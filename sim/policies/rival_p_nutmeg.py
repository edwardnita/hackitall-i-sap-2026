"""Replica of the "escalator" house bots of practice game 7: Nutmeg House (winner, 2.53M) and Clove House (2nd,
2.20M). See docs/RIVALS-PRACTICE.md, "Field".

Auction: on two-zone lots of 230+ expected customers (outside the 10-42% stretch of the lots, where they sat out)
it opens 50 and raises the standing bid by about 35% on each snapshot (27-36%, about 22-30% above 11,000), never in
the last 2.5 s, up to half its cash. The two of them climb against each other and leave the lot to whoever snipes
last. The second outpost: from 45% of the lots, any lot of 110+ customers, up to 80% of what is left.

Selling: about 0.50 R from tick 12 (higher on the first short-shelf ticks), rising to 0.567 R by tick 400.
Contracts of 50 ticks, each cancelled one tick before its end.
"""
from .p_common_field import POLL, FieldBot


class Policy(FieldBot):
    timers = POLL
    knots = ((0, .502), (.2, .502), (.5, .535), (.8, .567), (1, .567))
    cancel_before_end = True

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        if not owned:
            if not multi or cust < 230 or .1 < progress < .42:
                return None
            cap = .5 * cash
        else:
            if progress < .45 or cust < 110:
                return None
            cap = .8 * cash
        mult = (1.27, 1.36) if high < 11000 else (1.22, 1.30)
        return self.ladder(rid, remaining, high, cap, mult, opening=50, stop=2500)
