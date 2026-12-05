"""Rating-momentum strategy buys reachable traffic and grows reputation steadily.
It opens with service-focused pricing, then raises margin as ratings recover.
Shorter replenishment cycles respond quickly to local demand and stock changes.
Auction bids favor lots where a modest first stake can establish a strong shop."""

from .common import order, quote, rounded


class Policy:
    tick_zero = True
    shield_at_award = True
    timers = (650, 180)

    def __init__(self, ticks=None):
        self.ticks = ticks
        self.duration_cap = max(1, ticks // 10) if ticks is not None else 8

    def reset(self, view):
        self.name = view["me"]["teamName"]
        self.settings = view.get("auctionSettings") or {}
        self.start_cash = self.settings.get("startingBalance", 100000)
        self.slots = self.settings.get("maxStoresPerTeam", 2)
        self.pop = {z["name"]: z["population"] for z in view.get("zones", ())}
        data = (view.get("map") or {}).get("data") or {}
        self.zones = {s["name"]: tuple(s.get("zones") or ()) for s in data.get("stores", ())}
        self.shelves = {s["name"]: s.get("shelfCapacity", 0) for s in view.get("storeDetails", ())}
        self.members = {}
        for n, zs in self.zones.items():
            for z in zs:
                self.members.setdefault(z, set()).add(n)
        costs = [p.get("pricePerUnit", 0) for p in view.get("suppliers", ()) if p.get("pricePerUnit", 0) > 0]
        self.cost = min(costs) if costs else 20
        self.R = max(1.0, 3 * sum(costs) / max(1, len(costs)))
        self.capacity = sum(p.get("capacityPerTick", 0) for p in view.get("suppliers", ()))
        self.last_bid = -10**12
        self.prices = {}
        self.rating_memory = {}
        self.discount_memory = {}

    def _zones(self, name, lot=None):
        if name not in self.zones and lot:
            self.zones[name] = tuple(lot.get("zoneNames") or ())
            self.shelves[name] = lot.get("shelfCapacity", 0)
            for z in self.zones[name]:
                self.members.setdefault(z, set()).add(name)
        return self.zones.get(name, ())

    def _potential(self, view, name, zones, shelf):
        owners = {s["name"]: s.get("owner") for s in view.get("stores", ())}
        pool = 0.0
        unserved = 0.0
        for z in zones:
            pop = self.pop.get(z, 0)
            active = sum(1 for n in self.members.get(z, ()) if owners.get(n))
            total = max(1, len(self.members.get(z, ())))
            pool += 1.5 * pop / max(1, active + 0.45 * (total - active))
            if active == 0:
                unserved += pop
        service = min(shelf, pool * 0.55, self.capacity / max(1, len(view.get("teamDisplayNames", ())) * self.slots))
        return service * max(0, self.R - self.cost) * (1 + unserved / max(1, sum(self.pop.values())))

    def on_auction(self, view):
        lot = view.get("auction")
        if not lot or lot.get("currentLeader") == self.name:
            return None
        now = view.get("nowMs", 0)
        left = lot.get("endsAtEpochMs", now) - now
        if not 0 < left <= self.timers[0] or now - self.last_bid < self.settings.get("bidCooldownMs", 500):
            return None
        zones = self._zones(lot["storeName"], lot)
        owners = [s for s in view.get("stores", ()) if s.get("owner") == self.name]
        leaders = [a for a in view.get("auctions", ()) if a.get("roundId") != lot.get("roundId") and a.get("currentLeader") == self.name]
        need = self.slots - len(owners) - len(leaders)
        if need <= 0:
            return None
        value = self._potential(view, lot["storeName"], zones, lot.get("shelfCapacity", 0))
        balance = max(0, view["me"].get("balance", 0) - sum(a.get("currentHighBid", 0) for a in leaders))
        reserve = max(18000, int(self.start_cash * (0.34 if need > 1 else 0.16)))
        cap = min(balance - reserve, self.start_cash * (0.30 if need > 1 else 0.42), value * 22 + 1500, self.settings.get("maxBid", float("inf")))
        high = lot.get("currentHighBid", 0)
        if cap <= high or cap < self.settings.get("minBid", 1):
            return None
        bid = max(self.settings.get("minBid", 1), high + max(1, int(cap * (0.07 if high == 0 else 0.11))))
        if left <= 180:
            bid = min(cap, max(bid, high + max(1, int((cap - high) * 0.34))))
        if bid <= high:
            return None
        self.last_bid = now
        return int(min(cap, bid))

    def on_award(self, view):
        actions = []
        for s in view.get("storeDetails", ()):
            if s.get("owner") == self.name and s["id"] not in self.prices:
                self.prices[s["id"]] = rounded(self.R)
                actions.append(quote(s["id"], rounded(self.R)))
        return actions

    def _pools(self, view, store):
        result = []
        sid, name = store["storeId"], store.get("storeName", "")
        for z in (view.get("zone-stats") or {}).get("zones", ()):
            rows = z.get("stores") or ()
            own = next((r for r in rows if r.get("storeId") == sid and r.get("ownerTeam") == self.name), None)
            if own:
                total = sum(max(0.5, r.get("rating", 3.0)) for r in rows if r.get("ownerTeam"))
                result.append(rounded(1.5 * rounded(z.get("population", 0) * own.get("rating", 3.0) / max(0.5, total))))
        if result:
            return result
        owners = {s["name"]: s for s in view.get("stores", ())}
        for z in self._zones(name):
            rows = [owners[n] for n in self.members.get(z, ()) if n in owners and owners[n].get("owner")]
            total = sum(max(0.5, r.get("rating", 3.0)) for r in rows)
            result.append(rounded(1.5 * self.pop.get(z, 0) * 3 / max(3, total + (0 if any(r.get("owner") == self.name for r in rows) else 3))))
        return result or [100]

    def _willing(self, pools, price):
        return sum(rounded(b * max(0, 1 - price / self.R)) for b in pools)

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
        cash = max(0, view.get("me", {}).get("balance", 0) - max(4000, int(self.start_cash * 0.07)))
        actions = []
        for store in stores:
            sid = store["storeId"]
            rating = store.get("rating", 3.0)
            prior = self.rating_memory.get(sid, rating)
            discount = self.discount_memory.get(sid, max(0.0, 4.5 - rating) * 0.045 * self.R)
            if rating < prior - 0.015:
                discount = min(self.R * 0.18, discount + self.R * 0.025)
            elif rating > prior + 0.01:
                discount = max(0.0, discount - self.R * 0.012)
            self.rating_memory[sid] = rating
            self.discount_memory[sid] = discount
            shelf = max(1, store.get("shelfCapacity", 1))
            inventory = max(0, store.get("usedShelfSpace", 0))
            mine = [c for c in contracts if c.get("storeId") == sid]
            queued = [c for c in mine if c.get("status") == "QUEUED"]
            active = [c for c in mine if c.get("status") == "ACTIVE"]
            if queued:
                c = queued[0]
                if tick - (c.get("endTick", tick) - c.get("durationTicks", 1)) >= 2:
                    actions.append(dict(type="cancel", contractId=c["contractId"]))
                continue
            flow = sum(c.get("quantityPerTick", 0) for c in active if c.get("endTick", tick) >= tick + 1)
            pools = self._pools(view, store)
            raw = max(self.cost + 1, (self.R + self.cost) * 0.5 - discount)
            available = min(shelf, inventory + flow)
            if available > 0 and self._willing(pools, raw) > available:
                raw = max(raw, self.R * (1 - available / max(1, sum(pools))))
            price = max(self.cost + 1, min(self.R - 1, rounded(raw)))
            if self.prices.get(sid) != price:
                self.prices[sid] = price
                actions.append(quote(sid, price))
            target = min(shelf, max(1, rounded(self._willing(pools, price) * 0.96)))
            if active and max(c.get("endTick", tick) for c in active) > tick + 2:
                continue
            gap = max(0, target - inventory - flow)
            choices = [p for p in suppliers if free.get(p["id"], 0) > 0]
            choices.sort(key=lambda p: (p.get("pricePerUnit", 0), -free[p["id"]]))
            if not gap or not choices:
                continue
            supplier = choices[0]
            offer = supplier.get("pricePerUnit", self.cost)
            duration = min(self.duration_cap, 12)
            if self.ticks is not None:
                duration = min(duration, max(1, self.ticks - tick - 1))
            q = min(gap, free[supplier["id"]], cash // max(1, offer * duration))
            if q > 0:
                actions.append(order(sid, supplier["id"], q, duration, offer))
                cash -= q * offer * duration
                free[supplier["id"]] -= q
        return actions
