from math import ceil

from .common import order, quote


class Policy:
    timers = (150,)
    tick_zero = True

    def __init__(self, ticks=None):
        self.ticks = ticks

    def reset(self, view):
        self.name = view["me"]["teamName"]
        self.population = {z["name"]: z["population"] for z in view["zones"]}
        self.coverage = {}
        self.values = {}
        self.seen = set()
        self.quotes = {}
        self.signed = 0
        self.duration_cap = 28 if self.ticks is None else max(1, self.ticks // 10)
        suppliers = view["suppliers"]
        self.reservation = 3 * sum(p["pricePerUnit"] for p in suppliers) / max(1, len(suppliers))
        self.cost = min((p["pricePerUnit"] for p in suppliers), default=1)
        data = view["map"]["data"]
        if data:
            self.coverage = {s["name"]: tuple(s["zones"]) for s in data["stores"]}
        counts = {}
        for zones in self.coverage.values():
            for zone in zones:
                counts[zone] = counts.get(zone, 0) + 1
        for s in view["storeDetails"]:
            zones = self.coverage.get(s["name"], ())
            customers = sum(self.population.get(z, 0) / counts[z] for z in zones)
            self.values[s["name"]] = self._value(customers, s["shelfCapacity"])

    def _value(self, customers, shelf):
        demand = 1.5 * customers
        if not demand or self.reservation <= self.cost:
            return 0
        units = min(shelf, demand * (1 - self.cost / self.reservation) / 2)
        return units * (self.reservation * (1 - units / demand) - self.cost)

    def on_auction(self, view):
        lot = view["auction"]
        name = lot["storeName"]
        self.coverage[name] = tuple(lot["zoneNames"])
        self.seen.add(name)
        if lot["currentLeader"] == self.name or lot["endsAtEpochMs"] - view["nowMs"] > 150:
            return
        owned = sum(s["owner"] == self.name for s in view["stores"])
        value = self.values.get(name, 0)
        if not value:
            customers = sum(self.population.get(z, 0) for z in lot["zoneNames"])
            value = self._value(customers / 3, lot["shelfCapacity"])
        unseen = [v for k, v in self.values.items() if k not in self.seen]
        better = sum(v > value for v in unseen)
        if better > (min(3, len(unseen) // 5) if not owned else 0):
            return
        settings = view["auctionSettings"]
        cash = view["me"]["balance"]
        limit = min(settings["maxBid"], cash - settings["startingBalance"] * 0.25,
                    settings["startingBalance"] * (0.50 if owned else 0.46),
                    max(settings["minBid"], value * min(90, (self.ticks or 500) / 3)))
        bid = max(settings["minBid"], lot["currentHighBid"] + 1)
        if bid <= limit:
            return bid

    def _demand(self, view, stores):
        by_name = {s["storeName"]: s["storeId"] for s in stores}
        demand = dict.fromkeys(by_name.values(), 0)
        stats = view.get("zone-stats")
        if stats:
            for z in stats["zones"]:
                rivals = z["stores"]
                total = sum(s["rating"] for s in rivals if s["ownerTeam"])
                if total:
                    for s in rivals:
                        if s["storeId"] in demand:
                            customers = int(z["population"] * s["rating"] / total + 0.5)
                            demand[s["storeId"]] += int(1.5 * customers + 0.5)
        else:
            counts = {}
            for s in view["stores"]:
                if s["owner"]:
                    for z in self.coverage.get(s["name"], ()):
                        counts[z] = counts.get(z, 0) + 1
            for name, sid in by_name.items():
                demand[sid] = sum(1.5 * self.population.get(z, 0) / max(1, counts.get(z, 0))
                                  for z in self.coverage.get(name, ()))
        return demand

    def on_tick(self, view):
        stores = view["market"]["stores"]
        if not stores or self.reservation <= 1:
            return
        tick = view["tick"]
        demand = self._demand(view, stores)
        suppliers = sorted(view["suppliers"], key=lambda p: p["pricePerUnit"])
        free = {p["id"]: p["capacityPerTick"] - p["usedCapacity"] for p in suppliers}
        cash = view["me"]["balance"]
        remaining = self.ticks - tick if self.ticks is not None else 28
        live = view["contracts"]["contracts"]
        for c in live:
            if c["status"] == "QUEUED":
                free[c["supplierId"]] -= c["quantityPerTick"]
        for i, s in enumerate(sorted(stores, key=lambda s: -demand[s["storeId"]])):
            sid = s["storeId"]
            maximum = demand[sid]
            if maximum <= 0:
                continue
            stock = s["usedShelfSpace"]
            shelf = s["shelfCapacity"]
            next_delivery = future_delivery = 0
            for c in live:
                if c["storeId"] != sid:
                    continue
                q = c["quantityPerTick"]
                if c["status"] == "ACTIVE" and c["endTick"] >= tick + 1:
                    next_delivery += q
                if c["endTick"] >= tick + 2:
                    future_delivery += q
            available = min(shelf, stock + next_delivery)
            cost = next((p["pricePerUnit"] for p in suppliers if free[p["id"]] > 0), self.cost)
            margin_price = (self.reservation + cost * 1.05) / 2
            if remaining <= 5 or stock > shelf * 0.40:
                margin_price = (self.reservation + self.cost) / 2
            price = max(margin_price, self.reservation * (1 - available / maximum))
            price = max(1, min(1000000, round(price) if available else ceil(self.reservation)))
            if self.quotes.get(sid) != price:
                if (yield quote(sid, price)) == 200:
                    self.quotes[sid] = price
            surplus = max(0, available - maximum * max(0, 1 - price / self.reservation))
            budget = cash // (len(stores) - i)
            for p in suppliers:
                duration = min(remaining, self.duration_cap, 28)
                if duration < 2 or self.signed >= 5000 or budget <= 0:
                    break
                pid = p["id"]
                if free[pid] <= 0:
                    continue
                offer = p["pricePerUnit"] + (1 if tick == 0 else 0)
                target = min(shelf, maximum * (1 - offer * 1.05 / self.reservation) / 2)
                need = round(target - future_delivery - surplus / min(duration, 5))
                if need <= 0 or (future_delivery and need < target * 0.04):
                    break
                qty = min(need, free[pid])
                duration = min(duration, max(3, budget // (qty * offer)))
                while duration >= 2:
                    amount = min(qty, budget // (duration * offer))
                    if amount <= 0:
                        break
                    status = yield order(sid, pid, amount, duration, offer)
                    if status == 200:
                        cost_paid = amount * duration * offer
                        cash -= cost_paid
                        budget -= cost_paid
                        free[pid] -= amount
                        future_delivery += amount
                        self.signed += 1
                        break
                    if status != 400 or self.ticks is not None:
                        break
                    duration //= 2
                    self.duration_cap = min(self.duration_cap, duration)
