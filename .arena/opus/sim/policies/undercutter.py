from .common import rounded
from .trading import Trader


class Policy(Trader):
    """Undercut the inferred zone price by discount (default 0.04).

    The price_scale and fulfillment priors calibrate the inferred price.
    """
    style = "undercutter"

    def __init__(self, discount=.04, **params):
        super().__init__(**params)
        self.discount = discount

    def price(self, t, s, mem, parts, x, e, sold, v):
        return rounded((1 - self.discount) * mem["inferred"])
