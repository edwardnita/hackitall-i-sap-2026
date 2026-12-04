"""One bot with switches. Every decision the atlas searches is a named switch.

Categorical switches list their options. Numeric switches list ranges with a stated step
("even" or "mult"); a genome holds one value drawn inside a range, so no result hangs on one
round number. The atlas splits a range in two where neighbouring ranges disagree (see search.py).

The bot is the frozen v2 house policy (`sim/policies/versions/ours_v2.py`) with every constant
we search turned into a switch, plus the measured edge plays (selective second site, twin
discount, wholesale priority block) and the auction caps, timing and outpost count as switches.
Player-visible data only, like the policy it wraps.
"""
from collections import ChainMap, defaultdict
from math import floor
import hashlib
import json

from ..policies.versions.ours_v2 import Ours

AUCTION, OPENING, SUPPLY, PRICE, END = "auction", "opening", "supply", "price", "end"

# name: (block, kind, options-or-ranges, step, v2 value)
# kind "cat": options; kind "num": list of [lo, hi] ranges (value drawn inside a range).
SWITCHES = {
    "outposts":             (AUCTION, "cat", [1, 2], None, 2),
    "site_quantile":        (AUCTION, "num", [[.3, .5], [.5, .7], [.7, .85], [.85, .95]], "even", .75),
    "second_quantile":      (AUCTION, "num", [[.5, .7], [.7, .82], [.82, .9], [.9, .97]], "even", .75),
    "second_value_fraction": (AUCTION, "num", [[.2, .4], [.4, .55], [.55, .7], [.7, .9]], "even", .55),
    "qualify_lots_per_seeker": (AUCTION, "num", [[.6, .9], [.9, 1.25], [1.25, 1.65], [1.65, 2.5]], "even", 1.25),
    "opening_bid":          (AUCTION, "num", [[1, 10], [10, 100], [100, 1000], [1000, 10000]], "mult", 11),
    # Hard caps in credits for the first and the second outpost (100,000 = no cap at Sunday cash).
    "cap1":                 (AUCTION, "num", [[0, 5000], [5000, 15000], [15000, 30000], [30000, 60000], [60000, 100000]], "even", 100000),
    "cap2":                 (AUCTION, "num", [[0, 5000], [5000, 15000], [15000, 30000], [30000, 60000], [60000, 100000]], "even", 100000),
    "twin_discount":        (AUCTION, "num", [[0, .25], [.25, .75], [.75, 1.5], [1.5, 2.5]], "even", 0),
    "bid_timing":           (AUCTION, "cat", ["v2", "early", "snipe"], None, "v2"),
    "reserve_factor":       (OPENING, "num", [[.6, .9], [.9, 1.2], [1.2, 1.6], [1.6, 2.2]], "even", 1.1),
    "opening_duration":     (OPENING, "cat", [3, 5, 8, 12], None, 5),
    "duration_goal":        (OPENING, "cat", [8, 16, 32, 64], None, 32),
    "chunk_count":          (SUPPLY, "cat", [1, 2, 3, 4], None, 3),
    "buffer_ticks":         (SUPPLY, "num", [[.2, .45], [.45, .8], [.8, 1.2], [1.2, 2.]], "even", .65),
    "flow_deadband":        (SUPPLY, "num", [[.02, .05], [.05, .1], [.1, .2]], "even", .08),
    "scarce_fraction":      (SUPPLY, "num", [[.05, .1], [.1, .16], [.16, .3]], "even", .12),
    "ladder":               (SUPPLY, "cat", [0, 1], None, 0),
    "cash_reserve":         (SUPPLY, "num", [[0, .02], [.02, .1], [.1, .3]], "even", 0),
    "price_mult":           (PRICE, "num", [[.9, .96], [.96, 1.0], [1.0, 1.04], [1.04, 1.1]], "even", 1.0),
    "build_discount":       (PRICE, "num", [[0, .06], [.06, .12], [.12, .2], [.2, .3]], "even", .12),
    "build_horizon":        (PRICE, "num", [[60, 120], [120, 240], [240, 400]], "mult", 180),
    "harvest_ticks":        (PRICE, "num", [[10, 25], [25, 50], [50, 100]], "mult", 40),
    "dump_ratio":           (PRICE, "num", [[.4, .55], [.55, .7], [.7, .85]], "even", .65),
    "rating_value_ticks":   (PRICE, "num", [[30, 70], [70, 130], [130, 250]], "mult", 100),
    "end_stop":             (END, "num", [[0, 2], [2, 8], [8, 20], [20, 40]], "even", 0),
    "horizon_prior":        (END, "cat", [50, 300, 500], None, 50),
}
INTEGER = {"opening_bid", "cap1", "cap2", "end_stop"}
OURS_KEYS = ("site_quantile", "second_value_fraction", "qualify_lots_per_seeker", "opening_bid",
             "reserve_factor", "opening_duration", "duration_goal", "chunk_count", "buffer_ticks",
             "flow_deadband", "scarce_fraction", "build_discount", "build_horizon", "harvest_ticks",
             "dump_ratio", "rating_value_ticks", "horizon_prior")


def initial_ranges():
    return {k: [list(r) for r in spec[2]] for k, spec in SWITCHES.items() if spec[1] == "num"}


def v2_genes():
    return {k: spec[4] for k, spec in SWITCHES.items()}


def edge_genes():
    """The edge-hunt recommendation expressed in switches (selective second, twin discount, ladder)."""
    return v2_genes() | {"second_quantile": .9, "twin_discount": 1.0, "ladder": 1}


def clean(genes):
    out = v2_genes()
    for k, v in (genes or {}).items():
        if k in SWITCHES:
            out[k] = int(round(v)) if k in INTEGER and isinstance(v, (int, float)) else v
    return out


def genome_id(genes):
    text = json.dumps(clean(genes), sort_keys=True, separators=(",", ":"))
    return "g" + hashlib.sha256(text.encode()).hexdigest()[:10]


def range_index(ranges, name, value):
    for i, (lo, hi) in enumerate(ranges[name]):
        if lo <= value <= hi:
            return i
    return min(range(len(ranges[name])), key=lambda i: min(abs(value - ranges[name][i][0]), abs(value - ranges[name][i][1])))


def map_observables(view):
    """What a player knows about the map before the first lot: used by the champion's if-rules."""
    obs = {}
    try:
        zones = view.get("zones") or []
        population = sum(z.get("population", 0) for z in zones)
        drills = view.get("suppliers") or []
        capacity = sum(d.get("capacityPerTick", 0) for d in drills)
        prices = [d.get("pricePerUnit", 0) for d in drills]
        stores = view.get("storeDetails") or view.get("stores") or []
        teams = max(1, len(view.get("teamDisplayNames") or {}))
        if population:
            obs["supply_ratio"] = capacity / (1.5 * population)
        if prices and sum(prices):
            mean = sum(prices) / len(prices)
            obs["price_spread"] = (max(prices) - min(prices)) / mean
        obs["stores_per_team"] = len(stores) / teams
        shelves = [s.get("shelfCapacity", 0) for s in stores]
        if shelves and population:
            obs["shelf_ratio"] = sum(shelves) / (1.5 * population)
        geometry = ((view.get("map") or {}).get("data") or {}).get("stores") or []
        if geometry:
            sets = [tuple(sorted(s.get("zones", ()))) for s in geometry]
            count = defaultdict(int)
            for z in sets:
                count[z] += 1
            obs["twin_share"] = sum(count[z] > 1 for z in sets) / len(sets)
    except Exception:
        pass
    return obs


def rule_applies(rule, obs):
    name, lo, hi = rule["when"]
    value = obs.get(name)
    return value is not None and lo <= value < hi


class GeneBot(Ours):
    """The frozen v2 policy with every searched decision as a switch."""

    def __init__(self, genes=None, rules=None, told=None, playing_ticks=None):
        self.base_genes = clean(genes)
        self.rules = list(rules or [])
        self.told = told
        self.announced = playing_ticks
        self._configure(self.base_genes)
        self._receipt = {}

    def _configure(self, genes):
        self.g = genes
        params = {k: genes[k] for k in OURS_KEYS}
        params["opening_bid"] = max(1, int(params["opening_bid"]))
        params["playing_ticks"] = self.announced or self.told
        super().__init__(params)

    def reset(self, view):
        genes = self.base_genes
        if self.rules:
            obs = map_observables(view)
            for rule in self.rules:
                if rule_applies(rule, obs):
                    genes = clean(genes | rule["set"])
                    break
        if genes is not self.base_genes:
            self._configure(genes)
        super().reset(view)
        self.base_quantile = self.p["site_quantile"]

    # --- auction -----------------------------------------------------------------------------
    def _auction_batch(self, view, rounds):
        earned = any(s["owner"] == self.name for s in view["stores"])
        self.p["site_quantile"] = self.g["second_quantile"] if earned else self.base_quantile
        try:
            super()._auction_batch(view, rounds)
        finally:
            self.p["site_quantile"] = self.base_quantile

    def _auction_choice(self, rounds, now, deadline):
        g = self.g
        if self.owned_count >= g["outposts"]:
            return None
        timing = g["bid_timing"]
        guard = self.p["bid_guard_ms"]
        if timing == "early":
            self.p["bid_guard_ms"] = -10 ** 9
        try:
            bid = super()._auction_choice(rounds, now, deadline)
        finally:
            self.p["bid_guard_ms"] = guard
        if not bid:
            return None
        rid, amount = bid
        lot = next((r for r in rounds if r["roundId"] == rid), None)
        if lot is None:
            return bid
        high = lot["currentHighBid"]
        if timing == "snipe" and now + self.settings["bidCooldownMs"] + guard < deadline:
            self.pending_units.pop(rid, None)
            return None
        # Twin discount: a contested site whose economic twin is still to be auctioned.
        if g["twin_discount"] > 0 and not self.urgent and len(rounds) == 1 and high:
            zones = set(self.members.get(lot["storeName"], ()))
            shelf = self.shelves.get(lot["storeName"], 0)
            future = [n for n, m in self.members.items() if n not in self.auctioned
                      and zones and set(m) == zones and self.shelves.get(n, 0) >= shelf]
            if future:
                amount = int(amount / (1 + g["twin_discount"] * min(2, len(future))))
        cap = g["cap1"] if self.owned_count == 0 else g["cap2"]
        amount = min(amount, int(cap))
        if amount <= high or amount < self.settings["minBid"]:
            self.pending_units.pop(rid, None)
            return None
        return rid, amount

    # --- supply ------------------------------------------------------------------------------
    def _order(self, sid, quantity, target, tick, remaining, budget, free, contracts, actions):
        g = self.g
        if remaining <= g["end_stop"]:
            return 0
        if g["cash_reserve"] > 0:
            budget = int(budget * (1 - g["cash_reserve"]))
        start = len(actions)
        spent = super()._order(sid, quantity, target, tick, remaining, budget, free, contracts, actions)
        if not g["ladder"]:
            return spent
        groups = defaultdict(list)
        for a in actions[start:]:
            if a.get("type") == "contract":
                groups[a["supplierId"]].append(a)
        listed = {d["id"]: d["pricePerUnit"] for d in self.drills}
        for supplier, chunks in groups.items():
            if len(chunks) < 2:
                continue
            price = listed[supplier]
            duration = chunks[0]["durationTicks"]
            gross = sum(a["quantityPerTick"] * a["offeredPrice"] for a in chunks)
            units = sum(a["quantityPerTick"] for a in chunks)
            insured = min(chunks, key=lambda a: a["quantityPerTick"])
            allowance = gross - units * price + (budget - spent) // duration
            extra = min(3, self.p["price_limit"] - price, allowance // insured["quantityPerTick"])
            if extra < 2 or price + extra >= target:
                continue
            for a in chunks:
                a["offeredPrice"] = price + extra if a is insured else price
            spent += (units * price + extra * insured["quantityPerTick"] - gross) * duration
        return spent

    # --- price -------------------------------------------------------------------------------
    def _retail(self, sid, pools, zones, available, cost, remaining, tick, prices):
        actual, desired, shield = super()._retail(sid, pools, zones, available, cost, remaining, tick, prices)
        m = self.g["price_mult"]
        if m != 1.0 and not shield and actual < self.p["price_limit"]:
            actual = max(1, floor(actual * m + .5))
            desired = max(1, floor(desired * m + .5))
        return actual, desired, shield

    # --- the duration probe's answer (the house adapter forwards it the same way) ------------
    def on_response(self, action, status, body):
        if status == 400 and body and "duration must not exceed" in str(body.get("error", "")):
            self._receipt["contractError"] = body

    def on_tick(self, view):
        if self._receipt:
            view = ChainMap(self._receipt.copy(), view)
            self._receipt.clear()
        return super().on_tick(view)
