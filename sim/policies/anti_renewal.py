"""Contest public capacity releases as incumbent supply lines come due."""

from .common import order
from .rival_best import Policy as Generalist


class Policy(Generalist):
    def reset(self, view):
        super().reset(view)
        self.last_load = {}
        self.release_tick = {}

    def _extra_orders(self, view, drills, free, cash, shops, tick, remaining):
        active = {}
        for c in view["contracts"]["contracts"]:
            if c["status"] == "ACTIVE":
                key = c["supplierId"]
                active[key] = active.get(key, 0) + c["quantityPerTick"]
        result = []
        for drill in drills[:3]:
            key = drill["id"]
            rival = drill["usedCapacity"] - active.get(key, 0)
            released = self.last_load.get(key, rival) - rival
            self.last_load[key] = rival
            if released < max(8, drill["capacityPerTick"] // 22):
                continue
            if tick - self.release_tick.get(key, -20) < 4:
                continue
            duration = min(remaining, self.limit, 19)
            offer = drill["pricePerUnit"] + 4
            if duration < 2 or offer > 1_000_000 or offer >= self.reserve_price * .6:
                continue
            quantity = min(released, free[key], cash // max(1, offer * duration * 4))
            if quantity < 6:
                continue
            shop = max(shops, key=lambda s: s["shelfCapacity"] - s["usedShelfSpace"])
            result.append(order(shop["storeId"], key, quantity, duration, offer))
            free[key] -= quantity
            cash -= quantity * duration * offer
            self.release_tick[key] = tick
        return result, cash
