"""Leave a contested site to the field when its economic twin still awaits auction."""
from .versions.ours_v2 import Ours


class Policy(Ours):
    def _auction_choice(self, rounds, now, deadline):
        bid = super()._auction_choice(rounds, now, deadline)
        if not bid or self.urgent or len(rounds) != 1 or not rounds[0]["currentHighBid"]:
            return bid
        site = rounds[0]["storeName"]
        zones = set(self.members[site])
        future = [name for name, members in self.members.items() if name not in self.auctioned
                  and zones and set(members) == zones and self.shelves[name] >= self.shelves[site]]
        if not future:
            return bid
        rid, amount = bid
        # A future twin is a real option, but every remaining copy can still be bought.
        limit = int(amount / (1 + self.p.get("twin_discount", 1) * min(2, len(future))))
        return (rid, limit) if limit > rounds[0]["currentHighBid"] and limit >= self.settings["minBid"] else None
