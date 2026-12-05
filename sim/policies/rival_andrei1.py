"""Replica of the "Andrei 1" seat in the 5 Dec practice game: the escalator.

Auction: opens every lot at 50 the moment it appears, answers each rival bid on the next snapshot with
1.5 x the high bid - 25, and stops at a private value for the lot (about 158 per expected customer
minus 7,300; the same zone gave the same stop within 1%). Stops for good once it owns two outposts.
Selling: 75 for two ticks while the first stock arrives, then the revenue-maximising price (34 on that
map) plus one every fifth of the game; lists + 1 with the two cheapest suppliers; every contract is
cancelled one tick before it ends and replaced.
"""
from .g15_common import Replica, half_up


class Policy(Replica):
    tip = 1
    buffer = .8
    cancel_before_end = True
    cancel_queued = True

    def bid(self, a, memo, high, balance, owned, left_ms):
        if not high:
            return 50
        if "cap" not in memo:
            value = 158 * self.customers(a.get("storeName")) - 7300
            memo["cap"] = max(.03 * self.start_balance, value) * self.rng.uniform(.97, 1.03)
        return min(max(half_up(1.5 * high - 25), high + 1), int(memo["cap"]))

    def base_price(self):
        steps = 0 if self.tick < .1 * self.ticks else 1 + int((self.tick - .1 * self.ticks) // (.2 * self.ticks))
        return super().base_price() + steps

    def quote_for(self, tick, clearing, memo):
        self.tick = tick
        if tick < 2:
            return half_up(1.147 * self.reservation)     # 75: above what anyone pays, a placeholder
        return self.base_price()

    def duration_for(self, tick, cover):
        return max(5, int(cover))
