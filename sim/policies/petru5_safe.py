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
        if not v.get("auction"):
            return bid
        rescue = self._rescue(v, bid)
        if rescue is None or (bid is not None and bid >= rescue):
            return bid
        self.last_offer = v["nowMs"]
        return rescue

    def _rescue(self, v, bid):
        """Petru5 often bids on every late lot but too low; then the net raises its bid instead of waiting
        for the cooldown (plan 14, high_overlap game 19)."""
        a, lots, now = v["auction"], v["auctions"], v["nowMs"]
        mine = sum(s["owner"] == self.name for s in v["stores"])
        if mine or any(x["currentLeader"] == self.name for x in lots):
            return None
        remaining = a["endsAtEpochMs"] - now
        if not 0 < remaining <= self.timers[0]:
            return None
        if bid is None and now - self.last_offer < self.rules["bidCooldownMs"]:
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
        amount = min(int(spare), self.rules["maxBid"], max(high + 1, int(target) | 1))
        if amount <= high or amount < self.rules["minBid"]:
            return None
        return amount


class Late(Policy):
    """Plan 15: firing at half the lots took a middling lot that Petru5 would have beaten later."""
    rescue_after = 0.8


class Last(Policy):
    rescue_after = 0.9
    rescue_floor = 0.2
