from .variants import Fallback


class Policy(Fallback):
    """Raise early asks below valuation, overbook parallel lots, and seek bargains after 65% close.

    ticks controls valuation and premium can change subsequent retail supply offers.
    """
    style = "spoiler"
    def bid(self, a, remaining, opening):
        if len(self.mine) >= self.au["maxStoresPerTeam"] or a["roundId"] in self.accepted or a["currentLeader"] == self.name:
            return
        value = self.value(a["storeName"])[0]
        if self.h < .65:
            cap = min(.7 * self.cash, .3 * value)
            if value >= max((v[0] for v in self.values.values()), default=0) and len(self.values) > 1:
                return
        else:
            cap = max(self.au["minBid"], a["currentHighBid"] + 1)
        if self.au["minBid"] <= cap <= self.cash and cap > a["currentHighBid"]:
            return int(min(cap, self.au["maxBid"]))
