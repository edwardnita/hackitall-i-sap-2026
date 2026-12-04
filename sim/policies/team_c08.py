"""Team c08 (oneshot): value-ranked sniping in the auction, demand-model pricing, rolling supply."""
from math import ceil, floor

from .common import order, quote

DEMAND_PER_CUSTOMER = 1.5
ELASTICITY_K = 3.0


class Policy:
    timers = (1600, 900, 450)
    tick_zero = True
    shield_at_award = True

    def __init__(self, ticks=500):
        self.ticks = max(2, int(ticks))

    # ------------------------------------------------------------------ setup
    def reset(self, v):
        self.name = v["me"]["teamName"]
        s = v["auctionSettings"] or {}
        self.start = s.get("startingBalance") or 100000
        self.max_stores = s.get("maxStoresPerTeam") or 2
        self.min_bid = max(1, s.get("minBid") or 1)
        self.max_bid = s.get("maxBid") or 1000000
        self.pop = {z["name"]: z["population"] for z in v["zones"]}
        sup = list(v["suppliers"])
        prices = [p["pricePerUnit"] for p in sup] or [20]
        self.R = ELASTICITY_K * sum(prices) / len(prices)
        self.cmin = min(prices)
        self.shelf = {d["name"]: d.get("shelfCapacity") or 0 for d in v["storeDetails"]}
        self.n_stores = len(v["stores"])
        self.store_zones = {}
        self.full_map = False
        data = (v.get("map") or {}).get("data")
        if data and data.get("stores"):
            for st in data["stores"]:
                self.store_zones[st["name"]] = tuple(st.get("zones") or ())
                if st.get("shelfCapacity"):
                    self.shelf.setdefault(st["name"], st["shelfCapacity"])
            self.full_map = len(self.store_zones) >= self.n_stores
        self.done = set()          # store names whose lot we have seen
        self.seen_values = []
        self.last_bid_ms = -10 ** 12
        self.my_bids = {}          # roundId -> amount while leading
        self.maxdur = max(1, floor(self.ticks * 0.1))
        self.end = self.ticks
        self.factor = {}           # per-store correction of the reservation price
        self.miss = {}
        self.prev = {}             # storeId -> (stock expected, willing expected)
        self.price = {}

    # --------------------------------------------------------------- helpers
    def zone_count(self, z):
        if self.full_map:
            return max(1, sum(1 for zs in self.store_zones.values() if z in zs))
        return max(1.0, self.n_stores / max(1, len(self.pop)) * 1.3)

    def estimate(self, name, zones, shelf):
        demand = sum(DEMAND_PER_CUSTOMER * self.pop.get(z, 0) / self.zone_count(z) for z in zones)
        units = demand * (self.R - self.cmin) / (2 * self.R)
        return min(shelf or units, units)

    # --------------------------------------------------------------- auction
    def on_auction(self, v):
        a = v.get("auction")
        if not a:
            return None
        name = a["storeName"]
        zones = tuple(a.get("zoneNames") or ())
        if zones:
            self.store_zones.setdefault(name, zones)
        shelf = a.get("shelfCapacity") or self.shelf.get(name, 0)
        value = self.estimate(name, zones, shelf)
        if name not in self.done:
            self.done.add(name)
            self.seen_values.append(value)
        rid = a["roundId"]
        lots = v.get("auctions") or ()
        leading = {l["roundId"]: l["currentHighBid"] for l in lots
                   if l.get("currentLeader") == self.name and l["roundId"] != rid}
        owned = sum(1 for s in v["stores"] if s.get("owner") == self.name)
        slots = self.max_stores - owned - len(leading)
        if slots <= 0 or a.get("currentLeader") == self.name:
            return None
        now = v["nowMs"]
        left = a["endsAtEpochMs"] - now
        if left > 1700 or now - self.last_bid_ms < 520:
            return None
        # is this lot good enough compared with what is still to come?
        remaining_lots = self.n_stores - len(self.done) + 1
        if self.full_map:
            rest = sorted((self.estimate(n, zs, self.shelf.get(n, 0)) for n, zs in self.store_zones.items()
                           if n not in self.done), reverse=True)
            rank = sum(1 for x in rest if x > value)
            good = rank < slots * 3
        else:
            ordered = sorted(self.seen_values)
            good = value >= ordered[len(ordered) // 2] * 0.9
        if not good and remaining_lots > slots * 2 + 1:
            return None
        bal = v["me"]["balance"]
        room = bal - 0.3 * self.start - sum(leading.values())
        cap = min(0.33 * self.start, 160 * value + 500, room, self.max_bid)
        high = a.get("currentHighBid") or 0
        bid = max(self.min_bid, high + 1, high + high // 10)
        if bid > cap:
            bid = int(cap)
        if bid <= high or bid < self.min_bid:
            return None
        self.last_bid_ms = now
        return int(bid)

    def on_award(self, v):
        acts = []
        for s in v["stores"]:
            if s.get("owner") == self.name and s["id"] not in self.price:
                p = int(ceil(self.R)) * 10
                self.price[s["id"]] = p
                acts.append(quote(s["id"], p))
        return acts

    # --------------------------------------------------------------- trading
    def demand(self, v, sid, name, rating):
        zs = v.get("zone-stats")
        total = 0
        if zs and zs.get("zones"):
            for z in zs["zones"]:
                stores = z.get("stores") or ()
                if not any(s["storeId"] == sid for s in stores):
                    continue
                rsum = sum(s["rating"] for s in stores if s.get("ownerTeam"))
                if rsum <= 0:
                    continue
                cust = floor(z["population"] * rating / rsum + .5)
                total += floor(cust * DEMAND_PER_CUSTOMER + .5)
            return total
        zones = self.store_zones.get(name, ())
        for zname in zones:
            rsum = 0.0
            for s in v["stores"]:
                if s.get("owner") and zname in self.store_zones.get(s["name"], ()):
                    rsum += s["rating"]
            rsum = max(rsum, rating)
            cust = floor(self.pop.get(zname, 0) * rating / rsum + .5)
            total += floor(cust * DEMAND_PER_CUSTOMER + .5)
        return total

    def on_tick(self, v):
        if v["phase"] != "PLAYING":
            return
        t = v["tick"]
        if t >= self.end - 1:      # round runs longer than assumed
            self.end = t + 20
        balance = v["me"]["balance"]
        sups = sorted(v["suppliers"], key=lambda p: (p["pricePerUnit"], -p["capacityPerTick"]))
        if not sups:
            return
        cmin = sups[0]["pricePerUnit"]
        stores = v["market"]["stores"]
        if not stores:
            return
        names = {s["id"]: s["name"] for s in v["stores"]}
        live = [c for c in v["contracts"]["contracts"] if c["status"] in ("QUEUED", "ACTIVE")]
        plans = []
        for s in stores:
            sid = s["storeId"]
            shelf = s.get("shelfCapacity") or 0
            inv = sum(i["quantity"] for i in s.get("inventory") or ())
            mine = [c for c in live if c["storeId"] == sid]
            incoming = sum(c["quantityPerTick"] for c in mine
                           if c["status"] == "ACTIVE" and (c["endTick"] or 0) >= t + 1)
            D = self.demand(v, sid, s.get("storeName") or names.get(sid, ""), s.get("rating") or 3.0)
            f = self.factor.get(sid, 1.0)
            # learn from last tick: did we sell what the model expected?
            if sid in self.prev:
                stock_exp, want_exp = self.prev[sid]
                sold = stock_exp - inv
                expect = min(stock_exp, want_exp)
                if expect >= 5 and sold < 0.6 * expect:
                    self.miss[sid] = self.miss.get(sid, 0) + 1
                    if self.miss[sid] >= 2:
                        f = max(0.3, f * 0.92)
                else:
                    self.miss[sid] = 0
                    if expect >= 5 and sold >= 0.98 * stock_exp and f < 1.0:
                        f = min(1.0, f * 1.02)
                self.factor[sid] = f
            R = self.R * f
            stock = min(shelf, inv + incoming) if shelf else inv + incoming
            if stock <= 0 or D <= 0:
                price = int(ceil(self.R)) * 10
                want = 0
            else:
                p = R * (1 - stock / D)
                price = int(max(cmin + 1, min(ceil(R) - 1, floor(p + .5))))
                want = D * max(0.0, 1 - price / R)
            self.prev[sid] = (stock, want)
            if self.price.get(sid) != price:
                status = yield quote(sid, price)
                if status == 200:
                    self.price[sid] = price
            target = D * (R - cmin) / (2 * R) if R > cmin else 0
            if shelf:
                target = min(shelf, target)
            cover = sum(c["quantityPerTick"] for c in mine if (c["endTick"] or 0) >= t + 2)
            need = int(target - cover)
            if need >= max(3, 0.1 * target):
                plans.append((sid, need, target))
        if not plans:
            return
        dur_full = min(self.maxdur, self.end - t)
        if dur_full < 2:
            return
        total_target = sum(p[2] for p in plans) or 1
        budget_all = balance - 300
        planned = {}
        for sid, need, target in plans:
            budget = budget_all * target / total_target
            for p in sups:
                if need <= 0 or budget <= 0:
                    break
                free = p["capacityPerTick"] - (p.get("usedCapacity") or 0) - planned.get(p["id"], 0)
                q = min(need, free)
                if q <= 0:
                    continue
                offer = p["pricePerUnit"]
                dur = dur_full
                if q * offer * dur > budget:
                    short = min(10, dur_full)
                    d2 = int(budget // (q * offer))
                    if d2 >= short:
                        dur = d2
                    else:
                        dur = short
                        q = int(budget // (offer * dur))
                if q < 1 or dur < 2:
                    break
                status = yield order(sid, p["id"], q, dur, offer)
                if status == 400 and dur > 2:
                    self.maxdur = max(2, dur // 2)
                    dur = self.maxdur
                    status = yield order(sid, p["id"], q, dur, offer)
                if status == 200:
                    cost = q * offer * dur
                    budget -= cost
                    budget_all -= cost
                    need -= q
                    planned[p["id"]] = planned.get(p["id"], 0) + q
