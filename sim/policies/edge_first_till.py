"""Let the higher-throughput shop seed its sister from the common till."""
from collections import ChainMap

from .versions.ours_v2 import Ours


class Policy(Ours):
    def on_tick(self, view):
        stores = view["market"]["stores"]
        self.first_shop = None
        if view["phase"] == "PLAYING" and view["tick"] < 20 and len(stores) == 2:
            def opening_flow(s):
                zones = self.members.get(s["storeName"], ())
                traffic = sum(self.population[z] / max(1, self.zone_counts[z]) for z in zones)
                return min(s["shelfCapacity"], traffic * self.demand / 2)
            ranked = sorted(stores, key=opening_flow, reverse=True)
            if opening_flow(ranked[0]) > 1.25 * opening_flow(ranked[1]):
                self.first_shop = ranked[0]["storeId"]
                self.opening_cash = view["me"]["balance"]
                view = ChainMap(dict(market=dict(view["market"], stores=ranked)), view)
        return super().on_tick(view)

    def _order(self, sid, quantity, target, tick, remaining, budget, free, contracts, actions):
        if sid == self.first_shop:
            budget = max(budget, self.opening_cash * 85 // 100)
        return super()._order(sid, quantity, target, tick, remaining, budget, free, contracts, actions)
