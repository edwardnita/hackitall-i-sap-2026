"""Scratch ablation variants of ours_v2 (rival diagnosis). Registered as ours_v9N by the harness.

Each variant changes exactly one behaviour of ours_v2 and nothing else.
"""
from .versions.ours_v2 import Ours as Base


class CapFractions(Base):
    """team_x2's spending ceiling: at most 32% of cash on the first outpost, 40% on the second."""

    def _auction_choice(self, rounds, now, deadline):
        bid = super()._auction_choice(rounds, now, deadline)
        if not bid:
            return None
        rid, amount = bid
        limit = int(self.cash * (0.40 if self.owned_count else 0.32))
        lot = next((r for r in rounds if r["roundId"] == rid), None)
        amount = min(amount, limit)
        if lot is None or amount <= lot["currentHighBid"] or amount < self.settings["minBid"]:
            return None
        return rid, amount


class CapTight(Base):
    """Roughly what team_x2 actually pays: never more than 12,000 for one outpost."""
    LIMIT = 12000

    def _auction_choice(self, rounds, now, deadline):
        bid = super()._auction_choice(rounds, now, deadline)
        if not bid:
            return None
        rid, amount = bid
        lot = next((r for r in rounds if r["roundId"] == rid), None)
        amount = min(amount, self.LIMIT)
        if lot is None or amount <= lot["currentHighBid"] or amount < self.settings["minBid"]:
            return None
        return rid, amount


class MidpointPrice(Base):
    """team_x2/x3 pricing: sell at the monopoly midpoint, never discount to buy rating."""

    def __init__(self, params=None):
        super().__init__(dict(params or {}, build_discount=0.0))


class PickySites(Base):
    """team_x2's patience: only bid on a lot that is in the best 10% of the sites still to come."""

    def __init__(self, params=None):
        super().__init__(dict(params or {}, site_quantile=0.90))


VARIANTS = {"ours_v94": PickySites, "ours_v91": CapFractions, "ours_v92": CapTight, "ours_v93": MidpointPrice}
