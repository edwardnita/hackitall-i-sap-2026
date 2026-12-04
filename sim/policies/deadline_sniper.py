from .trading import Trader


class Policy(Trader):
    """Bid the ordinary store ceiling deadline_ms before close (default 150).

    bid_scale controls the maximum first-price payment.
    """
    style = "sniper"
    timers = (150,)

    def __init__(self, deadline_ms=150, **params):
        super().__init__(**params)
        self.timers = (deadline_ms,)

    def bid(self, a, remaining, opening):
        cap = self.ceiling(a["storeName"], a["roundId"])
        if remaining == self.timers[0] and a["currentLeader"] != self.name and cap >= max(self.au["minBid"], a["currentHighBid"] + 1):
            return cap
