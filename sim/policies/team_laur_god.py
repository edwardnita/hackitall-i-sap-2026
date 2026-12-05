"""Map-aware podium strategy ranks unowned outposts by their expected full-market demand.
It reserves its auction slots for the strongest lots, relaxing that cutoff as the map sells.
After winning, it prices to live demand and stock, then buys supply in affordable chunks.
Rating and contract feedback keep the shops responsive throughout the round."""

from .common import order, quote, rounded


class Policy:
    tick_zero = True
    shield_at_award = True
    timers = (2200, 800, 220)

    def __init__(self, ticks=None):
        self.ticks = ticks
        self.duration_cap = min(18, max(1, ticks // 10)) if ticks is not None else 12

    def reset(self, view):
        self.team = view["me"]["teamName"]
        self.settings = view.get("auctionSettings") or {}
        self.start_cash = self.settings.get("startingBalance", 100000)
        self.max_stores = self.settings.get("maxStoresPerTeam", 2)
        self.pop = {z["name"]: z.get("population", 0) for z in view.get("zones", ())}
        self.zones = {}
        self.shelves = {s["name"]: s.get("shelfCapacity", 0) for s in view.get("storeDetails", ())}
        self.members = {}
        data = (view.get("map") or {}).get("data") or {}
        for store in data.get("stores", ()):
            name = store["name"]
            self.zones[name] = tuple(store.get("zones") or ())
            self.shelves[name] = store.get("shelfCapacity", self.shelves.get(name, 0))
            for zone in self.zones[name]:
                self.members.setdefault(zone, set()).add(name)
        prices = [p.get("pricePerUnit", 0) for p in view.get("suppliers", ()) if p.get("pricePerUnit", 0) > 0]
        self.cost = min(prices) if prices else 20
        self.reservation = max(1.0, 3.0 * sum(prices) / max(1, len(prices)))
        self.supply = sum(p.get("capacityPerTick", 0) for p in view.get("suppliers", ()))
        self.teams = max(1, len(view.get("teamDisplayNames", ())))
        self.last_bid = -10**12
        self.prices = {}
        self.ratings = {}
        self.shielded = set()
        self.missed = {}

    def _attach(self, lot):
        name = lot["storeName"]
        if name not in self.zones:
            self.zones[name] = tuple(lot.get("zoneNames") or ())
            self.shelves[name] = lot.get("shelfCapacity", 0)
            for zone in self.zones[name]:
                self.members.setdefault(zone, set()).add(name)
        return self.zones[name]

    def _site_profit(self, view, name, zones, shelf):
        owners = {s["name"]: s.get("owner") for s in view.get("stores", ())}
        ratings = {s["name"]: max(0.5, s.get("rating", 3.0)) for s in view.get("stores", ())}
        raw_demand = 0.0
        for zone in zones:
            pop = self.pop.get(zone, 0)
            sites = self.members.get(zone, {name})
            rivals = [n for n in sites if n != name and owners.get(n)]
            future_sites = max(0, len(sites) - len(rivals) - 1)
            # With 40 lots for 40 available slots, unowned sites are likely to sell.
            # Count their expected rating fully instead of treating most as empty.
            rating_mass = sum(ratings.get(n, 3.0) for n in rivals) + 3.0 * (1 + future_sites)
            share = 3.0 / max(3.0, rating_mass)
            raw_demand += 1.5 * pop * share
        fair_supply = self.supply / max(1, self.teams * self.max_stores)
        quantity_limit = min(max(0, shelf), fair_supply)
        best = 0.0
        for price in range(max(1, int(self.cost) + 1), max(int(self.reservation), int(self.cost) + 2)):
            willing = rounded(raw_demand * max(0.0, 1.0 - price / self.reservation))
            sold = min(quantity_limit, willing)
            profit = sold * (price - self.cost)
            if profit > best:
                best = profit
        return best, raw_demand

    def on_auction(self, view):
        lot = view.get("auction")
        if not lot or lot.get("currentLeader") == self.team:
            return None
        now = view.get("nowMs", 0)
        left = lot.get("endsAtEpochMs", now) - now
        cooldown = self.settings.get("bidCooldownMs", 500)
        if not 0 < left <= self.timers[0] or now - self.last_bid < cooldown:
            return None
        zones = self._attach(lot)
        owned = sum(1 for s in view.get("stores", ()) if s.get("owner") == self.team)
        leading = [a for a in view.get("auctions", ())
                   if a.get("roundId") != lot.get("roundId") and a.get("currentLeader") == self.team]
        slots = self.max_stores - owned - len(leading)
        if slots <= 0:
            return None

        # Map data is public in the lobby. Save the limited slots for better lots,
        # then widen the acceptable percentile as the remaining inventory shrinks.
        owners = {s["name"]: s.get("owner") for s in view.get("stores", ())}
        live_names = [name for name in self.shelves if not owners.get(name)]
        if len(live_names) > 4:
            values = [
                (self._site_profit(view, name, self.zones.get(name, ()), self.shelves.get(name, 0))[0], name)
                for name in live_names
            ]
            current_value = next((value for value, name in values if name == lot["storeName"]), 0.0)
            rank = 1 + sum(value > current_value for value, _ in values)
            progress = 1.0 - len(live_names) / max(1, len(self.shelves))
            cutoff = (0.05 if slots >= 2 else 0.15) + (0.75 if slots >= 2 else 0.65) * progress
            if (rank - 1) / max(1, len(live_names)) > cutoff:
                return None

        value, demand = self._site_profit(view, lot["storeName"], zones, lot.get("shelfCapacity", 0))
        if value <= 0 or demand < 2:
            return None
        open_values = []
        for other in view.get("auctions", ()):
            if other.get("roundId") != lot.get("roundId"):
                other_zones = self._attach(other)
                open_values.append(self._site_profit(view, other.get("storeName", ""), other_zones,
                                                     other.get("shelfCapacity", 0))[0])
        if open_values and value < max(open_values) * 0.72 and len(open_values) > slots + 2:
            return None
        balance = max(0, view["me"].get("balance", 0) - sum(a.get("currentHighBid", 0) for a in leading))
        reserve = max(9000, int(self.start_cash * 0.11))
        cash_cap = self.start_cash * (0.58 if slots > 1 else 0.78)
        horizon = min(150, max(40, int((self.ticks or 500) * 0.30)))
        value_cap = value * horizon + self.start_cash * 0.035
        cap = min(balance - reserve, cash_cap, value_cap, self.settings.get("maxBid", float("inf")))
        high = lot.get("currentHighBid", 0)
        min_bid = self.settings.get("minBid", 1)
        if cap < min_bid or cap <= high:
            return None
        if high <= 0:
            bid = max(min_bid, int(cap * (0.30 if slots > 1 else 0.36)))
        else:
            share = 0.46 if left > 350 else 0.78
            bid = high + max(1, int((cap - high) * share))
        bid = min(int(cap), bid)
        if bid <= high:
            return None
        self.last_bid = now
        return bid

    def on_bid_result(self, round_id, amount, status):
        if status == 200:
            self.last_bid = max(0, self.last_bid)

    def on_award(self, view):
        actions = []
        shield_price = max(1, int(self.reservation) + int(int(self.reservation) < self.reservation))
        for store in view.get("storeDetails", ()):
            if store.get("owner") == self.team and store["id"] not in self.prices:
                self.prices[store["id"]] = shield_price
                self.shielded.add(store["id"])
                actions.append(quote(store["id"], shield_price))
        return actions

    def _pools(self, view, store):
        sid = store["storeId"]
        pools = []
        for zone in (view.get("zone-stats") or {}).get("zones", ()):
            rows = zone.get("stores") or ()
            own = next((r for r in rows if r.get("storeId") == sid and r.get("ownerTeam") == self.team), None)
            if own:
                total_rating = sum(max(0.5, r.get("rating", 3.0)) for r in rows if r.get("ownerTeam"))
                share = max(0.5, own.get("rating", 3.0)) / max(0.5, total_rating)
                pools.append(rounded(1.5 * zone.get("population", 0) * share))
        if pools:
            return pools
        name = store.get("storeName", "")
        owners = {s["name"]: s for s in view.get("stores", ())}
        for zone in self.zones.get(name, ()):
            rows = [owners[n] for n in self.members.get(zone, ()) if n in owners and owners[n].get("owner")]
            own = next((r for r in rows if r.get("id") == sid), None)
            own_rating = max(0.5, own.get("rating", 3.0)) if own else max(0.5, store.get("rating", 3.0))
            total = sum(max(0.5, r.get("rating", 3.0)) for r in rows)
            if own is None:
                total += own_rating
            pools.append(rounded(1.5 * self.pop.get(zone, 0) * own_rating / max(0.5, total)))
        return pools or [rounded(1.5 * sum(self.pop.values()) / max(1, len(self.shelves)))]

    def _willing(self, pools, price):
        return sum(rounded(p * max(0.0, 1.0 - price / self.reservation)) for p in pools)

    def _best_price(self, pools, available, cost, rating):
        low = max(1, int(cost) + 1)
        high = max(low, int(self.reservation) - 1)
        midpoint = rounded((self.reservation + cost) / 2)
        if available <= 0:
            return max(1, int(self.reservation) + int(int(self.reservation) < self.reservation))
        expected = max(1, self._willing(pools, midpoint))
        coverage = available / expected
        if coverage < 0.75:
            adjustment = min(self.reservation * 0.06, (0.75 - coverage) * self.reservation * 0.10)
        elif coverage > 1.20:
            adjustment = -min(self.reservation * 0.08, (coverage - 1.20) * self.reservation * 0.06)
        else:
            adjustment = 0
        if rating < 2.5:
            adjustment -= self.reservation * 0.04
        return max(low, min(high, rounded(midpoint + adjustment)))

    def on_response(self, action, status, body):
        if action.get("type") != "contract":
            return
        supplier_id = action.get("supplierId")
        if status == 200 and supplier_id is not None:
            self.missed.pop(supplier_id, None)
            return
        if status != 400:
            return
        error = body.get("error", "") if isinstance(body, dict) else str(body)
        if "duration" in error.lower():
            numbers = [int(token) for token in error.split() if token.isdigit()]
            if numbers:
                self.duration_cap = max(1, min(self.duration_cap, numbers[-1]))

    def on_tick(self, view):
        if view.get("phase") != "PLAYING":
            return []
        tick = int(view.get("tick", 0))
        stores = list((view.get("market") or {}).get("stores", ()))
        prior_ratings = {
            s.get("storeId"): self.ratings.get(s.get("storeId"), s.get("rating", 3.0))
            for s in stores
        }
        suppliers = list(view.get("suppliers", ()))
        if not stores or not suppliers:
            return []
        free = {p["id"]: max(0, p.get("capacityPerTick", 0) - p.get("usedCapacity", 0)) for p in suppliers}
        contracts = (view.get("contracts") or {}).get("contracts", ())
        cash = max(0, view.get("me", {}).get("balance", 0) - max(4000, int(self.start_cash * 0.06)))
        actions = []
        stores.sort(key=lambda s: -sum(self._pools(view, s)) * max(1, s.get("shelfCapacity", 1)))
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
                if tick - signed >= 1:
                    supplier_id = c.get("supplierId")
                    last_tick, misses = self.missed.get(supplier_id, (-100, 0))
                    misses = min(5, misses + 1) if tick - last_tick < 24 else 1
                    self.missed[supplier_id] = (tick, misses)
                    actions.append(dict(type="cancel", contractId=c["contractId"]))
                if inventory <= 0 and not active:
                    shield = max(1, int(self.reservation) + int(int(self.reservation) < self.reservation))
                    if self.prices.get(sid) != shield:
                        self.prices[sid] = shield
                        actions.append(quote(sid, shield))
                continue
            flow = sum(c.get("quantityPerTick", 0) for c in active if c.get("endTick", tick) >= tick + 1)
            cost = (sum(c.get("quantityPerTick", 0) * c.get("offeredPrice", 0) for c in active) / max(1, flow)) if flow else self.cost
            pools = self._pools(view, store)
            available = min(shelf, inventory + flow)
            rating = store.get("rating", 3.0)
            if available <= 0:
                self.shielded.add(sid)
                price = max(1, int(self.reservation) + int(int(self.reservation) < self.reservation))
                planning_price = rounded((self.reservation + cost) / 2)
            else:
                self.shielded.discard(sid)
                price = self._best_price(pools, available, cost, rating)
                planning_price = price
            previous = self.ratings.get(sid, rating)
            if rating < previous - 0.02:
                if available > 0:
                    price = max(int(cost) + 1, price - max(1, int(self.reservation * 0.025)))
            self.ratings[sid] = rating
            price = max(1, min(1_000_000, price))
            if self.prices.get(sid) != price:
                self.prices[sid] = price
                actions.append(quote(sid, price))
            daily_demand = self._willing(pools, planning_price)
            if rating < 2.5:
                stock_buffer = 1.12
            elif rating < 4.0:
                stock_buffer = 1.08
            else:
                stock_buffer = 1.04
            target_flow = min(shelf, max(1, rounded(daily_demand * stock_buffer)))
            if active and max(c.get("endTick", tick) for c in active) > tick + 3 and flow >= target_flow:
                continue
            gap = max(0, target_flow - flow)
            if not gap:
                continue
            if self.ticks is not None and self.ticks - tick <= 2:
                continue
            choices = [p for p in suppliers if free.get(p["id"], 0) > 0]
            available_capacity = sum(free.values())
            choices.sort(key=lambda p: (
                p.get("pricePerUnit", self.cost)
                + 2.0 * (p.get("usedCapacity", 0) / max(1, p.get("capacityPerTick", 1))) ** 2
                + 3.0 * self.missed.get(p["id"], (-100, 0))[1]
                    * (1 if tick - self.missed.get(p["id"], (-100, 0))[0] < 24 else 0),
                -free[p["id"]],
            ))
            if not choices:
                continue
            duration = min(self.duration_cap, 6 if available_capacity < target_flow * 1.3 else (7 if tick < 12 else 24))
            if self.ticks is not None:
                duration = min(duration, max(1, self.ticks - tick - 1))
            for supplier in choices[:2]:
                if gap <= 0 or duration <= 0:
                    break
                load = supplier.get("usedCapacity", 0) / max(1, supplier.get("capacityPerTick", 1))
                last_tick, misses = self.missed.get(supplier["id"], (-100, 0))
                recent_misses = misses if tick - last_tick < 24 else 0
                premium = int(load > 0.50) + 2 * int(load > 0.78) + min(5, 2 * recent_misses)
                offer = supplier.get("pricePerUnit", self.cost) + premium
                quantity = min(gap, free[supplier["id"]], cash // max(1, offer * duration))
                if quantity <= 0:
                    continue
                actions.append(order(sid, supplier["id"], quantity, duration, offer))
                cash -= quantity * offer * duration
                free[supplier["id"]] -= quantity
                gap -= quantity
        # If reputation fell, ease the quote upward only enough to avoid
        # asking for more stock than the store can actually sell.
        quotes = {a.get("storeId"): a for a in actions if a.get("type") == "price"}
        for store in stores:
            sid = store.get("storeId")
            rating = store.get("rating", 3.0)
            if rating >= prior_ratings.get(sid, rating) - 0.005 or sid not in self.prices:
                continue
            shelf = max(1, store.get("shelfCapacity", 1))
            inventory = max(0, store.get("usedShelfSpace", 0))
            active = [
                c for c in contracts
                if c.get("storeId") == sid and c.get("status") == "ACTIVE"
                and c.get("endTick", tick) >= tick + 1
            ]
            flow = sum(c.get("quantityPerTick", 0) for c in active)
            available = min(shelf, inventory + flow)
            if available <= 0:
                continue
            pools = self._pools(view, store)
            price = self.prices[sid]
            fill_limit = available / 0.98
            if self._willing(pools, price) <= fill_limit:
                continue
            target = None
            first = max(int(self.cost) + 1, price + 1)
            for candidate in range(first, int(self.reservation) + 2):
                if self._willing(pools, candidate) <= fill_limit:
                    target = candidate
                    break
            new_price = target if target is not None else int(self.reservation) + 1
            if new_price > price:
                self.prices[sid] = new_price
                if sid in quotes:
                    quotes[sid]["price"] = new_price
                else:
                    actions.append(quote(sid, new_price))
        return actions
