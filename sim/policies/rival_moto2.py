"""Replica of the "Moto 2" seat from practice game 15 (6th, 1.91M), rebuilt from the organisers' recording.

Auction. Moto 2 waits for the last 43% of the lots and then tops a standing bid by exactly 800, very late (0.05 s
before close on one lot, 0.54 s on the other). It won both of its outposts that way (58,572 and 19,484).

Selling. The Diana 1 idea (see rival_diana1.Tracker) with thinner margins for error: price follows the shelf, floor
about 30 early and rising late, but its idle price is only 40, so an empty shelf costs it rating (39 stockout ticks).

Supply. Always offers 23 to the 20-priced suppliers (a tip of 3), contracts of 5 ticks at first, then 10, then 20,
never cancels (478 contracts, none cancelled), and keeps almost no shelf buffer.

Guessed: which lots it chooses to top (a coin flip here) and its ceiling (62% of cash).
"""
from .rival_diana1 import Tracker


class Policy(Tracker):
    timers = (540, 50)
    idle_price = 40
    low = 31
    buffer = .10
    tip = 3
    list_cap = 20
    dmin, dmax = 5, 20
    cancels = False

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        if progress < .57:
            return None
        if rid not in self.plan:
            self.plan[rid] = (self.rng.choice(self.timers), self.rng.random() < .5)
        when, keen = self.plan[rid]
        if remaining != when or not self.once(rid, 0):
            return None
        if high >= 10000 and keen and high + 800 <= .62 * cash:
            return high + 800
        if high == 0 and progress >= .88 and owned == 0:
            return 12000
        return None
