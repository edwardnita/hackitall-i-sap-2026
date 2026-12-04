from math import ceil
from .common import willing
from .trading import Trader


class Policy(Trader):
    """Fund ten early ticks at half reservation less five, quoting the discount at full projected fill.

    ticks sets the horizon and elasticity sets the reservation-price prior.
    """
    style = "raid"

    def price(self, t, s, mem, parts, x, e, sold, v):
        if mem["shared"] and t < 10:
            low = max(1, ceil(.5 * self.R) - 5)
            if x >= willing(parts, low, self.R):
                return low
        return super().price(t, s, mem, parts, x, e, sold, v)

    def desired(self, parts, e, mem, t):
        if mem["shared"] and t < 10:
            return willing(parts, max(1, ceil(.5 * self.R) - 5), self.R)
        return super().desired(parts, e, mem, t)
