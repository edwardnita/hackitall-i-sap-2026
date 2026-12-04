"""Team c11: value-ranked bidding, rating-aware pricing, rolling supply contracts."""
import re

from .common import order, quote


class Policy:
    timers = (2500, 1500, 800)
    tick_zero = True
    shield_at_award = True

    def __init__(self, ticks=None):
        self.announced = ticks is not None
        self.ticks = ticks if ticks else 500

    # ------------------------------------------------------------------ setup
    def reset(self, v):
        self.name = v["me"]["teamName"]
        s = v.get("auctionSettings") or {}
        self.start_cash = s.get("startingBalance") or 100000
        self.max_stores = s.get("maxStoresPerTeam") or 2
        self.min_bid = s.get("minBid") or 1
        self.max_bid = s.get("maxBid") or 1000000
        sup = list(v["suppliers"])
        prices = [p["pricePerUnit"] for p in sup] or [20]
        self.c_min = min(prices)
        self.R = 3.0 * sum(prices) / len(prices)
        self.pop = {z["name"]: z["population"] for z in v["zones"]}
        self.n_stores = len(v["stores"])
        self.zone_count = {}
        self.store_zones = {}
        self.values = {}
        data = (v.get("map") or {}).get("data")
        if data and data.get("stores"):
            for st in data["stores"]:
                zs = list(st.get("zones") or [])
                self.store_zones[st["name"]] = zs
                for z in zs:
                    self.zone_count[z] = self.zone_count.get(z, 0) + 1
            for st in data["stores"]:
                self.values[st["name"]] = self._value(st["zones"], st.get("shelfCapacity") or 0)
        self.seen_zone = {}
        self.lots_seen = set()
        self.seen_values = {}
        self.last_bid_ms = -10 ** 12
        # trading state
        self.dur_cap = max(1, self.ticks // 10)
        self.cap_known = self.announced
        self.cust = {}
        self.price = {}
        self.prev_inv = {}
        self.prev_rating = {}
        self.xema = {}
        self.ceiling_ticks = {}
        self.short = {}
        self.adj = {}
        self.queued_since = {}

    def _zone_n(self, z):
        if z in self.zone_count:
            return max(1, self.zone_count[z])
        if self.seen_zone and self.lots_seen:
            est = self.seen_zone.get(z, 0) * self.n_stores / len(self.lots_seen)
            return max(1.0, est)
        return max(1.0, self.n_stores * 1.5 / max(1, len(self.pop)))

    def _customers(self, zones):
        return sum(self.pop.get(z, 0) / self._zone_n(z) for z in zones)

    def _best_price(self, cust, cap, c=None):
        """Price maximising (p - c) * min(demand(p), cap)."""
        c = self.c_min if c is None else c
        R = self.R
        maxd = 1.5 * cust
        p = (R + c) / 2.0
        if maxd > 0 and cap > 0 and maxd * (1 - p / R) > cap:
            p = R * (1 - cap / maxd)
        return max(int(c) + 1, min(int(R) - 1, int(round(p))))

    def _demand(self, sid, p):
        return 1.5 * self.cust.get(sid, 0) * max(0.0, 1 - p / self.R)

    def _value(self, zones, shelf):
        cust = self._customers(zones)
        cap = shelf if shelf else 1e9
        p = self._best_price(cust, cap)
        units = min(1.5 * cust * max(0.0, 1 - p / self.R), cap)
        return (p - self.c_min) * units * max(1, self.ticks - 5)

    # ---------------------------------------------------------------- auction
    def on_auction(self, v):
        a = v["auction"]
        if not a:
            return None
        name = a["storeName"]
        zones = a.get("zoneNames") or self.store_zones.get(name, [])
        if name not in self.lots_seen:
            self.lots_seen.add(name)
            for z in zones:
                self.seen_zone[z] = self.seen_zone.get(z, 0) + 1
        owned = sum(1 for s in v["stores"] if s.get("owner") == self.name)
        need = self.max_stores - owned
        if need <= 0 or a["currentLeader"] == self.name:
            return None
        now = v["nowMs"]
        if now - self.last_bid_ms < 520:
            return None
        cash = v["me"]["balance"] or 0
        val = self._value(zones, a.get("shelfCapacity") or 0)
        self.seen_values[name] = val
        if self.values:
            pool = [x for n, x in self.values.items() if n not in self.lots_seen] + [val]
        else:
            pool = list(self.seen_values.values())
        pool.sort(reverse=True)
        hi, lo = pool[0], pool[len(pool) // 2]
        score = 1.0 if hi <= lo else min(1.0, max(0.0, (val - lo) / (hi - lo)))
        remaining = max(1, self.n_stores - len(self.lots_seen) + 1)
        reserve = 0.4 * self.start_cash
        budget = max(0, cash - reserve)
        if remaining <= need + 1:
            w = 1.0
        else:
            w = 0.1 + 0.85 * score * score
            if need > 1:
                w *= 0.85
        limit = int(min(budget * w, self.max_bid))
        high = a["currentHighBid"] or 0
        if high + 1 > limit:
            return None
        left = a["endsAtEpochMs"] - now if a.get("endsAtEpochMs") else 10000
        if left > 3000:
            return None
        if left <= 1000:
            bid = limit
        else:
            bid = min(limit, max(high + 1, int(high * 1.08) + 1, self.min_bid))
        self.last_bid_ms = now
        return int(bid)

    def on_award(self, v):
        acts = []
        for s in v["storeDetails"]:
            if s.get("owner") == self.name and s["id"] not in self.price:
                zones = self.store_zones.get(s["name"], [])
                cust = self._customers(zones) if zones else 100
                p = self._best_price(cust, s.get("shelfCapacity") or 1e9)
                self.price[s["id"]] = p
                acts.append(quote(s["id"], p))
        return acts

    # ---------------------------------------------------------------- trading
    def on_response(self, action, status, body):
        if action.get("type") == "contract" and status == 400 and not self.cap_known:
            text = str(body)
            if "uration" in text:
                nums = [int(x) for x in re.findall(r"\d+", text)]
                nums = [x for x in nums if 0 < x < action["durationTicks"]]
                if nums:
                    self.dur_cap = max(nums)
                    self.cap_known = True
                else:
                    self.dur_cap = max(1, action["durationTicks"] // 2)
                self.ticks = self.dur_cap * 10 + 5

    def _initial_customers(self, v, sid, name):
        zones = self.store_zones.get(name)
        if zones:
            return self._customers(zones)
        zst = (v.get("zone-stats") or {}).get("zones") or []
        tot = 0.0
        for z in zst:
            if any(x["storeId"] == sid for x in z.get("stores", [])):
                n = sum(1 for x in z["stores"] if x.get("ownerTeam")) or 1
                tot += z["population"] / n
        return tot or 100.0

    def on_tick(self, v):
        if v["phase"] != "PLAYING":
            return None
        t = v["tick"]
        stores = v["market"]["stores"]
        if not stores:
            return None
        if not self.announced and t >= self.ticks - 3:
            self.ticks = t + 15
        acts = []
        details = {s["id"]: s for s in v["storeDetails"]}
        live = [c for c in v["contracts"]["contracts"] if c["status"] in ("QUEUED", "ACTIVE")]
        sup = {p["id"]: p for p in v["suppliers"]}
        cash = v["me"]["balance"]
        T = self.ticks
        stuck = set()
        queued_value = 0
        fresh = {}
        for c in live:
            if c["status"] == "QUEUED":
                first = self.queued_since.setdefault(c["contractId"], t)
                if t - first >= max(3, c["durationTicks"] // 3):
                    stuck.add(c["contractId"])
                    acts.append(dict(type="cancel", contractId=c["contractId"]))
                    continue
                queued_value += c["quantityPerTick"] * c["offeredPrice"] * c["durationTicks"]
                if t - first >= 1:
                    fresh[c["storeId"]] = fresh.get(c["storeId"], 0) + 1
        live = [c for c in live if c["contractId"] not in stuck]
        for s in stores:
            sid = s["storeId"]
            shelf = s.get("shelfCapacity") or details.get(sid, {}).get("shelfCapacity") or 1
            inv = sum(i["quantity"] for i in s.get("inventory") or [])
            rating = s.get("rating")
            mine = [c for c in live if c["storeId"] == sid]
            inflow = sum(c["quantityPerTick"] for c in mine
                         if c["status"] == "ACTIVE" and c["startTick"] is not None and c["startTick"] < t <= c["endTick"])
            prev = self.prev_inv.get(sid)
            p = self.price.get(sid)
            sold = 0
            if prev is not None and p and t > 0:
                avail = min(shelf, prev + inflow)
                sold = max(0, avail - inv)
                frac = max(0.05, 1 - p / self.R)
                est = sold / (1.5 * frac)
                old = self.cust.get(sid)
                if old is None:
                    self.cust[sid] = est
                elif inv > 0 or est > old:
                    self.cust[sid] = 0.7 * old + 0.3 * est
            self.prev_inv[sid] = inv
            if sid not in self.cust:
                self.cust[sid] = self._initial_customers(v, sid, details.get(sid, {}).get("name", ""))
            cust = self.cust[sid]
            short = self.short.get(sid, 0)
            # --- price: profit-maximising base, raised when supply falls short, trimmed for rating
            p_opt = self._best_price(cust, shelf)
            d_opt = self._demand(sid, p_opt)
            future = sum(c["quantityPerTick"] for c in mine if c["status"] == "ACTIVE" and c["endTick"] >= t + 2)
            queued = sum(c["quantityPerTick"] for c in mine if c["status"] == "QUEUED")
            supply_rate = future + inv / 3.0
            base = p_opt
            if t > 6 and supply_rate < 0.9 * d_opt:
                base = max(p_opt, self._best_price(cust, max(1.0, supply_rate)))
            adj = self.adj.get(sid, 1.0)
            rp = self.prev_rating.get(sid)
            if rating is not None:
                self.prev_rating[sid] = rating
            if p and rp is not None and rating is not None and t > 1:
                if rating >= 4.995 and rp >= 4.995:
                    k = self.ceiling_ticks.get(sid, 0) + 1
                    self.ceiling_ticks[sid] = k
                    if k % 3 == 0:
                        adj = min(1.0, adj + 0.02)
                else:
                    self.ceiling_ticks[sid] = 0
                    if 0.5 < rp < 5 and 0.5 < rating < 5 and inv > 0 and sold > 0:
                        x = (rating - rp - 0.004) / 0.05
                        xe = self.xema.get(sid)
                        xe = x if xe is None else 0.6 * xe + 0.4 * x
                        self.xema[sid] = xe
                        avg = p / max(0.2, 1 - xe)
                        if (xe < -0.01 and not short) or xe > 0.06:
                            want_p = avg * (0.98 if xe < 0 else 0.97)
                            adj = min(1.0, max(0.55, adj * (1 + 0.6 * (want_p / p - 1))))
                            self.xema[sid] = None
            self.adj[sid] = adj
            floor_p = int(self.c_min + 0.3 * (p_opt - self.c_min)) + 1
            newp = max(floor_p, min(int(self.R) - 1, int(round(base * adj))))
            if p:
                newp = max(p - 3, min(p + 3, newp))
            if t >= T - 8:
                newp = max(newp, p_opt)
            if t >= T - 2:
                newp = self._best_price(cust, max(1, inv))
            if newp != p:
                self.price[sid] = newp
                acts.append(quote(sid, newp))
                p = newp
            # --- supply
            demand = max(self._demand(sid, p), d_opt)
            target = min(shelf, demand * 1.1)
            want = target - future - queued
            if inv < demand * 0.3:
                want += min(demand * 0.2, shelf - inv)
            if inv + future > shelf * 0.95:
                want = 0
            remaining = T - t
            want = int(want)
            if remaining <= 2 or want <= 0:
                self.short[sid] = max(0, short - 1)
                continue
            unit = max(1, want) * (self.c_min + 2)
            dur = int(min(self.dur_cap, remaining, max(10, 0.5 * cash / unit)))
            contested = short > 0 or fresh.get(sid)
            premium = min(3, max(1, int(0.35 * (p - self.c_min))), 1 + short // 4) if contested else 0
            queue_room = max(0, 0.25 * cash - queued_value)
            if contested and queued_value > 0 and queue_room <= 0:
                self.short[sid] = short + 1
                continue
            picks, unmet = self._pick(sup, want, premium, contested)
            self.short[sid] = short + 1 if (unmet > 0 or fresh.get(sid)) and t > 3 else max(0, short - 1)
            for p_id, q, offer in picks:
                d = dur
                if q * offer * d > cash * 0.9:
                    d = max(4, min(d, int(cash * 0.9 / (q * offer))))
                    if q * offer * d > cash * 0.9:
                        q = int(cash * 0.9 / (offer * d))
                if q <= 0 or d > remaining:
                    break
                cash -= q * offer * d
                sup[p_id] = dict(sup[p_id], usedCapacity=(sup[p_id].get("usedCapacity") or 0) + q)
                acts.append(order(sid, p_id, q, d, offer))
        return acts

    def _pick(self, sup, want, premium, contested):
        """Cheapest capacity first, in chunks; a premium when capacity is contested."""
        out = []
        ranked = sorted(sup.values(), key=lambda p: p["pricePerUnit"])
        for p in ranked:
            if want <= 0:
                break
            free = p["capacityPerTick"] - (p.get("usedCapacity") or 0)
            if free <= 0:
                continue
            q = min(want, free)
            tight = contested or free < 2 * q
            offer = p["pricePerUnit"] + (premium if tight else 0)
            chunk = max(10, p["capacityPerTick"] // 8) if tight else q
            while q > 0:
                c = min(q, chunk)
                out.append((p["id"], int(c), offer))
                q -= c
                want -= c
        unmet = want
        if want > 0 and ranked:
            p = min(ranked, key=lambda p: p["pricePerUnit"] - 0.001 * p["capacityPerTick"])
            c = int(min(want, max(10, p["capacityPerTick"] // 8)))
            out.append((p["id"], c, p["pricePerUnit"] + max(1, premium)))
        return out, unmet

