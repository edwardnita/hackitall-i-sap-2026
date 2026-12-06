"""Replica of the Byte M3 Pro seats of the 6 Dec practice field (Byte M3 Pro, Byte M3 Pro 2: 1.0M-1.84M).
See docs/RIVALS-PRACTICE.md, "Field".

Auction: one bid 0.3 s before close (after nearly everyone else has shown their hand) worth about 225 per expected
customer when that tops the standing bid; the second outpost only from 45% of the lots, up to 85% of what is left.
It wins the lots the field undervalued (26,596 on a 117-customer lot, then 60,663 on a 273 in g7).

Selling: 0.52 R, rising to 0.63 R by tick 400 and 0.66 R at the end. Contracts of 50 ticks.
"""
from .p_common_field import FieldBot


class Policy(FieldBot):
    timers = (300,)
    knots = ((0, .52), (.2, .52), (.5, .58), (.8, .63), (.9, .66))

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        if not self.at(rid, remaining, 300) or progress < (.05 if not owned else .45):
            return None
        amount = min((.6 if not owned else .85) * cash, cust * self.rng.uniform(220, 230))
        return int(amount) if amount > high else None
