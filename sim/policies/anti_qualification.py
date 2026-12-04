"""Save an auction slot for a late outpost when several teams still lack one."""

from math import ceil

from .rival_best import Policy as Generalist


class Policy(Generalist):
    def _auction_bid(self, lot, slack, rounds):
        ordinary = super()._auction_bid(lot, slack, rounds)
        left = len(self.remaining)
        owned = len(self.own)
        if owned >= self.slots:
            return None
        if owned and left > max(5, ceil(1.25 * max(1, self.at_risk - 1))):
            return None
        if ordinary is not None and not owned and left > max(4, self.at_risk):
            return ordinary
        if left <= max(5, self.at_risk) and lot["currentLeader"] != self.name:
            ask = max(lot["currentHighBid"] + 1, self.settings["minBid"])
            daily, flow = self.site[lot["storeName"]]
            reserve = ceil((self.opening_flow + flow) * (self.minimum + 2) * 2)
            cap = min(self.cash - reserve, self.settings["maxBid"])
            if ask <= cap and (slack <= 900 or not lot["currentHighBid"]):
                return daily, 0, cap if slack <= 900 else min(cap, max(ask, reserve))
        return ordinary
