"""Diana 1, improved: the game-15 winner's style (rival_diana1) with its evident auction gaps closed.

Real rivals will have patched their bots overnight; this is our guess at the patch, kept small. Selling, supply
and the late single bid at 0.23 s are unchanged. `Plus` (also used by rival_wildcard2_plus and rival_moto2_plus)
adds two auction rules on top of the replica's own bid, only while the seat still has a free outpost slot:

- Endgame: when the lots left (this one included) are at most the outposts still wanted plus `grab_slack`, it
  bids on any lot, `step` over the high bid or `grab_per` per expected customer, up to its usual cash cap. The
  replica could finish with one outpost when its last lots were small or already above its value.
- Cheap late lots: from `grab_from` of the auction, a lot its own rule skipped (too small, or the standing bid
  above its value) is still taken when it is going for under `grab_per` per expected customer.
"""
from .rival_diana1 import Policy as Diana1


class Plus:
    grab_ms = 230        # timer (ms before close) for both rules; must be one of the class's timers
    grab_from = .80      # share of the lots after which cheap lots are taken
    grab_slack = 1       # endgame starts when lots left <= outposts wanted + this
    grab_per = 100       # value per expected customer for a lot the replica skipped
    step = 800           # raise over the standing bid
    cap_share = .72      # most of the cash one bid may use (the replica's own cap)
    lots = 1

    def on_auction(self, v):
        self.lots = len(v["stores"]) or 1
        return super().on_auction(v)

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        amount = super().bid(rid, remaining, progress, owned, cash, high, cust, multi)
        if amount and amount > high:
            return amount
        if owned >= self.want or remaining != self.grab_ms or not self.once(rid, "grab"):
            return None
        left = self.lots - self.seen.index(rid)
        cap = self.cap_share * cash
        value = self.grab_per * cust
        if left <= self.want - owned + self.grab_slack:
            return min(cap, max(high + self.step, value))
        if progress >= self.grab_from and high + self.step <= value:
            return min(cap, max(high + self.step, .5 * value))
        return None


class Policy(Plus, Diana1):
    pass
