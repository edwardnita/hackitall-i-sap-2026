"""Build rating with a sustained markdown while the defender is still investing."""

from .common import rounded
from .rival_best import Policy as Generalist


class Policy(Generalist):
    def _price_override(self, sid, tick, available, curve, actual, target, remaining):
        competitive = any(self.play_owners[other] != self.name and
                          self.recent_revenue.get(self.play_owners[other], 0) > 0
                          for z in self.play_members[sid] for other in self.zone_shops[z])
        if not competitive or tick > 195 or remaining <= 45 or self.ratings[sid] >= 4.97:
            return actual, target, False
        markdown = min(len(curve) - 1, max(self.minimum + 3, rounded(.48 * self.reserve_price)))
        if available < curve[markdown] * .92:
            # Reserve enough supply to quote the discount at reliable fill.
            return actual, min(target, markdown + 2), False
        return min(actual, markdown), min(target, markdown), False
