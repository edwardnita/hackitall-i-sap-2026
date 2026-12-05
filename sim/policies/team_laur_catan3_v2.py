"""Supply-resilience strategy chooses sites supportable by available capacity.
It discounts lots whose likely flow exceeds a fair share of total supply.
Trading rotates between open suppliers and splits large replenishment gaps.
Short contracts reduce the cost of a queue failure or a changing market."""

from .common import order, quote, rounded


class Policy:
    tick_zero = True
    shield_at_award = True
    timers = (1100, 300)

    def __init__(self, ticks=None):
        self.ticks = ticks
        self.duration_cap = max(1, ticks // 10) if ticks is not None else 8

    def reset(self, view):
        self.name = view["me"]["teamName"]
        self.start = (view.get("auctionSettings") or {}).get("startingBalance", 100000)
        self.slots = (view.get("auctionSettings") or {}).get("maxStoresPerTeam", 2)
        self.team_count = max(1, len(view.get("teamDisplayNames", ())))
        self.pop = {z["name"]: z["population"] for z in view.get("zones", ())}
        data = (view.get("map") or {}).get("data") or {}
        self.zones = {s["name"]: tuple(s.get("zones") or ()) for s in data.get("stores", ())}
        self.shelves = {s["name"]: s.get("shelfCapacity", 0) for s in view.get("storeDetails", ())}
        self.members = {}
        for n, zs in self.zones.items():
            for z in zs:
                self.members.setdefault(z, set()).add(n)
        costs = [p.get("pricePerUnit", 0) for p in view.get("suppliers", ()) if p.get("pricePerUnit", 0) > 0]
        self.costs = costs or [20]
        self.R = max(1.0, 3 * sum(self.costs) / len(self.costs))
        self.capacity = sum(p.get("capacityPerTick", 0) for p in view.get("suppliers", ()))
        self.last_bid = -10**12
        self.prices = {}

    def _attach(self, lot):
        name = lot["storeName"]
        if name not in self.zones:
            self.zones[name] = tuple(lot.get("zoneNames") or ())
            self.shelves[name] = lot.get("shelfCapacity", 0)
            for z in self.zones[name]:
                self.members.setdefault(z, set()).add(name)
        return self.zones[name]

    def _supply_value(self, view, name, zones, shelf):
        owners = {s["name"]: s.get("owner") for s in view.get("stores", ())}
        demand = 0.0
        for z in zones:
            active = sum(1 for n in self.members.get(z, ()) if owners.get(n))
            pool = 1.5 * self.pop.get(z, 0) / max(1, active + 0.6)
            demand += pool
        fair_flow = self.capacity / max(1, self.team_count * self.slots)
        price = (self.R + min(self.costs)) / 2
        willing = demand * max(0, 1 - price / self.R)
        delivered = min(shelf, willing, fair_flow)
        adequacy = min(1.0, fair_flow / max(1.0, willing))
        return max(0, price - min(self.costs)) * delivered * (0.45 + 0.55 * adequacy), willing

    def on_auction(self, view):
        lot = view.get("auction")
        if not lot or lot.get("currentLeader") == self.name:
            return None
        now = view.get("nowMs", 0)
        left = lot.get("endsAtEpochMs", now) - now
        settings = view.get("auctionSettings") or {}
        if not 0 < left <= self.timers[0] or now - self.last_bid < settings.get("bidCooldownMs", 500):
            return None
        zones = self._attach(lot)
        owned = sum(1 for s in view.get("stores", ()) if s.get("owner") == self.name)
        leaders = [a for a in view.get("auctions", ()) if a.get("roundId") != lot.get("roundId") and a.get("currentLeader") == self.name]
        need = self.slots - owned - len(leaders)
        if need <= 0:
            return None
        value, demand = self._supply_value(view, lot["storeName"], zones, lot.get("shelfCapacity", 0))
        if demand > self.capacity / max(1, self.team_count * self.slots) * 1.35:
            return None
        balance = max(0, view["me"].get("balance", 0) - sum(a.get("currentHighBid", 0) for a in leaders))
        reserve = max(22000, int(self.start * (0.30 if need > 1 else 0.18)))
        cap = min(balance - reserve, self.start * (0.27 if need > 1 else 0.38), value * 25, settings.get("maxBid", float("inf")))
        high = lot.get("currentHighBid", 0)
        if cap <= high or cap < settings.get("minBid", 1):
            return None
        bid = high + max(1, int((cap - high) * (0.24 if left > 300 else 0.50)))
        self.last_bid = now
        return int(min(cap, max(settings.get("minBid", 1), bid)))

    def on_award(self, view):
        actions = []
        for s in view.get("storeDetails", ()):
            if s.get("owner") == self.name and s["id"] not in self.prices:
                p = rounded(self.R * 0.94)
                self.prices[s["id"]] = p
                actions.append(quote(s["id"], p))
        return actions

    def _pools(self, view, store):
        pools = []
        sid, name = store["storeId"], store.get("storeName", "")
        for z in (view.get("zone-stats") or {}).get("zones", ()):
            rows = z.get("stores") or ()
            own = next((r for r in rows if r.get("storeId") == sid and r.get("ownerTeam") == self.name), None)
            if own:
                total = sum(max(0.5, r.get("rating", 3.0)) for r in rows if r.get("ownerTeam"))
                customers = rounded(z.get("population", 0) * own.get("rating", 3.0) / max(0.5, total))
                pools.append(rounded(1.5 * customers))
        if pools:
            return pools
        return [rounded(1.5 * self.pop.get(z, 0) / max(1, len(self.members.get(z, ())))) for z in self.zones.get(name, ())] or [60]

    def _willing(self, pools, price):
        return sum(rounded(p * max(0, 1 - price / self.R)) for p in pools)

    def on_response(self, action, status, body):
        if status == 400 and action.get("type") == "contract":
            error = body.get("error", "") if isinstance(body, dict) else str(body)
            for word in error.split():
                if word.isdigit():
                    self.duration_cap = max(1, min(self.duration_cap, int(word)))
                    break

    def on_tick(self, view):
        if view.get("phase") != "PLAYING":
            return []
        tick = int(view.get("tick", 0))
        stores = list((view.get("market") or {}).get("stores", ()))
        suppliers = list(view.get("suppliers", ()))
        if not stores or not suppliers:
            return []
        free = {p["id"]: max(0, p.get("capacityPerTick", 0) - p.get("usedCapacity", 0)) for p in suppliers}
        contracts = (view.get("contracts") or {}).get("contracts", ())
        cash = max(0, view.get("me", {}).get("balance", 0) - int(self.start * 0.08))
        actions = []
        for s in stores:
            sid, shelf, inventory = s["storeId"], max(1, s.get("shelfCapacity", 1)), s.get("usedShelfSpace", 0)
            pools = self._pools(view, s)
            active = [c for c in contracts if c.get("storeId") == sid and c.get("status") == "ACTIVE"]
            queued = [c for c in contracts if c.get("storeId") == sid and c.get("status") == "QUEUED"]
            if queued:
                c = queued[0]
                if tick - (c.get("endTick", tick) - c.get("durationTicks", 1)) >= 2:
                    actions.append(dict(type="cancel", contractId=c["contractId"]))
                continue
            flow = sum(c.get("quantityPerTick", 0) for c in active if c.get("endTick", tick) >= tick + 1)
            available = min(shelf, inventory + flow)
            total = sum(pools)
            average_cost = sum(self.costs) / max(1, len(self.costs))
            scarcity = max(0, 1 - sum(free.values()) / max(1, self.capacity))
            price = (self.R + average_cost) / 2 + self.R * 0.08 * scarcity
            if self._willing(pools, price) > available and available:
                price = max(price, self.R * (1 - available / max(1, total)))
            price = max(average_cost + 1, min(self.R - 1, rounded(price)))
            if self.prices.get(sid) != price:
                self.prices[sid] = price
                actions.append(quote(sid, price))
            target = min(shelf, max(1, rounded(self._willing(pools, price) * 0.86)))
            if active and max(c.get("endTick", tick) for c in active) > tick + 2:
                continue
            gap = max(0, target - inventory - flow)
            if not gap:
                continue
            ranked = sorted((p for p in suppliers if free.get(p["id"], 0) > 0), key=lambda p: (p.get("pricePerUnit", 0) + 2 * p.get("usedCapacity", 0) / max(1, p.get("capacityPerTick", 1)), -free[p["id"]]))
            duration = min(self.duration_cap, 10)
            if self.ticks is not None:
                duration = min(duration, max(1, self.ticks - tick - 1))
            for p in ranked[:2]:
                if gap <= 0:
                    break
                load = p.get("usedCapacity", 0) / max(1, p.get("capacityPerTick", 1))
                offer = p.get("pricePerUnit", average_cost) + (1 if load > 0.70 else 0)
                quantity = min(gap, free[p["id"]], cash // max(1, offer * duration))
                if quantity > 0:
                    actions.append(order(sid, p["id"], quantity, duration, offer))
                    cash -= quantity * offer * duration
                    gap -= quantity
                    free[p["id"]] -= quantity
        return actions
