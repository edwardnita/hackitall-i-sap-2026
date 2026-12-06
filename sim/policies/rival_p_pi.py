"""Replica of the "FIX70" house bot of the 6 Dec practice field: π (g17 1.63M, g20 1.69M), Mace House (g7) and
Bot 3 (g13). See docs/RIVALS-PRACTICE.md, "Field".

Auction: one bid of exactly 70,000 about 0.33 s before close on a big lot (165+ expected customers) whose
standing bid is between 40,000 and 70,000 (it only joins lots others already fight over; from 80% of the lots any
standing bid below 70,000). Second outpost: 21,000
at 0.33 s on a lot of 140+ customers in the last 40% of the auction while the standing bid is below 21,000.

Selling: flat 0.515 R until tick 200, +1 steps to about 0.555 R, then the profit optimum (R + cheapest) / 2 from
tick 400. Contracts of 24 ticks, no tip, no cancels.

Guessed: the lot filter (the recording does not show why some 2z lots under 70,000 were skipped).
"""
from .p_common_field import FieldBot


class Policy(FieldBot):
    timers = (330,)
    flat = True
    knots = ((0, .515), (.4, .515), (.795, .555), (.8, "top"))
    dmax = 24

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        if not self.at(rid, remaining, 330):
            return None
        if not owned:
            contested = 40000 <= high or progress >= .8
            return 70000 if cust >= 165 and contested and high < 70000 else None
        return 21000 if progress >= .6 and cust >= 140 and high < 21000 else None
