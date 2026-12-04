"""Keep a steady selling price to compress the defender's calibration range."""

from .common import rounded
from .rival_best import Policy as Generalist


class Policy(Generalist):
    def _price_override(self, sid, tick, available, curve, actual, target, remaining):
        if not self._shared(sid) or remaining <= 8:
            return actual, target, False
        band = min(len(curve) - 1, max(self.minimum + 2, rounded(.61 * self.reserve_price)))
        if available and available >= curve[band]:
            return band, band, False
        return actual, band, False
