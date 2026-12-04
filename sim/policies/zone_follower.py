from .common import rounded
from .trading import Trader


class Policy(Trader):
    """Match the zone price inferred from own fill and unclipped rating changes.

    price_scale and the fulfillment priors calibrate inference. ticks and bid_scale control acquisition.
    """
    style = "follower"

    def price(self, t, s, mem, parts, x, e, sold, v):
        return rounded(mem["inferred"])
