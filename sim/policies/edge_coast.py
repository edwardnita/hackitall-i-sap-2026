"""Harvest when public rival ratings are already surrendering our shared traffic."""
from .versions.ours_v2 import Ours, nearest


class Policy(Ours):
    def reset(self, view):
        super().reset(view)
        self.history = []

    def on_tick(self, view):
        if view["phase"] == "PLAYING" and view["tick"] > self.last_tick:
            self.history.append({s["id"]: s["rating"] for s in view["stores"]})
            self.history = self.history[-9:]
        return super().on_tick(view)

    def _retail(self, sid, pools, zones, available, cost, remaining, tick, prices):
        result = super()._retail(sid, pools, zones, available, cost, remaining, tick, prices)
        if len(self.history) < 9 or not sum(pools) or result[2]:
            return result
        old, now = self.history[0], self.history[-1]
        surrender = 0.
        for zone, pool in zip(zones, pools):
            rivals = [i for i in self.peers[zone] if self.owners[i] != self.name]
            if rivals and sum(old[i] - now[i] for i in rivals) > .08 * len(rivals):
                surrender += pool
        share = surrender / sum(pools)
        target = nearest(result[1] + share * max(0, (self.reservation + cost) / 2 - result[1]))
        return self._shelf_price(pools, available, target), target, False
