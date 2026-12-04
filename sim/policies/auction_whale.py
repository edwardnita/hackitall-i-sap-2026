from .trading import Trader


class Policy(Trader):
    """Bid fraction of all cash (default 1.0) on the first eligible above-median projected lot.

    ticks sets the horizon used to value candidates.
    """
    style = "whale"
    def __init__(self, fraction=1.0, **params):
        super().__init__(**params)
        self.fraction = fraction

    def bid(self, a, remaining, opening):
        if not opening or self.mine:
            return
        values = sorted(self.value(s)[0] for s in self.remaining)
        cap = int(min(self.au["maxBid"], self.fraction * self.cash))
        if self.value(a["storeName"])[0] >= values[len(values) // 2] and cap >= max(self.au["minBid"], a["currentHighBid"] + 1):
            return cap
