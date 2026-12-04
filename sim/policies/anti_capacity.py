"""Reserve the cheapest drill for much longer than the opening sales require."""

from math import ceil

from .common import order
from .rival_best import Policy as Generalist


class Policy(Generalist):
    def _extra_orders(self, view, drills, free, cash, shops, tick, remaining):
        drill = drills[0]
        key = drill["id"]
        available = free[key]
        if not available or available < drill["capacityPerTick"] * .08:
            return [], cash
        offer = drill["pricePerUnit"] + (4 if tick < 3 else 2)
        if offer > 1_000_000:
            return [], cash
        allowance = int(cash * (.68 if tick == 0 else .40))
        target = min(available, max(1, drill["capacityPerTick"] // 3))
        # Buy the opening block before spending spare receipts on longer locks.
        affordable_term = max(4, allowance // (offer * target))
        term = min(self.limit, remaining, 5 if tick == 0 else affordable_term)
        if term < 2:
            return [], cash
        qty = min(available, allowance // (term * offer))
        if qty < 8:
            return [], cash
        shop = max(shops, key=lambda s: s["shelfCapacity"] - s["usedShelfSpace"])
        actions = []
        # Three legs retain partial priority when another rival offers the same price.
        for legs in (3, 2, 1):
            chunk = ceil(qty / legs)
            actions.append(order(shop["storeId"], key, chunk, term, offer))
            free[key] -= chunk
            cash -= chunk * term * offer
            qty -= chunk
        return actions, cash
