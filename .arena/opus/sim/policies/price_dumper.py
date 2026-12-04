from .trading import Trader


class Policy(Trader):
    """Charge one in shared zones and fund demand at that price.

    ticks sets the horizon and bid_scale controls the ordinary acquisition ceiling.
    """
    style = "dump"

    def price(self, t, s, mem, parts, x, e, sold, v):
        if mem["shared"]:
            return 1
        return super().price(t, s, mem, parts, x, e, sold, v)
