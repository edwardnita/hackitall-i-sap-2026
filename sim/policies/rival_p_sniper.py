"""Replica of the Sniper seat as it played practice games 17 and 20 (2.00M and 1.50M); in games 7 and 12 it ran
older code (0.92M, 0.12M) and is left to fillers. See docs/RIVALS-PRACTICE.md, "Field".

Auction: on two-zone lots of 200+ expected customers it opens at once with 32% of its cash, answers rival bids with
1.1-1.2 x the standing bid in the first 1.2 s only, up to 57% of its cash, and tops a lower standing bid 1.15-1.5 x
0.4 s before close; with nothing won by the last 15% of the lots it does the same on single-zone lots up to half
its cash. The second outpost: single-zone lots of 110+ customers, opening at 5% of its cash, the same
answers up to 30%.

Selling: 0.50 R, 0.47 R from tick 50 to 250, up to 0.62 R by tick 400. Contracts of 50 ticks, each cancelled one
tick before its end.
"""
from .p_common_field import POLL, FieldBot


class Policy(FieldBot):
    timers = POLL + (400,)
    knots = ((0, .50), (.1, .47), (.5, .47), (.6, .50), (.7, .59), (.8, .62))
    cancel_before_end = True

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        if not owned and progress >= .85 and not multi:
            if cust < 110:      # nothing won by the last lots: single-zone lots, up to half the cash
                return None
            opening, cap = .10 * cash, .50 * cash
        elif not owned:
            if not (multi and cust >= 200):
                return None
            opening, cap = .32 * cash, .57 * cash
        else:
            if multi or cust < 110:
                return None
            opening, cap = .05 * cash, .30 * cash
        if remaining == 400:
            if self.once(rid, 400) and high < cap:
                return int(min(cap, high * self.rng.uniform(1.15, 1.5)))
            return None
        return self.ladder(rid, remaining, high, cap, (1.1, 1.2), int(opening), stop=8800)
