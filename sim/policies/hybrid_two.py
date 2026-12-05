"""Hybrid Pricing that does not settle for one outpost.

Plan 11 (5 Dec) showed where Hybrid Pricing misses the top 3: against the strongest bots it ended 70% of
games with one outpost (top 3 in 4% of those, 73% with two), while lots went unsold or sold for less than
its spare cash in nearly every such game. It waits for the best tenth of the lots and loses them to richer
bids. An outpost earns about 0.8M for a price of 1 to 90k, so an empty second slot costs far more than a
plain lot. The trading side is untouched; only the choice of lots changes.

- Any (hybrid_two_any): once it owns one, any lot with value is good enough for the second.
- Half (hybrid_two_half): the second must be in the better half, until few lots are left; then any.
- Open (hybrid_two_open): Any, and less picky about the first as well.
- Bargain (hybrid_two_bargain): takes a cheap first that the base bot would pass on, keeps the money for
  one of the best lots as the second, and accepts any lot when few are left.
"""
from math import floor

from .hybrid_pricing import Policy as HybridPricing


class Two(HybridPricing):
    patch = {}
    late_lots = 0          # lots still to come at or below which any lot will do for the second
    bargain_first = 0.0    # share of the starting balance offered for a first the base bot passes on

    def __init__(self, playing_ticks=None):
        super().__init__(playing_ticks)
        self.p = self.p | self.patch

    def _auction_batch(self, view, rounds):
        base = self.p["second_quantile"]
        if len(view["stores"]) - len(self.auctioned) <= self.late_lots:
            self.p["second_quantile"] = 0.0
        try:
            super()._auction_batch(view, rounds)
        finally:
            self.p["second_quantile"] = base

    def _raw_auction_choice(self, rounds, now, deadline):
        choice = super()._raw_auction_choice(rounds, now, deadline)
        settings = self.settings
        if choice or not self.bargain_first or self.owned_count or self.exposure or self.limit < 2:
            return choice
        cooldown = settings["bidCooldownMs"]
        # Only as the last action on the lot, so the price we see is as late as it gets.
        if now - self.last_bid_ms < cooldown or now + cooldown + self.p["bid_guard_ms"] < deadline:
            return None
        bid = min(floor(self.bargain_first * settings["startingBalance"]), self.cash, settings["maxBid"])
        best = None
        for lot in rounds:
            if lot["currentLeader"] == self.name or lot.get("status") == "CLOSED":
                continue
            value, units = self.lot_values[lot["roundId"]]
            if value <= 0 or bid < max(settings["minBid"], lot["currentHighBid"] + 1):
                continue
            if best is None or value > best[0]:
                best = (value, lot["roundId"], units)
        if best is None:
            return None
        self.pending_units[best[1]] = best[2]
        return best[1], bid


class Any(Two):
    patch = {"second_quantile": 0.0}


class Half(Two):
    patch = {"second_quantile": 0.5}
    late_lots = 6


class Open(Two):
    patch = {"second_quantile": 0.0, "site_quantile": 0.4}


class Bargain(Two):
    late_lots = 8
    bargain_first = 0.2
