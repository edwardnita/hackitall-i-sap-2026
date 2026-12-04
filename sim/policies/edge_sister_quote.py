"""Move rating toward the sister site with customers to win outside the shared zone."""
from .versions.ours_v2 import Ours, nearest


class Policy(Ours):
    def _retail(self, sid, pools, zones, available, cost, remaining, tick, prices):
        result = super()._retail(sid, pools, zones, available, cost, remaining, tick, prices)
        if remaining < 40 or result[2] or not available:
            return result
        sisters = [i for i, owner in self.owners.items() if owner == self.name and i != sid]
        if len(sisters) != 1:
            return result
        other = sisters[0]
        shared = set(zones).intersection(self.members.get(self.names[other], ()))
        if not shared:
            return result
        def outside_traffic(i):
            return sum(self.population[z] / len(self.peers[z]) for z in self.members[self.names[i]]
                       if z not in shared and any(self.owners[j] != self.name for j in self.peers[z]))
        ours, theirs = outside_traffic(sid), outside_traffic(other)
        if max(ours, theirs) < 1.5 * min(ours, theirs) + 10:
            return result
        # A markdown at the exporting shop buys one rating for all its zones.
        # Its sister recovers margin where their customer shares mostly offset.
        adjustment = -.08 if ours > theirs else .05
        target = max(1, nearest(result[1] + adjustment * self.reservation))
        return self._shelf_price(pools, available, target), target, False
