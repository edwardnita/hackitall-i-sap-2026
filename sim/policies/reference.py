"""Port of playbot/internal/strategy/naive.go and the lobby-start SSE state it reads."""
from .common import order, quote


class Policy:
    """Go defaults: bid_multiplier=.3, price_margin=1.2, contract_qty=10, contract_dur=20, max_contracts=3."""
    event_only = True

    def __init__(self, bid_multiplier=.3, price_margin=1.2, contract_qty=10, contract_dur=20, max_contracts=3):
        self.mult, self.margin = bid_multiplier, price_margin
        self.qty, self.duration, self.maximum = contract_qty, contract_dur, max_contracts

    def reset(self, v):
        self.pending = self.won = 0
        self.rounds, self.priced, self.leads = set(), set(), {}
        self.name = v["me"]["teamName"]
        self.balance = v["me"]["balance"]
        self.suppliers = tuple(v["suppliers"])
        self.by_id = {p["id"]: p for p in self.suppliers}

    def on_auction(self, v):
        a = v["auction"]
        rid = a["roundId"]
        leader = a["currentLeader"]
        if leader == self.name and self.leads.get(rid) != self.name:
            self.won += 1
        self.leads[rid] = leader
        if leader == self.name or (self.pending + self.won and not a["restricted"]) or rid in self.rounds:
            return
        return max(1, int(self.balance * self.mult), a["currentHighBid"] + 1)

    def on_bid_result(self, rid, amount, status):
        if status == 200:
            self.rounds.add(rid)
            self.pending += 1

    def on_tick(self, v):
        if v["phase"] != "PLAYING" or not v["tick"]:
            return
        self.balance = v["me"]["balance"]
        stores = v["market"]["stores"]
        if not stores:
            return
        live = [c for c in v["contracts"]["contracts"] if c["status"] in ("QUEUED", "ACTIVE")]
        covered = {(self.by_id[c["supplierId"]]["productCategory"], self.by_id[c["supplierId"]]["qualityTier"]) for c in live}
        count = len(live)
        for p in self.suppliers:
            if count >= self.maximum:
                break
            key = p["productCategory"], p["qualityTier"]
            if key not in covered:
                status = yield order(stores[0]["storeId"], p["id"], self.qty, self.duration, p["pricePerUnit"])
                if status == 200:
                    count += 1
                    covered.add(key)
        for s in stores:
            for c in live:
                if c["storeId"] != s["storeId"]:
                    continue
                p = self.by_id[c["supplierId"]]
                key = s["storeId"], p["productCategory"], p["qualityTier"]
                price = int(p["pricePerUnit"] * self.margin)
                if key not in self.priced and price > 0:
                    status = yield quote(s["storeId"], price)
                    if status == 200:
                        self.priced.add(key)
