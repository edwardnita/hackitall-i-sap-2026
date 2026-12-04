"""Common acquisition and lock sizing for the hostile counterfactuals."""
from .trading import Trader


class Lock(Trader):
    def reset(self, v):
        super().reset(v)
        self.targets = {p["id"] for p in self.drills[:2 if self.style == "hoard" else 1]}

    def lock_quantity(self, suppliers, q):
        capacity = sum(p["capacityPerTick"] for p in suppliers if p["id"] in self.targets)
        if self.style == "capacity":
            return min(250, capacity // 2)
        return capacity if self.style == "hoard" else q

    def place_orders(self, plans, cash, d, duration, t, stores, contracts, suppliers, released, actions):
        if self.style != "lock":
            # The 250-unit/half-drill and two-drill targets apply to the entire house.
            cancelled = {a["contractId"] for a in actions if a["type"] == "cancel"}
            committed = sum(c["quantityPerTick"] for c in contracts
                            if c["supplierId"] in self.targets and c["contractId"] not in cancelled)
            offers = [p["pricePerUnit"] + self.offer_extra(p, 1) for p in suppliers if p["id"] in self.targets]
            if not offers:
                return
            budget = min(max(0, self.lock_quantity(suppliers, 0) - committed), cash // (d * min(offers)))
            weights = [max(1, sum(row[4])) for row in plans]
            total = sum(weights)
            shares = [budget * w // total for w in weights]
            order = sorted(range(len(plans)), key=lambda i: (-(budget * weights[i] % total), plans[i][1]))
            for i in order[:budget - sum(shares)]:
                shares[i] += 1
            plans = [(priority, sid, min(q, share), blocked, parts, shelf, active)
                     for (priority, sid, q, blocked, parts, shelf, active), share in zip(plans, shares)]
        super().place_orders(plans, cash, d, duration, t, stores, contracts, suppliers, released, actions)


class Fallback(Trader):
    def bid(self, a, remaining, opening):
        if self.au["roundDurationSeconds"] * 1000 - remaining > self.au["bidCooldownMs"] * len(self.ids):
            return
        rid, high, s = a["roundId"], a["currentHighBid"], a["storeName"]
        if rid in self.accepted or a["currentLeader"] == self.name:
            return
        ranking = sorted(self.values, key=lambda name: (-self.values[name][0], self.ids[name]))
        cap = min(self.ceiling(s, rid), self.cash * .35) * .85**ranking.index(s)
        if cap >= max(high + 1, self.au["minBid"]):
            return max(self.au["minBid"], int(cap))
