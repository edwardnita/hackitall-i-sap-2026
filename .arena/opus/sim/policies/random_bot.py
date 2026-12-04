from math import ceil
from .trading import Trader


class Policy(Trader):
    """Use seed for random affordable bids, positive integer prices, suppliers and volumes.

    ticks and duration_fraction determine the planned contract duration.
    """
    style = "random"
    def bid(self, a, remaining, opening):
        lo = max(self.au["minBid"], a["currentHighBid"] + 1)
        hi = min(self.au["maxBid"], self.cash // 3)
        if opening and len(self.mine) < self.au["maxStoresPerTeam"] and lo <= hi and self.rng.random() < .35:
            return self.rng.randint(lo, hi)

    def price(self, t, s, mem, parts, x, e, sold, v):
        return self.rng.randint(1, max(1, ceil(self.R)))
