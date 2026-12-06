"""Replica of the "LADDER65" house bot of the 6 Dec practice field: ω (g17 2.18M) and Bot 4 (g13 0.97M); with
parameters also Bot 6 (rival_p_bot6) and Bot 7 (rival_p_bot7). See docs/RIVALS-PRACTICE.md, "Field".

Auction: on two-zone lots it opens 200 at once and answers every rival bid with 1.5 x the standing bid on the next
snapshot, up to 65,000 (65% of its cash), and from 80% of the lots on any lot of 165+ customers; after the first win it opens 200 on two-zone lots in the second half and
raises 1.5-1.7 x up to half its remaining cash.

Selling: flat 0.515 R, 0.53 R from tick 250, then 0.80 R from tick 450 (a late jump that cuts its own sales).
Contracts of 20 ticks, no tip, no cancels.
"""
from .p_common_field import POLL, FieldBot


class Policy(FieldBot):
    timers = POLL
    flat = True
    knots = ((0, .515), (.48, .515), (.5, .53), (.895, .53), (.9, .805))
    dmax = 20
    first_cap, second_cap, opening = 65000, .5, 200

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        if not owned and progress >= .8 and cust >= 165:     # still empty-handed: any big lot
            return self.ladder(rid, remaining, high, min(self.first_cap, cash), opening=self.opening)
        if not multi:
            return None
        if not owned:
            return self.ladder(rid, remaining, high, min(self.first_cap, cash), opening=self.opening)
        if progress < .5:
            return None
        return self.ladder(rid, remaining, high, self.second_cap * cash, mult=(1.5, 1.7), opening=self.opening)
