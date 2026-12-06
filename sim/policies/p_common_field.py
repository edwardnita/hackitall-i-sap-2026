"""Shared base for the replicas of the 6 Dec practice field (games 7, 12, 13, 17, 20): the house bots, the Greek
seats and the other teams. Rules and fit: docs/RIVALS-PRACTICE.md, "Field".

Selling and supply are the Diana 1 routine (rival_diana1.Tracker). What changes per bot:

- the price floor is a list of knots (share of the game, share of the reservation price R), read straight from the
  recordings (real price = revenue / units). "top" stands for the one-store profit optimum (R + cheapest) / 2, where
  most of the field ends. With `flat` the price is the floor whatever is on the shelf (the house bots do not raise
  the price when stock is short);
- contract length (`dmax`), tip and the end - 1 cancels;
- the auction, written per bot in `bid` with the helpers below. The bot is called on every published change and
  at its `timers` (ms before close); a bid placed after the last publish (250 ms before close) is seen by nobody.
"""
from .common import quote
from .rival_diana1 import Tracker

__all__ = ["FieldBot", "POLL"]

# Every poll slot of a 10 s lot. A bid refused by the 500 ms cooldown is only retried if the bot is called again,
# and the simulator calls it only on a changed snapshot or a timer; the recorded ladders answer every ~0.53 s.
POLL = tuple(range(250, 10000, 250))


class FieldBot(Tracker):
    knots = ((0, .52), (1, .52))
    flat = False
    dmax = 50
    cancel_before_end = False

    def reset(self, v):
        super().reset(v)
        self.top = int((self.R + self.cheapest) / 2)
        self.flat_priced = {}
        self.best_cust = max((sum(self.pop.get(z, 600) / max(1, len(self.members.get(z, ()))) for z in zones)
                              for zones in self.zones_of.values()), default=300)

    # ------------------------------------------------------------------ price
    def share(self, x):
        def value(k):
            return self.top / self.R if k == "top" else k
        pts = self.knots
        if x <= pts[0][0]:
            return value(pts[0][1])
        for (a, pa), (b, pb) in zip(pts, pts[1:]):
            if x <= b:
                return value(pb) if b <= a else value(pa) + (value(pb) - value(pa)) * (x - a) / (b - a)
        return value(pts[-1][1])

    def floor_price(self, tick, rating):
        return max(1, int(self.R * self.share(tick / self.T) + .5))

    def on_tick(self, v):
        if not self.flat:
            yield from super().on_tick(v)
            return
        # Flat: the floor whenever there is stock, the idle price when there is none.
        self.priced = {}
        gen, reply = super().on_tick(v), None
        tick = v.get("tick", 0)
        while True:
            try:
                act = gen.send(reply)
            except StopIteration:
                return
            if act.get("type") != "price":
                reply = yield act
                continue
            sid = act["storeId"]
            price = act["price"] if act["price"] >= self.idle_price else self.floor_price(tick, 0)
            if self.flat_priced.get(sid) != price and (yield quote(sid, price)) == 200:
                self.flat_priced[sid] = price
            reply = 200

    # ---------------------------------------------------------------- auction
    def at(self, rid, remaining, ms):
        """True once, on this bot's timer `ms` before close of lot `rid`."""
        return remaining == ms and self.once(rid, ("at", ms))

    def ladder(self, rid, remaining, high, cap, mult=(1.5, 1.5), opening=0, stop=0):
        """Ladder bots set `timers = POLL` so that a bid refused by the cooldown is retried on the next poll.

        Open with `opening` on the first call of the lot, then answer every rival bid with mult x high, up to `cap`,
        while more than `stop` ms remain."""
        if opening and self.once(rid, "open"):
            if high < opening <= cap:
                return opening
        if not high or remaining < stop or high >= cap:
            return None
        return min(cap, max(high + 1, high * self.rng.uniform(*mult)))
