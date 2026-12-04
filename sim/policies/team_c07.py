"""Team c07: value-ranked outposts, last-moment bids, demand-matched contracts, rating-aware prices."""
from .common import order, quote


class Policy:
    timers = (2200, 800)
    tick_zero = True
    shield_at_award = True

    def __init__(self, ticks=500):
        self.T = max(2, int(ticks))
        self.dur_cap = max(1, min(self.T, self.T // 10))
        self.prem = 1
        self.shade = {}
        self.prev_rating = {}
        self.price = {}

    # ------------------------------------------------------------------ setup
    def reset(self, v):
        self.name = v["me"]["teamName"]
        self.sup = [dict(p) for p in v["suppliers"]]
        prices = [p["pricePerUnit"] for p in self.sup] or [20]
        self.avg = sum(prices) / len(prices)
        self.cmin = min(prices)
        self.R = 3.0 * self.avg
        self.maxstores = v["auctionSettings"].get("maxStoresPerTeam", 2)
        self.zpop = {z["name"]: z["population"] for z in v["zones"]}
        self.nstores = len(v["stores"])
        self.info = {}
        self.names_in_order = []
        data = (v.get("map") or {}).get("data")
        if data and data.get("stores"):
            for s in data["stores"]:
                self.info[s["name"]] = (s.get("shelfCapacity", 0), tuple(s.get("zones") or ()))
            for z in data.get("zones") or []:
                self.zpop.setdefault(z["name"], z["population"])
        self.nz = {}
        for cap, zs in self.info.values():
            for z in zs:
                self.nz[z] = self.nz.get(z, 0) + 1
        self.seen = []
        self.seen_set = set()
        self.done = set()
        self.last_round = None
        self.price_set_at_award = set()

    # ---------------------------------------------------------------- auction
    def _value(self, name, cap, zones):
        """Rough profit per tick of an outpost if every outpost were owned."""
        cust = 0.0
        for z in zones:
            pop = self.zpop.get(z, 0)
            n = self.nz.get(z) or max(1.0, self.nstores / max(1, len(self.zpop)))
            cust += pop / n
        p = 1.3 * self.cmin + 2
        d = cust * 1.5 * max(0.0, 1 - p / self.R)
        d = min(d, cap * 1.0 if cap else d)
        return d * (p - self.cmin)

    def on_auction(self, v):
        a = v["auction"]
        if a is None:
            return None
        name = a["storeName"]
        rid = a["roundId"]
        if rid != self.last_round:
            if self.last_round is not None and self.cur_name:
                self.done.add(self.cur_name)
            self.last_round = rid
            self.cur_name = name
        held = sum(1 for s in v["stores"] if s["owner"] == self.name)
        need = self.maxstores - held
        if need <= 0 or a["currentLeader"] == self.name:
            return None
        bal = v["me"]["balance"]
        cap, zones = self.info.get(name, (a.get("shelfCapacity", 0), tuple(a.get("zoneNames") or ())))
        if not zones:
            zones = tuple(a.get("zoneNames") or ())
        val = self._value(name, a.get("shelfCapacity") or cap, zones)
        pool = []
        for n2, (c2, z2) in self.info.items():
            if n2 not in self.done:
                pool.append(self._value(n2, c2, z2))
        if pool:
            better = sum(1 for x in pool if x > val * 1.0001)
            if len(pool) > need * 2 and better >= need * 8:
                return None
        total = val * self.T * 0.25
        budget = bal * (0.38 if need > 1 else 0.5)
        cap_bid = int(min(total, budget))
        high = a["currentHighBid"]
        left = a["endsAtEpochMs"] - v["nowMs"]
        if left > 2600:
            return None
        if left > 1300:
            amt = high + 1
        else:
            amt = max(high + 1, int(high * 2) + 1, 300 + (sum(map(ord, self.name)) * 7 + rid * 131 + rid * rid * 17 * sum(map(ord, self.name))) % 700)
        amt = max(amt, a.get("minBid", 1) or 1)
        if amt > cap_bid or amt > bal:
            return None
        return amt

    def on_award(self, v):
        acts = []
        for s in v["stores"]:
            if s["owner"] == self.name and s["id"] not in self.price_set_at_award:
                self.price_set_at_award.add(s["id"])
                p = max(self.cmin + 1, int(round(self.avg * 1.2)))
                self.price[s["id"]] = p
                acts.append(quote(s["id"], p))
        return acts

    # ---------------------------------------------------------------- trading
    def on_tick(self, v):
        try:
            return self._trade(v)
        except Exception:
            return None

    def on_response(self, action, status, body):
        if action.get("type") == "contract" and status == 400:
            text = str(body).lower()
            if "duration" in text and self.dur_cap > 1:
                self.dur_cap = max(1, self.dur_cap // 2)

    def _demand(self, sid, zstats, rating, price):
        total = 0.0
        for z in zstats:
            members = z["stores"]
            if not any(m["storeId"] == sid for m in members):
                continue
            ssum = 0.0
            for m in members:
                if m["storeId"] == sid:
                    ssum += rating
                elif m.get("ownerTeam"):
                    ssum += m["rating"]
            if ssum <= 0:
                continue
            cust = round(z["population"] * rating / ssum)
            maxd = round(cust * 1.5)
            total += round(maxd * max(0.0, 1 - price / self.R))
        return total

    def _trade(self, v):
        if v["phase"] != "PLAYING":
            return None
        t = v["tick"]
        stores = v["market"]["stores"]
        if not stores:
            return None
        zs = (v.get("zone-stats") or {}).get("zones")
        if zs is None:
            zs = self._fake_zones(v, stores)
        cash = v["me"]["balance"]
        live = [c for c in v["contracts"]["contracts"] if c["status"] in ("QUEUED", "ACTIVE")]
        free = {p["id"]: p["capacityPerTick"] - p["usedCapacity"] for p in v["suppliers"]}
        listed = {p["id"]: p["pricePerUnit"] for p in v["suppliers"]}
        acts = []
        remaining = self.T - t
        # queue pressure: raise the premium when a contract has waited
        stuck = 0
        for c in live:
            if c["status"] == "QUEUED":
                age = t - (c["endTick"] - c["durationTicks"])
                if age >= 2:
                    stuck += 1
        if stuck:
            self.prem = min(self.prem + 1, 2)
        elif t % 10 == 0 and self.prem > 1:
            self.prem -= 1

        plans = []
        for s in stores:
            sid = s["storeId"]
            rating = s["rating"]
            inv = s["usedShelfSpace"]
            cap = s["shelfCapacity"]
            mine = [c for c in live if c["storeId"] == sid]
            cover = sum(c["quantityPerTick"] for c in mine if c["endTick"] >= t + 2)
            tot_all = sum(c["quantityPerTick"] for c in mine)
            if mine:
                ceff = sum(c["offeredPrice"] * c["quantityPerTick"] for c in mine) / tot_all
            else:
                ceff = self.cmin + self.prem
            # price
            p0 = self.price.get(sid, int(round(self.avg * 1.2)))
            prev = self.prev_rating.get(sid, rating)
            dr = rating - prev
            self.prev_rating[sid] = rating
            sh = self.shade.get(sid, 1.0)
            if rating >= 4.9:
                sh *= 1.02
            elif dr < -0.003 or rating < 2.5:
                sh *= 0.93
            sh = 1.0
            self.shade[sid] = sh
            supply = max(cover, 1) + inv * 0.3
            best_p, best_v = p0, -1
            hi = int(self.R) - 1
            lo = int(ceff) + 1
            endgame = remaining <= 3
            if endgame:
                ceff_p = self.cmin
                supply = inv + cover
            else:
                ceff_p = ceff
            for p in range(max(1, lo if not endgame else self.cmin), max(lo, hi) + 1):
                d = self._demand(sid, zs, rating, p)
                val = (p - ceff_p) * min(d, supply)
                if val > best_v:
                    best_v, best_p = val, p
            newp = best_p if endgame else int(round(best_p * sh))
            newp = max(int(ceff) + 1 if not endgame else self.cmin, min(newp, hi))
            if newp != self.price.get(sid):
                self.price[sid] = newp
                acts.append(quote(sid, newp))
            # volume target
            p_now = self.price[sid]
            dem = self._demand(sid, zs, rating, p_now)
            target = dem * 1.05
            if inv > 2 * dem:
                target = 0
            elif inv > dem:
                target *= 0.5
            target = min(target, cap * 0.95)
            plans.append((sid, max(0, target - cover), cap))
        if remaining < 4:
            return acts
        pend = [pl for pl in plans if pl[1] >= 1]
        for i, (sid, deficit, cap) in enumerate(pend):
            budget = cash / (len(pend) - i)
            need = int(deficit + 0.999)
            ordered = sorted((p for p in v["suppliers"] if free[p["id"]] > 0), key=lambda p: p["pricePerUnit"])
            d = min(self.dur_cap, remaining, 20)
            for p in ordered:
                if need <= 0:
                    break
                q = min(need, free[p["id"]])
                offer = p["pricePerUnit"] + self.prem
                dd = d
                if q * offer * dd > budget:
                    dd2 = int(budget // max(1, q * offer))
                    if dd2 >= min(4, d):
                        dd = dd2
                    else:
                        dd = min(d, 4)
                        q = int(budget // max(1, offer * dd))
                if q < 1 or dd < 2:
                    continue
                acts.append(order(sid, p["id"], q, dd, offer))
                cost = q * offer * dd
                budget -= cost
                cash -= cost
                free[p["id"]] -= q
                need -= q
        return acts

    def _fake_zones(self, v, stores):
        """Tick 0 fallback: assume every outpost is owned and ratings are equal."""
        zones = []
        mine = {s["storeId"]: s for s in stores}
        for z, pop in self.zpop.items():
            members = []
            for name, (cap, zl) in self.info.items():
                if z in zl:
                    members.append(name)
            ms = []
            for s in v["stores"]:
                if s["name"] in members:
                    ms.append(dict(storeId=s["id"], rating=3.0, ownerTeam="x"))
            zones.append(dict(zoneName=z, population=pop, stores=ms))
        return zones
