from math import ceil, floor
from .common import order, quote

DPC = 1.5      # demand per customer (manual default)
K = 3.0        # reservation price multiple (manual default)


class Policy:
    tick_zero = True
    shield_at_award = True
    timers = (2200, 1100, 450)

    def __init__(self, ticks=500):
        self.ticks = ticks
        self.maxdur = max(1, ticks // 10)
        self.name = None
        self.last_bid = -10 ** 9
        self.price = {}
        self.changed = {}
        self.seen = set()
        self.premium = 0.08
        self.bid_log = {}

    def reset(self, v):
        self.name = v["me"]["teamName"]
        self.last_bid = -10 ** 9

    # ---------- economics helpers ----------
    def _costs(self, v):
        sup = v["suppliers"]
        prices = [p["pricePerUnit"] for p in sup] or [20]
        avg = sum(prices) / len(prices)
        return avg, min(prices)

    def _map_demand(self, v, store_name, shelf):
        """Max demand per tick (price 0) for a store, from map data or fallback."""
        zones = {z["name"]: z["population"] for z in v["zones"]}
        data = (v.get("map") or {}).get("data")
        if data and data.get("stores"):
            count = {}
            mine = None
            for s in data["stores"]:
                for zn in s.get("zones") or []:
                    count[zn] = count.get(zn, 0) + 1
                if s.get("name") == store_name:
                    mine = s
            if mine is not None and mine.get("zones"):
                return sum(zones.get(zn, 0) / max(1, count.get(zn, 1)) for zn in mine["zones"]) * DPC
        total = sum(zones.values())
        return total * DPC / max(1, len(v["stores"])) * 1.4

    def _live_demand(self, v, sid, rating):
        """Max demand per tick from zone-stats (owned stores share customers by rating)."""
        zs = v.get("zone-stats")
        if not zs:
            return None
        d = 0.0
        found = False
        for z in zs["zones"]:
            rs = [s["rating"] for s in z["stores"] if s.get("ownerTeam")]
            ids = [s["storeId"] for s in z["stores"]]
            if sid in ids:
                found = True
                tot = sum(rs) or 1.0
                d += z["population"] * rating / tot * DPC
        return d if found else None

    def _best_price(self, R, c, shelf, d0):
        p = (R + c) / 2
        if d0 > 0 and shelf > 0:
            p = max(p, R * (1 - shelf / d0))
        p = p * 0.95
        return max(c * 1.1 + 1, min(p, R * 0.8))

    # ---------- auction ----------
    def _value(self, v, lot):
        avg, cheap = self._costs(v)
        R = K * avg
        c = cheap * (1 + self.premium)
        shelf = lot.get("shelfCapacity") or 0
        d0 = self._map_demand(v, lot["storeName"], shelf)
        p = self._best_price(R, c, shelf, d0)
        sales = min(d0 * max(0.0, 1 - p / R), shelf)
        margin = max(0.0, p - c)
        return sales * margin * max(0, self.ticks - 30)

    def on_auction(self, v):
        lot = v["auction"]
        if lot is None:
            return None
        me = v["me"]
        bal = me["balance"]
        if lot.get("currentLeader") == self.name:
            return None
        now = v["nowMs"]
        remaining = lot["endsAtEpochMs"] - now
        if remaining > 2600 or now - self.last_bid < 520:
            return None
        start = v["auctionSettings"]["startingBalance"]
        owned = sum(1 for s in v["stores"] if s["owner"] == self.name)
        value = self._value(v, lot)
        cap = min(0.2 * value, 0.33 * start)
        if owned >= 1:
            cap = min(cap, bal - 0.36 * start)
        cap = min(cap, bal)
        high = lot["currentHighBid"]
        lo, hi = v["auctionSettings"]["minBid"], v["auctionSettings"]["maxBid"]
        if cap < max(lo, 1500):
            return None
        if high == 0:
            amount = max(lo, int(0.08 * cap))
        else:
            amount = high + max(1, int(high * 0.04))
            amount = min(amount, int(cap))
        if amount <= high or amount > cap or amount > hi or amount < lo:
            return None
        self.last_bid = now
        return int(amount)

    def on_award(self, v):
        return self._initial_prices(v)

    # ---------- trading ----------
    def _initial_prices(self, v):
        acts = []
        avg, cheap = self._costs(v)
        R = K * avg
        c = cheap * (1 + self.premium)
        for s in v["storeDetails"]:
            if s["owner"] != self.name or s["id"] in self.price:
                continue
            d0 = self._map_demand(v, s["name"], s["shelfCapacity"])
            p = int(round(self._best_price(R, c, s["shelfCapacity"], d0)))
            self.price[s["id"]] = max(1, p)
            self.changed[s["id"]] = 0
            acts.append(quote(s["id"], self.price[s["id"]]))
        return acts

    def on_response(self, action, status, body):
        if action.get("type") == "contract" and status == 400 and "duration" in str(body).lower():
            self.maxdur = max(1, int(action["durationTicks"] * 0.7))

    def on_tick(self, v):
        if v["phase"] != "PLAYING":
            return None
        tick = v["tick"]
        acts = []
        mk = v["market"]["stores"]
        if not mk:
            return None
        acts += self._initial_prices(v)
        avg, cheap = self._costs(v)
        R = K * avg
        balance = v["me"]["balance"]
        contracts = [c for c in v["contracts"]["contracts"] if c["status"] in ("QUEUED", "ACTIVE")]
        sup = sorted(v["suppliers"], key=lambda p: p["pricePerUnit"])
        free = {p["id"]: p["capacityPerTick"] - p["usedCapacity"] for p in sup}
        left = len(mk)
        remaining = self.ticks - tick

        # cancel contracts stuck in the queue and raise the offer premium
        for c in contracts:
            if c["status"] == "QUEUED" and tick - (c["endTick"] - c["durationTicks"]) >= 3 and remaining > 6:
                acts.append(dict(type="cancel", contractId=c["contractId"]))
                self.premium = min(0.35, self.premium + 0.05)
        stuck = {c["contractId"] for c in contracts
                 if c["status"] == "QUEUED" and tick - (c["endTick"] - c["durationTicks"]) >= 3 and remaining > 6}
        contracts = [c for c in contracts if c["contractId"] not in stuck]

        for s in mk:
            sid = s["storeId"]
            cap = s["shelfCapacity"]
            used = s["usedShelfSpace"]
            mine = [c for c in contracts if c["storeId"] == sid]
            if used > 0:
                self.seen.add(sid)
            c_eff = cheap * (1 + self.premium)
            lo = c_eff * 1.05 + 1
            hi = R * 0.75
            p = self.price.get(sid)
            if p is None:
                left -= 1
                continue
            # adapt the price to leftover stock or sell-outs
            if tick >= 3 and tick - self.changed.get(sid, 0) >= 3 and sid in self.seen:
                delivering = any(c["status"] == "ACTIVE" and (c["startTick"] or 10 ** 9) < tick - 1 for c in mine)
                newp = p
                if used > 0.35 * cap:
                    newp = max(lo, p * 0.96)
                elif used == 0 and delivering:
                    newp = min(hi, p * 1.04)
                newp = int(round(newp))
                if newp != p and newp >= 1:
                    self.price[sid] = p = newp
                    self.changed[sid] = tick
                    acts.append(quote(sid, p))
            # supply
            d0 = self._live_demand(v, sid, s["rating"])
            if d0 is None:
                d0 = self._map_demand(v, s["storeName"], cap)
            target = min(cap, int(ceil(d0 * max(0.0, 1 - p / R) * 1.05)))
            target = max(target, 1)
            covered = sum(c["quantityPerTick"] for c in mine if c["endTick"] >= tick + 2)
            need = target - covered
            budget = balance / max(1, left)
            left -= 1
            if remaining < 4 or need < max(1, int(0.25 * target)):
                continue
            dur = max(1, min(self.maxdur, remaining))
            for pr in sup:
                if need <= 0:
                    break
                offer = pr["pricePerUnit"] + max(1, int(ceil(pr["pricePerUnit"] * self.premium)))
                q = min(need, pr["capacityPerTick"], free[pr["id"]])
                if q <= 0:
                    continue
                d = dur
                if q * offer * d > budget:
                    d = max(min(3, dur), int(budget // (q * offer)))
                    d = min(d, dur)
                    if q * offer * d > budget:
                        q = int(budget // (offer * d))
                if q < 1 or d < 1:
                    continue
                cost = q * offer * d
                acts.append(order(sid, pr["id"], q, d, offer))
                free[pr["id"]] -= q
                need -= q
                budget -= cost
                balance -= cost
        return acts
