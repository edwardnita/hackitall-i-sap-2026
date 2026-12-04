"""Make a previously qualified bidder use its full second-outpost ceiling."""

from .anti_auction_cap import Policy as CapReader
from .rival_best import Policy as Generalist


class Policy(CapReader):
    def _auction_bid(self, lot, slack, rounds):
        ordinary = Generalist._auction_bid(self, lot, slack, rounds)
        if (len(rounds) != 1 or not 750 <= slack <= 1250 or lot["currentLeader"] == self.name
                or len(self.own) >= self.slots):
            return ordinary
        leader = self._target(lot, owned=1)
        if leader is None:
            return ordinary
        cap = self._defender_cap(lot, leader)
        daily, _ = self.site[lot["storeName"]]
        bid = cap - 1
        if lot["currentHighBid"] < bid <= min(self.cash * .8, daily * (self.horizon - 2),
                                               self.settings["maxBid"]):
            return daily, 0, bid
        return ordinary
