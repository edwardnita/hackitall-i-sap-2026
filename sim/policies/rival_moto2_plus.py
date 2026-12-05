"""Moto 2 with late fallback bids, a shelf buffer, and supplier failover."""

from .rival_diana1 import Tracker
from .rival_diana1_plus import Plus
from .rival_moto2 import Policy as Moto2


class Policy(Plus, Moto2):
    replica = Moto2
    grab_ms = 540
    cap_share = .62
    idle_price = Tracker.idle_price
    buffer = .25
    cancel_before_end = True

    def reset(self, v):
        super().reset(v)
        if self.list_cap is not None:
            self.list_cap = max(self.list_cap, self.cheapest)

    def supplier_for(self, qty, used, tick):
        # Keep the usual cheap, tipped orders when they cover a meaningful share.
        supplier, available = Moto2.supplier_for(self, qty, used, tick)
        if available > 0 and 4 * available >= qty:
            return supplier, available
        backup, backup_qty = super().supplier_for(qty, used, tick)
        if backup_qty > available and backup["pricePerUnit"] + self.tip < self.low:
            return backup, backup_qty
        return supplier, available
