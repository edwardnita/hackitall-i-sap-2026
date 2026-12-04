from .common import rounded, willing
from .trading import Trader


class Policy(Trader):
    """Fund a 15% local discount for 20 ticks in games of at least 300 ticks, subject to 95% fill.

    ticks sets the horizon and price_scale calibrates the inferred local price.
    """
    style = "reputation"

    def price(self, t, s, mem, parts, x, e, sold, v):
        if mem["shared"] and self.T >= 300 and t < 20:
            low = max(1, rounded(.85 * mem["inferred"]))
            if x >= .95 * willing(parts, low, self.R):
                return low
        return super().price(t, s, mem, parts, x, e, sold, v)

    def desired(self, parts, e, mem, t):
        if mem["shared"] and self.T >= 300 and t < 20:
            return willing(parts, max(1, rounded(.85 * mem["inferred"])), self.R)
        return super().desired(parts, e, mem, t)
