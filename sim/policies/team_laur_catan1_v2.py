"""Coverage strategy expands into populations our first shop does not serve.
It bids for complementary zones and limits the price of an overlapping site.
Retail pricing favors fair share in shared zones and margin in open territory.
Supplier orders replenish each outpost separately to protect fulfillment."""

from .common import order, quote, rounded


class Policy:
    tick_zero = True
    shield_at_award = True
    timers = (1200, 500, 140)

    def __init__(self, ticks=None):
        self.ticks = ticks
        self.duration_cap = max(1, ticks // 10) if ticks is not None else 8

    def reset(self, view):
        self.team = view["me"]["teamName"]
        self.start = (view.get("auctionSettings") or {}).get("startingBalance", 100000)
        self.slots = (view.get("auctionSettings") or {}).get("maxStoresPerTeam", 2)
        self.pop = {z["name"]: z["population"] for z in view.get("zones", ())}
        data = (view.get("map") or {}).get("data") or {}
        self.zones = {s["name"]: tuple(s.get("zones") or ()) for s in data.get("stores", ())}
        self.shelves = {s["name"]: s.get("shelfCapacity", 0) for s in view.get("storeDetails", ())}
        self.members = {}
        for name, zones in self.zones.items():
            for z in zones:
                self.members.setdefault(z, set()).add(name)
        prices = [p.get("pricePerUnit", 0) for p in view.get("suppliers", ()) if p.get("pricePerUnit", 0) > 0]
        self.wholesale = min(prices) if prices else 20
        self.R = max(1.0, 3 * sum(prices) / max(1, len(prices)))
        self.last_bid = -10**12
        self.prices = {}

    def _attach(self, lot):
        name = lot["storeName"]
        if name not in self.zones:
            self.zones[name] = tuple(lot.get("zoneNames") or ())
            self.shelves[name] = lot.get("shelfCapacity", 0)
            for z in self.zones[name]:
                self.members.setdefault(z, set()).add(name)
        return self.zones.get(name, ())

    def _coverage(self, view, zones):
        owners = {s["name"]: s.get("owner") for s in view.get("stores", ())}
        population = sum(self.pop.get(z, 0) for z in zones)
        uncovered = sum(self.pop.get(z, 0) for z in zones if not any(owners.get(n) == self.team for n in self.members.get(z, ())))
        return uncovered / max(1, population)

    def _site(self, view, name, zones, shelf):
        owners = {s["name"]: s.get("owner") for s in view.get("stores", ())}
        demand = 0.0
        for z in zones:
            competitors = sum(1 for n in self.members.get(z, ()) if n != name and owners.get(n))
            open_sites = max(0, len(self.members.get(z, ())) - competitors - 1)
            demand += 1.5 * self.pop.get(z, 0) / max(1, 1 + competitors + 0.22 * open_sites)
        midpoint = (self.R + self.wholesale) / 2
        units = min(shelf, demand * max(0, 1 - midpoint / self.R))
        return max(0, midpoint - self.wholesale) * units * (1 + 0.7 * self._coverage(view, zones))

    def on_auction(self, view):
        lot = view.get("auction")
        if not lot or lot.get("currentLeader") == self.team:
            return None
        now = view.get("nowMs", 0)
        left = lot.get("endsAtEpochMs", now) - now
        settings = view.get("auctionSettings") or {}
        if not 0 < left <= self.timers[0] or now - self.last_bid < settings.get("bidCooldownMs", 500):
            return None
        zones = self._attach(lot)
        owned = [s for s in view.get("stores", ()) if s.get("owner") == self.team]
        leading = [a for a in view.get("auctions", ()) if a.get("roundId") != lot.get("roundId") and a.get("currentLeader") == self.team]
        need = self.slots - len(owned) - len(leading)
        if need <= 0:
            return None
        coverage = self._coverage(view, zones)
        if need == 1 and coverage < 0.18:
            return None
        value = self._site(view, lot["storeName"], zones, lot.get("shelfCapacity", 0))
        balance = max(0, view["me"].get("balance", 0) - sum(a.get("currentHighBid", 0) for a in leading))
        reserve = max(15000, int(self.start * (0.22 if need > 1 else 0.13)))
        cap = min(balance - reserve, self.start * (0.32 if need > 1 else 0.40), value * 30 + self.start * 0.02, settings.get("maxBid", float("inf")))
        high = lot.get("currentHighBid", 0)
        if cap <= high or cap < settings.get("minBid", 1):
            return None
        bid = high + max(1, int((cap - high) * (0.25 if left > 140 else 0.55)))
        self.last_bid = now
        return int(min(cap, max(settings.get("minBid", 1), bid)))

    def on_award(self, view):
        actions = []
        for s in view.get("storeDetails", ()):
            if s.get("owner") == self.team and s["id"] not in self.prices:
                p = rounded(self.R)
                self.prices[s["id"]] = p
                actions.append(quote(s["id"], p))
        return actions

    def _pool(self, view, store):
        out = []
        sid = store["storeId"]
        for z in (view.get("zone-stats") or {}).get("zones", ()):
            rows = z.get("stores") or ()
            own = next((r for r in rows if r.get("storeId") == sid and r.get("ownerTeam") == self.team), None)
            if own:
                total = sum(max(0.5, r.get("rating", 3.0)) for r in rows if r.get("ownerTeam"))
                out.append(rounded(1.5 * rounded(z.get("population", 0) * own.get("rating", 3.0) / max(0.5, total))))
        if out:
            return out
        return [rounded(1.5 * self.pop.get(z, 0) / max(1, len(self.members.get(z, ())))) for z in self.zones.get(store.get("storeName", ""), ())]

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
        cash = max(0, view.get("me", {}).get("balance", 0) - int(self.start * 0.06))
        actions = []
        for s in stores:
            sid, shelf, inventory = s["storeId"], max(1, s.get("shelfCapacity", 1)), s.get("usedShelfSpace", 0)
            pools = self._pool(view, s)
            rivals = sum(1 for z in (view.get("zone-stats") or {}).get("zones", ())
                         if any(r.get("storeId") == sid for r in z.get("stores", ()))
                         for r in z.get("stores", ())
                         if r.get("storeId") != sid and r.get("ownerTeam"))
            active = [c for c in contracts if c.get("storeId") == sid and c.get("status") == "ACTIVE"]
            queued = [c for c in contracts if c.get("storeId") == sid and c.get("status") == "QUEUED"]
            if queued:
                c = queued[0]
                if tick - (c.get("endTick", tick) - c.get("durationTicks", 1)) >= 2:
                    actions.append(dict(type="cancel", contractId=c["contractId"]))
                continue
            flow = sum(c.get("quantityPerTick", 0) for c in active if c.get("endTick", tick) >= tick + 1)
            cost = sum(c.get("quantityPerTick", 0) * c.get("offeredPrice", 0) for c in active) / max(1, flow) if flow else self.wholesale
            ideal = (self.R + cost) / 2
            available = min(shelf, inventory + flow)
            if self._willing(pools, ideal) > available and available:
                ideal = max(ideal, self.R * (1 - available / max(1, sum(pools))))
            price = max(cost + 1, min(self.R - 1, rounded(ideal * (0.97 if rivals else 1.02))))
            if self.prices.get(sid) != price:
                self.prices[sid] = price
                actions.append(quote(sid, price))
            target = min(shelf, max(1, rounded(self._willing(pools, price) * 0.91)))
            if active and max(c.get("endTick", tick) for c in active) > tick + 2:
                continue
            gap = max(0, target - inventory - flow)
            choices = [p for p in suppliers if free.get(p["id"], 0) > 0]
            choices.sort(key=lambda p: p.get("pricePerUnit", 0))
            if not gap or not choices:
                continue
            p = choices[0]
            duration = min(self.duration_cap, 18)
            if self.ticks is not None:
                duration = min(duration, max(1, self.ticks - tick - 1))
            offer = p.get("pricePerUnit", self.wholesale)
            qty = min(gap, free[p["id"]], cash // max(1, offer * duration))
            if qty > 0:
                actions.append(order(sid, p["id"], qty, duration, offer))
                cash -= qty * offer * duration
                free[p["id"]] -= qty
        return actions
