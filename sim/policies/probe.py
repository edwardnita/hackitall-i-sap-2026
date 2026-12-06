"""Probes for public practice games: bots that make the other teams show their bidding, nothing more.

They share no code or ideas with the live bot: the selling side is the decoy's (cheapest drills, fixed markup).
- Ladder: on any lot someone else already leads, answer with a small raise (x1.15) up to a low cap (3-7% of cash),
  so ladder, escalator and whale bots reveal how they answer and where they stop.
- Anchor: one early, visible bid of 20-35% of cash on most two-zone lots (and a few single ones), so the logs show which
  teams snipe over a standing high bid at the last moment and by how much.
Both stop at two outposts, like every team.
"""
from .decoy import Policy as Decoy


class Ladder(Decoy):
    def __init__(self, cap=(.03, .07), step=1.15, seed=None, **params):
        super().__init__(seed=seed, **params)
        self.cap_share, self.step = cap, step

    def on_auction(self, v):
        a = v["auction"]
        rid, leader, high = a["roundId"], a["currentLeader"], a["currentHighBid"]
        if not leader or leader == self.name:
            return None
        self.balance = v["me"]["balance"] or self.balance
        if sum(1 for s in v["stores"] if s.get("owner") == self.name) >= self.want and not a.get("restricted"):
            return None
        tries = self.bids.get(rid, 0)
        if tries >= 4:
            return None
        cap = int(self.balance * self.rng.uniform(*self.cap_share))
        amount = max(high + 1, int(high * self.step))
        if amount > cap:
            return None
        self.bids[rid] = tries + 1
        return amount


class Anchor(Decoy):
    def __init__(self, share=(.20, .35), multi=.6, single=.1, seed=None, **params):
        super().__init__(seed=seed, **params)
        self.anchor_share, self.multi, self.single = share, multi, single

    def on_auction(self, v):
        a = v["auction"]
        rid, leader, high = a["roundId"], a["currentLeader"], a["currentHighBid"]
        if leader == self.name or rid in self.bids:
            return None
        self.balance = v["me"]["balance"] or self.balance
        if sum(1 for s in v["stores"] if s.get("owner") == self.name) >= self.want and not a.get("restricted"):
            return None
        self.bids[rid] = 0
        if self.rng.random() > (self.multi if len(a.get("zoneNames") or ()) >= 2 else self.single):
            return None
        amount = max(high + 1, int(self.balance * self.rng.uniform(*self.anchor_share)))
        if amount > self.balance * .4:
            return None
        self.bids[rid] = 1
        return amount
