from .common import rounded
from .trading import Trader


class Policy(Trader):
    """Sell at one third of reservation throughout shared-zone trading.

    elasticity sets the reservation-price prior and bid_scale scales auction ceilings.
    """
    style = "drain"

    def price(self, t, s, mem, parts, x, e, sold, v):
        if mem["shared"]:
            return rounded(self.R / 3)
        return super().price(t, s, mem, parts, x, e, sold, v)
