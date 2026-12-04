"""Play one unit of work (one match, or the auction alone) and measure the pressure we met.

Worker-side code: everything here is picklable and imported fresh in each spawned process.
"""
from functools import lru_cache
import json
import os
import sys
import types

# The simulator is shared with another build; work around its Unix-only and kit imports here.
try:
    import resource  # noqa: F401
except ImportError:  # Windows
    sys.modules["resource"] = types.ModuleType("resource")

from .. import mapgen
from ..policies import REGISTRY
from .. import tournament
from .genome import GeneBot, clean, genome_id

GENE = "atlas2_gene"
PRESSURE = "atlas2_pressure"


class Absent(REGISTRY["idle"]):
    """A team that never connected: no bid, no order, no price."""
    style = "absent"

    def bid(self, a, remaining, opening):
        return None

    def on_tick(self, v):
        return ()


def register():
    REGISTRY.setdefault(GENE, GeneBot)
    REGISTRY.setdefault("atlas2_absent", Absent)
    if PRESSURE not in REGISTRY:
        from .pressure import PressureBot
        REGISTRY[PRESSURE] = PressureBot


register()


def strategy_id(strategy):
    return genome_id(strategy["genes"]) if "genes" in strategy else "f:" + strategy["fixed"]


@lru_cache(maxsize=32)
def build_map(text):
    spec = json.loads(text)
    try:
        data = mapgen.generate(spec["seed"], spec["teams"], family=spec["family"], **spec["params"])
    except Exception:
        params = {k: v for k, v in spec["params"].items() if k == "outposts_per_team"}
        data = mapgen.generate(spec["seed"], spec["teams"], family=spec["family"], **params)
    outline, stores, zones = mapgen._renderer_data(data)
    return data, tournament.freeze(dict(outline=outline, stores=stores, zones=zones))


def entry(strategy, case, rules=None):
    if "genes" in strategy:
        params = {"genes": clean(strategy["genes"])}
        if rules:
            params["rules"] = rules
        if case["horizon"] == "told500":
            params["told"] = 500
        return GENE, params
    return strategy["fixed"], {}


class Stop(Exception):
    pass


class Meter:
    """The pressure we actually met, measured from the match (not from the rivals' parameters)."""

    def __init__(self, auction_only=False):
        self.auction_only = auction_only

    def start(self, e, team, auctions):
        self.team = team
        self.e = e
        prices, opened_without = [], []
        owned_before = 0
        paid = 0
        for batch in auctions or []:
            closing = []
            for lot in batch:
                s, bids = lot["store"], lot["bids"]
                owner = e.owner[s]
                amount = next((a for a, _, t in reversed(bids) if t == owner), 0) if owner >= 0 else 0
                if owner >= 0:
                    prices.append(amount)
                    closing.append(amount)
                if owner == team:
                    paid += amount
            if owned_before == 0 and closing:
                opened_without.extend(closing)
            owned_before += sum(1 for lot in batch if e.owner[lot["store"]] == team)
        self.lot_mean = sum(prices) / len(prices) if prices else 0
        self.lot_min_open = min(opened_without) if opened_without else 0
        self.lots_sold = len(prices)
        self.paid = paid
        mine = set(e.owned[team])
        self.mine = sorted(mine)
        zones = [z for z, (_, stores, _, _) in enumerate(e.markets) if mine & set(stores)] if hasattr(e, "markets") else []
        rivals = set()
        for z in zones:
            rivals.update(s for s in e.markets[z][1] if e.owner[s] != team)
        self.rivals = sorted(rivals)
        # Lot value for the value table: customers we would get (population / owners per zone), shelves.
        value = shelf = 0.
        for s in mine:
            for z, (pop, stores, _, _) in enumerate(e.markets):
                if s in stores:
                    value += pop / max(1, len(stores))
            shelf += e.shelves[s]
        self.site_customers, self.site_shelf = value, shelf
        total_cap = sum(e.capacity) or 1
        population = sum(p for p, _, _, _ in e.markets) or 1
        self.supply_ratio = total_cap / (population * e.cfg["demandPerCustomer"])
        self.cap_total = total_cap
        self.sr = total_cap / (population * 1.5)  # what a player computes (map_observables)
        self.free0 = None
        self.free_sum = self.free_n = 0
        self.price_sum = self.price_n = 0
        self.price_min = None
        self.rating_gap_sum = self.rating_gap_n = 0
        if self.auction_only:
            raise Stop

    def capacity(self, e):
        free = sum(max(0, c - u) for c, u in zip(e.capacity, e.used)) / self.cap_total
        if self.free0 is None:
            self.free0 = free
        self.free_sum += free
        self.free_n += 1

    def shop(self, e):
        if not self.rivals or not e.reservation:
            return
        live = [e.price[s] for s in self.rivals if e.sold[s] or e.stock[s]]
        if live:
            low = min(live) / e.reservation
            self.price_sum += low
            self.price_n += 1
            self.price_min = low if self.price_min is None else min(self.price_min, low)
        if self.mine:
            ours = sum(e.rating[s] for s in self.mine) / len(self.mine)
            theirs = sum(e.rating[s] for s in self.rivals) / len(self.rivals)
            self.rating_gap_sum += theirs - ours
            self.rating_gap_n += 1

    def pressure(self):
        r = lambda x, n=4: round(x, n) if x is not None else None
        return [round(self.lot_mean), self.lot_min_open, r(self.free0 or 0, 3),
                r(self.free_sum / self.free_n if self.free_n else 0, 3), len(self.rivals),
                r(self.price_sum / self.price_n if self.price_n else 0, 3), r(self.price_min or 0, 3),
                r(self.rating_gap_sum / self.rating_gap_n if self.rating_gap_n else 0, 3)]


PRESSURE_KEYS = ["lot_mean", "lot_min_while_empty", "free_cap_t0", "free_cap_mean", "rival_outposts_in_zones",
                 "rival_min_price_mean", "rival_min_price_min", "rival_rating_gap"]


def play_unit(unit):
    """unit: dict(id, kind, case, strategy, [host], [rules]). Returns (compact row, full row)."""
    case = unit["case"]
    gm, geometry = build_map(json.dumps(case["map"], sort_keys=True))
    ours = entry(unit["strategy"], case, unit.get("rules"))
    if unit["kind"] == "invade":
        host = entry(unit["host"], case)
        rivals = [host] * (case["map"]["teams"] - 1)
    else:
        rivals = [tuple(r) for r in case["rivals"]]
    field = [(1, ours[0], ours[1])] + [(i + 2, name, params) for i, (name, params) in enumerate(rivals)]
    settings = dict(case["settings"])
    pin = "seeded" if case["pin"] == "seeded" else f'{case["pin"]}:{ours[0]}'
    auction_only = unit["kind"] == "lab"
    meter = Meter(auction_only)
    announced = case["horizon"] == "announced"
    try:
        rows = tournament.play(field, None, settings, case["seed"], pin, map_data=(gm, geometry),
                               announced=announced, meter=meter)
    except Stop:
        rows = None
    sid = strategy_id(unit["strategy"])
    e = meter.e
    team = meter.team
    compact = dict(u=unit["id"], k=unit["kind"], s=sid, c=case["id"], f=case["field"], kn=int(case["known"]))
    compact["fa"] = case["map"]["family"]
    compact["ls"] = case["settings"]["auctionRoundDurationSeconds"]
    if case.get("cell"):
        a, d, o = case["cell"]
        compact["cl"] = a * 16 + d * 4 + o
    if case["slice"] != "sunday":
        compact["rb"] = 1
    if unit["kind"] == "invade":
        compact["h"] = strategy_id(unit["host"])
    if rows is None:
        compact.update(o=len(e.owned[team]), sp=meter.paid, cash=e.balance[team], cu=round(meter.site_customers, 1),
                       sh=meter.site_shelf, p=meter.pressure()[:2])
        if "lab" in unit:
            compact["lab"] = unit["lab"]
        return compact, dict(compact, case=case_summary(case), strategy=unit["strategy"])
    me = next(r for r in rows if r["team"] == "House 01")
    others = [r for r in rows if r is not me]
    best = max(others, key=lambda r: r["net_worth"])
    worth = me["net_worth"]
    ratio = min(2., worth / best["net_worth"]) if best["net_worth"] > 0 else (2. if worth > 0 else 1.)
    compact.update(nw=worth, br=best["net_worth"], rk=me["rank"], o=me["outposts_won"], sp=me["auction_spend"],
                   r=round(ratio, 4), cu=round(meter.site_customers, 1), sh=meter.site_shelf,
                   cash=e.cfg["startingBalance"] - me["auction_spend"], p=meter.pressure(), sr=round(meter.sr, 3))
    full = dict(compact, case=case_summary(case), strategy=unit["strategy"], pressure_keys=PRESSURE_KEYS,
                supply_ratio=round(meter.supply_ratio, 4), teams=rows)
    return compact, full


def case_summary(case):
    return {k: v for k, v in case.items() if k != "rivals"} | {"rivals": [r[0] for r in case["rivals"]]}


def worker_init():
    os.environ.setdefault("SPICE_NO_KIT", os.environ.get("SPICE_NO_KIT", "0"))
    register()
