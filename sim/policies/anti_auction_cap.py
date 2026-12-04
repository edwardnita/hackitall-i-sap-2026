"""Beat the defender's forecast auction ceiling by one credit on a desired lot."""

from collections import Counter
from math import ceil, floor

from .rival_best import Policy as Generalist


class Policy(Generalist):
    timers = (900, 325, 210)

    def _defender_cap(self, lot, target, high=None):
        if high is None:
            high = lot["currentHighBid"]
        cash = self.funds.get(target, self.settings["startingBalance"])
        remaining = self.remaining
        urgent = not self.awards[target] and len(remaining) <= 1.25 * self.at_risk
        horizon = self.announced_ticks or 50
        term = max(1, min(5, horizon // 10))
        slots = min(len(self.shelves), self.team_count * self.settings["maxStoresPerTeam"])
        occupancy = slots / len(self.shelves)
        membership = Counter(z for zones in self.members.values() for z in zones)
        occupied = Counter(z for name in self.owners for z in self.members.get(name, ()))
        owned = Counter(z for name, owner in self.owners.items() if owner == target
                        for z in self.members.get(name, ()))
        cost = self.minimum * max(2, term) / max(1, term - 1)
        price = (self.reserve_price + cost) / 2
        future = {}

        def value(name, occupied, owned):
            people = 0.
            for z in self.members.get(name, ()):
                others = occupied[z] + occupancy * max(0, membership[z] - occupied[z] - 1)
                people += self.population[z] / (1 + others) * (1 - owned[z] / max(1, others))
            units = min(self.shelves[name], self.total_capacity / max(1, slots),
                        max(0., people * self.demand * (1 - price / self.reserve_price)))
            earned = max(price, self.reserve_price * (1 - units / (people * self.demand))) if people else price
            return units * max(0, earned - cost) * max(0, horizon - 2), units

        opened = {name for name in remaining if name not in self.completed}
        for name in opened | {lot["storeName"]}:
            future[name] = value(name, occupied, owned)
        upcoming = sorted(future[n][0] for n in opened)
        alternative = upcoming[floor(.75 * (len(upcoming) - 1))] if upcoming else 0
        margin, flow = future[lot["storeName"]]
        if not urgent and margin < alternative:
            return 0
        ours = [n for n, owner in self.owners.items() if owner == target]
        opening = sum(min(self.shelves[n], sum(self.population[z] for z in self.members.get(n, ())) *
                          self.demand / 8) for n in ours)
        cap = cash - ceil(1.1 * (opening + flow) * self.minimum * term)
        if not ours:
            cap = max(cap, min(cash, max(11, self.settings["minBid"])))
            if not urgent and alternative and self.settings["maxStoresPerTeam"] > 1:
                cap = floor(cap * margin / (margin + alternative))
        else:
            cap = min(cap, floor(.55 * margin))
            if cap <= high and margin > 0 and self.reserve_price > self.minimum:
                actual = sum(value(n, occupied - Counter(self.members.get(n, ())), Counter())[1]
                             for n in ours)
                seed_price = (self.reserve_price + self.minimum) / 2
                seed_term = min(term, floor(seed_price / (seed_price - self.minimum)) + 1)
                cap = min(max(cap, cash - ceil(1.1 * (actual + flow) * self.minimum * seed_term)),
                          floor(.55 * margin))
        if not ours and len(remaining) == 1 and high >= cap:
            cap = cash
        richest = max((funds for name, funds in self.funds.items()
                       if name != target and self.awards[name] < self.settings["maxStoresPerTeam"]), default=0)
        return min(cap, self.settings["maxBid"], richest + 1)

    def on_auction(self, view):
        lot = view["auction"]
        now = view["nowMs"]
        old = self.last_lead.get(lot["roundId"], (None, 0))
        result = super().on_auction(view)
        leader, high = lot["currentLeader"], lot["currentHighBid"]
        if (len(view["auctions"]) == 1 and leader and leader != self.name and high >= 1_000
                and (leader, high) != old and lot["endsAtEpochMs"] - now <= 500
                and abs(high - self._defender_cap(lot, leader, old[1])) <= 1):
            self.signal[leader] += 2
        return result

    def _target(self, lot, owned=None):
        names = sorted((n for n in self.signal if self.awards[n] < self.slots and
                        (owned is None or self.awards[n] == owned)),
                       key=lambda n: (-self.signal[n], n))
        current = lot["currentLeader"]
        if current in names:
            return current
        return names[0] if names and self.signal[names[0]] >= 2 else None

    def _auction_bid(self, lot, slack, rounds):
        ordinary = super()._auction_bid(lot, slack, rounds)
        if len(rounds) != 1 or not 210 <= slack <= 325 or lot["currentLeader"] == self.name:
            return ordinary
        proposer = self._target(lot)
        if proposer is None or len(self.own) >= self.slots:
            return ordinary
        high = lot["currentHighBid"]
        predicted = self._defender_cap(lot, proposer)
        if predicted <= 0 or high > predicted and lot["currentLeader"] != proposer:
            return ordinary
        daily, flow = self.site[lot["storeName"]]
        bid = max(high, predicted, self.settings["minBid"] - 1) + 1
        reserve = ceil((self.opening_flow + flow) * (self.minimum + 2) * 3)
        if daily >= .65 * self.site_order[0] and bid <= min(
                self.settings["maxBid"], self.cash - reserve, .75 * daily * (self.horizon - 2)):
            return (daily, 0, bid) if slack == 210 else None
        return ordinary
