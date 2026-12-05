"""High-variance auction strategy takes calculated risks on top-ranked sites.
It varies its bid ceiling and jumps more aggressively when rivals contest a lot.
A cash floor remains for contracts, while its proven demand and trading planner
keeps the supply side disciplined after an unusually expensive win."""

from math import ceil
from random import Random

from .common import order, quote, rounded


class Policy:
    timers = (2400, 1700, 1000, 550, 180)
    tick_zero = True

    def __init__(self, ticks=None):
        self.ticks = ticks

    def reset(self, view):
        self.team = view["me"]["teamName"]
        self.gamble_rng = Random(self.team)
        self.bid_at = -10**12
        self.seen = set()
        self.auction_ranks = {}
        self.prices = {}
        self.missed = {}
        self.duration_cap = max(1, (self.ticks or 500) // 10)
        self.population = {zone["name"]: zone["population"] for zone in view["zones"]}
        self.shelves = {store["name"]: store["shelfCapacity"] for store in view["storeDetails"]}
        self.gamble_factor = {name: self.gamble_rng.uniform(1.05, 1.45) for name in sorted(self.shelves)}
        self.risk_jump = {name: self.gamble_rng.uniform(0.22, 0.60) for name in sorted(self.shelves)}
        geometry = view["map"].get("data") or {}
        self.zones = {store["name"]: tuple(store["zones"]) for store in geometry.get("stores", ())}
        self.members = {}
        for store, zones in self.zones.items():
            for zone in zones:
                self.members.setdefault(zone, set()).add(store)
        self.prior_demand = 1.5 * sum(self.population.values()) / max(1, len(self.shelves))
        suppliers = view["suppliers"]
        listed = [supplier["pricePerUnit"] for supplier in suppliers]
        self.cheapest = min(listed, default=1)
        self.reservation = 3 * sum(listed) / len(listed) if listed else 3.0
        self.highest_price = min(1_000_000, ceil(self.reservation) - 1)

    def _value(self, name, owned, sold, open_names, occupancy):
        zones = self.zones.get(name, ())
        if zones:
            demand = 0.0
            for zone in zones:
                neighbors = self.members[zone] - {name}
                committed = len(neighbors & sold)
                pending = len(neighbors & open_names)
                share = 1.5 * self.population.get(zone, 0) / (1 + 0.85 * committed + occupancy * pending)
                if neighbors.intersection(owned):
                    share *= 0.66
                demand += share
        else:
            demand = self.prior_demand
        shelf = self.shelves.get(name, 0)
        # A small shelf can still realize a high margin on its last unit.
        width = max(0.0, 1 - self.cheapest / self.reservation)
        units = min(shelf, 0.5 * width * demand)
        return units * max(0.0, self.reservation * (1 - units / max(1, demand)) - self.cheapest)

    def on_auction(self, view):
        lot = view["auction"]
        name = lot["storeName"]
        if name not in self.zones:
            for zone in lot["zoneNames"]:
                self.members.setdefault(zone, set()).add(name)
            self.zones[name] = tuple(lot["zoneNames"])
        self.seen.add(name)
        if lot["currentLeader"] == self.team:
            return
        now = view["nowMs"]
        settings = view["auctionSettings"]
        left = lot["endsAtEpochMs"] - now
        if not 0 < left <= self.timers[0] or now - self.bid_at < settings["bidCooldownMs"]:
            return
        sold = {store["name"] for store in view["stores"] if store["owner"]}
        owned = tuple(store["name"] for store in view["stores"] if store["owner"] == self.team)
        other_lots = [
            item for item in view["auctions"]
            if item["roundId"] != lot["roundId"] and item["currentLeader"] == self.team
        ]
        slots = settings["maxStoresPerTeam"] - len(owned) - len(other_lots)
        if slots <= 0:
            return
        key = name, owned
        progress = len(self.seen) / max(1, len(self.shelves))
        if key not in self.auction_ranks:
            open_names = (self.shelves.keys() - self.seen) | {item["storeName"] for item in view["auctions"]}
            occupancy = min(0.9, (len(sold) + 8) / (len(self.seen) + 10))
            value = self._value(name, owned, sold, open_names, occupancy)
            unseen = [self._value(other, owned, sold, open_names, occupancy) for other in open_names if other != name]
            superior = sum(other > value * 1.015 for other in unseen)
            self.auction_ranks[key] = value, superior, len(unseen) + 1
        value, superior, remaining = self.auction_ranks[key]
        preference = 0.16 + 0.40 * progress + 0.20 * progress**2 + (0.08 if not owned else 0)
        if superior > max(slots - 1, remaining * preference) and remaining > slots + 3:
            return
        # Vary when equally placed houses enter without requiring a random seed.
        entry = self.timers[sum(ord(char) for char in self.team + name) % len(self.timers)]
        if left > entry and remaining > slots + 2:
            return
        cash = view["me"]["balance"] - sum(item["currentHighBid"] for item in other_lots)
        initial = settings["startingBalance"]
        high = lot["currentHighBid"]
        operating_cash = min(initial * 0.30, max(initial * 0.16, self.cheapest * lot["shelfCapacity"] * 2))
        risk_value = (value * min(90, 0.28 * (self.ticks or 500))
                      + initial * (0.012 + 0.08 * progress**4)) * self.gamble_factor.get(name, 1.2)
        cap = min(max(0, cash - operating_cash), settings["maxBid"], risk_value)
        if cap < settings["minBid"]:
            return
        floor_bid = max(settings["minBid"], high + max(1, high // 40))
        jump = self.risk_jump.get(name, 0.4)
        if high <= 0:
            bid = max(settings["minBid"], int(cap * jump))
        else:
            surge = max(1, int((cap - high) * jump))
            if left <= 1000 and superior < slots:
                surge = max(surge, min(5000, int(value * 0.22)))
            bid = max(floor_bid, high + surge)
        bid = min(cap, bid)
        if settings["minBid"] <= bid <= cap and bid > high:
            self.bid_at = now
            return int(bid)

    def _demand(self, view, markets):
        demand = {store["storeId"]: [] for store in markets}
        pressure = dict.fromkeys(demand, 0.0)
        stats = view.get("zone-stats")
        if stats:
            for zone in stats["zones"]:
                eligible = [store for store in zone["stores"] if store["ownerTeam"]]
                total = sum(store["rating"] for store in eligible)
                if total:
                    rival_rating = sum(
                        max(0.0, store["rating"] - 0.8)
                        for store in eligible if store["ownerTeam"] != self.team
                    )
                    for store in eligible:
                        sid = store["storeId"]
                        if sid in demand:
                            maximum = rounded(1.5 * rounded(zone["population"] * store["rating"] / total))
                            demand[sid].append(maximum)
                            pressure[sid] += maximum * rival_rating / total
        else:
            owners = [store for store in view["stores"] if store["owner"]]
            for zone, population in self.population.items():
                eligible = [store for store in owners if zone in self.zones.get(store["name"], ())]
                total = sum(store["rating"] for store in eligible)
                if total:
                    for store in eligible:
                        if store["id"] in demand:
                            demand[store["id"]].append(rounded(1.5 * rounded(population * store["rating"] / total)))
            for sid, values in demand.items():
                if not values:
                    values.append(rounded(self.prior_demand))
        return demand, {sid: weight / max(1, sum(demand[sid])) for sid, weight in pressure.items()}

    def _willing(self, demand, price):
        fraction = max(0.0, 1 - price / self.reservation)
        return sum(rounded(units * fraction) for units in demand)

    def _price(self, demand, available, cost, pressure):
        maximum = sum(demand)
        if not available or not maximum:
            return self.highest_price + int(self.highest_price < 1_000_000)
        midpoint = (self.reservation + cost) * 0.5
        clearance = self.reservation * (1 - available / maximum)
        center = min(self.highest_price, rounded(max(midpoint, clearance)))
        best, value = 1, -float("inf")
        for price in range(max(1, center - 5), min(self.highest_price, center + 5) + 1):
            willing = self._willing(demand, price)
            sold = min(available, willing)
            profit = sold * (price - cost) - (willing - sold) * self.cheapest * (0.06 + 0.28 * pressure)
            if profit > value:
                best, value = price, profit
        return best

    def _duration(self, tick, sid):
        duration = min((8 if tick < 12 else 22) + sid % 5, self.duration_cap)
        if self.ticks is not None:
            return min(duration, self.ticks - tick)
        if 470 <= tick < 500:
            return min(duration, 500 - tick)
        return duration

    def on_tick(self, view):
        markets = view["market"]["stores"]
        if not markets:
            return
        tick = view["tick"]
        cash = view["me"]["balance"]
        demand, rival_pressure = self._demand(view, markets)
        suppliers = view["suppliers"]
        free = {item["id"]: max(0, item["capacityPerTick"] - item["usedCapacity"]) for item in suppliers}
        capacity = sum(item["capacityPerTick"] for item in suppliers)
        scarce = 0.44 * 1.5 * sum(self.population.values()) > capacity
        contracts = {store["storeId"]: [] for store in markets}
        for contract in view["contracts"]["contracts"]:
            contracts[contract["storeId"]].append(contract)

        for index, store in enumerate(sorted(markets, key=lambda item: -sum(demand[item["storeId"]]))):
            sid = store["storeId"]
            stock = store["usedShelfSpace"]
            shelf = store["shelfCapacity"]
            local = demand[sid]
            remaining = self.ticks - tick if self.ticks is not None else 120
            rivalry = rival_pressure[sid] * min(1.0, max(0, remaining - 2) / 85)
            discount = 0.15 * self.reservation * rivalry
            incoming = future = paid = 0
            for contract in contracts[sid]:
                quantity = contract["quantityPerTick"]
                supplier_id = contract["supplierId"]
                if contract["status"] == "QUEUED":
                    if (yield dict(type="cancel", contractId=contract["contractId"])) == 200:
                        recent, losses = self.missed.get(supplier_id, (-100, 0))
                        self.missed[supplier_id] = tick, min(5, losses + 1) if tick - recent < 25 else 1
                        cash += contract["durationTicks"] * quantity * contract["offeredPrice"] * 4 // 5
                    continue
                if contract["endTick"] > tick:
                    incoming += quantity
                    paid += quantity * contract["offeredPrice"]
                if contract["endTick"] > tick + 1:
                    future += quantity

            cost = (paid / incoming if incoming else self.cheapest) - discount
            if remaining <= 2:
                cost = self.cheapest
            price = self._price(local, min(shelf, stock + incoming), cost, rivalry)
            if price != self.prices.get(sid) and (yield quote(sid, price)) == 200:
                self.prices[sid] = price

            duration = self._duration(tick, sid)
            if duration < 2:
                continue
            sold = min(shelf, stock + incoming, self._willing(local, price))
            carry = min(shelf, stock + incoming) - sold
            funds = cash // (len(markets) - index)
            choices = []
            for supplier in suppliers:
                supplier_id = supplier["id"]
                room = free[supplier_id]
                if room:
                    recent, losses = self.missed.get(supplier_id, (-100, 0))
                    contention = losses if tick - recent < 18 else 0
                    offer = supplier["pricePerUnit"] + int(scarce) + min(3, contention)
                    offer = min(1_000_000, offer)
                    load = 1 - room / supplier["capacityPerTick"]
                    choices.append((offer + 0.9 * load + 0.65 * contention, -room, supplier_id, offer))
            for _, _, supplier_id, offer in sorted(choices):
                room = free[supplier_id]
                trial = duration
                while trial >= 2:
                    effective = offer * trial / (trial - 1)
                    if effective >= self.reservation:
                        break
                    target_price = rounded((self.reservation + effective - discount) / 2)
                    ideal = min(shelf, self._willing(local, target_price))
                    reserve = min(ideal, max(0, shelf - ideal)) if scarce else 0
                    need = ideal - future + rounded((reserve - carry) / (trial - 1))
                    if need < max(1, ideal // 12):
                        break
                    if trial > 5 and funds < min(need, room) * offer * trial:
                        trial = max(5, funds // (min(need, room) * offer))
                        continue
                    quantity = min(need, room, funds // (offer * trial))
                    if not quantity:
                        break
                    status = yield order(sid, supplier_id, quantity, trial, offer)
                    if status == 200:
                        expense = quantity * offer * trial
                        cash -= expense
                        funds -= expense
                        future += quantity
                        free[supplier_id] -= quantity
                        break
                    if status != 400 or self.ticks is not None:
                        break
                    self.duration_cap = min(self.duration_cap, trial // 2)
                    trial = self.duration_cap
                duration = min(duration, self.duration_cap)
