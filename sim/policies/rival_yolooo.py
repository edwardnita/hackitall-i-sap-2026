"""Replica of the "Yolooo 1" seat in the 5 Dec practice game (1.14M): cheap ladder bids, fixed price.

Auction: 1.5 s into a lot it bids 6% of the starting cash (6,000) and, each time it is outbid, the next
multiple of 3,000, up to 21,000. It won two outposts at 15,000 and 9,000.
Selling: a fixed 34 (the revenue-maximising price) all game. 50-tick contracts with the cheapest
supplier, never cancelled. It starts with a quarter of the demand and adds a few units every other tick
while the shelf is empty, so it is sold out for most of the first 50 ticks and overstocked later.
"""
from .g15_common import Replica


class Policy(Replica):
    event_only = False
    timers = (8500,)
    block = 30
    parallel = 1
    buffer = 1.5
    fallback_suppliers = 1

    def bid(self, a, memo, high, balance, owned, left_ms):
        if self.round_ms - left_ms < 1500 or left_ms <= 0:
            return None
        unit = .03 * self.start_balance
        amount = 2 * unit if high < 2 * unit else (high // unit + 1) * unit
        return amount if amount <= 7 * unit else None

    def wanted(self, tick, memo, demand, next_supply, next_stock, cover):
        if not tick:
            return 0
        if not next_supply:
            return demand / 4
        if next_stock <= 0:
            return max(3, demand * .04) if tick % 2 else 0
        return min(self.block, super().wanted(tick, memo, demand, next_supply, next_stock, cover))
