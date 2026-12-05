"""Petru5 with a safety net: it never ends the auction without an outpost.

Plan 12 (5 Dec): Petru5 beats Hybrid Pricing on top 3 on every field (+11 pp overall, +15 against the
strongest bots) but ended 2 of 1,155 rounds with no outpost, which is a DNQ for the whole competition.
The net only acts when Petru5 itself passes, holds and leads nothing, and over half the lots are gone:
then it bids on the batch lot with the most customers, from 30% of the starting balance rising to all
spare cash as the lots run out. In the rounds Petru5 already wins an outpost it never fires.
"""
from .petru5_base import Policy as Petru5


class Policy(Petru5):
    rescue_after = 0.5
    rescue_floor = 0.30

    def on_auction(self, v):
        bid = super().on_auction(v)
        if bid is not None or not v.get("auction"):
            return bid
        return self._rescue(v)

    def _rescue(self, v):
        a, lots, now = v["auction"], v["auctions"], v["nowMs"]
        mine = sum(s["owner"] == self.name for s in v["stores"])
        if mine or self.pending or any(x["currentLeader"] == self.name for x in lots):
            return None
        remaining = a["endsAtEpochMs"] - now
        if not 0 < remaining <= self.timers[0] or now - self.last_offer < self.rules["bidCooldownMs"]:
            return None
        total = len(self.capacity)
        gone = (len(self.finished) + len(lots)) / max(1, total)
        if gone < self.rescue_after:
            return None
        open_lots = [x for x in lots if not x.get("restricted")]
        reach = lambda x: (sum(self.population.get(z, 0) for z in x["zoneNames"]), x["storeName"])
        if not open_lots or a["storeName"] != max(open_lots, key=reach)["storeName"]:
            return None
        start = self.rules["startingBalance"]
        spare = v["me"]["balance"] - 0.07 * start
        urgency = min(1.0, (gone - self.rescue_after) / (1 - self.rescue_after))
        target = start * self.rescue_floor + urgency * max(0, spare - start * self.rescue_floor)
        high = a["currentHighBid"]
        bid = min(int(spare), self.rules["maxBid"], max(high + 1, int(target) | 1))
        if bid <= high or bid < self.rules["minBid"]:
            return None
        self.last_offer = now
        return bid
