"""Mark down only enough to rescue already-paid units from the next delivery."""
from math import ceil

from .versions.ours_v2 import Ours, nearest, willing


class Policy(Ours):
    def on_tick(self, view):
        self.following = {}
        for c in view["contracts"]["contracts"]:
            if c["status"] == "ACTIVE" and c["endTick"] >= view["tick"] + 2:
                sid = c["storeId"]
                self.following[sid] = self.following.get(sid, 0) + c["quantityPerTick"]
        return super().on_tick(view)

    def _retail(self, sid, pools, zones, available, cost, remaining, tick, prices):
        price, target, shield = super()._retail(sid, pools, zones, available, cost, remaining, tick, prices)
        shelf = self.shelves[self.names[sid]]
        clearance = available + self.following.get(sid, 0) - shelf
        if shield or remaining <= 1 or clearance <= willing(pools, price, self.reservation):
            return price, target, shield
        # The next delivery replaces these units for free. Discount only if
        # higher receipts now cover the value of any units sold beyond that point.
        best = (0., price)
        old_units = min(available, willing(pools, price, self.reservation))
        floor_price = max(1, min(price, nearest(self.reservation / 2)) - 1)
        stop = min(price, ceil(self.reservation))
        stride = max(1, ceil((stop - floor_price) / 128))
        for candidate in range(floor_price, stop, stride):
            sold = min(available, willing(pools, candidate, self.reservation))
            gain = sold * candidate - old_units * price - cost * max(0, sold - clearance)
            best = max(best, (gain, candidate))
        return best[1], target, False
