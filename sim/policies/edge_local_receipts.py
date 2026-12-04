"""Ignore a stale rival quote when permitted local receipts show no paying customers."""
from .versions.ours_v2 import Ours


class Policy(Ours):
    def reset(self, view):
        super().reset(view)
        self.store_receipts = {}
        self.sample_tick = {}
        self.silent_ticks = {}
        self.local_silence = set()

    def on_tick(self, view):
        if view["phase"] == "PLAYING" and view["tick"] > self.last_tick:
            self.local_silence.clear()
            if self.p.get("require_public_quotes"):
                totals = view.get("storeRevenueVisible")
                public_quotes = any(r.get("pricing") is not None for r in view["stores"] if r["owner"] != self.name)
                if not totals or not public_quotes:
                    return super().on_tick(view)
            for row in view["stores"]:
                sid = row["id"]
                data = row.get("financials") or {}
                if row["owner"] == self.name or row["owner"] is None:
                    continue
                stamp = data.get("tick")
                if stamp != view["tick"] or stamp <= self.sample_tick.get(sid, -1):
                    continue
                self.sample_tick[sid] = stamp
                if "totalRevenue" in data:
                    receipts = data["totalRevenue"]
                    quiet = self.store_receipts.get(sid) == receipts
                    self.store_receipts[sid] = receipts
                elif "recentRevenue" in data:
                    quiet = data["recentRevenue"] == 0
                else:
                    continue
                self.silent_ticks[sid] = self.silent_ticks.get(sid, 0) + 1 if quiet else 0
                if self.silent_ticks[sid] >= 2:
                    self.local_silence.add(sid)
        return super().on_tick(view)

    def _retail(self, sid, pools, zones, available, cost, remaining, tick, prices):
        public = self.revenue_change
        if self.local_silence:
            peers = {i for z in zones for i in self.peers[z] if self.owners[i] != self.name}
            local = peers.intersection(self.local_silence)
            if local:
                # Another shop of the same house can keep generating receipts
                # on the opposite side of the map. Mask only this store's view.
                active_owners = {self.owners[i] for i in peers - local}
                silent = {self.owners[i] for i in local} - active_owners
                self.revenue_change = {owner: (0 if owner in silent else amount)
                                       for owner, amount in public.items()}
                prices = {i: p for i, p in prices.items() if i not in local}
        try:
            return super()._retail(sid, pools, zones, available, cost, remaining, tick, prices)
        finally:
            self.revenue_change = public
