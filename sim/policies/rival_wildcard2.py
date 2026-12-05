"""Replica of the "Wildcard 2" seat from practice game 15 (4th, 2.24M), rebuilt from the organisers' recording.

Selling and supply are the Diana 1 style (see rival_diana1.Tracker): same price floor, ramp and contract pattern.

Auction. Wildcard 2 stays out for the first 57% of the lots, then places one bid per lot, usually 0.77 s before
close (sometimes 0.25 or 1.3 s). Lots that reach two zones are bid about 182 per expected customer (57,772 and
56,201 in the recording), the third one at its cap (62,875), single-zone lots about 100 (84 once it owns one),
never above 63% of its cash.

Guessed: the per-customer values are a fit to six bids; which timing is used on which lot is drawn at random.
"""
from .rival_diana1 import Tracker


class Policy(Tracker):
    timers = (1300, 770, 250)

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        if progress < .57:
            return None
        if rid not in self.plan:
            self.plan[rid] = self.rng.choices(self.timers, (.15, .60, .25))[0]
        if remaining != self.plan[rid] or not self.once(rid, 0):
            return None
        if multi and owned == 0:
            # 182 per customer on the first two two-zone lots (57,772 and 56,201), then its cap (62,875).
            tries = self.plan.setdefault("multi", 0)
            self.plan["multi"] = tries + 1
            if tries >= 2:
                return .63 * cash
        per = 182 if multi else (100 if owned == 0 else 84)
        return min(.63 * cash, per * cust * self.rng.uniform(.98, 1.02))
