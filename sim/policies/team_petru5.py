"""Petru5 bids for outposts with the most traffic relative to those still available.
It estimates the closing price, reserves opening cash, and times bids from recent replies.
Retail quotes weigh profit on the next sale against the customer share earned by ratings.
Orders cover forecast shortages and keep contracts short while working cash is scarce."""
from math import ceil
from time import monotonic

from .common import order, quote, rounded


class Policy:
    timers = (1800, 1050, 650, 360, 165)
    tick_zero = True
    shield_at_award = True

    def __init__(self, ticks=500):
        self.term_limit = 48

    def reset(self, view):
        self.name = view["me"]["teamName"]
        self.term_limit = 48
        self.settings = view["auctionSettings"]
        self.store_slots = self.settings["maxStoresPerTeam"] * len(view["teamDisplayNames"])
        self.shelves = {s["name"]: s["shelfCapacity"] for s in view["storeDetails"]}
        self.sparse = self.store_slots < .7 * len(self.shelves)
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
        self.attempts = {}
        self.round_trips = []
        self.deadline = 360
        self.sent_at = {}
        self.last_bid = -1000000
        self.misses = {}
        self.pressure = {}
        self.known_suppliers = set()
        self.prices = {}
        self.rating_windows = {}

    @staticmethod
    def _expected_share(occupied, probabilities):
        """Expected equal-rating share after the remaining sites have gone to auction."""
        counts = [1.0]
        for sale_probability in probabilities:
            counts = [unsold * (1 - sale_probability) + sold * sale_probability
                      for unsold, sold in zip(counts + [0.0], [0.0] + counts)]
        return sum(chance / (1 + occupied + extra) for extra, chance in enumerate(counts))

    def _value_batch(self, view):
        lots = view["auctions"]
        owners = {s["name"]: s["owner"] for s in view["stores"] if s["owner"]}
        self.owner_counts = {}
        for owner in owners.values():
            self.owner_counts[owner] = self.owner_counts.get(owner, 0) + 1
        self.owned = self.owner_counts.get(self.name, 0)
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
        passed = {s for s in self.seen if len(self.links.get(s, ())) == 1}
        sold = sum(s in owners for s in passed)
        # Infer likely occupancy from available slots and observed single-zone awards.
        hubs = sum(len(zs) > 1 for zs in self.links.values()) if topology else round(.2 * len(self.shelves))
        initial_rate = max(.15, min(.94, (.85 * self.store_slots - .97 * hubs) / max(1, len(self.shelves) - hubs)))
        rate = (9 * initial_rate + sold) / (9 + len(passed))
        odds = {}
        for s in remaining:
            if len(self.links.get(s, ())) > 1:
                odds[s] = .97
            else:
                site_rate = rate
                for z in self.links.get(s, ()):
                    local = self.members[z].intersection(passed)
                    site_rate = (3 * rate + sum(k in owners for k in local)) / (3 + len(local))
                odds[s] = max(.08, min(.97, site_rate + 1.6 * (raw.get(s, typical) / max(1, typical) - 1)))
        self.values = {}
        for site in remaining:
            value = 0.0
            for z in self.links.get(site, ()):
                neighbors = self.members[z] - {site}
                sold = sum(n in owners for n in neighbors)
                mine = any(owners.get(n) == self.name for n in neighbors)
                if topology:
                    probabilities = (odds[n] for n in sorted(neighbors & remaining))
                    share = self._expected_share(sold, probabilities)
                else:
                    passed_neighbors = neighbors & self.seen
                    mean_degree = 1.2 * len(self.shelves) / len(self.pop)
                    unseen = max(0, mean_degree * 1.03 - 1 - len(passed_neighbors))
                    relative_pop = self.pop[z] * len(self.pop) / sum(self.pop.values())
                    occupied_rate = max(.25, min(.96, rate + .70 * (relative_pop - 1)))
                    occupied_rate = (3 * occupied_rate + sold) / (3 + len(passed_neighbors))
                    count = 1 + sold + unseen * occupied_rate
                    share = 1 / count + unseen * occupied_rate * (1 - occupied_rate) / count ** 3
                value += self.pop[z] * share * (.78 if mine else 1 + 0.18 * sold / max(1, len(neighbors)))
            self.values[site] = value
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
            self.attempts.clear()
        now = view["nowMs"]
        remaining = lot["endsAtEpochMs"] - now
        high = lot["currentHighBid"]
        rid = lot["roundId"]
        if remaining <= 0 or remaining > self.deadline:
            return None
        if remaining < self.deadline // 2:
            return None
        if now - self.last_bid < self.settings["bidCooldownMs"]:
            return None
        for a in view["auctions"]:
            if a["currentHighBid"] > self.leads.get(a["roundId"], 0):
                self.leads.pop(a["roundId"], None)
        if rid in self.leads or lot["currentLeader"] == self.name or (lot["restricted"] and self.owned):
            return None
        if self.owned + len(self.leads) >= self.settings["maxStoresPerTeam"]:
            return None
        site = lot["storeName"]
        value = self.values.get(site, 0)
        cash = view["me"]["balance"] - sum(self.leads.values())
        start = self.settings["startingBalance"]
        if view["map"]["data"]:
            future = sorted(self.values[s] for s in self.values if s not in self.seen)
            percentile = .87 if self.owned else .90
            cutoff = future[int(percentile * (len(future) - 1))] if future else self.typical
            quality = value / max(1, cutoff, self.typical * .90)
            if quality >= 1:
                share = 1.0 if self.owned else .72
            elif quality >= .94 or self.left <= 3:
                share = .33 if self.owned else .15
            else:
                return None
            if high >= start * share:
                return None
            bid = max(high + 1, rounded(start * share))
            if view.get("leaderboard"):
                best_future = future[-1] if future else value
                forecast = self._closing_band(
                    value / max(1, self.typical), value / max(1, best_future),
                    sum(v > value for v in future) / max(1, len(future)))
                expected_bid = max(high + 1, rounded(start * (forecast + .02)))
                if expected_bid < bid:
                    bid = max(expected_bid, round(bid * .35))
                elif quality >= 1 and not self.owned:
                    bid = min(expected_bid, bid + rounded(start * .04))
        else:
            bid = self._unmapped_bid(lot, value, high, cash, start)
            if bid:
                cap = cash if self.owned else rounded(start * .72)
                bid = min(bid + rounded(start * .017), cap)
        if bid and view.get("leaderboard"):
            # A team with no ownership slots left cannot raise the price.
            limit = 1 if lot["restricted"] else self.settings["maxStoresPerTeam"]
            richest = max((r["balance"] for r in view["leaderboard"] if r["teamName"] != self.name
                           and self.owner_counts.get(r["teamName"], 0) < limit), default=0)
            bid = min(bid, max(self.settings["minBid"], high + 1, richest + 1))
        reserve = int(start * 0.07)
        bid = min(bid, self.settings["maxBid"], cash - reserve)
        minimum = max(self.settings["minBid"], high + 1, self.attempts.get(rid, 0) + 1)
        if bid < minimum:
            return None
        self.attempts[rid] = bid
        self.last_bid = now
        self.sent_at[rid] = (monotonic(), remaining)
        return bid

    @staticmethod
    def _closing_band(relative_traffic, best_ratio, better_share):
        """Estimate a closing price as a fraction of opening cash from auction traffic ranks."""
        if best_ratio <= 0.85:
            if best_ratio <= 0.35:
                if better_share <= 0.6:
                    return 0.035
                return 0.0
            if best_ratio <= 0.55:
                return 0.069
            return 0.218
        if relative_traffic <= 2.5:
            return 0.718
        if best_ratio <= 0.95:
            return 0.845
        return 0.903

    def _unmapped_bid(self, lot, value, high, cash, start):
        mean_pop = sum(self.pop.values()) / len(self.pop)
        alternative = mean_pop * (1.814 if self.left > 6 else 1.15) / 3.3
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
        reserve = start * 0.07
        target = start * fraction * 1.1 * min(1.7, quality) ** 0.963
        if self.owned and (quality > 1.2 or self.left <= 3):
            target = max(target, cash - reserve)
        bid = min(int(cash - reserve), self.settings["maxBid"],
                  max(self.settings["minBid"], high + 1, rounded(target)))
        return bid

    def on_bid_result(self, roundId, amount, status):
        sent = self.sent_at.pop(roundId, None)
        if sent is None:
            return
        sent_time, time_left = sent
        elapsed = max(0, 1000 * (monotonic() - sent_time))
        if status == 409:
            elapsed = max(elapsed, time_left + 1)
        self.round_trips.append(elapsed)
        del self.round_trips[:-8]
        target = max(self.round_trips) + 60
        self.deadline = next((ms for ms in reversed(self.timers) if ms >= target), self.timers[0])
        if status == 200 and roundId in self.attempts:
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
            contested = any(s["ownerTeam"] != self.name for s in active)
            for s in active:
                if s["ownerTeam"] == self.name and total > 0:
                    pool = rounded(1.5 * rounded(z["population"] * s["rating"] / total))
                    if contested:
                        competition[s["storeId"]] = competition.get(s["storeId"], 0) + pool * (1 - s["rating"] / total)
                    pools.setdefault(s["storeId"], []).append(pool)
        suppliers = view["suppliers"]
        free = {s["id"]: s["capacityPerTick"] - s["usedCapacity"] for s in suppliers}
        supply = {s["storeId"]: [0] * self.term_limit for s in stores}
        unit_costs = {}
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
            if not queued:
                unit_costs.setdefault(c["storeId"], []).append((c["quantityPerTick"],
                    c["offeredPrice"] * c["durationTicks"] / max(1, c["durationTicks"] - 1)))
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
            prices = [s["pricePerUnit"] for s in suppliers if free[s["id"]] >= max(1, pool // 30)]
            replacement = (min(prices) if prices else self.wholesale) + 1
            contracts = unit_costs.get(store_id, ())
            if contracts:
                paid = sum(q * p for q, p in contracts) / sum(q for q, _ in contracts)
                replacement += 0.55 * (paid - replacement)
            # Estimate the zone-average selling price from our last fulfilled sale
            # and the public rating change. Capped ratings give only a bound.
            rating = store["rating"]
            market, old_rating, old_price, fulfilled = self.rating_windows.get(
                store_id, (self.reservation * .62, rating, self.reservation, False))
            if fulfilled and rating >= 5 and old_rating >= 4.99:
                market = max(market, old_price / 1.08)
            if fulfilled and .5 < rating < 5:
                price_delta = rating - old_rating - .004
                implied = old_price / max(.55, min(1.55, 1 - price_delta / .05))
                market += .22 * (max(self.wholesale, min(self.reservation, implied)) - market)
            cost = replacement * 1.04
            margin_price = (self.reservation + cost) / 2
            optimal_margin = (margin_price - cost) * (1 - margin_price / self.reservation)
            # A higher rating draws extra customers only in zones shared with another store.
            rating_value = 125 * optimal_margin * competition.get(store_id, 0) / max(1.0, rating)
            target_price = margin_price - min(.19 * self.reservation,
                rating_value * .025 * self.reservation / (pool * max(1, market)))
            if rating >= 4.9:
                target_price = max(target_price, min(margin_price, market * 1.075))
            target_price = margin_price + 0.85 * (target_price - margin_price)
            rating_discount = max(0, (margin_price - target_price) / self.reservation)
            clearing = max(target_price, self.reservation * (1 - stock / pool))
            center = max(1, min(1000000, rounded(clearing)))
            def proceeds(p):
                desired = sum(rounded(part * max(0, 1 - p / self.reservation)) for part in parts)
                units = min(stock, desired)
                delta = (units / max(1, desired) - .8) if desired else 0
                change = delta * (.02 if delta >= 0 else .05)
                if units and competition.get(store_id, 0):
                    change += .05 * (market - p) / max(1, market)
                gain = min(5 - rating, max(.5 - rating, change))
                return (p - replacement) * units + rating_value * gain, p
            price = max(range(max(1, center-2), min(1000000, center+2)+1), key=proceeds) if stock else min(1000000, ceil(self.reservation))
            wanted = sum(rounded(part * max(0, 1 - price / self.reservation)) for part in parts)
            self.rating_windows[store_id] = (market, rating, price, 0 < wanted <= stock)
            if self.prices.get(store_id) != price:
                status = yield quote(store_id, price)
                if status == 200:
                    self.prices[store_id] = price

            carry_stock = 0
            if self.spare_capacity:
                carry_stock = max(0, stock - wanted)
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
                if s["pricePerUnit"] <= self.wholesale + 2:
                    premium = max(premium, 1)
                offer = s["pricePerUnit"] + premium
                offers.append((offer, -free[sid], sid))
            for offer, _, sid in sorted(offers):
                target = min(shelf, max(0, rounded(pool * ((1 - offer * 1.1 / self.reservation) / 2 + rating_discount))))
                budget = funds if self.spare_capacity else cash // len(stores)
                term = min(self.term_limit, max(3, budget // max(1, offer * target)))
                # Keep funds available while the opening stock is growing.
                if funds < 12 * offer * target:
                    term = min(term, max(3, (term + 1) // 2))
                if sid not in self.known_suppliers or self.misses.get(sid, -100) > tick - 3:
                    term = min(term, 8)
                if term < 2:
                    break
                carry = carry_stock if self.spare_capacity else max(0, stock - target)
                # Replenish the first uncovered delivery instead of overlapping
                # a running contract for its entire remaining life.
                gap = max(0, min(shelf, target + target // 12) - forecast[1] - carry)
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
