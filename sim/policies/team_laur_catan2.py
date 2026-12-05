"""Focused strategy inspired by Catan's strong-resource and longest-road races.
It concentrates bids on high-yield zones where one store can gain a large share.
An assertive first bid secures the core; overlap discounts temper the second bid.
Prices track competition and supply contracts scale with the reachable demand."""

from .common import order, quote, rounded


DEMAND_PER_CUSTOMER = 1.5
ELASTICITY = 3.0
COVERAGE_BONUS = 0.06
DOMINANT_ZONE_BONUS = 0.3
SECOND_OVERLAP_PENALTY = 0.2
AUCTION_RESERVE_FACTOR = 0.16
BID_SPEND_MULTI = 0.7
BID_SPEND_SINGLE = 0.91
BID_CASH_CAP_MULTI = 0.6
BID_CASH_CAP_SINGLE = 0.78
VALUE_SHARE_MULTI = 0.43
VALUE_SHARE_SINGLE = 0.52
OPENING_BID_SHARE = 0.48
FINAL_BID_MS = 190
LATE_BID_MS = 680
EARLY_STEP_FRACTION = 0.33
LATE_STEP_FRACTION = 0.48
TRADE_RESERVE_FACTOR = 0.05
MAX_CONTRACT_TICKS = 25
SUPPLY_TIGHT_THRESHOLD = 0.62
SUPPLY_PREMIUM = 0.05
FILL_TARGET = 0.89


class Policy:
    tick_zero = True
    shield_at_award = True
    timers = (1600, 600, 120)

    def __init__(self, ticks=500):
        self.ticks = max(1, int(ticks))
        self.duration_limit = max(1, self.ticks // 10)

    def reset(self, view):
        self.name = view["me"]["teamName"]
        settings = view.get("auctionSettings") or {}
        self.start_cash = settings.get("startingBalance") or 100000
        self.max_stores = settings.get("maxStoresPerTeam") or 2
        self.min_bid = settings.get("minBid") or 1
        self.max_bid = settings.get("maxBid") or 1000000
        self.cooldown = settings.get("bidCooldownMs") or 500
        self.populations = {z["name"]: z["population"] for z in view.get("zones", ())}
        self.zone_names = {z["id"]: z["name"] for z in view.get("zones", ())}
        self.store_names = {s["id"]: s["name"] for s in view.get("stores", ())}
        self.shelves = {s["name"]: s.get("shelfCapacity") or 0
                        for s in view.get("storeDetails", ())}
        self.ratings = {s["name"]: s.get("rating") or 3.0
                        for s in view.get("stores", ())}
        self.store_zones = {}
        self.zone_counts = {}
        geometry = (view.get("map") or {}).get("data") or {}
        self.full_map = bool(geometry.get("stores"))
        for zone in geometry.get("zones", ()):
            self.populations.setdefault(zone["name"], zone.get("population") or 0)
        for store in geometry.get("stores", ()):
            self._set_store_zones(store["name"], store.get("zones") or ())
            if store.get("shelfCapacity"):
                self.shelves.setdefault(store["name"], store["shelfCapacity"])

        self.store_count = max(1, len(self.store_names))
        self.team_count = max(1, len(view.get("teamDisplayNames", ())))
        self.default_zone_size = max(
            1.0, self.store_count * 1.45 / max(1, len(self.populations))
        )
        self.sale_rate = min(
            1.0, self.team_count * self.max_stores / self.store_count
        )
        suppliers = list(view.get("suppliers", ()))
        costs = [s["pricePerUnit"] for s in suppliers if s.get("pricePerUnit", 0) > 0]
        self.cheapest = min(costs) if costs else 20
        self.mean_cost = sum(costs) / max(1, len(costs))
        self.reservation = max(1.0, ELASTICITY * self.mean_cost)
        self.supply_per_store = sum(s.get("capacityPerTick", 0) for s in suppliers) / max(
            1, min(self.store_count, self.team_count * self.max_stores)
        )

        self.seen_lots = set()
        self.site_values = {}
        self.pending_bids = {}
        self.last_bid_ms = -10 ** 12
        self.prices = {}
        self.previous = {}
        self.effective_prices = {}
        self.last_ratings = {}
        self.queued_since = {}
        self._map_values = {}
        if self.full_map:
            for name, zones in self.store_zones.items():
                self._map_values[name] = self._site_value(
                    None, name, zones, self.shelves.get(name, 0)
                )

    def _set_store_zones(self, name, zones):
        zones = tuple(zones)
        old = self.store_zones.get(name)
        if old == zones:
            return
        if old:
            for zone in old:
                self.zone_counts[zone] = max(0, self.zone_counts.get(zone, 0) - 1)
        self.store_zones[name] = zones
        for zone in zones:
            self.zone_counts[zone] = self.zone_counts.get(zone, 0) + 1

    def _remember_lot(self, lot):
        name = lot.get("storeName")
        if not name:
            return
        self.seen_lots.add(name)
        if lot.get("zoneNames") and name not in self.store_zones:
            self._set_store_zones(name, lot["zoneNames"])
        if lot.get("shelfCapacity"):
            self.shelves[name] = lot["shelfCapacity"]

    def _possible_stores(self, zone, known_owners=0):
        if self.full_map:
            return max(1.0, float(self.zone_counts.get(zone, 1)))
        observed = self.zone_counts.get(zone, 0)
        return max(self.default_zone_size, float(observed + 1), float(known_owners + 1))

    def _expected_pools(self, view, zones, candidate=None):
        pools = []
        if not zones:
            total = sum(self.populations.values()) * DEMAND_PER_CUSTOMER
            return [rounded(total / max(1, self.store_count) * 1.4)]

        owners = {}
        owner_ratings = dict(self.ratings)
        if view is not None:
            owners = {s["name"]: s.get("owner") for s in view.get("stores", ())}
            for detail in view.get("storeDetails", ()):
                owner_ratings[detail["name"]] = detail.get("rating") or 3.0
        for zone in zones:
            population = self.populations.get(zone, 0)
            if population <= 0:
                continue
            zone_owners = []
            for name, members in self.store_zones.items():
                if name != candidate and zone in members and owners.get(name):
                    zone_owners.append(max(0.5, owner_ratings.get(name, 3.0)))
            possible = self._possible_stores(zone, len(zone_owners))
            not_yet_owned = max(0.0, possible - len(zone_owners) - 1.0)
            total_rating = sum(zone_owners) + 3.0 + 3.0 * not_yet_owned * self.sale_rate
            share = 3.0 / max(3.0, total_rating)
            pools.append(rounded(population * share * DEMAND_PER_CUSTOMER))
        return pools

    def _live_pools(self, view, store_id, name):
        stats = view.get("zone-stats") or {}
        pools = []
        rivals = 0
        for zone in stats.get("zones", ()):
            rows = zone.get("stores") or ()
            own = next((row for row in rows if row.get("storeId") == store_id
                        and row.get("ownerTeam") == self.name), None)
            if own is None:
                continue
            owned = [row for row in rows if row.get("ownerTeam")]
            total_rating = sum(max(0.5, row.get("rating") or 3.0) for row in owned)
            rating = max(0.5, own.get("rating") or 3.0)
            customers = rounded(zone.get("population", 0) * rating / max(0.5, total_rating))
            pools.append(rounded(customers * DEMAND_PER_CUSTOMER))
            rivals += sum(1 for row in owned if row.get("ownerTeam") != self.name)
        if pools:
            return pools, rivals
        return self._expected_pools(view, self.store_zones.get(name, ()), name), 0

    def _observe_price(self, view, store, name, pools, rivals):
        sid = store["storeId"]
        previous = self.previous.get(sid)
        if previous is None or rivals <= 0:
            return
        available, old_pools, old_rating, old_price = previous
        sold = max(0, available - store.get("usedShelfSpace", 0))
        wanted = self._willing(old_pools, old_price, self.reservation)
        rating = store.get("rating", old_rating)
        if sold <= 0 or wanted <= 0 or not (0.55 < old_rating < 4.95 and 0.55 < rating < 4.95):
            return
        fill = min(1.0, sold / float(wanted))
        service = (fill - 0.8) * (0.02 if fill >= 0.8 else 0.05)
        residual = rating - old_rating - service
        denominator = 1.0 - residual / 0.05
        if denominator <= 0.05:
            return
        average = old_price / denominator
        if average <= 0 or average > self.reservation * 2:
            return
        prior = self.effective_prices.get(sid)
        self.effective_prices[sid] = average if prior is None else 0.5 * prior + 0.5 * average

    @staticmethod
    def _willing(pools, price, reservation):
        if reservation <= 0:
            return 0
        fraction = max(0.0, 1.0 - price / reservation)
        return sum(rounded(pool * fraction) for pool in pools)

    def _profit(self, pools, shelf):
        if not pools or shelf <= 0:
            return 0.0
        cost = self.cheapest * 1.05
        price = max(cost + 1.0, (self.reservation + cost) / 2.0)
        demand = self._willing(pools, price, self.reservation)
        flow = min(float(shelf), float(self.supply_per_store), float(demand))
        if flow < demand and sum(pools) > 0:
            price = max(price, self.reservation * (1.0 - flow / sum(pools)))
            price = min(self.reservation - 1.0, price)
            demand = self._willing(pools, price, self.reservation)
            flow = min(float(shelf), float(self.supply_per_store), float(demand))
        return max(0.0, price - cost) * flow

    def _site_value(self, view, name, zones, shelf):
        pools = self._expected_pools(view, zones, name)
        profit = self._profit(pools, shelf)
        coverage = self._coverage(view, zones)
        horizon = min(self.ticks, 180)
        dominance = max(pools) / max(1.0, sum(pools)) if pools else 0.0
        return profit * horizon * (1.0 + COVERAGE_BONUS * coverage) * (1.0 + DOMINANT_ZONE_BONUS * dominance)

    def _coverage(self, view, zones):
        if not zones:
            return 0.0
        owners = {} if view is None else {
            s["name"]: s.get("owner") for s in view.get("stores", ())
        }
        total, uncovered = 0.0, 0.0
        for zone in zones:
            population = self.populations.get(zone, 0)
            total += population
            if not any(owners.get(name) == self.name and zone in members
                       for name, members in self.store_zones.items()):
                uncovered += population
        return uncovered / total if total else 0.0

    def _auction_cap(self, view, lot, owned, pending_count):
        balance = max(0, view["me"].get("balance", 0))
        need = self.max_stores - owned - pending_count
        if need <= 0:
            return 0
        reserve = max(16000, int(self.start_cash * AUCTION_RESERVE_FACTOR))
        pending_cash = sum(
            amount for rid, amount in self.pending_bids.items()
            if rid != lot.get("roundId")
        )
        spendable = max(0, balance - reserve - pending_cash)
        cash_cap = spendable * (BID_SPEND_MULTI if need > 1 else BID_SPEND_SINGLE)
        if need > 1:
            cash_cap = min(cash_cap, self.start_cash * BID_CASH_CAP_MULTI)
        else:
            cash_cap = min(cash_cap, self.start_cash * BID_CASH_CAP_SINGLE)

        name = lot["storeName"]
        zones = lot.get("zoneNames") or self.store_zones.get(name, ())
        shelf = lot.get("shelfCapacity") or self.shelves.get(name, 0)
        value = self._site_value(view, name, zones, shelf)
        if need == 1 and SECOND_OVERLAP_PENALTY:
            value *= 1.0 - SECOND_OVERLAP_PENALTY * (1.0 - self._coverage(view, zones))
        self.site_values[name] = value

        lots_left = max(1, self.store_count - len(self.seen_lots) + 1)
        owned_elsewhere = sum(1 for s in view.get("stores", ()) if s.get("owner") and s.get("owner") != self.name)
        rival_slots = max(0, (self.team_count - 1) * self.max_stores - owned_elsewhere)
        slack = lots_left - rival_slots - need
        peers = list(self.site_values.values())
        if self.full_map:
            peers = [v for n, v in self.site_values.items() if n not in self.seen_lots]
            peers.extend(v for n, v in self._map_values.items() if n not in self.seen_lots)
        peers = sorted(v for v in peers if v > 0)
        quality = sum(1 for peer in peers if peer <= value) / max(1, len(peers))
        if slack >= 5 and quality < 0.28:
            return 0
        value_share = VALUE_SHARE_MULTI if need > 1 else VALUE_SHARE_SINGLE
        if slack < 2:
            value_share += 0.12
        elif slack >= 5 and quality < 0.45:
            value_share *= 0.55
        return max(0, int(min(cash_cap, value * value_share, self.max_bid, balance)))

    def _pending(self, view):
        rounds = view.get("auctions") or ()
        live = {lot["roundId"]: lot for lot in rounds}
        count = 0
        for rid in list(self.pending_bids):
            lot = live.get(rid)
            if lot is None or lot.get("currentLeader") != self.name:
                self.pending_bids.pop(rid, None)
            else:
                count += 1
        return count

    def on_auction(self, view):
        lot = view.get("auction")
        if not lot or lot.get("status") not in (None, "OPEN"):
            return None
        self._remember_lot(lot)
        for other in view.get("auctions") or ():
            self._remember_lot(other)
        if lot.get("currentLeader") == self.name:
            self.pending_bids[lot["roundId"]] = lot.get("currentHighBid", 0)
            return None

        now = view.get("nowMs", 0)
        left = lot.get("endsAtEpochMs", now) - now
        if left <= 0 or left > 1600:
            return None
        if now - self.last_bid_ms < self.cooldown:
            return None

        owned = sum(1 for store in view.get("stores", ()) if store.get("owner") == self.name)
        pending_count = self._pending(view)
        if owned + pending_count >= self.max_stores:
            return None
        if len(view.get("auctions") or ()) > 1:
            candidates = []
            for item in view["auctions"]:
                if item.get("currentLeader") == self.name:
                    continue
                cap = self._auction_cap(view, item, owned, pending_count)
                gap = cap - item.get("currentHighBid", 0)
                if gap > 0:
                    candidates.append((gap, self.site_values.get(item.get("storeName"), 0), item["roundId"]))
            if candidates and max(candidates)[2] != lot["roundId"]:
                return None

        cap = self._auction_cap(view, lot, owned, pending_count)
        high = lot.get("currentHighBid") or 0
        ask = max(self.min_bid, high + 1)
        if cap < ask:
            return None
        if left <= FINAL_BID_MS:
            amount = cap
        elif high <= 0:
            amount = max(ask, min(cap, max(500, int(cap * OPENING_BID_SHARE))))
        else:
            step = max(250, int(high * 0.10), int((cap - high) * (LATE_STEP_FRACTION if left <= LATE_BID_MS else EARLY_STEP_FRACTION)))
            amount = min(cap, high + step)
        if amount <= high or amount > self.max_bid:
            return None
        self.last_bid_ms = now
        return int(amount)

    def on_bid_result(self, round_id, amount, status):
        if status == 200:
            self.pending_bids[round_id] = amount
        else:
            self.pending_bids.pop(round_id, None)

    def on_award(self, view):
        actions = []
        for store in view.get("storeDetails", ()):
            if store.get("owner") != self.name:
                continue
            sid = store["id"]
            if sid in self.prices:
                continue
            name = store["name"]
            pools = self._expected_pools(view, self.store_zones.get(name, ()), name)
            price = self._best_price(pools, store.get("shelfCapacity", 0), 0,
                                     self.cheapest, store.get("rating", 3.0), 0)
            self.prices[sid] = price
            actions.append(quote(sid, price))
        return actions

    def _best_price(self, pools, shelf, flow, cost, rating, rivals, average=None):
        total = sum(pools)
        if total <= 0 or shelf <= 0:
            return max(1, int(self.reservation))
        cost = max(1.0, float(cost))
        optimum = max(cost + 1.0, (self.reservation + cost) / 2.0)
        cap = min(float(shelf), float(flow)) if flow > 0 else float(shelf)
        demand = self._willing(pools, optimum, self.reservation)
        price = optimum
        if average and rivals:
            neutral = average * (1.0 + (1.0 - 0.8) * 0.02 / 0.05)
            target = neutral * (0.92 if rating < 4.95 else 1.0)
            price = min(price, max(cost + 1.0, target))
        if demand > cap and cap > 0:
            price = max(optimum, self.reservation * (1.0 - cap / total))
        if rivals and rating < 4.85:
            price *= 0.96
        elif rating >= 4.85:
            price *= 1.01
        price = max(cost + 1.0, min(self.reservation - 1.0, price))
        return max(1, int(rounded(price)))

    def _supplier(self, suppliers, target, used_capacity):
        choices = [p for p in suppliers if p.get("capacityPerTick", 0) > 0]
        if not choices:
            return None
        return min(
            choices,
            key=lambda p: (
                0 if p["capacityPerTick"] - used_capacity.get(p["id"], 0) >= min(target, p["capacityPerTick"]) else 1,
                p["pricePerUnit"],
                -(p["capacityPerTick"] - used_capacity.get(p["id"], 0)),
            ),
        )

    def on_tick(self, view):
        if view.get("phase") != "PLAYING":
            return None
        tick = int(view.get("tick", 0))
        remaining = self.ticks - tick
        stores = list(view.get("market", {}).get("stores", ()))
        if not stores:
            return None
        suppliers = [p for p in view.get("suppliers", ()) if p.get("capacityPerTick", 0) > 0]
        if not suppliers:
            return None

        actions = []
        live = [c for c in view.get("contracts", {}).get("contracts", ())
                if c.get("status") in ("ACTIVE", "QUEUED")]
        cash = max(0, view.get("me", {}).get("balance", 0))
        stores.sort(key=lambda s: (s.get("usedShelfSpace", 0) / max(1, s.get("shelfCapacity", 1)), s["storeId"]))
        reserve = max(3000, int(self.start_cash * TRADE_RESERVE_FACTOR))
        cash_budget = max(0, cash - reserve)
        store_budget = cash_budget / max(1, len(stores))
        used_capacity = {p["id"]: p.get("usedCapacity", 0) for p in suppliers}
        next_previous = {}
        for store in stores:
            sid = store["storeId"]
            name = store.get("storeName", self.store_names.get(sid, ""))
            shelf = max(1, store.get("shelfCapacity", self.shelves.get(name, 1)))
            inventory = max(0, store.get("usedShelfSpace", 0))
            rating = store.get("rating", 3.0)
            pools, rivals = self._live_pools(view, sid, name)
            self._observe_price(view, store, name, pools, rivals)
            mine = [c for c in live if c.get("storeId") == sid]
            active = [c for c in mine if c.get("status") == "ACTIVE"]
            queued = [c for c in mine if c.get("status") == "QUEUED"]
            active_flow = sum(c.get("quantityPerTick", 0) for c in active
                              if c.get("endTick", 0) >= tick)
            unit_cost = self.cheapest
            weighted = [(c.get("quantityPerTick", 0), c.get("offeredPrice", 0)) for c in active]
            if sum(q for q, _ in weighted) > 0:
                unit_cost = sum(q * p for q, p in weighted) / sum(q for q, _ in weighted)
            price = self._best_price(pools, shelf, min(shelf, inventory + active_flow),
                                     unit_cost, rating, rivals, self.effective_prices.get(sid))
            old_price = self.prices.get(sid)
            if old_price is not None and abs(price - old_price) > 1:
                price = int(rounded(old_price * 0.65 + price * 0.35))
            if price != old_price:
                self.prices[sid] = price
                actions.append(quote(sid, price))

            next_previous[sid] = (min(shelf, inventory + active_flow), pools, rating, price)

            wanted = self._willing(pools, price, self.reservation)
            target_flow = min(shelf, max(1, int(wanted * FILL_TARGET + 0.5)))
            if remaining <= 3 or queued:
                if queued and remaining > 5:
                    for contract in queued:
                        signed = contract.get("endTick", tick) - contract.get("durationTicks", 1)
                        waited = tick - signed
                        self.queued_since[contract["contractId"]] = signed
                        if waited >= 3:
                            actions.append(dict(type="cancel", contractId=contract["contractId"]))
                continue
            active_ends = [c.get("endTick", tick) for c in active]
            if active_ends and max(active_ends) - tick > 2:
                continue
            if active_flow > 0 and inventory + active_flow * 2 >= target_flow * 2.5:
                continue
            if inventory >= shelf * 0.70 and active_flow > 0:
                continue

            target = max(1, min(shelf, target_flow))
            supplier = self._supplier(suppliers, target, used_capacity)
            if supplier is None:
                continue
            cap = max(1, supplier.get("capacityPerTick", 0))
            free = max(0, cap - used_capacity.get(supplier["id"], 0))
            utilization = used_capacity.get(supplier["id"], 0) / cap
            tight = free < target or utilization >= SUPPLY_TIGHT_THRESHOLD
            premium = max(1, int(supplier["pricePerUnit"] * SUPPLY_PREMIUM)) if tight else 0
            offer = supplier["pricePerUnit"] + premium
            duration = min(self.duration_limit, MAX_CONTRACT_TICKS, max(1, remaining - 1))
            affordable = int(store_budget // max(1, offer * duration))
            quantity = min(target, cap, affordable)
            if free > 0:
                quantity = min(quantity, free)
            elif not tight:
                continue
            if quantity < 1:
                continue
            actions.append(order(sid, supplier["id"], quantity, duration, offer))
            cost = quantity * offer * duration
            cash_budget = max(0, cash_budget - cost)
            store_budget = max(0, store_budget - cost)
            used_capacity[supplier["id"]] += quantity
        self.previous = next_previous
        return actions
