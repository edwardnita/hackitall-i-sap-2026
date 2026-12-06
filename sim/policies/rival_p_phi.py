"""Replica of the "FIX76" house bot of the 6 Dec practice field: φ (g20 0.95M) and Bot 5 (g13 1.01M).
See docs/RIVALS-PRACTICE.md, "Field".

Auction: exactly 76,000 about 1.47 s before close on two-zone lots (not the first lot) while the standing bid is
below 76,000; then 2,880 at 1.47 s on every lot until it wins a second, quiet one.

Selling: flat 0.495 R, 0.513 R from tick 250, 0.60 R from tick 400 (below the optimum). Contracts of 8 ticks, no
tip, no cancels.
"""
from .p_common_field import FieldBot


class Policy(FieldBot):
    timers = (1470,)
    flat = True
    knots = ((0, .495), (.48, .495), (.5, .513), (.795, .513), (.8, .60))
    dmin, dmax = 6, 8

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        if not self.at(rid, remaining, 1470):
            return None
        if not owned:
            return 76000 if multi and progress > 0 and high < 76000 else None
        return 2880 if high < 2880 else None
