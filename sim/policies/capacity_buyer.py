from .variants import Lock


class Policy(Lock):
    """Request the smaller of 250 units and half of the cheapest drill across all owned stores.

    premium overrides the default list-plus-three offer and ticks sets the horizon.
    """
    style = "capacity"
    def offer_extra(self, p, q):
        return 3 if self.premium is None else self.premium
