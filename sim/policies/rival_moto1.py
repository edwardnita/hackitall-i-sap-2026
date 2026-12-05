"""Replica of the "Moto 1" seat from practice game 15 (last, 0.51M), rebuilt from the organisers' recording.

Auction. One outpost only. From the tenth lot on it places a single bid of 76,000 to 80,000 about 0.85 s before
close on a lot that reaches two zones (76,381 lost, 79,602 won).

Selling and supply. The Diana 1 idea (see rival_diana1.Tracker) on 3-tick contracts with a tip of 1, idle price 68.

Weak: the original spent nearly all its income on overlapping 3-tick contracts that delivered far more than it
sold, which is why it finished last. That waste is not reproduced, so this replica scores higher than the original.
"""
from .rival_diana1 import Tracker


class Policy(Tracker):
    timers = (850,)
    want = 1
    idle_price = 68
    low = 30
    buffer = .10
    tip = 1
    dmin, dmax = 3, 3

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        if progress < .33 or not multi or remaining != 850 or not self.once(rid, 0):
            return None
        return self.rng.uniform(76000, 80000)
