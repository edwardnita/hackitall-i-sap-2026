"""Replica of the "Ra7van" seats in the 5 Dec practice game (1.54M and 1.71M): one late bid, long contracts.

Auction: watches the first fifth of the lots, then places a single bid about 1.1 s before a lot closes,
on some lots only. It spends at most 65% of its cash on both outposts: the first bid is its value for
the lot (or the high bid + 1 when that is close), the second is everything left of the 65% on a good
lot and a value bid on a small one.
Selling: quotes 999999 for two ticks while stock arrives, then slides from base + 6 to the base price
(34) by tick 30 and steps up to base + 10 after tick 400. Contracts at list + 1 with the two cheapest
suppliers, short at first and 50 ticks later; never cancels; holds under one tick of stock.
"""
from .g15_common import Replica


class Policy(Replica):
    event_only = False
    timers = (1100,)
    tip = 1
    block = 45
    parallel = 3
    buffer = .85
    budget = .65

    def bid(self, a, memo, high, balance, owned, left_ms):
        if "done" in memo or not 0 < left_ms <= 1100:
            return None
        memo["done"] = True
        if len(self.rounds_seen) <= .2 * len(self.zones_of) or self.rng.random() > .45:
            return None
        left = balance - (1 - self.budget) * self.start_balance
        customers = self.customers(a.get("storeName"))
        if owned and customers >= self.median_share():
            return left
        value = customers * self.rng.uniform(90, 230)
        if high + 1 > 1.3 * value:
            return None
        return min(max(high + 1, value), left)

    def quote_for(self, tick, clearing, memo):
        if tick < 2:
            return 999999
        base, t = self.base_price(), tick * 500 / self.ticks
        if "bias" not in memo:
            memo["bias"] = self.rng.choice((-1, 0, 0, 1))
        if t < 30:
            return base + round(6 * (1 - t / 30)) + memo["bias"]
        step = 0 if t < 100 else 2 if t < 250 else 5 if t < 350 else 7 if t < 400 else 10
        return base + step + (memo["bias"] if t < 100 else 0)

    def duration_for(self, tick, cover):
        return max(6, int(cover * self.rng.uniform(.5, 1.0)))
