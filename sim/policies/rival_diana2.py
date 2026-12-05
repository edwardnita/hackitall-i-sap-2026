"""Replica of the "Diana 2" seat from practice game 15 (3rd, 2.28M), rebuilt from the organisers' recording.

Selling and supply are the Diana 1 style (see rival_diana1.Tracker); the recording shows the same price floor,
ramp and contract pattern on both of its outposts.

Auction. Diana 2 bids on nearly every lot from the first one: three bids about 0.58 s apart, the first 2.7, 2.2 or
1.7 s before close. The first is its own low valuation (about 50 per expected customer with no outpost yet) or 3%
over the standing bid, the second 3% over, the third 37 to 50% over, up to 43% of its cash (21% once it owns one).
Late in the auction and still short of two outposts it snipes 0.23 s before close with up to 80% of its cash.

Guessed: the valuation numbers are a fit to ten lots, and the late snipe is modelled as planned although in the
recording it may have been a reaction to two bids that landed 30 ms earlier.
"""
from .rival_diana1 import Tracker


class Policy(Tracker):
    STARTS = (2700, 2200, 1700)
    GAP = 580
    timers = (2700, 2120, 1540, 2200, 1620, 1040, 1700, 1120, 540, 230)
    tip = 1     # recorded mean offer 1.92 over list; 2 overpays in the sim, whose queues are shorter

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        if rid not in self.plan:
            self.plan[rid] = self.rng.choice(self.STARTS)
        start = self.plan[rid]
        if owned == 0 and cust < 155:   # recorded: no bid on the 94- and 140-customer lots before its first win
            return None
        cap = (.43 if owned == 0 else .21) * cash
        if remaining == 230 and progress >= .60 and self.once(rid, "snipe"):
            return min(.805 * cash, 190 * cust)
        for k in range(3):
            if remaining != start - k * self.GAP or not self.once(rid, k):
                continue
            if k == 0:
                if owned == 0:
                    opening = 50.4 * cust
                else:
                    opening = 15000 * cash / 73000 if multi else max(700, 60 * (cust - 95))
                amount = opening if opening > high else high * 1.03
            elif k == 1:
                amount = high * 1.03
            else:
                amount = high * self.rng.uniform(1.37, 1.50)
            return amount if amount <= cap else None
        return None
