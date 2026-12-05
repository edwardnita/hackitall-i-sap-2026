"""Petru3 estimates customer traffic from the outposts rivals buy and pass.
It weighs single-zone outposts against hubs and keeps cash for a second site and deliveries.
Stock on hand and expected arrivals guide retail prices, with discounts to protect ratings.
Short supplier trials turn into longer contracts after deliveries prove reliable."""
from math import ceil

from .common import order, quote, rounded


class Policy:
    timers = (140,)
    tick_zero = True
    shield_at_award = True

    def __init__(self, ticks=500):
        self.term_limit = 32

    def reset(self, view):
        self.name = view["me"]["teamName"]
        self.term_limit = 32
        self.settings = view["auctionSettings"]
        total_slots = self.settings["maxStoresPerTeam"] * len(view["teamDisplayNames"])
        self.shelves = {s["name"]: s["shelfCapacity"] for s in view["storeDetails"]}
        self.sparse = total_slots < .7 * len(self.shelves)
        self.pop = {z["name"]: z["population"] for z in view["zones"]}
        geometry = view["map"]["data"] or {}
        self.links = {s["name"]: tuple(s["zones"]) for s in geometry.get("stores", ())}
        self.members = {}
        for site, zones in self.links.items():
            for z in zones:
                self.members.setdefault(z, set()).add(site)
        costs = [s["pricePerUnit"] for s in view["suppliers"]]
        self.wholesale = min(costs)
        capacity = sum(p["capacityPerTick"] for p in view["suppliers"])
        # Compare listed capacity with the demand pool before price elasticity.
        self.capacity = capacity
        self.spare_capacity = capacity > 1.5 * sum(self.pop.values())
        self.reservation = 3 * sum(costs) / len(costs)
        self.batch = None
        self.seen = set()
        self.site_value = {}
        self.leads = {}
        self.last_bid = -1000000
        self.misses = {}
        self.pressure = {}
        self.known_suppliers = set()
        self.prices = {}
        self.rating_windows = {}

    def _value_batch(self, view):
        lots = view["auctions"]
        owners = {s["name"]: s["owner"] for s in view["stores"] if s["owner"]}
        self.owned = sum(owner == self.name for owner in owners.values())
        remaining = self.shelves.keys() - self.seen
        for lot in lots:
            site = lot["storeName"]
            self.links[site] = tuple(lot["zoneNames"])
            for z in lot["zoneNames"]:
                self.members.setdefault(z, set()).add(site)
        # Learn which single-zone lots the field is passing. A hub tends to be
        # occupied even when several ordinary lots in the same zone go unclaimed.
        topology = bool(view["map"]["data"])
        raw = {s: sum(self.pop[z] / max(1, len(self.members[z])) for z in zs)
               for s, zs in self.links.items()}
        singles = sorted(v for s, v in raw.items() if len(self.links[s]) == 1)
        typical = singles[len(singles) // 2] if topology and singles else sum(self.pop.values()) / (3.7 * len(self.pop))
        self.typical = typical
        passed = [s for s in self.seen if len(self.links.get(s, ())) == 1]
        sold = sum(s in owners for s in passed)
        rate = (4 + sold) / (7 + len(passed))
        odds = {}
        for s in remaining:
            if len(self.links.get(s, ())) > 1:
                odds[s] = .97
            else:
                odds[s] = max(.08, min(.97, rate + 1.6 * (raw.get(s, typical) / max(1, typical) - 1)))
        self.values = {}
        for site in remaining:
            value = 0.0
            for z in self.links.get(site, ()):
                neighbors = self.members[z] - {site}
                sold = sum(n in owners for n in neighbors)
                mine = any(owners.get(n) == self.name for n in neighbors)
                if topology:
                    chances = [odds[n] for n in sorted(neighbors & remaining)]
                    # Approximate the expected market share when the remaining sites may go unsold.
                    count = 1 + sold + sum(chances)
                    share = 1 / count + sum(p * (1 - p) for p in chances) / count ** 3
                else:
                    passed = neighbors & self.seen
                    vacant = sum(n not in owners for n in passed)
                    estimate = (2.4 if passed else 3.15) - .45 * vacant
                    share = 1 / (1 + max(sold, estimate))
                value += self.pop[z] * share * (.86 if mine else 1)
            self.values[site] = value
        # Price bands are fractions of the opening balance. An early hub generally
        # draws a larger field than an ordinary site in a low-population zone.
        self.costs = {}
        early = len(remaining) > len(self.shelves) * .70
        for site in remaining:
            single = len(self.links.get(site, ())) < 2
            if single:
                ratio = raw.get(site, typical) / max(1, typical)
                if ratio < .88:
                    band = (.001, .005, .045, .18, .45)
                elif ratio < 1.10:
                    band = (.001, .035, .16, .37, .68)
                else:
                    band = (.045, .18, .4, .61, .865)
            elif early:
                band = (.56, .628, .682, .807, .941)
            else:
                band = (.20, .49, .602, .686, .865)
            self.costs[site] = band
        self.site_value.update(self.values)
        self.left = len(remaining)
        self.seen.update(a["storeName"] for a in lots)
        self.leads.clear()

    def on_auction(self, view):
        lot = view["auction"]
        batch = view["auctions"][0]["roundId"]
        if self.batch != batch:
            self.batch = batch
            self._value_batch(view)
        now = view["nowMs"]
        if now - self.last_bid < self.settings["bidCooldownMs"]:
            return None
        if lot["currentLeader"] == self.name or (lot["restricted"] and self.owned):
            return None
        for a in view["auctions"]:
            rid = a["roundId"]
            if a["currentHighBid"] > self.leads.get(rid, 0):
                self.leads.pop(rid, None)
        if self.owned + len(self.leads) >= self.settings["maxStoresPerTeam"]:
            return None
        site = lot["storeName"]
        value = self.values.get(site, 0)
        high = lot["currentHighBid"]
        if lot["endsAtEpochMs"] - now > 140:
            return None
        cash = view["me"]["balance"] - sum(self.leads.values())
        start = self.settings["startingBalance"]
        if view["map"]["data"]:
            bid = self._portfolio_bid(site, value, high, cash, start)
        else:
            bid = self._unmapped_bid(lot, value, high, cash, start)
        if bid < self.settings["minBid"] or bid <= high:
            return None
        self.last_bid = now
        return bid

    def _unmapped_bid(self, lot, value, high, cash, start):
        mean_pop = sum(self.pop.values()) / len(self.pop)
        alternative = mean_pop * (1.68 if self.left > 6 else 1.15) / 3.3
        progress = 1 - self.left / len(self.shelves)
        threshold = self.typical * 1.602 * (1 - 0.854 * progress ** 2)
        if self.owned:
            threshold *= 1.092
        quality = value / max(1, threshold, alternative)
        slots = self.settings["maxStoresPerTeam"] - self.owned
        remaining_per_slot = self.left / max(1, slots)
        urgency = min(1.0, 0.68 + (1 - 0.68) * remaining_per_slot / 11)
        quality /= urgency
        if quality < 1 and self.left > 1:
            return 0
        if len(lot["zoneNames"]) > 1:
            fraction = 0.855 if self.owned else 0.550
        else:
            fraction = 0.440 if self.owned else 0.588
        reserve = start * 0.06
        target = start * fraction * min(1.7, quality) ** 0.963
        if self.owned and (quality > 1.2 or self.left <= 3):
            target = max(target, cash - reserve)
        bid = min(int(cash - reserve), self.settings["maxBid"],
                  max(self.settings["minBid"], high + 1, rounded(target)))
        return bid

    @staticmethod
    def _continuation(samples, balance, slots):
        """Average the best traffic still affordable across five auction-price scenarios."""
        total = 0
        for choices in samples:
            best = 0.0
            for i, (cost, gain) in enumerate(choices):
                if cost > balance:
                    continue
                best = max(best, gain)
                if slots > 1:
                    for other_cost, other_gain in choices[i+1:]:
                        if cost + other_cost <= balance:
                            best = max(best, gain + other_gain)
            total += best
        return total / len(samples)

    def _portfolio_bid(self, site, value, high, cash, start):
        spendable = cash / start - 0.045
        if spendable <= 0:
            return 0
        # Estimate the traffic we could still buy after this lot. Pair a cheap
        # site with a premium site when both fit the remaining auction budget.
        future = sorted((s for s in self.values if s not in self.seen), key=lambda s: (-self.values[s], s))[:12]
        samples = []
        for draw in range(5):
            choices = []
            for i, other in enumerate(future):
                band = self.costs[other]
                which = (draw * 3 + i * 7) % 5
                cost = band[which] + .02
                choices.append((cost, self.values[other]))
            samples.append(choices)
        slots = self.settings["maxStoresPerTeam"] - self.owned
        wait = self._continuation(samples, spendable, slots)
        best_gain = 0.0
        bid = 0
        levels = self.costs[site]
        for level in levels:
            fraction = max(high / start + .0002, min(spendable, level + 0.038))
            if fraction > spendable:
                continue
            chance = sum(x < fraction for x in levels) / len(levels)
            if chance == 0:
                chance = .045 * fraction / max(.001, levels[0])
            after = self._continuation(samples, spendable - fraction, 1) if slots > 1 else 0
            gain = chance * (value + 0.91 * (after - wait) - .025 * self.typical * fraction)
            if gain > best_gain:
                best_gain = gain
                bid = min(self.settings["maxBid"], max(self.settings["minBid"], rounded(fraction * start)))
        return bid

    def on_bid_result(self, roundId, amount, status):
        if status == 200:
            self.leads[roundId] = amount

    def on_award(self, view):
        return [quote(s["storeId"], min(1000000, ceil(self.reservation))) for s in view["market"]["stores"]]

    def on_response(self, action, status, body):
        if status == 400 and action["type"] == "contract" and body:
            message = body.get("error", "")
            if "duration must not exceed" in message:
                for word in message.split():
                    if word.isdigit():
                        self.term_limit = min(self.term_limit, int(word))
                        break

    def on_tick(self, view):
        stores = view["market"]["stores"]
        if not stores:
            return
        tick = view["tick"]
        cash = view["me"]["balance"]
        if self.sparse and tick == 1:
            covered = sum(z["population"] for z in view.get("zone-stats", {}).get("zones", ())
                          if any(s["ownerTeam"] for s in z["stores"]))
            if covered:
                self.spare_capacity = self.capacity > .8 * covered
        pools = {}
        competition = {}
        for z in view.get("zone-stats", {}).get("zones", ()):
            active = [s for s in z["stores"] if s["ownerTeam"]]
            total = sum(s["rating"] for s in active)
            contested = self.sparse and any(s["ownerTeam"] != self.name for s in active)
            for s in active:
                if s["ownerTeam"] == self.name and total > 0:
                    pool = rounded(1.5 * rounded(z["population"] * s["rating"] / total))
                    if contested:
                        competition[s["storeId"]] = competition.get(s["storeId"], 0) + pool
                    pools.setdefault(s["storeId"], []).append(pool)
        suppliers = view["suppliers"]
        free = {s["id"]: s["capacityPerTick"] - s["usedCapacity"] for s in suppliers}
        supply = {s["storeId"]: [0] * self.term_limit for s in stores}
        for c in view["contracts"]["contracts"]:
            sid = c["supplierId"]
            queued = c["status"] == "QUEUED"
            if not queued:
                self.known_suppliers.add(sid)
            if queued and tick > c["endTick"] - c["durationTicks"]:
                status = yield {"type": "cancel", "contractId": c["contractId"]}
                if status == 200:
                    self.misses[sid] = tick + 1
                    self.pressure[sid] = min(9, self.pressure.get(sid, 0) + 2)
                    continue
            if queued:
                free[sid] -= c["quantityPerTick"]
            deliveries = supply[c["storeId"]]
            for i in range(int(queued), min(len(deliveries), c["endTick"] - tick)):
                deliveries[i] += c["quantityPerTick"]

        ranked = sorted(stores, key=lambda s: -self.site_value.get(s["storeName"], 0))
        for index, store in enumerate(ranked):
            funds = cash
            if self.spare_capacity and index + 1 < len(ranked):
                funds = cash * 3 // 5
            store_id = store["storeId"]
            shelf = store["shelfCapacity"]
            parts = pools.get(store_id)
            if not parts:
                parts = [rounded(1.5 * self.pop[z] / max(1, len(self.members[z])))
                         for z in self.links.get(store["storeName"], ())] or [shelf]
            pool = max(1, sum(parts))
            forecast = supply[store_id]
            stock = min(shelf, store["usedShelfSpace"] + forecast[0])
            prices = [s["pricePerUnit"] for s in suppliers if free[s["id"]] > 0]
            replacement = (min(prices) if prices else self.wholesale) + 2
            rating_discount = min(.145, max(0, (5.0 - store["rating"]) * .085 + .025))
            if self.spare_capacity:
                # A sustained rating loss in a well-supplied zone calls for a
                # local price cut and enough inventory to serve the extra traffic.
                rating = store["rating"]
                last_tick, previous, extra = self.rating_windows.get(store_id, (tick, rating, 0.0))
                if tick - last_tick >= 12:
                    slope = (rating - previous) / (tick - last_tick)
                    if slope < -.0005 and rating < 4.5:
                        extra = min(0.07, extra + min(.045, -3.2 * slope))
                    elif slope > .003 or rating >= 4.6:
                        extra = max(0, extra - .012)
                    last_tick, previous = tick, rating
                self.rating_windows[store_id] = (last_tick, previous, extra)
                rating_discount += extra
            if self.sparse and tick:
                rating_discount *= competition.get(store_id, 0) / pool
            floor_price = (self.reservation + replacement * 1.1) / 2 - rating_discount * self.reservation
            clearing = max(floor_price, self.reservation * (1 - stock / pool))
            center = max(1, min(1000000, rounded(clearing)))
            def proceeds(p):
                units = min(stock, sum(rounded(part * max(0, 1 - p / self.reservation)) for part in parts))
                return (p - replacement) * units, p
            price = max(range(max(1, center-2), min(1000000, center+2)+1), key=proceeds) if stock else min(1000000, ceil(self.reservation))
            if self.prices.get(store_id) != price:
                status = yield quote(store_id, price)
                if status == 200:
                    self.prices[store_id] = price

            carry_stock = 0
            if self.spare_capacity:
                demand = sum(rounded(part * max(0, 1 - price / self.reservation)) for part in parts)
                carry_stock = max(0, stock - demand)
            offers = []
            for s in suppliers:
                sid = s["id"]
                if free[sid] <= 0 or self.misses.get(sid, 0) > tick:
                    continue
                crowded = s["capacityPerTick"] < shelf or free[sid] < shelf // 3
                priority = self.pressure.get(sid, 0)
                if self.spare_capacity:
                    age = max(0, tick - self.misses.get(sid, -100))
                    premium = max(0, priority - age // 10)
                else:
                    premium = max(priority, 4 if crowded else 1)
                offer = s["pricePerUnit"] + premium
                offers.append((offer, -free[sid], sid))
            for offer, _, sid in sorted(offers):
                target = min(shelf, max(0, rounded(pool * ((1 - offer * 1.1 / self.reservation) / 2 + rating_discount))))
                budget = funds if self.spare_capacity else cash // len(stores)
                term = min(self.term_limit, max(3, budget // max(1, offer * target)))
                if sid not in self.known_suppliers or self.misses.get(sid, -100) > tick - 3:
                    term = min(term, 5)
                if term < 2:
                    break
                carry = carry_stock if self.spare_capacity else max(0, stock - target)
                # Replenish the first uncovered delivery instead of overlapping
                # a running contract for its entire remaining life.
                gap = max(0, target - forecast[1] - carry)
                qty = min(free[sid], funds // (offer * term), gap)
                if qty <= 0 or (qty < target * .06 and forecast[1] > 0):
                    continue
                status = yield order(store_id, sid, qty, term, offer)
                if status == 200:
                    cash -= qty * term * offer
                    funds -= qty * term * offer
                    free[sid] -= qty
                    for i in range(1, term):
                        forecast[i] += qty
