"""Replica of the "Moto 1" seat from practice game 15 (last, 0.51M), rebuilt from the organisers' recording.

Auction. One outpost only. From the tenth lot on it places a single bid of 76,000 to 80,000 about 0.85 s before
close on a lot that reaches two zones (76,381 lost, 79,602 won).

Selling and supply. The Diana 1 idea (see rival_diana1.Tracker), idle price 68, but supplied by one new 3-tick
contract every tick for half the demand: each is paid for 3 ticks and delivers twice, so a unit costs 1.5x the
list price (about 32 against a selling price of 35). That is why it finished last.
"""
from .rival_diana1 import Tracker


class Policy(Tracker):
    timers = (850,)
    want = 1
    idle_price = 68
    low, top = 34, 47           # recorded: 30-35 to tick 300, then +6 per 100 ticks (41 at 400, 47 at 500)
    ramp_start, ramp_ticks = .56, 16
    buffer = .10
    tip = 0
    dmin, dmax = 3, 3
    rolling = True              # one 3-tick contract per tick for half the demand (296 of its 361 contracts)
    cancel_before_end = False   # it cancelled nothing but two queued orders

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        if progress < .33 or not multi or remaining != 850 or not self.once(rid, 0):
            return None
        return self.rng.uniform(76000, 80000)
