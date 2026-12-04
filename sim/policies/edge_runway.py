"""Buy just the residual demand after projecting all paid deliveries through the finish."""
from math import ceil

from .versions.ours_v2 import Ours


class Policy(Ours):
    def on_tick(self, view):
        self.stock = {s["storeId"]: s["usedShelfSpace"] for s in view["market"]["stores"]}
        return super().on_tick(view)

    def _order(self, sid, quantity, target, tick, remaining, budget, free, contracts, actions):
        if 2 <= remaining <= 20 and sid in self.sales and self.sales[sid] > 0:
            lines = [c for c in contracts if c["storeId"] == sid and c["status"] == "ACTIVE"]
            stock = self.stock[sid]
            sales = self.sales[sid]
            shelf = self.shelves[self.names[sid]]
            required = 0
            # A new order cannot deliver at offset 1. Shortages carry no backlog.
            for offset in range(1, remaining + 1):
                arrivals = sum(c["quantityPerTick"] for c in lines if c["endTick"] >= tick + offset)
                stock = min(shelf, stock + arrivals) - sales
                if stock < 0:
                    if offset > 1:
                        required -= stock
                    stock = 0
            quantity = min(quantity, ceil(required / (remaining - 1)))
        return super()._order(sid, quantity, target, tick, remaining, budget, free, contracts, actions)
