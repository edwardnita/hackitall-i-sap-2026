"""Replica of the Erikobot seats of the 6 Dec practice field (Erikobot-1, Erikobot-2: 0.82M-2.13M).
See docs/RIVALS-PRACTICE.md, "Field".

Auction: on lots of 170+ expected customers (150+ for the second) it leaves 2 about 0.75 s before close on a quiet
lot, then 0.17 s before close, after the last snapshot, it tops the standing bid by 3-30% (at least 100), up to 75%
of its cash for the first outpost and 25% for the second.

Selling: 0.44 R until tick 200, rising to 0.63 R by tick 450. Contracts of 30 ticks.
"""
from .p_common_field import FieldBot


class Policy(FieldBot):
    timers = (750, 170)
    knots = ((0, .44), (.4, .44), (.5, .48), (.6, .53), (.7, .57), (.8, .61), (.9, .63))
    dmax = 30

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        if remaining not in self.timers or not self.once(rid, remaining):
            return None
        if cust < (170 if not owned else 150):
            return None
        if remaining == 750:
            return 2 if not high else None
        cap = (.75 if not owned else .25) * cash
        amount = max(high + 100, high * self.rng.uniform(1.03, 1.3))
        return int(min(cap, amount)) if high and high < cap else None
