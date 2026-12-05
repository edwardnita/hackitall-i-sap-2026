"""Replica of the "Wildcard 1" seat from practice game 15 (8th, 1.61M), rebuilt from the organisers' recording.

Auction. Wildcard 1 buys the first two lots whatever they cost. On its first outpost it outbids the leader by a
few units 2.34, 1.69, 1.03 and 0.32 s before close; on its second it raises by about 3.7% of its cash 2.62 s and
again 0.06 s before close, down to its last few hundred (it paid 33,937 and 65,679 and started trading with 384).

Selling and supply are the Diana 1 style (see rival_diana1.Tracker), but from an empty wallet: its idle price is
69, just above the reservation price, its contracts are 3 ticks long until the cash builds up, and its rating fell
to 1.7 on the outpost it could not stock before recovering. From tick 60 on it follows the same price floor.

Guessed: the cap on the first outpost (set to two thirds of the cash, so that the second remains affordable).
"""
from .rival_diana1 import Tracker


class Policy(Tracker):
    timers = (2620, 2340, 1690, 1030, 320, 60)
    idle_price = 69
    dmin, dmax = 3, 40

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        if not self.once(rid, remaining):
            return None
        if owned == 0 and remaining in (2340, 1690, 1030, 320):
            amount = high + self.rng.randint(2, 9)
            return amount if amount <= .67 * cash else None
        if owned == 1 and remaining in (2620, 60):
            amount = high + .0373 * cash
            return amount if amount <= cash - 300 else None
        return None
