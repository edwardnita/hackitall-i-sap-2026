from .variants import Lock


class Policy(Lock):
    """Request both cheapest drills up to cash at list plus five for maximum legal duration.

    premium overrides five and trade_duration can shorten the commitment.
    """
    style = "hoard"
    max_chunks = 2

    def offer_extra(self, p, q):
        return 5 if self.premium is None else self.premium
