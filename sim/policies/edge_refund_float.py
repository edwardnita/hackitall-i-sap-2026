"""Use confirmed proceeds of our existing queued cancellations in the same interval."""
from collections import ChainMap

from .versions.ours_v2 import Ours


class Policy(Ours):
    def on_tick(self, view):
        tick = view["tick"]
        if view["phase"] != "PLAYING" or tick <= self.last_tick:
            for action in super().on_tick(view):
                yield action
            return
        contracts = view["contracts"]["contracts"]
        cancelled = set()
        attempted = set()
        refund = 0
        for c in contracts:
            if c["status"] != "QUEUED" or not c["endTick"] - c["durationTicks"] < tick < c["endTick"]:
                continue
            attempted.add(c["contractId"])
            status = yield dict(type="cancel", contractId=c["contractId"])
            if status == 200:
                cancelled.add(c["contractId"])
                self.blocked_until[c["supplierId"]] = tick + self.p["retry_ticks"]
                basis = c["quantityPerTick"] * c["offeredPrice"] * c["durationTicks"]
                refund += basis - basis * self.p["cancel_percent"] // 100
        if cancelled:
            view = ChainMap(dict(me=dict(view["me"], balance=view["me"]["balance"] + refund),
                                 contracts=dict(view["contracts"], contracts=[
                                     c for c in contracts if c["contractId"] not in cancelled])), view)
        for action in super().on_tick(view):
            if action["type"] != "cancel" or action["contractId"] not in attempted:
                yield action
