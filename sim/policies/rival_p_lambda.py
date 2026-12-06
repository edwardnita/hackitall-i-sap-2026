"""Replica of the "small snipe" house bot of the 6 Dec practice field: λ (g17 1.87M, g20 1.33M), Cardamom House
(g7 1.30M) and Bot 1 (g13 1.23M). See docs/RIVALS-PRACTICE.md, "Field".

Auction: from the first lot it leaves 1 about 0.97 s before close on a quiet lot (or one above a tiny standing bid),
then, if outbid, raises the standing bid by 10-40% at 0.45 s and again at 0.23 s, up to about 180 per expected
customer and half its cash. It collects cheap single-zone lots early (147 and 519 in g17).

Selling: about 0.7 R in the first ticks, down to 0.45 R by tick 50, back up from tick 200 to the profit optimum at
tick 400. Contracts of 49 ticks, a tip of 1, no cancels.
"""
from math import ceil

from .p_common_field import FieldBot


class Policy(FieldBot):
    timers = (970, 450, 230)
    knots = ((0, .70), (.03, .62), (.1, .47), (.4, .45), (.6, .52), (.72, .62), (.8, "top"))
    dmax = 49
    tip = 1

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        if remaining not in self.timers or not self.once(rid, remaining):
            return None
        if remaining == 970:
            return high + 1 if high < 110 else None
        cap = min(.5 * cash, 180 * cust)
        amount = ceil(high * self.rng.uniform(1.1, 1.4)) + 1
        return min(amount, int(cap)) if high and high < cap else None
