"""Auction imitation based on public map and winning bids."""
from collections import ChainMap, Counter
from math import log


def site_features(zones, shelves):
    """Use equal-rating headcount and shelf size to compare lots across maps."""
    shared = Counter()
    for population, members in zones:
        if members:
            for site in members:
                shared[site] += population / len(members)
    return {site: (round(shared[site], 4), shelf) for site, shelf in shelves.items()}


def comparable(traffic, shelf, observations):
    candidates = []
    for old_traffic, old_shelf, price, remaining, duration in observations:
        if min(traffic, old_traffic, shelf, old_shelf) <= 0:
            continue
        traffic_gap, shelf_gap = abs(log(traffic / old_traffic)), abs(log(shelf / old_shelf))
        if traffic_gap <= log(1.5) and shelf_gap <= log(2):
            candidates.append((traffic_gap + shelf_gap, -price, remaining / duration))
    if candidates:
        _, negative_price, time_left = min(candidates)
        return -negative_price, time_left
    return None


def wrapper(base, observations, *, compact_trade, ours_adapter):
    """Compose a fresh policy with a sequential-auction bid overlay."""
    class Visible(base):
        def reset(self, view):
            super().reset(view)
            renderer = ((view.get("map") or {}).get("data") or {}).get("stores", ())
            members = {z["name"]: [] for z in view["zones"]}
            for site in renderer:
                for zone in site.get("zones", ()):
                    if zone in members:
                        members[zone].append(site["name"])
            zones = [(z["population"], members[z["name"]]) for z in view["zones"]]
            shelves = {s["name"]: s["shelfCapacity"] for s in view["storeDetails"]}
            self._visible_settings = view["auctionSettings"]
            self._visible_name = view["me"]["teamName"]
            self._visible_receipt = {}
            self._visible_last_bid = float("-inf")
            self._visible_base_bid = False
            duration = self._visible_settings["roundDurationSeconds"] * 1000
            self._visible_lots = {}
            for name, features in site_features(zones, shelves).items():
                comparison = comparable(*features, observations)
                if comparison:
                    cap, time_left = comparison
                    self._visible_lots[name] = cap, max(1, round(duration * time_left))

        def on_auction(self, view):
            lot = view["auction"]
            base_bid = super().on_auction(view)
            self._visible_base_bid = base_bid is not None
            settings, now = self._visible_settings, view["nowMs"]
            rule = self._visible_lots.get(lot["storeName"])
            if rule is None:
                bid = base_bid
            elif now < lot["endsAtEpochMs"] - rule[1]:
                bid = None
            else:
                bid = base_bid
                if bid is None and lot["currentLeader"] != self._visible_name:
                    ask = max(settings["minBid"], lot["currentHighBid"] + 1)
                    cash = view["me"]["balance"] - settings["startingBalance"] // 10
                    if ask <= min(rule[0], cash, settings["maxBid"]):
                        bid = ask
            if now - self._visible_last_bid < settings["bidCooldownMs"]:
                bid = None
            if bid is None and base_bid is not None:
                self.on_bid_result(lot["roundId"], base_bid, 429)
            if bid is not None:
                self._visible_last_bid = now
            return bid

        def on_bid_result(self, round_id, amount, status):
            callback = getattr(super(), "on_bid_result", None)
            if callback and self._visible_base_bid:
                callback(round_id, amount, status)

        def on_response(self, action, status, body):
            if ours_adapter:
                if status == 400 and body and "duration must not exceed" in body.get("error", ""):
                    self._visible_receipt["contractError"] = body
            else:
                callback = getattr(super(), "on_response", None)
                if callback:
                    callback(action, status, body)

        def on_tick(self, view):
            if self._visible_receipt:
                view = ChainMap(self._visible_receipt.copy(), view)
                self._visible_receipt.clear()
            return super().on_tick(view)

    Visible.compact_auction = False
    Visible.compact_trade = compact_trade
    return Visible
