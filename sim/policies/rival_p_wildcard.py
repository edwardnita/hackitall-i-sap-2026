"""Replica of the Wildcard seats as they played practice games 17 and 20 (Wildcard1 1.84M; Wildcard2 1.86M and
1.25M). Their game-15 code (rival_wildcard1/2) bid differently. See docs/RIVALS-PRACTICE.md, "Field".

Auction: from 10% of the lots, one bid per lot on single-zone lots of 110+ expected customers (two-zone lots too),
0.3-0.6 s before close and only over a lower standing bid, taking about one lot in three: 36-89% of its cash for the
first outpost, 10-50% of what is left for the second (89,027 on a 178-customer lot, then 1,123).

Selling: 0.51 R, rising from tick 200 to the profit optimum by tick 450. Contracts of 40 ticks.
"""
from .p_common_field import FieldBot


class Policy(FieldBot):
    timers = (610, 410, 290)
    knots = ((0, .515), (.1, .50), (.3, .51), (.4, .53), (.5, .56), (.6, .58), (.7, .61), (.8, .63), (.9, .645))
    dmin, dmax = 6, 40

    def reset(self, v):
        super().reset(v)
        self.when = {}

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        if remaining not in self.timers or progress < .1 or cust < 110:
            return None
        if self.when.setdefault(rid, self.rng.choice(self.timers)) != remaining or not self.once(rid, "one"):
            return None
        if self.rng.random() > .35:
            return None
        amount = cash * (self.rng.uniform(.36, .89) if not owned else self.rng.uniform(.10, .50))
        return int(amount) if amount > high else None
