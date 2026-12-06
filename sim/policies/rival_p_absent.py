"""A seat that never bids and never trades: the three Stefan seats of practice game 17 (100,000 each, no bid in the
recording). `idle` is not used because it buys a one-credit outpost. See docs/RIVALS-PRACTICE.md, "Field"."""


class Policy:
    tick_zero = True
    timers = ()

    def __init__(self, ticks=500, seed=None):
        self.T = ticks

    def reset(self, v):
        pass

    def on_auction(self, v):
        return None

    def on_tick(self, v):
        return iter(())
