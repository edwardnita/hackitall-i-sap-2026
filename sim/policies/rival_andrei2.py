"""Replica of the "Andrei 2" seat in the 5 Dec practice game (2nd, 2.29M): late fixed bids, cash-poor start.

Auction: nothing until 0.86 s before a lot closes. First outpost: only two-zone lots, one bid of all
cash minus a 21.6% reserve (78,424), and only while the high bid is far below it. Second outpost: one
bid of all cash minus a 9.4% reserve (12,204), 0.3-0.9 s before the close, on lots with at least a
median customer base, whenever the high bid is still lower. It started trading with 9,372.
Selling: the price that clears the stock it can afford (75 falling to 34 over ~20 ticks, with noisy
probes), then 34 plus one every fifth of the game. Contracts of at most ~20 units with the two cheapest
suppliers at list price, as long as cash covers (5 ticks at first, 50 from tick ~100); every contract
is cancelled one tick before it ends and replaced; orders a full supplier did not start are cancelled.
"""
from .g15_common import half_up
from .rival_andrei1 import Policy as Escalator


class Policy(Escalator):
    event_only = False
    timers = (860, 600)
    tip = 0
    tight_tip = 1
    buffer = 1.2
    buffer_needs = 8
    first_reserve, second_reserve = .21576, .09372

    def bid(self, a, memo, high, balance, owned, left_ms):
        if "done" in memo:
            return None
        if not owned:
            two_zone = len(a.get("zoneNames") or ()) >= 2
            if two_zone and 0 < left_ms <= 860:
                amount = int(balance - self.first_reserve * self.start_balance)
                memo["done"] = True
                return amount if high < .6 * amount else None
            if two_zone or any(len(z) >= 2 for z in self.zones_of.values()) and len(self.rounds_seen) < .6 * len(self.zones_of):
                return None
        if not 0 < left_ms <= 600 or self.customers(a.get("storeName")) < self.median_share():
            return None
        memo["done"] = True
        reserve = self.second_reserve * self.start_balance
        return int(balance - reserve) if owned else int(.566 * balance)

    def quote_for(self, tick, clearing, memo):
        self.tick = tick
        base = self.base_price()
        if tick < 2:
            return half_up(1.147 * self.reservation)
        price = max(base, int(clearing) + 1)
        if tick < .08 * self.ticks:
            if price > base:
                price = max(base, price + self.rng.randint(-3, 3))
            elif self.rng.random() < .15:
                price = base + self.rng.randint(2, 17)
        return min(price, half_up(1.147 * self.reservation))
