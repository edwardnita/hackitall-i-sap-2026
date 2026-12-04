"""Team c12: quality-weighted late sniping, rating-aware pricing, rolling supply contracts."""
from math import floor

from .common import order, quote

FT, FR, SP, RS = 0.8, 0.02, 0.05, 0.05      # rating settings (server defaults)
K = 3.0                                      # demand elasticity (server default)
DPC = 1.5                                    # demand per customer (server default)
DEBUG = True


def rnd(x):
    return int(floor(x + .5))


class Policy:
    timers = (1800, 1250, 700, 150)
    tick_zero = True
    shield_at_award = True

    # tunables
    SNIPE_MS = 230
    RESERVE = 20000
    PREMIUM = 900          # credits per customer of expected share above the alternative
    BASE = 2500
    DELTA = 0.08           # undercut while climbing
    HOLD = 0.05            # markup over the zone average once the rating is near the ceiling
    D_PREF = 25
    ENDGAME = 15

    def __init__(self, ticks=None):
        self.announced = ticks
        self.ticks = ticks or 500

    # ------------------------------------------------------------------ lobby
    def reset(self, v):
        self.name = v["me"]["teamName"]
        st = v.get("auctionSettings") or {}
        self.max_stores = st.get("maxStoresPerTeam") or 2
        self.min_bid = st.get("minBid") or 1
        self.max_bid = st.get("maxBid") or 1000000
        self.cooldown = st.get("bidCooldownMs") or 500
        self.last_bid_ms = None
        names = v.get("teamDisplayNames") or ()
        self.n_teams = len(names) or 20
        self.zpop = {z["name"]: z["population"] for z in v["zones"]}
        self.zname = {z["id"]: z["name"] for z in v["zones"]}
        self.store_name = {s["id"]: s["name"] for s in v["stores"]}
        self.store_rating = {s["name"]: s.get("rating") or 3.0 for s in v["stores"]}
        self.shelf = {d["name"]: d.get("shelfCapacity") or 0 for d in (v.get("storeDetails") or ())}
        self.szones = {}
        data = (v.get("map") or {}).get("data")
        self.has_map = bool(data and data.get("stores"))
        if self.has_map:
            for z in data.get("zones") or ():
                self.zpop.setdefault(z["name"], z.get("population") or 0)
            for s in data["stores"]:
                self.szones[s["name"]] = list(s.get("zones") or ())
                if s.get("shelfCapacity"):
                    self.shelf.setdefault(s["name"], s["shelfCapacity"])
        self.seen = set()
        self.quality_cache = None
        # trading state
        self.dcap = max(2, int(self.ticks * 0.1))
        self.prices = {}
        self.mem = {}
        self.queued_since = {}
        self.premium = {}
        self.gamma = 1.0
        self.my_zones = {}

    # ---------------------------------------------------------------- auction
    def _n_per_zone(self):
        count = {}
        for zs in self.szones.values():
            for z in zs:
                count[z] = count.get(z, 0) + 1
        return count

    def _quality(self, name, count):
        zs = self.szones.get(name)
        if not zs:
            return None
        r = self.store_rating.get(name, 3.0) or 3.0
        cust = 0.0
        for z in zs:
            n = max(1, count.get(z, 1))
            if not self.has_map:
                n = max(n, self._n_guess)
            cust += self.zpop.get(z, 0) * r / (r + 3.0 * (n - 1))
        shelf = self.shelf.get(name) or 0
        if shelf:
            cust = min(cust, shelf / 1.15)
        return cust

    def _lot_values(self, current):
        count = self._n_per_zone()
        if not self.has_map:
            seen_links = sum(len(z) for z in self.szones.values())
            per_store = seen_links / max(1, len(self.szones))
            self._n_guess = max(2, rnd(len(self.store_name) * per_store / max(1, len(self.zpop))))
        q = {}
        known = []
        for name in self.store_name.values():
            val = self._quality(name, count)
            if val is not None:
                q[name] = val
                known.append(val)
        fill = sum(known) / len(known) if known else 100.0
        return {name: q.get(name, fill) for name in self.store_name.values()}

    def _note_lot(self, a):
        name = a["storeName"]
        self.seen.add(name)
        if name not in self.szones and a.get("zoneNames"):
            self.szones[name] = list(a["zoneNames"])
        if a.get("shelfCapacity"):
            self.shelf.setdefault(name, a["shelfCapacity"])

    def _cap(self, v, a, need):
        name = a["storeName"]
        q = self._lot_values(name)
        qi = q.get(name, 0.0)
        others = sorted((q[n] for n in q if n not in self.seen), reverse=True)
        balance = v["me"]["balance"]
        spend = max(0, balance - self.RESERVE)
        cap = spend * (0.55 if need >= 2 else 1.0)
        owned_by_others = sum(1 for s in v["stores"] if s.get("owner") and s["owner"] != self.name)
        demand_others = max(0, (self.n_teams - 1) * self.max_stores - owned_by_others)
        left = len(others)
        if left < need + 2:
            return cap
        alt = others[min(left - 1, int(left * 0.6))]
        slack = left - demand_others - need
        if qi <= alt:
            # a weak lot: pass only while there are clearly more lots than buyers
            if slack >= 4:
                return 0
            return min(cap, self.BASE + self.PREMIUM * qi * 0.15)
        return min(cap, self.BASE + self.PREMIUM * (qi - alt))

    def on_auction(self, v):
        a = v.get("auction")
        if not a:
            return None
        self._note_lot(a)
        for other in v.get("auctions") or ():
            self._note_lot(other)
        if a.get("status") not in (None, "OPEN"):
            return None
        owned = sum(1 for s in v["stores"] if s.get("owner") == self.name)
        need = self.max_stores - owned
        if need <= 0 or a.get("currentLeader") == self.name:
            return None
        now = v["nowMs"]
        left = a["endsAtEpochMs"] - now
        if left <= 0:
            return None
        if self.last_bid_ms is not None and now - self.last_bid_ms < self.cooldown:
            return None
        lots = [x for x in (v.get("auctions") or ()) if x.get("status") in (None, "OPEN")]
        parallel = len(lots) > 1
        if parallel:
            if left > 1900:
                return None
            leading = sum(1 for x in lots if x.get("currentLeader") == self.name)
            if leading >= need:
                return None
            best, best_gap = None, 0
            for x in lots:
                if x.get("currentLeader") == self.name:
                    continue
                c = self._cap(v, x, need)
                gap = c - x.get("currentHighBid", 0)
                if gap > best_gap:
                    best, best_gap = x, gap
            if best is None or best["roundId"] != a["roundId"]:
                return None
        elif left > self.SNIPE_MS:
            return None
        cap = int(self._cap(v, a, need))
        high = a.get("currentHighBid") or 0
        cap = min(cap, v["me"]["balance"], self.max_bid)
        if cap <= high or cap < self.min_bid:
            return None
        if high <= 0:
            amount = max(self.min_bid, int(cap * 0.2))
        else:
            amount = high + max(1, int(high * 0.08), int((cap - high) * 0.25))
        amount = max(self.min_bid, min(cap, amount))
        if amount <= high:
            return None
        self.last_bid_ms = now
        return amount

    def on_bid_result(self, rid, amount, status):
        return None

    def on_award(self, v):
        acts = []
        R = self._reservation(v)
        for s in v["stores"]:
            if s.get("owner") == self.name and s["id"] not in self.prices:
                self.prices[s["id"]] = int(R) + 1
                acts.append(quote(s["id"], int(R) + 1))
        return acts

    # ---------------------------------------------------------------- trading
    def _reservation(self, v):
        ps = [p["pricePerUnit"] for p in v["suppliers"]]
        return K * sum(ps) / len(ps) if ps else 60.0

    def _world(self, v):
        """zones: id -> (population, [(storeId, rating, owner)]); my store -> zone ids."""
        zs = v.get("zone-stats")
        zones, member = {}, {}
        if zs and zs.get("zones"):
            for z in zs["zones"]:
                rows = [(s["storeId"], s.get("rating") or 0.0, s.get("ownerTeam")) for s in z.get("stores") or ()]
                zones[z["zoneId"]] = (z.get("population") or 0, rows)
                for sid, _, _ in rows:
                    member.setdefault(sid, []).append(z["zoneId"])
            return zones, member
        by_name = {s["name"]: s for s in v["stores"]}
        zid = {name: i for i, name in self.zname.items()}
        for sname, znames in self.szones.items():
            s = by_name.get(sname)
            if not s:
                continue
            for zn in znames:
                i = zid.get(zn, zn)
                pop, rows = zones.setdefault(i, (self.zpop.get(zn, 0), []))
                rows.append((s["id"], s.get("rating") or 3.0, s.get("owner")))
                member.setdefault(s["id"], []).append(i)
        return zones, member

    def _demand(self, sid, rating, price, zones, member, R):
        willing = pool_total = 0
        rivals = 0
        for zi in member.get(sid, ()):
            pop, rows = zones[zi]
            total = rating + sum(r for s, r, o in rows if o and s != sid)
            rivals += sum(1 for s, r, o in rows if o and s != sid)
            cust = rnd(pop * rating / total) if total > 0 else pop
            pool = rnd(cust * DPC)
            pool_total += pool
            willing += rnd(pool * max(0.0, 1 - price / R))
        return willing, pool_total, rivals

    def on_tick(self, v):
        if v.get("phase") not in (None, "PLAYING"):
            return None
        t = v["tick"]
        if t >= self.ticks:
            self.ticks = t + 50
        stores = v["market"]["stores"]
        if not stores:
            return None
        sups = [p for p in v["suppliers"] if p.get("capacityPerTick", 0) > 0]
        if not sups:
            return None
        R = self._reservation(v)
        cmin = min(p["pricePerUnit"] for p in sups)
        zones, member = self._world(v)
        live = [c for c in v["contracts"]["contracts"] if c["status"] in ("QUEUED", "ACTIVE")]
        balance = v["me"]["balance"]
        acts = []
        end = self.ticks
        left = end - t

        # stuck queued contracts: count them as uncertain, cancel once waiting costs more than the penalty
        max_offer = int(0.42 * R)
        for c in live:
            if c["status"] == "QUEUED":
                first = self.queued_since.setdefault(c["contractId"], t)
                waited = t - first
                if waited >= 1:
                    c["_unsure"] = True
                if waited >= max(2, int(0.2 * c["durationTicks"])):
                    acts.append(dict(type="cancel", contractId=c["contractId"]))
                    sup = c["supplierId"]
                    self.premium[sup] = min(2, max(self.premium.get(sup, 0), c["offeredPrice"] + 1 - self._list(v, sup)))
                    c["_cancel"] = True
        live = [c for c in live if not c.get("_cancel")]

        rem = {p["id"]: p["capacityPerTick"] - (p.get("usedCapacity") or 0) for p in sups}
        for c in live:
            if c["status"] == "QUEUED" and c["supplierId"] in rem:
                rem[c["supplierId"]] -= c["quantityPerTick"]

        plans = []
        for s in stores:
            sid = s["storeId"]
            shelf = s["shelfCapacity"]
            inv = s.get("usedShelfSpace") or 0
            rating = s["rating"]
            m = self.mem.setdefault(sid, dict(A=None, r=None, inv=None, d=0, p=None, W=None))
            mine = [c for c in live if c["storeId"] == sid]
            self._learn(m, inv, rating, R)

            d1 = sum(c["quantityPerTick"] for c in mine if c["status"] == "ACTIVE" and c["endTick"] >= t + 1)
            d2 = sum(c["quantityPerTick"] for c in mine if c["endTick"] >= t + 2 and not c.get("_unsure"))
            stock1 = min(shelf, inv + d1)

            price, W, pool, rivals = self._price(m, sid, rating, stock1, zones, member, R, cmin, left)
            if self.prices.get(sid) != price:
                self.prices[sid] = price
                acts.append(quote(sid, price))
            m.update(r0=m["r"] if m["r"] is not None else rating, r=rating, inv=inv, d=d1, p=price, W=W, shelf=shelf)

            # supply for t + 2, planned at the normal (not the stock-clearing) price
            if left < 3:
                continue
            normal = self._normal(m, rating, rivals, R, cmin)
            if left <= self.ENDGAME:
                normal = max(normal, int(round((R + cmin) / 2)))
            S = min(shelf, self._demand(sid, rating, normal, zones, member, R)[0] * self.gamma)
            if rating < m.get("r0", rating):
                S *= 0.97
            after1 = max(0, stock1 - min(stock1, S))
            buffer = 0.4 * S if left > self.ENDGAME else 0.05 * S
            rate = S * 1.03 + (buffer - after1) / 3.0
            rate = min(rate, shelf - after1)
            need = rate - d2
            if inv >= 0.85 * shelf and d2 > S * 1.1:
                # shelf is full and more is coming than sells: cancel the longest surplus contracts
                surplus = d2 - S
                for c in sorted((c for c in mine if c["status"] == "ACTIVE" and c["endTick"] >= t + 3),
                                key=lambda c: -c["endTick"]):
                    if c["quantityPerTick"] <= surplus:
                        acts.append(dict(type="cancel", contractId=c["contractId"]))
                        surplus -= c["quantityPerTick"]
                continue
            if need < max(3, 0.05 * S):
                continue
            plans.append((sid, need, S))

        for sid, need, S in plans:
            for p in sorted(sups, key=lambda p: p["pricePerUnit"] + self.premium.get(p["id"], 0)):
                if need < 3:
                    break
                free = rem[p["id"]]
                limit = max(10, 3 * p["capacityPerTick"] // max(1, self.n_teams)) if t <= 2 else free
                qty = int(min(need, free, limit, p["capacityPerTick"]))
                if qty < 3:
                    continue
                offer = p["pricePerUnit"] + self.premium.get(p["id"], 0)
                if free < 2 * qty:
                    offer += 1
                offer = max(p["pricePerUnit"], min(offer, max_offer))
                budget = max(0, balance - 200) * (0.35 if len(plans) > 1 else 0.5)
                d = min(self.dcap, self.D_PREF, left, int(budget // (qty * offer)))
                if d < 4:
                    d = min(4, self.dcap, left)
                    qty = min(qty, int(budget // (offer * d)) if d > 0 else 0)
                if d < 3 or qty < 3:
                    break
                acts.append(order(sid, p["id"], qty, d, offer))
                balance -= qty * offer * d
                rem[p["id"]] -= qty
                need -= qty
        if DEBUG and self.name == "House 01" and t in (0, 1, 3, 10, 50, 150, 300, 450):
            import sys
            info = [(s["storeId"], round(s["rating"], 2), s.get("usedShelfSpace"), s["shelfCapacity"], self.prices.get(s["storeId"]),
                     None if self.mem[s["storeId"]]["A"] is None else round(self.mem[s["storeId"]]["A"], 1)) for s in stores]
            nq = sum(1 for c in live if c["status"] == "QUEUED")
            na = sum(c["quantityPerTick"] for c in live if c["status"] == "ACTIVE")
            print(f"t={t} bal={v['me']['balance']} R={R:.1f} cmin={cmin} g={self.gamma:.2f} stores={info} q={nq} actQty={na} prem={self.premium} acts={len(acts)}", file=sys.stderr)
        return acts

    def _list(self, v, sup):
        for p in v["suppliers"]:
            if p["id"] == sup:
                return p["pricePerUnit"]
        return 0

    def _learn(self, m, inv, rating, R):
        if m["r"] is None or m["p"] is None:
            return
        delivered = min(m["d"], m["shelf"] - m["inv"])
        sold = m["inv"] + delivered - inv
        p = m["p"]
        if sold < 0 or p >= R:
            return
        W = m["W"] or 0
        if inv > 0 and W > 0 and sold > 0:
            self.gamma = 0.9 * self.gamma + 0.1 * (sold / W)
        if not (0.5 + 1e-9 < rating < 5 - 1e-9 and 0.5 + 1e-9 < m["r"] < 5 - 1e-9):
            return
        if sold <= 0:
            return
        if inv > 0:
            f = 1.0
        else:
            f = min(1.0, sold / max(1.0, W * self.gamma))
        fa = (f - FT) * (FR if f >= FT else SP)
        pa = rating - m["r"] - fa
        if abs(pa) < 1e-12:
            return
        x = pa / RS
        if x >= 0.9:
            return
        A = p / (1 - x)
        A = max(1.0, min(R * 1.2, A))
        m["A"] = A if m["A"] is None else 0.65 * m["A"] + 0.35 * A

    def _normal(self, m, rating, rivals, R, cmin):
        ceil_p = (R + cmin) / 2
        if not rivals:
            return int(round(ceil_p))
        A = m["A"] if m["A"] is not None else 0.5 * R
        if rating >= 4.85:
            p = A * (1 + self.HOLD)
        else:
            p = A * (1 - self.DELTA)
        if rating >= 2.5:
            floor_p = 0.45 * R
        elif rating >= 1.5:
            floor_p = 0.40 * R
        else:
            floor_p = max(0.35 * R, 1.25 * cmin)
        floor_p = max(floor_p, 1.2 * cmin)
        return int(round(max(floor_p, min(ceil_p, p))))

    def _price(self, m, sid, rating, stock, zones, member, R, cmin, left):
        closed = int(R) + 1
        _, _, rivals = self._demand(sid, rating, 0, zones, member, R)
        if stock <= 0:
            return closed, 0, 0, rivals
        p = self._normal(m, rating, rivals, R, cmin)
        if left <= self.ENDGAME:
            p = max(p, int(round((R + cmin) / 2)))
        W, pool, _ = self._demand(sid, rating, p, zones, member, R)
        if W * self.gamma > stock and pool > 0:
            clear = R * (1 - stock / (0.9 * pool * self.gamma))
            p = max(p, min(closed - 1, int(clear + 0.999)))
            W, pool, _ = self._demand(sid, rating, p, zones, member, R)
        return p, W, pool, rivals

    def on_response(self, action, status, body):
        if status == 200:
            return
        if action.get("type") == "contract" and status == 400 and "uration" in str(body):
            self.dcap = max(2, min(self.dcap, action["durationTicks"]) * 2 // 3)
        elif action.get("type") == "price":
            self.prices.pop(action["storeId"], None)
