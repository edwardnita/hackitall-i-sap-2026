"""Replica of the Stefan seats of the 6 Dec practice field (Stefan 1, 2, 3: up to 2.00M; all three idle in g17,
mapped there to `idle`). See docs/RIVALS-PRACTICE.md, "Field".

Auction: one bid 0.06 s before close, after the last snapshot, so nobody sees it or can answer: about 78% of its
cash (74-95% recorded) on a two-zone lot of 250+ expected customers, and 60-78% of what is left on a single-zone
lot of 115+ customers for the second. It picks lots early, at random: half the big lots, a quarter of the others.

Selling: 0.47 R (the first ticks clear higher), rising to 0.63 R by the end. Contracts of up to 50 ticks.
"""
from .p_common_field import FieldBot


class Policy(FieldBot):
    timers = (60,)
    knots = ((0, .47), (.2, .49), (.5, .52), (.7, .55), (.8, .60), (.95, .63))

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        if not self.at(rid, remaining, 60):
            return None
        if not owned:
            if not (multi and cust >= 250 and self.rng.random() < .5):
                return None
            amount = cash * min(.95, self.rng.uniform(.74, .82))
        else:
            if not (cust >= 115 and progress >= .15 and self.rng.random() < .25):
                return None
            amount = cash * self.rng.uniform(.60, .78)
        return int(amount) if amount > high else None
