"""Choose an opening duration by the capital it makes available for the next order."""
from .versions.ours_v2 import Ours


class Policy(Ours):
    def _order(self, sid, quantity, target, tick, remaining, budget, free, contracts, actions):
        limit = self.limit
        if tick < 20 and quantity > 0 and self.minimum > 0 and limit >= 3:
            price = self.minimum + 1
            # A short contract frees prepayment but loses one delivery. Compare
            # daily gross margin, with volume bounded by both cash and real demand.
            def early_margin(duration):
                q = min(quantity, budget // (price * duration))
                return q * (target * (duration - 1) / duration - price)
            best = max(range(2, min(limit, remaining, 20) + 1), key=early_margin, default=limit)
            self.limit = min(limit, best)
        try:
            return super()._order(sid, quantity, target, tick, remaining, budget, free, contracts, actions)
        finally:
            self.limit = limit
