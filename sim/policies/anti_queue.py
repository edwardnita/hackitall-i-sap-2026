"""Bid above forecast queued supply and recycle the reservation after a contested activation."""

from .common import order
from .rival_best import Policy as Generalist


class Policy(Generalist):
    def reset(self, view):
        super().reset(view)
        self.order_tick = -10

    def _extra_orders(self, view, drills, free, cash, shops, tick, remaining):
        d = drills[0]
        key = d["id"]
        actions = []
        duration = min(2, self.limit)
        offer = d["pricePerUnit"] + 5
        for c in view["contracts"]["contracts"]:
            if (c["supplierId"] == key and c["durationTicks"] == 2
                    and c["offeredPrice"] == offer and c["status"] == "ACTIVE"):
                actions.append(dict(type="cancel", contractId=c["contractId"]))
                free[key] += c["quantityPerTick"]
        # Alternate the contested windows to let cheaper rival plans re-enter.
        if duration < 2 or remaining < 2 or tick - self.order_tick < 3 or offer > 1_000_000:
            return actions, cash
        lot = free[key]
        qty = min(lot, cash * (75 if tick < 2 else 32) // (100 * offer * duration))
        if qty < max(4, d["capacityPerTick"] // 20):
            return actions, cash
        shop = max(shops, key=lambda s: s["shelfCapacity"])
        self.order_tick = tick
        free[key] -= qty
        cash -= qty * offer * duration
        actions.append(order(shop["storeId"], key, qty, duration, offer))
        return actions, cash
