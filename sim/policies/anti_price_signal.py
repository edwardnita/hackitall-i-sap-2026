"""Alternate scarce high-price sales and cheap full service in overlapping zones."""

from .common import rounded
from .rival_best import Policy as Generalist


class Policy(Generalist):
    def _price_override(self, sid, tick, available, curve, actual, target, remaining):
        if not self._shared(sid) or remaining <= 45 or tick < 3 or not available:
            return actual, target, False
        # The previous tick's weighted mean gives a poor forecast of either the
        # next selling price or the share of sales in each zone.
        cheap = min(len(curve) - 1, max(1, rounded(.25 * self.reserve_price)))
        high = min(len(curve) - 1, max(1, rounded(.78 * self.reserve_price)))
        if tick % 4 == 0 and available >= max(1, .40 * curve[cheap]):
            return cheap, target, False
        if tick % 4 == 1 and curve[high]:
            return high, target, False
        return actual, target, False
