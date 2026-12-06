"""Estimate each outpost's added retail profit from traffic, shelf space and supplier costs.
Practice-market price distributions estimate the cost of buying now or waiting.
Discounts respond to rating changes, while scarce inventory raises the clearing price.
Staggered deliveries reserve working cash and favor reliable, inexpensive suppliers.
From lot 7 the bid stops just above what the rivals still in the room have been seen to pay."""
from math import ceil, sqrt
from time import monotonic
from .common import order, quote, rounded


class Policy:
    access = 0.48
    split = 0.82
    depletion = 0.22
    patience = 0.95
    cash_value = 3000
    timers = (220, 480, 950, 1800)
    shield_at_award = True
    tick_zero = True
    working_days = 0.7
    discount_rate = 0.65
    cover = 1.02
    duration_scale = 5.0
    supplier_tip = 1
    # Rival bid model: closed lots before it is used, margin over the expected rival ceiling,
    # a first bid this close to the end counts as late, quantile of the room's prices for silent rivals.
    read_after = 6
    read_margin = .10
    late_ms = 1500
    silent_quantile = .5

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
        self.failure = {}
        self.supply_premium = {}
        self.max_term = 50
        self.reach = {}
        self.timing = {}
        self.clearing = []
        self.watch = {}
        self.closed_lots = 0
        self.last_wallets = {}
        self.rival_cash = {}
        self.saved = 0

    def _open(self, v, lots):
        owners = {s["name"]: s["owner"] for s in v["stores"] if s["owner"]}
        wallets = {t["teamName"]: t["balance"] for t in v.get("leaderboard", ())}
        self._learn(owners, wallets)
        self.finished.update(self.last_sites)
        self.last_sites = tuple(a["storeName"] for a in lots)
        self.batch_ids = tuple(a["roundId"] for a in lots)
        self.pending.clear()
        counts = {}
        for team in owners.values():
            counts[team] = 1 + counts.get(team, 0)
        self.slots = self.limit - counts.get(self.name, 0)
        start = self.rules["startingBalance"]
        rivals = (set(v.get("teamDisplayNames") or ()) | set(wallets) | set(owners.values())) - {self.name}
        self.rival_cash = {team: wallets.get(team, start) for team in rivals if counts.get(team, 0) < self.limit}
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
        # Estimate each site's share of supplier capacity once per auction lot.
        expected_sites = max(1., len(owners) + occupancy * unseen)
        self.supply_curve = sorted(
            (supplier["pricePerUnit"] + self.supplier_tip,
             1.5 * supplier["capacityPerTick"] / expected_sites)
            for supplier in v["suppliers"]
        )
        # A site's share of zone population predicts whether it attracts a bidder.
        # Apply this estimate only to unauctioned rivals visible on the map.
        expected_rivals = {}
        occupancy_by_site = {}
        if v["map"]["data"]:
            typical = self.total_population / len(self.capacity)
            for other, districts in self.districts.items():
                share = sum(self.population[z] / len(peers[z]) for z in districts)
                occupancy_by_site[other] = max(.20, min(.98, .20 + 1.65 * (share / typical - .50)))
            for z, sites in peers.items():
                expected_rivals[z] = sum(occupancy_by_site[s] for s in sites if s not in self.finished)
        appeal_for_profit = 1.7
        self.profits = {}
        self.values = {}
        self.parts = {}
        for site, zs in self.districts.items():
            if site in self.finished:
                continue
            value = 0.
            profit_visits = contested_visits = 0.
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
                # Compare our combined share before and after buying this site.
                profit_crowd = crowd
                if z in expected_rivals:
                    profit_crowd = busy - mine + max(0., expected_rivals[z] - occupancy_by_site[site])
                before = mine * appeal_for_profit + profit_crowd
                after = before + appeal_for_profit
                previous_share = mine * appeal_for_profit / max(.001, before)
                share_gain = (1 - previous_share) * appeal_for_profit / after
                visits = self.population[z] * share_gain * (1 + .7 * variance / after**2)
                profit_visits += visits
                contested_visits += visits * profit_crowd / after
            competition = contested_visits / max(1., profit_visits)
            self.profits[site] = self._retail_value(profit_visits, self.capacity[site], competition)
            self.values[site] = min(value, 2.5 * self.capacity[site])
        if len(lots) == 1:
            self.prior_values.append(self.values[lots[0]["storeName"]])
        self.remaining = unseen

    def _customers(self, site):
        return sum(self.population.get(z, 0) for z in self.districts.get(site, ()))

    def _learn(self, owners, wallets):
        # Each closed lot: every rival's highest bid and the lot's customers, whether its first bid came late and whether it
        # raised. The winner's price is its exact cash drop; a winner never seen leading bid after our last look.
        for site in self.last_sites:
            seen = self.watch.pop(site, {})
            winner = owners.get(site)
            if winner and winner != self.name and winner in wallets and winner in self.last_wallets:
                entry = seen.setdefault(winner, [0, 0, 0])
                paid = self.last_wallets[winner] - wallets[winner]
                if paid > entry[0]:
                    entry[2] |= entry[0] > 0
                    entry[0] = paid
            size = self._customers(site)
            self.closed_lots += 1
            if not size:
                continue
            for team, (amount, first, raised) in seen.items():
                if amount <= 0:
                    continue
                self.reach.setdefault(team, []).append((amount, size))
                counts = self.timing.setdefault(team, [0, 0, 0])
                counts[first > self.late_ms] += 1
                counts[2] += raised
                if team == winner:
                    self.clearing.append(amount)
        self.last_wallets = wallets

    def _shade(self, site, high, bid):
        # Stop just above the highest bid a rival with a free slot and the cash is expected to reach here.
        # A one-shot bidder already on this lot stays at its bid; an early bidder not on it by now stays out;
        # a bid seen on a smaller lot scales up with customers; silent rivals get the room's median price.
        size = self._customers(site)
        if self.closed_lots < self.read_after or not self.clearing or not size:
            return bid
        prices = sorted(self.clearing)
        silent = prices[min(len(prices) - 1, int(self.silent_quantile * len(prices)))]
        seen = self.watch.get(site, {})
        ceiling = high
        for team, money in self.rival_cash.items():
            history = self.reach.get(team)
            if not history:
                expected = silent
            else:
                late, early, raised = self.timing[team]
                expected = max(amount * max(1., size / customers) for amount, customers in history)
                if team in seen:
                    expected = seen[team][0] if not raised and late + early >= 2 else max(expected, seen[team][0])
                elif not late and early >= 2:
                    continue
            ceiling = max(ceiling, min(money, expected))
        target = max(high + 1, self.rules["minBid"], ceil(ceiling * (1 + self.read_margin)) + 1)
        return min(bid, target)

    def _retail_value(self, visits, shelf, competition):
        """Expected margin per tick, scaled to the units used by the auction budget model."""
        pool = 1.5 * visits
        if pool <= 0 or self.choke <= 0:
            return 0.
        markup_discount = 0.09 * competition * self.choke
        units = expense = best = 0.
        for cost, capacity in self.supply_curve:
            ceiling = min(shelf, units + capacity)
            target = pool * ((self.choke - cost) / 2 + markup_discount) / self.choke
            quantity = min(ceiling, max(units, target))
            price = self.choke * (1 - quantity / pool)
            best = max(best, quantity * price - expense - (quantity - units) * cost)
            if target <= ceiling or ceiling >= shelf:
                break
            expense += (ceiling - units) * cost
            units = ceiling
        reference_margin = 1.5 * (self.choke - self.unit_cost)**2 / (4 * self.choke)
        return best / max(1., reference_margin)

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
        if v.get("leaderboard"):
            cap = min(cap, max(floor, max(self.budgets, default=0) + 1))
        if cap < floor:
            return 0
        # Later lots clear after more of the field has spent its cash.
        future_age = (1 + age) / 2
        future_wallet = wallet * (1 - self.depletion * (1 - age))
        price_map = {visits: self._prices(visits, future_age, future_wallet) for visits in set(alternatives)}
        if v["map"]["data"]:
            catalog = sorted(((self.profits[other], price_map[visits]) for other, visits in self.values.items()
                              if other != site), reverse=True)
        else:
            typical_shelf = sum(self.capacity.values()) / len(self.capacity)
            catalog = [(self._retail_value(visits, typical_shelf, .5), price_map[visits]) for visits in alternatives]
        after = catalog
        if left > 1 and v["map"]["data"]:
            discounted = []
            for other, visits in self.values.items():
                if other == site:
                    continue
                loss = sum(part / max(1., denominator) for z, (part, denominator) in self.parts[other].items() if z in self.parts[site])
                retained = max(0., 1 - .65 * loss / max(1., visits))
                discounted.append((self.profits[other] * retained, price_map[visits]))
            after = sorted(discounted, reverse=True)
        wait = self._opportunity(catalog, purse / max(1, left)**self.split, left)
        prices = self._prices(value, age, wallet)
        candidates = {floor, cap}
        candidates.update(min(cap,max(floor,round(p + .009 * start) + 1)) for p in prices)
        best = 0.
        offer = 0
        for amount in sorted(candidates):
            chance = (sum(p < amount for p in prices) + .25 * amount / max(1,start)) / (len(prices) + .25)
            rest = self._opportunity(after, purse - amount, 1) if left > 1 else 0
            gain = chance * (self.profits[site] + rest - self.patience * wait - amount / self.cash_value)
            if gain > best:
                best = gain
                offer = amount
        return offer

    def on_auction(self, v):
        lots = v["auctions"]
        if tuple(a["roundId"] for a in lots) != self.batch_ids:
            self._open(v, lots)
        a = v["auction"]
        now = v["nowMs"]
        for lot in lots:
            leader = lot["currentLeader"]
            if leader and leader != self.name:
                entry = self.watch.setdefault(lot["storeName"], {}).setdefault(leader, [0, lot["endsAtEpochMs"] - now, 0])
                if lot["currentHighBid"] > entry[0]:
                    entry[2] |= entry[0] > 0
                    entry[0] = lot["currentHighBid"]
        margin = self.response_ms + 4 * self.jitter_ms + 35
        deadline = next((ms for ms in self.timers if ms >= margin), self.timers[-1])
        remaining = a["endsAtEpochMs"] - now
        if not min(self.response_ms / 2, deadline) <= remaining <= deadline or now - self.last_offer < self.rules["bidCooldownMs"]:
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
        shaded = self._shade(site, high, bid)
        self.saved += bid - shaded
        bid = shaded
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
        if status == 400 and action["type"] == "contract" and body:
            words = body.get("error", "").split()
            if "duration" in words and "limit" in words:
                limits = [int(x) for x in words if x.isdecimal()]
                if limits:
                    self.max_term = max(1, min(self.max_term, limits[-1]))

    def _supplier_offer(self, sid, listed_price, units, available):
        return listed_price + round(self.supply_premium.get(sid, 0.) * min(1., 3 * units / available))

    def _supplier_rank(self, candidate, gap):
        _, negative_free, sid, listed = candidate
        capacity = -negative_free
        pressure = self.supply_premium.get(sid, 0.)
        expected = self._supplier_offer(sid, listed, min(gap, capacity), capacity)
        rank = expected + pressure
        return rank, negative_free, sid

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
        expiring = dict.fromkeys(demand, 0)
        paid = {k: [] for k in demand}
        queue_results = {}
        for c in view["contracts"]["contracts"]:
            key, sid, q = c["storeId"], c["supplierId"], c["quantityPerTick"]
            if c["status"] == "QUEUED":
                # Give a stalled order a chance to activate while a delivery is still possible.
                waited = tick - (c["endTick"] - c["durationTicks"])
                if waited >= 2 or tick + 1 >= c["endTick"]:
                    self.failure[sid] = tick
                    queue_results.setdefault(sid, [0, 0])[1] += q
                    yield {"type": "cancel", "contractId": c["contractId"]}
                else:
                    free[sid] -= q
                    deliveries[key][1] += q
                continue
            if tick + 1 < c["endTick"] <= tick + 4:
                expiring[key] += q
            if c["startTick"] == tick:
                queue_results.setdefault(sid, [0, 0])[0] += q
            for i in range(2):
                if tick + i < c["endTick"]:
                    deliveries[key][i] += q
            paid[key].append((q, c["offeredPrice"] * c["durationTicks"] / max(1, c["durationTicks"] - 1)))
        for sid, (accepted, missed) in queue_results.items():
            previous = self.supply_premium.get(sid, 0.)
            adjustment = (1.0 * missed - 0.23 * accepted) / (missed + accepted)
            self.supply_premium[sid] = min(4., max(0., previous + adjustment))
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
            price = ceil(self.choke)
            if ready:
                floor_price = max(1, int(self.choke * (1 - ready / volume)) - 1)
                center = max(floor_price, round(price_goal))
                # This marginal cost preserves the rating-adjusted target on a smooth demand curve.
                marginal_cost = 2 * price_goal - self.choke
                lowest = max(floor_price, center - 4)
                highest = min(price, center + 4)
                best = None
                for offer_price in range(lowest, highest + 1):
                    units = sum(rounded(part * max(0., 1 - offer_price / self.choke)) for part in pools)
                    if units > ready:
                        continue
                    profit = units * (offer_price - marginal_cost)
                    # A cheaper quote can build customer share while the rating is below its cap.
                    profit -= 4 * (offer_price - price_goal) * competition * max(0., 5 - rating) * volume / self.choke
                    score = (profit, -abs(offer_price - price_goal), offer_price)
                    if best is None or score > best:
                        best = score
                        price = offer_price
            sale = min(ready, sum(rounded(part * max(0., 1 - price / self.choke)) for part in pools))
            self.observed_rating[key] = (rating, sale)
            if self.last_price.get(key) != price:
                if (yield quote(key, price)) == 200:
                    self.last_price[key] = price
            # Build stock before active supply expires.
            target = ceil(optimal_units * self.cover + 0.5 * expiring[key])
            gap = max(0, min(s["shelfCapacity"], target) - (ready - sale) - deliveries[key][1])
            if gap and len(supply) > 1:
                supply.sort(key=lambda candidate: self._supplier_rank(candidate, gap))
            for _, _, sid, listed_price in supply:
                if not gap:
                    break
                units = min(free[sid], gap)
                if units <= 0:
                    continue
                offer = self._supplier_offer(sid, listed_price, units, free[sid])
                runway = budget / max(1, units * offer)
                # Commit longer to inexpensive supply while cash is scarce.
                length_factor = max(.6, 2.0 / (1 + (offer - self.unit_cost) / 5))
                term = min(self.max_term, max(3, int(self.duration_scale * length_factor * sqrt(runway))))
                # Short contracts lose a delivery tick, so thinner margins need a longer term.
                break_even_term = ceil(offer / max(1., price_goal - offer)) + 1
                term = min(term, max(break_even_term + 2, int(2 * runway)))
                quantity = min(units, budget // (term * offer))
                if quantity <= 0:
                    continue
                if (yield order(key, sid, quantity, term, offer)) == 200:
                    debit = quantity * term * offer
                    budget -= debit
                    cash -= debit
                    gap -= quantity
                    free[sid] -= quantity
