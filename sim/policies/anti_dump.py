"""Sell at one credit in short pulses to trigger the defender's dump timer."""

from .rival_best import Policy as Generalist


class Policy(Generalist):
    def _shared(self, sid):
        return any(self.play_owners[other] != self.name
                   for z in self.play_members[sid] for other in self.zone_shops[z])

    def _price_override(self, sid, tick, available, curve, actual, target, remaining):
        if (2 <= tick <= 150 and remaining > 41 and tick % 7 in (2, 3)
                and available >= max(1, curve[1] * .33) and self._shared(sid)):
            return 1, target, False
        return actual, target, False
