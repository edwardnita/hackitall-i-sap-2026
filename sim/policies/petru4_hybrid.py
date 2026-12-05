"""Petru4 variants that never leave the auction empty-handed.

Petru4 plays the trading phase better than Hybrid Pricing but, against strong fields, ends about one
game in six with no outpost, scoring almost nothing that round. Two fixes, tested side by side:

- Policy (petru4_hybrid): Hybrid Pricing's auction, which almost never ends empty, then Petru4's play.
  Petru4 still values every batch, so its play keeps the site values and zone links it relies on.
- Safe (petru4_safe): Petru4's own auction with a safety net. Once half the lots have gone and it still
  holds nothing, it bids firmly on the best lot of each batch until it owns one.
"""
from .common import rounded
from .hybrid_pricing import Policy as HybridPricing
from .petru4_base import Policy as Petru4


class Policy:
    tick_zero = True
    shield_at_award = True
    timers = HybridPricing.timers

    def __init__(self, playing_ticks=None):
        self.auction = HybridPricing(playing_ticks)
        self.play = Petru4(playing_ticks or 500)

    def reset(self, view):
        self.auction.reset(view)
        self.play.reset(view)

    def on_auction(self, view):
        if view.get("auction") and view.get("auctions"):
            self.play.on_auction(view)   # valuation only; its bid is not sent
        return self.auction.on_auction(view)

    def on_bid_result(self, rid, amount, status):
        self.auction.on_bid_result(rid, amount, status)

    def on_award(self, view):
        return self.play.on_award(view)

    def on_response(self, action, status, body):
        self.play.on_response(action, status, body)

    def on_tick(self, view):
        return self.play.on_tick(view)


class Safe(Petru4):
    rescue_after = 0.5     # share of lots gone before the safety net starts
    rescue_floor = 0.30    # opening bid as a share of the starting balance, rising to all spare cash

    def on_auction(self, view):
        bid = super().on_auction(view)
        if bid is not None or not view.get("auction"):
            return bid
        return self._rescue(view)

    def _rescue(self, view):
        lot = view["auction"]
        now = view["nowMs"]
        if self.owned + len(self.leads) > 0 or lot["currentLeader"] == self.name:
            return None
        if lot["endsAtEpochMs"] - now > 140 or now - self.last_bid < self.settings["bidCooldownMs"]:
            return None
        total = len(self.shelves)
        after = self.left - len(view["auctions"])     # lots still to come after this batch
        gone = 1 - after / max(1, total)
        if gone < self.rescue_after:
            return None
        # One lot per batch: the one Petru4 values most among those not already led by us.
        open_lots = [a for a in view["auctions"] if a["currentLeader"] != self.name and not a.get("restricted")]
        if not open_lots or lot["storeName"] != max(open_lots, key=lambda a: (self.values.get(a["storeName"], 0), a["storeName"]))["storeName"]:
            return None
        start = self.settings["startingBalance"]
        spare = view["me"]["balance"] - 0.07 * start
        urgency = min(1.0, (gone - self.rescue_after) / (1 - self.rescue_after))
        target = start * self.rescue_floor + urgency * max(0, spare - start * self.rescue_floor)
        high = lot["currentHighBid"]
        bid = min(int(spare), self.settings["maxBid"], max(high + 1, rounded(target)))
        if bid <= high or bid < self.settings["minBid"]:
            return None
        self.last_bid = now
        return bid
