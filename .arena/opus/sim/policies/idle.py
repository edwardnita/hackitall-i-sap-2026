from .common import Model


class Policy(Model):
    """Bid the game minimum on an empty lot until qualified, then hold the cash.

    No strategy-specific parameters.
    """
    style = "idle"
    def bid(self, a, remaining, opening):
        if opening and not self.mine and not self.accepted and not a["currentHighBid"] and self.cash >= self.au["minBid"]:
            return self.au["minBid"]

    def on_tick(self, v):
        return ()
