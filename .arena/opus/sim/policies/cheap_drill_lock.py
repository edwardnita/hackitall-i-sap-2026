from .variants import Lock


class Policy(Lock):
    """Buy retail-sized flow from the cheapest drill for maximum legal duration.

    premium overrides the default list-plus-two offer and ticks sets the horizon.
    """
    style = "lock"
    def offer_extra(self, p, q):
        return 2 if self.premium is None else self.premium
