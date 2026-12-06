"""Replica of the "FIX35" house bot of the 6 Dec practice field: γ (g17 1.05M, g20 1.08M), Fennel House (g7 1.58M)
and Bot 2 (g13 1.40M). See docs/RIVALS-PRACTICE.md, "Field".

Auction: sits out the first 42% of the lots, then bids exactly 35,750 about 0.97 s before close on every lot until
it wins one; from 65% of the lots on it bids 25,700 the same way for the second. It never bids over a higher
standing bid, so it buys the first quiet lot of the second half whatever its size.

Selling: flat 0.53 R until tick 200, +1 steps to 0.58 R, the profit optimum from tick 400. Contracts of 50 ticks,
offered one above list, no cancels.
"""
from .p_common_field import FieldBot


class Policy(FieldBot):
    timers = (970,)
    flat = True
    knots = ((0, .53), (.4, .53), (.795, .58), (.8, "top"))
    tip = 1

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        if not self.at(rid, remaining, 970):
            return None
        amount = 35750 if not owned else 25700
        return amount if progress >= (.42 if not owned else .65) and high < amount else None
