"""ROI portfolio strategy ranks lots by expected profit and capital payback.
It chooses a strong alternative instead of chasing every auction.
Retail prices clear only the stock it can support and contracts renew in stages.
Its goal is a balanced two-store portfolio with dependable cash flow."""

from .common import order, quote, rounded


class Policy:
    tick_zero = True
    shield_at_award = True
    timers = (900, 250)

    def __init__(self, ticks=None):
        self.ticks = ticks
        self.duration_cap = max(1, ticks // 10) if ticks is not None else 8

    def reset(self, view):
        self.name = view["me"]["teamName"]
        self.start_cash = (view.get("auctionSettings") or {}).get("startingBalance", 100000)
        self.max_stores = (view.get("auctionSettings") or {}).get("maxStoresPerTeam", 2)
        self.pop = {z["name"]: z["population"] for z in view.get("zones", ())}
        self.shelves = {s["name"]: s.get("shelfCapacity", 0) for s in view.get("storeDetails", ())}
        self.zones = {}
        data = (view.get("map") or {}).get("data") or {}
        for s in data.get("stores", ()):
            self.zones[s["name"]] = tuple(s.get("zones") or ())
        self.members = {}
        for name, zones in self.zones.items():
            for z in zones:
                self.members.setdefault(z, set()).add(name)
        costs = [s.get("pricePerUnit", 0) for s in view.get("suppliers", ()) if s.get("pricePerUnit", 0) > 0]
        self.cheap = min(costs) if costs else 20
        self.R = max(1.0, 3.0 * sum(costs) / max(1, len(costs)))
        self.supply_per_team = sum(s.get("capacityPerTick", 0) for s in view.get("suppliers", ())) / max(1, len(view.get("teamDisplayNames", ())) * self.max_stores)
        self.last_bid = -10**12
        self.prices = {}

    def _zones(self, name, lot=None):
        zones = self.zones.get(name)
        if zones:
            return zones
        if lot:
            zones = tuple(lot.get("zoneNames") or ())
            self.zones[name] = zones
            self.shelves.setdefault(name, lot.get("shelfCapacity", 0))
            for z in zones:
                self.members.setdefault(z, set()).add(name)
            return zones
        return ()

    def _score(self, view, name, zones, shelf):
        owners = {s["name"]: s.get("owner") for s in view.get("stores", ())}
        pool = 0.0
        for z in zones:
            sites = self.members.get(z, set())
            occupied = sum(1 for n in sites if n != name and owners.get(n))
            unopened = max(0, len(sites) - occupied - 1)
            pool += 1.5 * self.pop.get(z, 0) / max(1.0, 1 + occupied + 0.28 * unopened)
        price = (self.R + self.cheap) / 2.0
        units = min(float(shelf), pool * max(0.0, 1 - price / self.R), self.supply_per_team)
        return max(0.0, price - self.cheap) * units

    def on_auction(self, view):
        lot = view.get("auction")
        if not lot or lot.get("currentLeader") == self.name:
            return None
        now = view.get("nowMs", 0)
        left = lot.get("endsAtEpochMs", now) - now
        settings = view.get("auctionSettings") or {}
        if not 0 < left <= self.timers[0] or now - self.last_bid < settings.get("bidCooldownMs", 500):
            return None
        self._zones(lot["storeName"], lot)
        owned = sum(1 for s in view.get("stores", ()) if s.get("owner") == self.name)
        leads = [a for a in view.get("auctions", ()) if a.get("roundId") != lot.get("roundId") and a.get("currentLeader") == self.name]
        slots = self.max_stores - owned - len(leads)
        if slots <= 0:
            return None
        cash = max(0, view["me"].get("balance", 0) - sum(a.get("currentHighBid", 0) for a in leads))
        name = lot["storeName"]
        value = self._score(view, name, self._zones(name, lot), lot.get("shelfCapacity", 0))
        alternatives = []
        for a in view.get("auctions", ()):
            if a.get("roundId") != lot.get("roundId"):
                alternatives.append(self._score(view, a.get("storeName", ""), self._zones(a.get("storeName", ""), a), a.get("shelfCapacity", 0)))
        if alternatives and value < max(alternatives) * 0.58 and len(alternatives) > slots + 2:
            return None
        reserve = max(8000, int(self.start_cash * (0.17 if slots > 1 else 0.09)))
        cap = min(cash - reserve, self.start_cash * (0.38 if slots > 1 else 0.54), value * 34 + self.start_cash * 0.025, settings.get("maxBid", float("inf")))
        high = lot.get("currentHighBid", 0)
        if cap <= high or cap < settings.get("minBid", 1):
            return None
        fraction = 0.28 if left > 250 else 0.62
        bid = min(int(cap), max(settings.get("minBid", 1), high + max(1, int((cap - high) * fraction))))
        if bid <= high:
            return None
        self.last_bid = now
        return bid

    def on_bid_result(self, round_id, amount, status):
        if status == 200:
            self.last_bid = max(self.last_bid, 0)

    def on_award(self, view):
        p = max(1, rounded(self.R))
        actions = []
        for s in view.get("storeDetails", ()):
            if s.get("owner") == self.name and s["id"] not in self.prices:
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
                customers = rounded(z.get("population", 0) * max(0.5, own.get("rating", 3.0)) / max(0.5, total))
                pools.append(rounded(1.5 * customers))
        if pools:
            return pools
        owners = {s["name"]: s for s in view.get("stores", ())}
        for z in self._zones(name):
            rows = [owners[n] for n in self.members.get(z, ()) if n in owners and owners[n].get("owner")]
            rating = max(0.5, store.get("rating", 3.0))
            total = sum(max(0.5, r.get("rating", 3.0)) for r in rows) + (0 if any(r.get("id") == sid for r in rows) else rating)
            pools.append(rounded(1.5 * self.pop.get(z, 0) * rating / max(0.5, total)))
        return pools or [rounded(1.5 * sum(self.pop.values()) / max(1, len(self.shelves)))]

    def _willing(self, pools, price):
        return sum(rounded(b * max(0.0, 1 - price / self.R)) for b in pools)

    def on_response(self, action, status, body):
        if status != 400 or action.get("type") != "contract":
            return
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
        if not stores:
            return []
        suppliers = list(view.get("suppliers", ()))
        free = {p["id"]: max(0, p.get("capacityPerTick", 0) - p.get("usedCapacity", 0)) for p in suppliers}
        contracts = (view.get("contracts") or {}).get("contracts", ())
        cash = max(0, view.get("me", {}).get("balance", 0) - max(3000, int(self.start_cash * 0.06)))
        actions = []
        stores.sort(key=lambda s: -sum(self._pools(view, s)))
        for store in stores:
            sid = store["storeId"]
            inventory = max(0, store.get("usedShelfSpace", 0))
            shelf = max(1, store.get("shelfCapacity", 1))
            mine = [c for c in contracts if c.get("storeId") == sid]
            queued = [c for c in mine if c.get("status") == "QUEUED"]
            active = [c for c in mine if c.get("status") == "ACTIVE"]
            if queued:
                c = queued[0]
                signed = c.get("endTick", tick) - c.get("durationTicks", 1)
                if tick - signed >= 3:
                    actions.append(dict(type="cancel", contractId=c["contractId"]))
                continue
            flow = sum(c.get("quantityPerTick", 0) for c in active if c.get("endTick", tick) >= tick + 1)
            cost = (sum(c.get("quantityPerTick", 0) * c.get("offeredPrice", 0) for c in active) / max(1, flow)) if flow else self.cheap
            pools = self._pools(view, store)
            total = sum(pools)
            ideal = max(cost + 1, (self.R + cost) / 2)
            available = min(shelf, inventory + flow)
            price = ideal
            if self._willing(pools, price) > available and available > 0:
                price = max(price, self.R * (1 - available / max(1.0, total)))
            price = max(cost + 1, min(self.R - 1, rounded(price)))
            if self.prices.get(sid) != price:
                self.prices[sid] = price
                actions.append(quote(sid, price))
            target = min(shelf, max(1, rounded(self._willing(pools, price) * 0.90)))
            if active and max(c.get("endTick", tick) for c in active) > tick + 3:
                continue
            gap = max(0, target - inventory - flow)
            if gap <= 0:
                continue
            choices = [p for p in suppliers if free.get(p["id"], 0) > 0]
            choices.sort(key=lambda p: (p.get("pricePerUnit", 0) + (2 if p.get("usedCapacity", 0) > 0.75 * max(1, p.get("capacityPerTick", 1)) else 0), -free[p["id"]]))
            if not choices:
                continue
            p = choices[0]
            offer = p.get("pricePerUnit", self.cheap) + int(p.get("usedCapacity", 0) > 0.75 * max(1, p.get("capacityPerTick", 1)))
            duration = min(self.duration_cap, 18)
            if self.ticks is not None:
                duration = min(duration, max(1, self.ticks - tick - 1))
            q = min(gap, free[p["id"]], cash // max(1, offer * duration))
            if q > 0 and duration > 0:
                actions.append(order(sid, p["id"], q, duration, offer))
                cash -= q * offer * duration
                free[p["id"]] -= q
        return actions
