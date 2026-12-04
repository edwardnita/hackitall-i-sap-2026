"""Team c02 (tweaker): the reference bot, with bids limited by what a lot can earn, prices at half
the reservation price (raised when the shelf is small) and contracts sized to each store's demand."""
from .common import order, quote

PER_CUSTOMER = 1.5      # demand per customer per tick (kit default)
RESERVATION_K = 3.0     # reservation price = k x average listed supplier price (kit default)
RENEW_LEAD = 3          # a contract with this few ticks left no longer counts as cover
SIGN_PER_TICK = 4       # new contracts per store and tick at most


class Policy:
    timers = (5000,)    # one extra look at each lot, halfway through its 10 seconds

    def __init__(self, ticks=500, bid_share=0.2, reserve=5000, duration=10):
        self.ticks = max(1, int(ticks))
        self.bid_share = bid_share
        self.reserve = reserve
        self.duration = max(2, min(int(duration), self.ticks // 10))
        self.name = None
        self.zone_pop = {}
        self.members = {}
        self.avg_store_pop = 1.0
        self.prices = {}
        self.factor = {}
        self.last_rating = {}

    def reset(self, v):
        self.name = v["me"]["teamName"]
        self.zone_pop = {z["name"]: z["population"] for z in v["zones"]}
        self.members = {}
        map_data = (v.get("map") or {}).get("data")
        if map_data:
            for s in map_data["stores"]:
                for z in s.get("zones", []):
                    self.members[z] = self.members.get(z, 0) + 1
        stores = max(1, len(v["stores"]))
        self.avg_store_pop = max(1.0, sum(self.zone_pop.values()) / stores)

    def _lot_value(self, lot):
        return sum(self.zone_pop.get(z, 0) / self.members.get(z, 1) for z in lot["zoneNames"])

    def on_auction(self, v):
        lot = v.get("auction")
        if not lot or lot["currentLeader"] == self.name:
            return None
        settings = v["auctionSettings"]
        owned = len((v.get("market") or {}).get("stores", []))
        leading = sum(1 for x in v.get("auctions", []) if x["currentLeader"] == self.name)
        if owned + leading >= settings["maxStoresPerTeam"]:
            return None
        balance = v["me"]["balance"]
        value = self._lot_value(lot) / self.avg_store_pop
        limit = int(balance * self.bid_share * value)
        bid = max(lot["currentHighBid"] + 1, settings["minBid"])
        if bid > limit or bid > balance:
            return None
        return bid

    def _customers(self, v):
        """Customers per owned store, from the zone statistics (available from tick 1)."""
        out = {}
        for z in (v.get("zone-stats") or {}).get("zones", []):
            owners = [s for s in z["stores"] if s.get("ownerTeam")]
            total = sum(s["rating"] for s in owners)
            if total <= 0:
                continue
            for s in owners:
                out[s["storeId"]] = out.get(s["storeId"], 0.0) + z["population"] * s["rating"] / total
        return out

    def on_tick(self, v):
        if v["phase"] != "PLAYING" or v["tick"] < 1:
            return []
        owned = (v.get("market") or {}).get("stores", [])
        suppliers = v.get("suppliers") or []
        if not owned or not suppliers:
            return []
        tick = v["tick"]
        remaining = self.ticks - tick
        reserve_price = RESERVATION_K * sum(s["pricePerUnit"] for s in suppliers) / len(suppliers)
        customers = self._customers(v)
        live = [c for c in (v.get("contracts") or {}).get("contracts", [])
                if c["status"] in ("QUEUED", "ACTIVE")]
        free = {s["id"]: s["capacityPerTick"] - s["usedCapacity"] for s in suppliers}
        cash = v["me"]["balance"]
        actions = []

        floor_price = max(min(s["pricePerUnit"] for s in suppliers) + 1,
                          1.1 * reserve_price / RESERVATION_K)
        for st in owned:
            sid, shelf = st["storeId"], st["shelfCapacity"]
            demand = PER_CUSTOMER * customers.get(sid, 0.0)
            rating = st["rating"]
            last = self.last_rating.get(sid)
            factor = self.factor.get(sid, 0.5)
            if last is not None:
                if rating < last or rating < 3.0:
                    factor -= 0.01
                elif rating > last and rating >= 3.5:
                    factor += 0.01
            self.factor[sid] = factor = min(max(factor, 0.25), 0.5)
            self.last_rating[sid] = rating
            price = reserve_price * factor
            if demand > 0 and shelf < demand / 2:
                price = max(price, reserve_price * (1 - shelf / demand))
            price = int(min(max(price, floor_price), max(floor_price, reserve_price - 1)))
            if self.prices.get(sid) != price:
                actions.append(quote(sid, price))
                self.prices[sid] = price

            if demand <= 0 or remaining < 2:
                continue
            willing = demand * (1 - price / reserve_price)
            want = min(shelf, int(willing * 1.05) + 1)
            stock = sum(i["quantity"] for i in st.get("inventory", []))
            covered = sum(c["quantityPerTick"] for c in live
                          if c["storeId"] == sid and c["endTick"] - tick > RENEW_LEAD)
            need = 0 if stock > 3 * want else want - covered
            dur = min(self.duration, remaining)

            signed = 0
            for s in sorted(suppliers, key=lambda s: (s["pricePerUnit"], s["id"])):
                if need < 1 or signed >= SIGN_PER_TICK:
                    break
                offer = s["pricePerUnit"] + (1 if free[s["id"]] < need else 0)
                if offer >= price:
                    continue
                affordable = (cash - self.reserve) // (offer * dur)
                qty = min(need, s["capacityPerTick"], affordable)
                if qty < 1:
                    break
                actions.append(order(sid, s["id"], qty, dur, offer))
                cash -= offer * qty * dur
                free[s["id"]] -= qty
                need -= qty
                signed += 1
        return actions

    def on_response(self, action, status, body):
        if status == 400 and action.get("type") == "contract" and "duration" in str(body).lower():
            self.duration = max(2, action["durationTicks"] - 1)
