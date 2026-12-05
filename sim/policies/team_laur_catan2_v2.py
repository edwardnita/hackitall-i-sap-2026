"""Concentrated-market strategy builds around zones with the best solo margin.
It prefers a large, under-owned population pocket over broad but thin exposure.
The auction protects a premium ceiling for the most valuable lot.
Retail prices favor margin when local competition is limited."""

from .common import order, quote, rounded


class Policy:
    tick_zero = True
    shield_at_award = True
    timers = (750, 160)

    def __init__(self, ticks=None):
        self.ticks = ticks
        self.duration_cap = max(1, ticks // 10) if ticks is not None else 8

    def reset(self, view):
        self.name = view["me"]["teamName"]
        self.start = (view.get("auctionSettings") or {}).get("startingBalance", 100000)
        self.slots = (view.get("auctionSettings") or {}).get("maxStoresPerTeam", 2)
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

    def _focus_score(self, view, zones, shelf):
        owners = {s["name"]: s.get("owner") for s in view.get("stores", ())}
        opportunities = []
        for z in zones:
            busy = sum(1 for n in self.members.get(z, ()) if owners.get(n))
            potential = 1.5 * self.pop.get(z, 0) / max(1, 1 + busy)
            opportunities.append(potential)
        if not opportunities:
            return 0.0, 0.0
        opportunities.sort(reverse=True)
        focus = opportunities[0]
        concentration = focus / max(1.0, sum(opportunities))
        price = min(self.R - 1, max(self.cost + 1, self.R * 0.63))
        units = min(shelf, focus * max(0, 1 - price / self.R))
        return max(0, price - self.cost) * units * (1 + 0.55 * concentration), concentration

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
        value, concentration = self._focus_score(view, zones, lot.get("shelfCapacity", 0))
        if concentration < 0.48:
            return None
        balance = max(0, view["me"].get("balance", 0) - sum(a.get("currentHighBid", 0) for a in leaders))
        reserve = max(12000, int(self.start * (0.17 if need > 1 else 0.08)))
        cap = min(balance - reserve, self.start * (0.45 if need > 1 else 0.52), value * 38, settings.get("maxBid", float("inf")))
        high = lot.get("currentHighBid", 0)
        if cap <= high or cap < settings.get("minBid", 1):
            return None
        jump = max(1, int((cap - high) * (0.5 if left <= 160 else 0.28)))
        self.last_bid = now
        return int(min(cap, max(settings.get("minBid", 1), high + jump)))

    def on_award(self, view):
        actions = []
        for s in view.get("storeDetails", ()):
            if s.get("owner") == self.name and s["id"] not in self.prices:
                price = rounded(self.R * 0.63)
                self.prices[s["id"]] = price
                actions.append(quote(s["id"], price))
        return actions

    def _pools(self, view, store):
        pools = []
        sid = store["storeId"]
        for z in (view.get("zone-stats") or {}).get("zones", ()):
            rows = z.get("stores") or ()
            own = next((r for r in rows if r.get("storeId") == sid and r.get("ownerTeam") == self.name), None)
            if own:
                total = sum(max(0.5, r.get("rating", 3.0)) for r in rows if r.get("ownerTeam"))
                pools.append(rounded(1.5 * rounded(z.get("population", 0) * own.get("rating", 3.0) / max(0.5, total))))
        if pools:
            return pools
        zones = self.zones.get(store.get("storeName", ""), ())
        owners = {s["name"]: s.get("owner") for s in view.get("stores", ())}
        return [rounded(1.5 * self.pop.get(z, 0) / max(1, sum(1 for n in self.members.get(z, ()) if owners.get(n)))) for z in zones] or [80]

    def _willing(self, pools, price):
        return sum(rounded(p * max(0, 1 - price / self.R)) for p in pools)

    def on_response(self, action, status, body):
        if status == 400 and action.get("type") == "contract":
            error = body.get("error", "") if isinstance(body, dict) else str(body)
            for token in error.split():
                if token.isdigit():
                    self.duration_cap = max(1, min(self.duration_cap, int(token)))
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
        cash = max(0, view.get("me", {}).get("balance", 0) - int(self.start * 0.05))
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
            cost = sum(c.get("quantityPerTick", 0) * c.get("offeredPrice", 0) for c in active) / max(1, flow) if flow else self.cost
            total = sum(pools)
            concentration = max(pools or [0]) / max(1, total)
            price = max(cost + 1, min(self.R - 1, rounded((self.R + cost) * (0.48 + 0.12 * concentration))))
            available = min(shelf, inventory + flow)
            if self._willing(pools, price) > available and available:
                price = max(price, rounded(self.R * (1 - available / max(1, total))))
            price = max(cost + 1, min(self.R - 1, price))
            if self.prices.get(sid) != price:
                self.prices[sid] = price
                actions.append(quote(sid, price))
            target = min(shelf, max(1, rounded(self._willing(pools, price) * 0.77)))
            if active and max(c.get("endTick", tick) for c in active) > tick + 3:
                continue
            gap = max(0, target - inventory - flow)
            choices = [p for p in suppliers if free.get(p["id"], 0) > 0]
            choices.sort(key=lambda p: (p.get("pricePerUnit", 0), -free[p["id"]]))
            if not gap or not choices:
                continue
            p = choices[0]
            duration = min(self.duration_cap, 24)
            if self.ticks is not None:
                duration = min(duration, max(1, self.ticks - tick - 1))
            offer = p.get("pricePerUnit", self.cost)
            q = min(gap, free[p["id"]], cash // max(1, offer * duration))
            if q > 0:
                actions.append(order(sid, p["id"], q, duration, offer))
                cash -= q * offer * duration
                free[p["id"]] -= q
        return actions
