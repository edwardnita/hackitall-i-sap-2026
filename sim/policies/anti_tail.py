"""Buy reputation immediately before the defender switches to margin pricing."""

from .common import rounded
from .rival_best import Policy as Generalist


class Policy(Generalist):
    def _price_override(self, sid, tick, available, curve, actual, target, remaining):
        if not 30 <= remaining <= 88 or not self._shared(sid):
            return actual, target, False
        price = min(len(curve) - 1, max(self.minimum + 2, rounded(.45 * self.reserve_price)))
        if available < .80 * curve[price]:
            return actual, min(target, price + 2), False
        return min(actual, price), min(target, price), False
