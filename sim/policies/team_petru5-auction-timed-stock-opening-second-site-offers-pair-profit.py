"""Estimate each outpost's added customer share and budget bids for the remaining purchases.
A second site's bid ceiling reserves cash for both stores' opening stock.
Opening checks reconcile our own shelf prices and recover rejected starter orders.
The second site's value is the projected increase in both stores' trading profit.
Supplier offers start at list price and learn from our own queued and activated orders."""
from math import ceil, sqrt
from time import monotonic
from .common import order, quote, rounded


class Policy:
    second_site_risk = 1.0
    stock_cycles = 9
    access = 0.48
    split = 0.82
    depletion = 0.22
    patience = 0.95
    cash_value = 3000
    timers = (220, 480, 950, 1800)
    shield_at_award = True
    tick_zero = True
    working_days = 2.2
    discount_rate = 0.65
    cover = 1.02
    duration_scale = 5.0
    supplier_tip = 1

    def __init__(self, ticks=500):
        self.max_term = 50

    def reset(self, view):
        self.rules = view["auctionSettings"]
        self.name = view["me"]["teamName"]
        self.population = {z["name"]: z["population"] for z in view["zones"]}
        self.total_population = sum(self.population.values())
        self.capacity = {s["name"]: s["shelfCapacity"] for s in view["storeDetails"]}
        geometry = view["map"]["data"] or {}
        self.districts = {s["name"]: tuple(s["zones"]) for s in geometry.get("stores", ())}
        prices = [s["pricePerUnit"] for s in view["suppliers"]]
        self.unit_cost = min(prices)
        self.choke = 3 * sum(prices) / len(prices)
        self.limit = self.rules["maxStoresPerTeam"]
        self.batch_ids = ()
        self.finished = set()
        self.last_sites = ()
        self.pending = {}
        self.outbound = {}
        self.response_ms = 180.
        self.jitter_ms = 55.
        self.last_offer = -10**12
        self.prior_values = []
        self.markdown = {}
        self.observed_rating = {}
        self.last_price = {}
        self.opening_order_error = ""
        self.failure = {}
        self.supplier_premiums = {}
        self.observed_contracts = {}
        self.max_term = 50

    def _open(self, v, lots):
        owners = {s["name"]: s["owner"] for s in v["stores"] if s["owner"]}
        wallets = {t["teamName"]: t["balance"] for t in v.get("leaderboard", ())}
        self.finished.update(self.last_sites)
        self.last_sites = tuple(a["storeName"] for a in lots)
        self.batch_ids = tuple(a["roundId"] for a in lots)
        self.pending.clear()
        counts = {}
        for team in owners.values():
            counts[team] = 1 + counts.get(team, 0)
        self.slots = self.limit - counts.get(self.name, 0)
        self.budgets = [money for team, money in wallets.items() if team != self.name and counts.get(team, 0) < self.limit]
        for a in lots:
            self.districts[a["storeName"]] = tuple(a["zoneNames"])
        unseen = len(self.capacity) - len(self.finished)
        open_slots = self.limit * len(v["teamDisplayNames"]) - len(owners)
        participation = (len(owners) + 4) / (len(self.finished) + 5)
        occupancy = min(.98, open_slots / max(1, unseen), participation)
        peers = {z: [] for z in self.population}
        for site, zs in self.districts.items():
            for z in zs:
                peers[z].append(site)
        self.values = {}
        self.parts = {}
        for site, zs in self.districts.items():
            if site in self.finished:
                continue
            value = 0.
            self.parts[site] = {}
            for z in zs:
                area = peers[z]
                busy = sum(other in owners for other in area)
                mine = sum(owners.get(other) == self.name for other in area)
                available = sum(other not in self.finished and other != site for other in area)
                if not v["map"]["data"]:
                    degree = len(self.capacity) / len(peers)
                    available += max(0, 1.25 * degree - len(area))
                neighbors = busy + occupancy * available
                # Buying a second site in one district also changes our first site's share.
                appeal = 1.2
                crowd = max(0., neighbors - mine)
                old_weight = mine * appeal + crowd
                denominator = appeal + old_weight
                variance = available * occupancy * (1 - occupancy)
                added = (1 - mine * appeal / max(.001, old_weight)) * appeal / denominator
                # A partially occupied zone sometimes has far fewer stores than its mean.
                added *= 1 + 0.7 * variance / denominator**2
                contribution = self.population[z] * added
                value += contribution
                self.parts[site][z] = (contribution, denominator)
            self.values[site] = min(value, 2.5 * self.capacity[site])
        if len(lots) == 1:
            self.prior_values.append(self.values[lots[0]["storeName"]])
        self.remaining = unseen
        self.second_values = {}
        if self.limit == 2 and self.slots == 1:
            owned = next(site for site, owner in owners.items() if owner == self.name)
            self._value_second_sites(v, owned, owners, peers, occupancy)

    def _profit_per_tick(self, visits, shelf):
        demand = 1.5 * visits
        if demand <= 0:
            return 0.
        # At a binding shelf limit, sell the smaller quantity at its clearing price.
        units = min(shelf, demand * self.profit_fraction)
        return units * (self.choke * (1 - units / demand) - self.projected_unit_cost)

    def _value_second_sites(self, view, owned, owners, peers, occupancy):
        # Auction-time cost estimate from the public supplier book.
        suppliers = view["suppliers"]
        capacity = sum(s["capacityPerTick"] for s in suppliers)
        self.projected_unit_cost = (sum(s["pricePerUnit"] * s["capacityPerTick"] for s in suppliers)
                                    / capacity if capacity else self.unit_cost)
        if self.choke <= self.projected_unit_cost:
            return
        self.profit_fraction = .5 * (1 - self.projected_unit_cost / self.choke)
        self.profit_per_visit = 1.5 * self.choke * self.profit_fraction**2
        # The existing share model gives our stores 1.2 times a rival's attraction.
        appeal = 1.2
        first_visits = {}
        for zone in self.districts.get(owned, ()):
            area = peers[zone]
            rivals = sum(s in owners and s != owned for s in area)
            future = sum(s not in self.finished and s not in owners for s in area)
            if not view["map"]["data"]:
                future += max(0., 1.25 * len(self.capacity) / len(peers) - len(area))
            first_visits[zone] = self.population[zone] * appeal / (appeal + rivals + occupancy * future)
        before = sum(first_visits.values())
        first_profit = self._profit_per_tick(before, self.capacity[owned])
        for site, parts in self.parts.items():
            kept = before
            visits = 0.
            for zone, (_, denominator) in parts.items():
                share = self.population[zone] * appeal / denominator
                visits += share
                if zone in first_visits:
                    kept += share - first_visits[zone]
            pair_profit = (self._profit_per_tick(kept, self.capacity[owned])
                           + self._profit_per_tick(visits, self.capacity[site]))
            # Express incremental profit in the units used by the existing bid utility.
            self.second_values[site] = max(0., (pair_profit - first_profit) / self.profit_per_visit)

    # Clearing-price quantiles measured on newly generated practice markets.
    closing = (
        (
            (0.0, 0.0, 0.0, 0.0, 0.077, 0.282, 0.955),
            (0.0, 0.024, 0.176, 0.31, 0.45, 0.733, 0.955),
            (0.0, 0.376, 0.529, 0.686, 0.829, 0.929, 0.974),
            (0.53, 0.734, 0.862, 0.93, 0.955, 0.967, 0.976),
            (0.767, 0.884, 0.932, 0.95, 0.958, 0.966, 0.974),
        ),
        (
            (0.0, 0.0, 0.0, 0.0, 0.0, 0.046, 0.368),
            (0.0, 0.0, 0.004, 0.096, 0.236, 0.377, 0.609),
            (0.0, 0.0, 0.217, 0.355, 0.466, 0.589, 0.814),
            (0.0, 0.423, 0.55, 0.646, 0.767, 0.881, 0.957),
            (0.402, 0.621, 0.743, 0.842, 0.901, 0.942, 0.969),
        ),
        (
            (0.0, 0.0, 0.0, 0.018, 0.22, 0.445, 0.884),
            (0.0, 0.0, 0.053, 0.239, 0.408, 0.562, 0.941),
            (0.0, 0.09, 0.305, 0.41, 0.545, 0.673, 1.041),
            (0.0, 0.279, 0.429, 0.541, 0.662, 0.814, 1.223),
            (0.069, 0.442, 0.555, 0.658, 0.76, 0.888, 1.191),
        ),
    )

    knots = (0.55, 0.8, 1.05, 1.3, 1.6, 2.0, 2.6, 3.4)
    surface = (
        (
            (0.0, 0.0, 0.0, 0.0, 0.0, 0.069, 0.544),
            (0.0, 0.0, 0.0, 0.056, 0.154, 0.323, 0.919),
            (0.0, 0.016, 0.171, 0.306, 0.44, 0.647, 0.929),
            (0.0, 0.24, 0.421, 0.557, 0.716, 0.873, 0.959),
            (0.067, 0.5, 0.687, 0.832, 0.907, 0.955, 0.97),
            (0.429, 0.778, 0.873, 0.924, 0.949, 0.96, 0.971),
            (0.387, 0.791, 0.904, 0.939, 0.952, 0.961, 0.97),
            (0.0, 0.454, 0.693, 0.867, 0.934, 0.953, 0.971),
        ),
        (
            (0.0, 0.0, 0.0, 0.0, 0.0, 0.007, 0.24),
            (0.0, 0.0, 0.0, 0.0, 0.02, 0.114, 0.386),
            (0.0, 0.0, 0.004, 0.096, 0.238, 0.373, 0.574),
            (0.0, 0.0, 0.128, 0.308, 0.415, 0.529, 0.727),
            (0.0, 0.215, 0.412, 0.525, 0.637, 0.78, 0.919),
            (0.016, 0.497, 0.634, 0.734, 0.834, 0.902, 0.957),
            (0.271, 0.605, 0.735, 0.834, 0.898, 0.935, 0.959),
            (0.053, 0.504, 0.675, 0.814, 0.896, 0.934, 0.961),
        ),
        (
            (0.0, 0.0, 0.0, 0.0, 0.007, 0.213, 0.567),
            (0.0, 0.0, 0.0, 0.026, 0.175, 0.383, 0.635),
            (0.0, 0.0, 0.038, 0.218, 0.354, 0.493, 0.704),
            (0.0, 0.013, 0.22, 0.344, 0.456, 0.584, 0.795),
            (0.0, 0.119, 0.351, 0.458, 0.577, 0.7, 0.925),
            (0.0, 0.36, 0.493, 0.595, 0.7, 0.826, 0.976),
            (0.01, 0.444, 0.558, 0.641, 0.733, 0.847, 0.951),
            (0.118, 0.443, 0.501, 0.572, 0.679, 0.861, 0.965),
        ),
    )

    def _prices(self, value, age, wallet):
        productivity = value * len(self.capacity) / self.total_population
        band = sum(productivity >= cut for cut in (.88, 1.14, 1.48, 1.9))
        stage = int(age >= .30) + int(age >= .70)
        index = min(len(self.knots)-2, sum(productivity > knot for knot in self.knots[1:-1]))
        local = max(0., min(1., (productivity-self.knots[index]) / (self.knots[index+1]-self.knots[index])))
        time_position = max(0., min(2., (age-.12)/.36))
        young = min(1, int(time_position))
        progress = time_position - young
        low, high = self.surface[young], self.surface[young+1]
        forecast = []
        for j, prior in enumerate(self.closing[stage][band]):
            early = low[index][j] + local * (low[index+1][j]-low[index][j])
            late = high[index][j] + local * (high[index+1][j]-high[index][j])
            blend = early + progress * (late - early)
            forecast.append(max(0., (prior + 0.7 * (blend-prior)) * wallet))
        return tuple(forecast)

    def _opportunity(self, catalog, funds, slots):
        # Probability that zero or exactly one more valuable site was affordable.
        none, one, utility = 1., 0., 0.
        for value, prices in catalog:
            chance = self.access * sum(p <= funds for p in prices) / len(prices)
            utility += value * chance * (none + one if slots > 1 else none)
            one = one * (1 - chance) + none * chance
            none *= 1 - chance
        return utility

    def _second_site_wait(self, catalog, funds):
        # Descending site values make the first attainable site the best one.
        # If none is attainable, its value is zero in both moments.
        remaining = 1.
        mean = second_moment = 0.
        for value, prices in catalog:
            chance = self.access * sum(price <= funds for price in prices) / len(prices)
            probability = remaining * chance
            mean += probability * value
            second_moment += probability * value * value
            remaining *= 1 - chance
        spread = sqrt(max(0., second_moment - mean * mean))
        return max(0., mean - self.second_site_risk * spread)

    def _opening_stock_cost(self, owned_site, new_site):
        # A first contract with the normal three-tick minimum delivers twice.
        offer = self.unit_cost + self.supplier_tip
        price = (self.choke + offer) / 2
        sell_fraction = max(0., 1 - price / self.choke)
        growth = max(1., 2 * price / (3 * offer))
        zone_counts = {}
        for zones in self.districts.values():
            for zone in zones:
                zone_counts[zone] = zone_counts.get(zone, 0) + 1
        typical_degree = max(1., len(self.capacity) / max(1, len(self.population)))
        known_map = len(self.districts) == len(self.capacity)
        reserve = 0
        for site in (owned_site, new_site):
            visits = 0.
            for zone in self.districts.get(site, ()):
                degree = zone_counts[zone]
                if not known_map:
                    degree = max(degree, typical_degree)
                visits += self.population[zone] / degree
            if not visits:
                visits = self.total_population / max(1, len(self.capacity))
            units = min(self.capacity[site], 1.5 * visits * sell_fraction * self.cover)
            opening_quantity = max(1, ceil(units / growth ** self.stock_cycles))
            reserve += 3 * offer * opening_quantity
        return reserve

    def _allocate(self, v, site, left, cash, high):
        start = self.rules["startingBalance"]
        age = 1 - self.remaining / len(self.capacity)
        richest = sorted(self.budgets, reverse=True)[:3]
        wallet = sum(richest) / len(richest) if richest else start
        alternatives = sorted((value for other, value in self.values.items() if other != site), reverse=True)
        if not v["map"]["data"]:
            samples = sorted(self.prior_values[:-1] + [sum(self.population.values()) / len(self.capacity) * k for k in (.85, 1.3, 1.9, 2.4)])
            alternatives = sorted((samples[min(len(samples)-1, int((i + .5) * len(samples) / max(1,self.remaining-1)))]
                                   for i in range(self.remaining-1)), reverse=True)
        value = self.values[site]
        reserve = min(.30 * cash, self.working_days * self.unit_cost * .5 * value)
        purse = max(0, int(cash - reserve))
        floor = max(high + 1, self.rules["minBid"])
        cap = min(self.rules["maxBid"], purse)
        if left == self.limit - 1:
            owned = [s["name"] for s in v["stores"] if s["owner"] == self.name]
            if len(owned) == 1 and not self.pending:
                cap = min(self.rules["maxBid"], cash - self._opening_stock_cost(owned[0], site))
        if v.get("leaderboard"):
            cap = min(cap, max(floor, max(self.budgets, default=0) + 1))
        if cap < floor:
            return 0
        # Later lots clear after more of the field has spent its cash.
        future_age = (1 + age) / 2
        future_wallet = wallet * (1 - self.depletion * (1 - age))
        price_map = {visits: self._prices(visits, future_age, future_wallet) for visits in set(alternatives)}
        catalog = [(visits, price_map[visits]) for visits in alternatives]
        after = catalog
        if left > 1 and v["map"]["data"]:
            discounted = []
            for other, visits in self.values.items():
                if other == site:
                    continue
                loss = sum(part / max(1., denominator) for z, (part, denominator) in self.parts[other].items() if z in self.parts[site])
                discounted.append((max(0., visits - 0.65 * loss), price_map[visits]))
            after = sorted(discounted, reverse=True)
        if self.limit == 2 and left == 1 and self.slots == 1 and not self.pending:
            if self.second_values:
                if v["map"]["data"]:
                    catalog = sorted(((self.second_values[other], price_map[visits])
                                      for other, visits in self.values.items() if other != site), reverse=True)
                else:
                    # Unrevealed locations have no zone data. The existing traffic prior
                    # estimates added visits; average their profit over remaining shelves.
                    shelves = [cap for other, cap in self.capacity.items()
                               if other != site and other not in self.finished]
                    if shelves:
                        catalog = [(sum(self._profit_per_tick(visits, cap) for cap in shelves)
                                    / (len(shelves) * self.profit_per_visit), prices)
                                   for visits, prices in catalog]
            wait = self._second_site_wait(catalog, purse)
        else:
            wait = self._opportunity(catalog, purse / max(1, left)**self.split, left)
        prices = self._prices(value, age, wallet)
        candidates = {floor, cap}
        candidates.update(min(cap,max(floor,round(p + .009 * start) + 1)) for p in prices)
        if self.limit == 2 and left == 1 and self.slots == 1 and not self.pending:
            value = self.second_values.get(site, value)
        best = 0.
        offer = 0
        for amount in sorted(candidates):
            chance = (sum(p < amount for p in prices) + .25 * amount / max(1,start)) / (len(prices) + .25)
            rest = self._opportunity(after, purse - amount, 1) if left > 1 else 0
            gain = chance * (value + rest - self.patience * wait - amount / self.cash_value)
            if gain > best:
                best = gain
                offer = amount
        return offer

    def fallback_bid_lead_ms(self):
        margin = self.response_ms + 4 * self.jitter_ms + 35
        return next((ms for ms in self.timers if ms >= margin), self.timers[-1])

    def on_auction(self, v):
        lots = v["auctions"]
        if tuple(a["roundId"] for a in lots) != self.batch_ids:
            self._open(v, lots)
        a = v["auction"]
        now = v["nowMs"]
        remaining = a["endsAtEpochMs"] - now
        if v.get("liveBidDue") is False:
            return None
        if v.get("liveBidDue") is None:
            deadline = self.fallback_bid_lead_ms()
            if not min(self.response_ms / 2, deadline) <= remaining <= deadline:
                return None
        if now - self.last_offer < self.rules["bidCooldownMs"]:
            return None
        for other in lots:
            rid = other["roundId"]
            if other["currentHighBid"] > self.pending.get(rid, 0):
                self.pending.pop(rid, None)
        left = self.slots - len(self.pending)
        rid = a["roundId"]
        if left <= 0 or rid in self.pending or a["currentLeader"] == self.name or (a["restricted"] and left < self.limit):
            return None
        cash = v["me"]["balance"] - sum(self.pending.values())
        site = a["storeName"]
        high = a["currentHighBid"]
        bid = self._allocate(v, site, left, cash, high)
        if bid < max(high + 1, self.rules["minBid"]):
            return None
        self.last_offer = now
        self.outbound[(rid, bid)] = (monotonic(), remaining)
        return bid

    def on_bid_result(self, roundId, amount, status):
        stamp = self.outbound.pop((roundId, amount), None)
        if stamp is not None:
            measured = max(0., 1000 * (monotonic() - stamp[0]))
            if status == 409:
                measured = max(measured, stamp[1] + self.rules.get("pollIntervalMs", 250))
            self.jitter_ms += .25 * (abs(measured - self.response_ms) - self.jitter_ms)
            self.response_ms += .25 * (measured - self.response_ms)
        if status == 200 and roundId in self.batch_ids:
            self.pending[roundId] = amount

    def on_award(self, view):
        return [quote(s["storeId"], ceil(self.choke)) for s in view["market"]["stores"]]

    def on_response(self, action, status, body):
        if status == 400 and action["type"] == "contract" and isinstance(body, dict):
            self.opening_order_error = str(body.get("error", ""))
            words = self.opening_order_error.split()
            if "duration" in words and "limit" in words:
                limits = [int(x) for x in words if x.isdecimal()]
                if limits:
                    self.max_term = max(1, min(self.max_term, limits[-1]))

    def _observe_supplier_outcomes(self, contracts, tick):
        observed = {}
        outcomes = {}
        for contract in contracts:
            status = contract["status"]
            if status == "QUEUED":
                if tick <= contract["endTick"] - contract["durationTicks"]:
                    continue
            elif status != "ACTIVE":
                continue
            contract_id = contract["contractId"]
            observed[contract_id] = status
            if self.observed_contracts.get(contract_id) == status:
                continue
            supplier = contract["supplierId"]
            quantities = outcomes.setdefault(supplier, [0, 0])
            quantities[0 if status == "ACTIVE" else 1] += contract["quantityPerTick"]
        self.observed_contracts = observed
        for supplier, (active, stalled) in outcomes.items():
            previous = self.supplier_premiums.get(supplier, 0.)
            adjustment = (stalled - .23 * active) / (stalled + active)
            self.supplier_premiums[supplier] = min(4., max(0., previous + adjustment))

    def on_tick(self, view):
        shops = view["market"]["stores"]
        if not shops:
            return
        tick = view["tick"]
        cash = view["me"]["balance"]
        suppliers = view["suppliers"]
        free = {s["id"]: s["capacityPerTick"] - s["usedCapacity"] for s in suppliers}
        demand = {s["storeId"]: [] for s in shops}
        overlap = dict.fromkeys(demand, 0.)
        for zone in view.get("zone-stats", {}).get("zones", ()):
            active = [s for s in zone["stores"] if s["ownerTeam"]]
            total = sum(s["rating"] for s in active)
            for s in active:
                key = s["storeId"]
                if key in demand and total:
                    share = s["rating"] / total
                    units = rounded(1.5 * rounded(share * zone["population"]))
                    demand[key].append(units)
                    overlap[key] += units * (1 - share)
        deliveries = {k: [0, 0] for k in demand}
        opening = tick <= 8
        unfunded = {s["storeId"] for s in shops if not s["usedShelfSpace"]} if opening else set()
        shelf_prices = {}
        if opening:
            for store in view["stores"]:
                if store["id"] in demand and store.get("pricing") is not None:
                    shelf_prices[store["id"]] = next((p["price"] for p in store["pricing"]
                        if p["productCategory"] == "PRODUCE" and p["qualityTier"] == "STANDARD"), 0)
        paid = {k: [] for k in demand}
        contracts = view["contracts"]["contracts"]
        self._observe_supplier_outcomes(contracts, tick)
        for c in contracts:
            key, sid, q = c["storeId"], c["supplierId"], c["quantityPerTick"]
            unfunded.discard(key)
            if c["status"] == "QUEUED":
                if tick > c["endTick"] - c["durationTicks"]:
                    self.failure[sid] = tick
                    yield {"type": "cancel", "contractId": c["contractId"]}
                else:
                    free[sid] -= q
                    deliveries[key][1] += q
                continue
            for i in range(2):
                if tick + i < c["endTick"]:
                    deliveries[key][i] += q
            paid[key].append((q, c["offeredPrice"] * c["durationTicks"] / max(1, c["durationTicks"] - 1)))
        weights = {s["storeId"]: max(1, sum(demand[s["storeId"]]) or self.values.get(s["storeName"], 100) * 1.5) for s in shops}
        weight_left = sum(weights.values())
        for s in sorted(shops, key=lambda shop: -weights[shop["storeId"]]):
            key = s["storeId"]
            pools = demand[key] or [rounded(weights[key])]
            volume = max(1, sum(pools))
            budget = int(cash * weights[key] / weight_left)
            weight_left -= weights[key]
            supply = []
            for src in suppliers:
                sid = src["id"]
                if free[sid] <= 0:
                    continue
                crowded = 1 - free[sid] / src["capacityPerTick"]
                premium = self.supplier_tip if crowded > .45 or src["pricePerUnit"] == self.unit_cost else 0
                premium += max(0, 3 - (tick - self.failure.get(sid, -100)) // 3)
                # Keep the existing supplier ranking and retail cost estimate.
                supply.append((src["pricePerUnit"] + premium, -free[sid], sid, src["pricePerUnit"]))
            supply.sort()
            cost = supply[0][0] if supply else self.unit_cost
            if paid[key]:
                cost = .5 * (cost + sum(q*p for q,p in paid[key]) / sum(q for q,_ in paid[key]))
            rating = s["rating"]
            competition = overlap[key] / volume
            previous = self.observed_rating.get(key)
            discount = self.markdown.get(key, .09 * competition)
            if previous:
                old_rating, prior_sales = previous
                if prior_sales:
                    target_growth = min(.012, max(0., (5 - rating) * .007))
                    discount += self.discount_rate * (target_growth - (rating - old_rating))
                    if rating >= 4.995:
                        discount -= .002
            discount = max(0., min(.23 * competition, discount))
            self.markdown[key] = discount
            price_goal = (self.choke + cost) / 2 - discount * self.choke
            optimal_units = min(s["shelfCapacity"], max(1, rounded(volume * (1 - price_goal / self.choke))))
            ready = min(s["shelfCapacity"], s["usedShelfSpace"] + deliveries[key][0])
            price = max(1, ceil(max(price_goal, self.choke * (1 - ready / volume)) - .5))
            while ready and sum(rounded(part * max(0., 1 - price / self.choke)) for part in pools) > ready:
                price += 1
            if ready:
                # A higher quote can give the same integer sales in several districts.
                demand_at_price = sum(rounded(part * max(0., 1 - price / self.choke)) for part in pools)
                while demand_at_price > 0 and price + 1 <= self.choke:
                    at_next_price = sum(rounded(part * max(0., 1 - (price + 1) / self.choke)) for part in pools)
                    if at_next_price != demand_at_price:
                        break
                    price += 1
            if not ready:
                price = ceil(self.choke)
            sale = min(ready, sum(rounded(part * max(0., 1 - price / self.choke)) for part in pools))
            self.observed_rating[key] = (rating, sale)
            sellable = ready > 0 and price < self.choke
            observed = shelf_prices.get(key)
            stuck = sellable and observed is not None and (observed == 0 or observed >= self.choke)
            if self.last_price.get(key) != price or stuck:
                status = yield quote(key, price)
                if stuck and status in (502, 503, 504):
                    # An identical price PUT is idempotent. Allow one retry.
                    status = yield quote(key, price)
                if status == 200:
                    self.last_price[key] = price
            gap = max(0, min(s["shelfCapacity"], ceil(optimal_units * self.cover)) - (ready - sale) - deliveries[key][1])
            for _, _, sid, listed_price in supply:
                if not gap:
                    break
                units = min(free[sid], gap)
                if units <= 0:
                    continue
                share = min(1., 3 * units / free[sid])
                offer = listed_price + round(self.supplier_premiums.get(sid, 0.) * share)
                runway = budget / max(1, units * offer)
                term = min(self.max_term, max(3, int(self.duration_scale * sqrt(runway))))
                quantity = min(units, budget // (term * offer))
                if quantity <= 0:
                    continue
                submitted_term, submitted_quantity = term, quantity
                self.opening_order_error = ""
                status = yield order(key, sid, quantity, term, offer)
                if key in unfunded and status == 400:
                    # Only retry a definitive rejection whose cause we can correct.
                    if term > self.max_term >= 2:
                        term = self.max_term
                        status = yield order(key, sid, quantity, term, offer)
                    elif self.opening_order_error.lower().startswith("insufficient balance"):
                        term = min(term, 3)
                        quantity = max(1, quantity // 2)
                        if term >= 2 and (term < submitted_term or quantity < submitted_quantity):
                            status = yield order(key, sid, quantity, term, offer)
                    unfunded.discard(key)
                if opening and (status in (None, 0, 429) or status >= 500):
                    # Reconcile the private contract snapshot before any further orders.
                    return
                if status == 200:
                    unfunded.discard(key)
                    debit = quantity * term * offer
                    budget -= debit
                    cash -= debit
                    gap -= quantity
                    free[sid] -= quantity
