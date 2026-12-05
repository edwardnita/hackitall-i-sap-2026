"""Petru2 values outposts by the traffic they can win and the cash needed to stock them.
When few teams can occupy the map, it waits for valuable sites and weighs customer overlap.
Stores reserve cash for deliveries and cut prices where ratings can win customers.
Suppliers earn longer contracts after short orders demonstrate access to their capacity."""
from math import ceil
from random import Random

from .common import order, quote, rounded


class Policy:
    timers = (140,)
    tick_zero = True
    shield_at_award = True

    def __init__(self, ticks=500):
        self.term_limit = 32

    def reset(self, view):
        self.name = view["me"]["teamName"]
        rng = Random(self.name)
        self.term_limit = 32
        self.settings = view["auctionSettings"]
        self.total_slots = self.settings["maxStoresPerTeam"] * len(view["teamDisplayNames"])
        self.shelves = {s["name"]: s["shelfCapacity"] for s in view["storeDetails"]}
        self.sparse = self.total_slots < .7 * len(self.shelves)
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
        largest_zones = sorted(self.pop.values(), reverse=True)[:2]
        self.unknown_target = min(largest_zones, default=0)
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
        self.jitter = {s: rng.uniform(.98, 1.02) for s in self.shelves}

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
        free_slots = self.total_slots - len(owners)
        occupancy = min(.85, max(0, free_slots - 1) / max(1, len(remaining) - 1)) if self.sparse else .85
        zone_value = {}
        for zone, members in self.members.items():
            occupied = sum(s in owners for s in members)
            mine = sum(owners.get(s) == self.name for s in members)
            potential = sum(s in remaining for s in members)
            # Allow for uncovered outposts, particularly on the map without geometry.
            rivals = occupied + occupancy * max(0, potential - 1)
            if not view["map"]["data"]:
                rivals = max(rivals, 2 * occupancy if self.sparse else 1.5)
            pool = 1.5 * self.pop.get(zone, 0) / (1 + rivals)
            adjustment = pool * mine / max(1, rivals)
            if self.sparse:
                # Entering an occupied zone can draw traffic from a rival.
                opponent = occupied - mine
                adjustment -= 0.8 * pool * opponent / max(1, rivals)
            zone_value[zone] = pool, adjustment
        self.values = {}
        for site in remaining:
            zones = self.links.get(site, ())
            if not zones:
                continue
            pool = sum(zone_value[z][0] for z in zones)
            overlap = sum(zone_value[z][1] for z in zones)
            margin = self.reservation - self.wholesale - 3
            qty = min(self.shelves[site], pool * max(0, margin) / (2 * self.reservation))
            retail = self.reservation * (1 - qty / max(1, pool))
            gain = qty * max(0, retail - self.wholesale - 3)
            self.values[site] = gain * max(.15, 1 - overlap / max(1, pool)) * self.jitter[site]
        slots = max(1, self.settings["maxStoresPerTeam"] - self.owned)
        ordered = sorted(self.values.values(), reverse=True)
        choice = max(slots - 1, len(ordered) // (12 if not self.owned else 8))
        if self.sparse:
            choice = slots - 1
        self.benchmark = ordered[min(choice, len(ordered) - 1)] if ordered else 0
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
        quality = value / max(1, self.benchmark)
        # A low standing bid makes a productive alternative worth securing.
        price_share = min(1.0, high / max(1, cash))
        cutoff = 0.68 + .35 * price_share
        if self.left <= max(5, len(self.shelves) // 4):
            cutoff *= .74
        if self.sparse and self.left > 3:
            cutoff = .985
        if self.sparse and not view["map"]["data"] and self.left > max(4, len(self.shelves) // 3):
            reach = sum(self.pop[z] for z in lot["zoneNames"])
            if reach < self.unknown_target * (1.1 if self.owned else 1.0):
                return None
        if quality < cutoff:
            return None
        premium = max(0, min(1, (quality - .85) * 2.5))
        reserve = start * (.47 - .18 * premium if not self.owned else .08)
        cap = int(min(self.settings["maxBid"], cash - reserve, value * 75))
        jump = max(.035 * start, high * .08)
        if self.sparse:
            jump = max(31, .035 * high)
            premium *= .18
        bid = min(cap, max(self.settings["minBid"], rounded(high + jump + premium * .09 * start)))
        if bid < self.settings["minBid"] or bid <= high:
            return None
        self.last_bid = now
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
