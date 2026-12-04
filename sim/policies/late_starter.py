from .trading import Trader


class Policy(Trader):
    """Participate in auctions normally and start fixed-price trading at start_tick (default five).

    ticks sets the horizon and premium overrides the list offer.
    """
    style = "fixed"
    def __init__(self, start_tick=5, **kwargs):
        super().__init__(start_tick=start_tick, **kwargs)
