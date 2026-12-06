"""Replica of the Octabot seats of the 6 Dec practice field (Octabot, Octabot 3, Octabot 4: 1.37M-1.68M).
See docs/RIVALS-PRACTICE.md, "Field".

Auction: early quiet single-zone lots (first 25%) get the standing bid plus 500-1,000 at 0.21 s; from 45% of the
lots, two-zone lots get a show bid of 18-46% of its cash at 0.72 s and then, 0.12 s before close and unseen, 45-48%
of its cash.

Selling: flat 0.583 R until tick 450, then 0.62 R and 0.65 R. Contracts of 50 ticks.
"""
from .p_common_field import FieldBot


class Policy(FieldBot):
    timers = (720, 210, 120)
    flat = True
    knots = ((0, .583), (.89, .583), (.9, .62), (.95, .648))
    snipe = (.45, .48)

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        if remaining not in self.timers or not self.once(rid, remaining):
            return None
        if not multi:
            if remaining == 210 and progress < .25 and high < 1500:
                return high + self.rng.randint(500, 1000)
            return None
        if progress < .45:
            return None
        if remaining == 720:
            amount = cash * self.rng.uniform(.18, .46)
        elif remaining == 120:
            amount = cash * self.rng.uniform(*self.snipe)
        else:
            return None
        return int(amount) if amount > high else None
