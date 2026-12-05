"""Decoy for public trial games: an honest-looking but deliberately modest bot.

It lets the first lots go and then bids in plain view as each round opens (a small share of the wallet,
nudged by a random factor), raises once at most and stops at two outposts; it stocks from the cheapest drills with fixed short contracts and sells at a fixed markup.
It shares no code or ideas with the live bot, so trial logs reveal nothing about it.
"""
import random

from .common import order, quote


class Policy:
    event_only = True

    def __init__(self, share=(.08, .16), wait=.4, want=2, raise_step=1.2, markup=1.4, qty=8, duration=15, contracts=2, seed=None):
        self.wait, self.want = wait, want
        self.share, self.raise_step, self.markup = share, raise_step, markup
        self.qty, self.duration, self.contracts = qty, duration, contracts
        self.rng = random.Random(seed)

    def reset(self, v):
        self.name = v["me"]["teamName"]
        self.balance = v["me"]["balance"]
        self.suppliers = sorted(v["suppliers"], key=lambda p: p["pricePerUnit"])
        self.by_id = {p["id"]: p for p in self.suppliers}
        self.bids, self.priced, self.seen = {}, {}, set()

    def on_auction(self, v):
        """Bargain hunter: lets the first lots go, then bids in the open as each round starts, one raise at most."""
        a = v["auction"]
        rid, leader, high = a["roundId"], a["currentLeader"], a["currentHighBid"]
        self.seen.add(rid)
        if leader == self.name:
            return None
        self.balance = v["me"]["balance"] or self.balance
        lots = len(v["stores"]) or 40
        owned = sum(1 for s in v["stores"] if s.get("owner") == self.name)
        if owned >= self.want and not a.get("restricted"):
            return None
        late = len(self.seen) / lots
        if late < self.wait and not a.get("restricted"):
            return None
        tries = self.bids.get(rid, 0)
        if tries >= 2:
            return None
        share = self.share[1] if late > .8 or a.get("restricted") else self.share[0]
        cap = int(self.balance * share * self.rng.uniform(.85, 1.15))
        amount = max(high + 1, cap // 2 if tries == 0 else int(high * self.raise_step))
        if amount > cap:
            return None
        self.bids[rid] = tries + 1
        return amount

    def on_tick(self, v):
        if v["phase"] != "PLAYING" or not v["tick"]:
            return
        self.balance = v["me"]["balance"]
        stores = v["market"]["stores"]
        if not stores:
            return
        live = [c for c in v["contracts"]["contracts"] if c["status"] in ("QUEUED", "ACTIVE")]
        for store in stores:
            sid = store["storeId"]
            mine = [c for c in live if c["storeId"] == sid]
            for p in self.suppliers:
                if len(mine) >= self.contracts:
                    break
                if any(c["supplierId"] == p["id"] for c in mine):
                    continue
                if (yield order(sid, p["id"], self.qty, self.duration, p["pricePerUnit"])) == 200:
                    mine.append(dict(supplierId=p["id"]))
            costs = [self.by_id[c["supplierId"]]["pricePerUnit"] for c in mine if c["supplierId"] in self.by_id]
            if costs:
                price = max(1, int(max(costs) * self.markup))
                if self.priced.get(sid) != price and (yield quote(sid, price)) == 200:
                    self.priced[sid] = price
