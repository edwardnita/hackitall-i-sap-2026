"""Territory strategy scores productive zones and discounts served neighbors.
It holds a cash reserve, bids late, and raises increments on contested lots.
Orders follow expected demand and deliveries across the cheapest open suppliers.
Pricing clears stock while preserving margin and late-game cash."""

from math import ceil
from random import Random

from .common import order, quote


class Policy:
    tick_zero = True
    timers = (160,)

    def __init__(self, ticks=None):
        self.ticks = ticks
        self.max_duration = max(1, ticks // 10) if ticks else 16

    def reset(self, view):
        self.name = view["me"]["teamName"]
        data = view["map"]["data"] or {}
        self.map_stores = data.get("stores", ())
        self.population = {z["name"]: z["population"] for z in view["zones"]}
        coverage = {}
        for store in data.get("stores", ()):
            for zone in store["zones"]:
                coverage[zone] = coverage.get(zone, 0) + 1
        self.values = {}
        for store in data.get("stores", ()):
            customers = sum(self.population.get(z, 0) / coverage[z] for z in store["zones"])
            self.values[store["name"]] = min(customers, 2 * store["shelfCapacity"])
        self.seen = set()
        self.rng = Random(self.name)
        self.preference = {s["name"]: self.rng.uniform(0.90, 1.10) for s in self.map_stores}
        self.auction_noise = {}
        self.contested = False
        self.attempted = set()
        self.network = {}
        self.prices = {}
        self.blocked_until = {}
        self.failures = {}
        self.sorted_suppliers = sorted(view["suppliers"], key=lambda s: s["pricePerUnit"])
        self.reservation = 3 * sum(s["pricePerUnit"] for s in self.sorted_suppliers) / max(1, len(self.sorted_suppliers))

    def _lot_values(self, view, current):
        occupancy = {}
        own_zones = {}
        owners = {s["name"]: s["owner"] for s in view["stores"]}
        for store in self.map_stores:
            name = store["name"]
            weight = 1 if owners.get(name) else (0 if name in self.seen else 0.75)
            for zone in store["zones"]:
                occupancy[zone] = occupancy.get(zone, 0) + weight
                if owners.get(name) == self.name:
                    own_zones[zone] = own_zones.get(zone, 0) + 1
        values = {}
        for store in self.map_stores:
            name = store["name"]
            if name in self.seen and name != current:
                continue
            customers = 0
            for zone in store["zones"]:
                others = max(0, occupancy[zone] - (0 if name == current else 0.75))
                own_share = own_zones.get(zone, 0) / max(1, others)
                customers += self.population.get(zone, 0) * (1 - own_share) / (1 + others)
            values[name] = self.preference[name] * min(customers, 2 * store["shelfCapacity"])
        return values

    def on_auction(self, view):
        lot = view["auction"]
        name = lot["storeName"]
        if name not in self.seen:
            self.auction_noise[name] = self.rng.uniform(0.65, 1.35)
            self.seen.add(name)
            if any(s["owner"] and s["owner"] != self.name and
                   s["name"] in self.attempted
                   for s in view["stores"]):
                self.contested = True
        if lot["currentLeader"] == self.name or lot["endsAtEpochMs"] - view["nowMs"] > 160:
            return
        owned = sum(s["owner"] == self.name for s in view["stores"])
        slots = view["auctionSettings"]["maxStoresPerTeam"] - owned
        if not slots:
            return
        values = self._lot_values(view, name)
        value = values.get(name, sum(self.population.get(z, 0) for z in lot["zoneNames"]) / 4)
        future = [v for k, v in values.items() if k != name]
        better = sum(v > value for v in future)
        fraction = (0.42 if owned else 0.52) if self.contested else (0.12 if owned else 0.18)
        if better >= max(slots, len(future) * fraction):
            return
        settings = view["auctionSettings"]
        limit = min(settings["maxBid"], int(view["me"]["balance"] * (0.40 if owned else 0.32)))
        amount = max(settings["minBid"], lot["currentHighBid"] + 1)
        if self.contested:
            rank = 1 - better / max(1, len(future))
            amount += int((500 + 5000 * rank ** 3) * self.auction_noise[name])
        else:
            amount += int(25 * self.auction_noise[name])
        if amount <= limit:
            self.attempted.add(name)
            return amount

    def on_tick(self, view):
        tick = view["tick"]
        stores = view["market"]["stores"]
        if not stores or not self.sorted_suppliers:
            return
        if tick == 1 or (tick and not self.network):
            mine = {s["storeId"] for s in stores}
            for z in view["zone-stats"]["zones"]:
                ids = tuple(s["storeId"] for s in z["stores"] if s["ownerTeam"])
                for sid in mine.intersection(ids):
                    self.network.setdefault(sid, []).append((z["population"], ids))
        ratings = {s["id"]: s["rating"] for s in view["stores"]} if self.network else {}
        suppliers = {s["id"]: s for s in view["suppliers"]}
        free = {i: s["capacityPerTick"] - s["usedCapacity"] for i, s in suppliers.items()}
        cash = view["me"]["balance"]
        remaining = self.ticks - tick if self.ticks else 100
        contracts = view["contracts"]["contracts"]
        for c in contracts:
            if c["status"] == "QUEUED":
                pid = c["supplierId"]
                self.failures[pid] = min(5, self.failures.get(pid, 0) + 1)
                self.blocked_until[pid] = tick + self.rng.randint(2, 2 ** self.failures[pid] + 3)
                yield dict(type="cancel", contractId=c["contractId"])
        for index, store in enumerate(stores):
            sid = store["storeId"]
            shelf = store["shelfCapacity"]
            if sid in self.network:
                demand = sum(1.5 * round(pop * ratings[sid] / max(0.01, sum(ratings[i] for i in ids)))
                             for pop, ids in self.network[sid])
            else:
                demand = 1.5 * self.values.get(store["storeName"], shelf / 2)
            cost = self.sorted_suppliers[0]["pricePerUnit"]
            price = max(1, round((self.reservation + cost) / 2))
            target = min(shelf, max(0, round(demand * (1 - price / self.reservation))))
            stock = store["usedShelfSpace"]
            pipeline = 0
            for c in contracts:
                if c["storeId"] != sid:
                    continue
                if c["status"] == "ACTIVE" and c["endTick"] >= tick + 2:
                    pipeline += c["quantityPerTick"]
            need = max(0, ceil(target - pipeline - stock / min(4, max(1, remaining - 1))))
            budget = int(cash * 0.83) // (len(stores) - index)
            for info in self.sorted_suppliers:
                if need <= 0 or remaining < 2:
                    break
                pid = info["id"]
                if self.blocked_until.get(pid, 0) > tick:
                    continue
                crowded = tick < 3 or self.failures.get(pid, 0) or free[pid] < info["capacityPerTick"] * 0.30
                premium = self.rng.randrange(1, 4) if crowded else 0
                offer = info["pricePerUnit"] + premium
                duration = min(30, self.max_duration, remaining)
                if duration < 2 or offer >= price:
                    continue
                minimum_term = min(duration, 7)
                per_order_budget = int(budget * 0.55) if crowded else budget
                qty = min(need, free[pid], per_order_budget // (offer * minimum_term))
                if qty <= 0:
                    continue
                duration = min(duration, per_order_budget // (offer * qty))
                if duration * offer >= (duration - 1) * price:
                    continue
                status = yield order(sid, pid, qty, duration, offer)
                if status == 200:
                    spend = qty * duration * offer
                    free[pid] -= qty
                    budget -= spend
                    cash -= spend
                    need -= qty
                elif status == 400 and not self.ticks:
                    self.max_duration = max(1, duration // 2)
            arriving = sum(c["quantityPerTick"] for c in contracts
                           if c["storeId"] == sid and c["status"] == "ACTIVE" and c["endTick"] > tick)
            if demand > 0:
                price = max(price, ceil(self.reservation * (1 - min(shelf, stock + arriving) / demand)))
            if self.prices.get(sid) != price:
                if (yield quote(sid, price)) == 200:
                    self.prices[sid] = price
