"""Keep affordable fallback bids on multiple parallel lots when displaced."""

from math import floor

from .rival_best import Policy as Generalist


class Policy(Generalist):
    def _auction_bid(self, lot, slack, rounds):
        if len(rounds) == 1:
            return super()._auction_bid(lot, slack, rounds)
        if len(self.own) >= self.slots or lot["currentLeader"] == self.name:
            return None
        leaders = sum(other["currentLeader"] == self.name for other in rounds)
        if len(self.own) + leaders >= self.slots and lot["roundId"] not in self.batch_bids:
            return None
        site, flow = self.site[lot["storeName"]]
        ask = max(lot["currentHighBid"] + 1, self.settings["minBid"])
        reserve = (self.opening_flow + flow) * (self.minimum + 2) * 4
        cap = floor(min(self.cash - reserve, self.settings["maxBid"],
                        max(ask if not self.own and self.at_risk >= len(self.remaining) else 0,
                            site * self.horizon * .45)))
        if ask > cap or (ask >= cap * .7 and slack > 900):
            return None
        bid = cap if slack <= 325 else min(cap, ask + max(0, cap // 70))
        return site / max(1, ask), 0, bid
