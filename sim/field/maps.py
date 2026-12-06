"""Twenty-team, forty-outpost variations local to the field study."""
from collections import Counter
import json
import math
from pathlib import Path
import random

from .. import mapgen

DESCRIPTIONS = {
    "dominant_zone": "One zone holds most of the population and competes through eight outposts.",
    "rich_and_poor": "Three rich zones share the map with nine small, low-population zones.",
    "three_zones_per_site": "Every outpost serves three zones in a balanced overlapping network.",
    "pure_monopolies": "Each of the forty outposts has a private zone with uneven population.",
    "twin_outposts": "Twenty zones each have two outposts with the same shelf and zone membership.",
    "crowded_centre": "Twenty-eight outposts crowd into two overlapping central zones while twelve serve the rim.",
    "uneven_shelves": "Similar catchments have shelves spanning an eightfold range.",
    "inverted_shelves": "The sites with the highest shared demand have the smallest shelves.",
    "equal_sites": "Every outpost has the same shelf and exactly the same population and number of rivals in its zone.",
    "one_jewel": "One private outpost has access to a large share of the map population.",
    "two_jewels": "Two private outposts each serve a large town while ordinary outposts share rural zones.",
    "one_crowded_zone": "Twenty-five monopoly zones sit alongside a single fifteen-outpost zone.",
    "extreme_scarcity": "Seven drills together supply just one eighth of baseline demand.",
    "supply_glut": "Seven drills together can supply four times baseline demand.",
    "cheap_scarce_supply": "Two cheap drills have little capacity while two expensive drills provide most supply.",
    "one_tight_supplier": "A single cheap drill supplies only a quarter of baseline demand.",
    "five_zones": "Five zones of different populations each contain eight outposts.",
    "thirty_zones": "Twenty solo catchments and ten two-outpost catchments give thirty zones.",
    "one_shared_market": "All forty outposts compete in one zone.",
    "two_shared_markets": "Two equally populous independent zones have twenty outposts each.",
    "hub_and_spokes": "Ten hub sites serve the whole map alongside three local outposts in each zone.",
    "large_tiny_shelf": "A broad shared market has uniformly tiny shelves that constrain most sites.",
    "bimodal_shelves": "Half the sites have shelves an order of magnitude larger than the other half.",
    "fragmented_supply": "Twenty small drills split normal total capacity at similar prices.",
    "trial_forty": "One of the two forty-outpost maps the organisers used in the 5 Dec trial games.",
    "practice": "One of the five recorded 6 Dec practice-game maps (games 7 and 12 share a map).",
}
TRIAL_MAPS = sorted(Path(__file__).with_name("trial_maps").glob("trial-forty-*.json"))
# Built from the 6 Dec practice recordings (docs/briefs/practice-games.md): map, seats and results per game.
PRACTICE_MAPS = sorted(Path(__file__).with_name("trial_maps").glob("practice_g*.json"))
PRACTICE_GAMES = tuple(path.stem.removeprefix("practice_") for path in PRACTICE_MAPS)


def practice_game(seed):
    """The practice game ("g12") whose map the practice family plays for this map seed."""
    return PRACTICE_GAMES[seed % len(PRACTICE_GAMES)]


def practice_record(game):
    """The full recorded practice map: stores, zones, suppliers, settings, seats, lot order and results."""
    return json.loads(Path(__file__).with_name("trial_maps").joinpath(f"practice_{game}.json").read_text(encoding="utf-8"))


def partition(stores, sizes):
    start = 0
    groups = []
    for size in sizes:
        groups.append(stores[start:start + size])
        start += size
    assert start == len(stores)
    return groups


def zones(data, groups, weights=None):
    weights = weights or [1] * len(groups)
    people = mapgen._apportion(6700, weights)
    data["zones"] = [
        {"name": f"Zone {i}", "stores": members, "population": count}
        for i, (members, count) in enumerate(zip(groups, people, strict=True), 1)
    ]
    demand = site_demand(data)
    for store in data["stores"]:
        store["shelfCapacity"] = max(1, math.ceil(1.7 * demand[store["name"]]))


def site_demand(data):
    demand = Counter()
    for zone in data["zones"]:
        members = zone["stores"]
        share = zone["population"] * mapgen.DEMAND_PER_CUSTOMER / len(members)
        for name in members:
            demand[name] += share
    return demand


def generate(kind, seed):
    if kind in mapgen.FAMILIES:
        return mapgen.generate(seed, 20, family=kind, outposts_per_team=2)
    if kind not in DESCRIPTIONS:
        raise ValueError(f"Unknown field map {kind}")
    if kind == "trial_forty":  # fixed maps; the engine still shuffles the lot order per case, as the server does
        return json.loads(TRIAL_MAPS[seed % len(TRIAL_MAPS)].read_text(encoding="utf-8"))
    if kind == "practice":  # the recorded map only; the field keeps its own settings and shuffled lot order
        record = practice_record(practice_game(seed))
        return {key: record[key] for key in ("name", "stores", "zones", "suppliers")}

    supply = {
        "extreme_scarcity": {"capacity_multiplier": .125},
        "supply_glut": {"capacity_multiplier": 4},
        "cheap_scarce_supply": {"supplier_count": 4},
        "one_tight_supplier": {"supplier_count": 1, "base_price": 14, "capacity_multiplier": .25},
        "fragmented_supply": {"supplier_count": 20, "supplier_price_spread": .05},
    }.get(kind, {})
    # Short stable names keep views compact and stop the name from carrying the map seed.
    data = mapgen.generate(seed, 20, outposts_per_team=2, **supply)
    data["name"] = f"{kind}-t20-s{seed}"
    names = {store["name"]: f"Outpost {i:02}" for i, store in enumerate(data["stores"], 1)}
    for store in data["stores"]:
        store["name"] = names[store["name"]]
    for i, zone in enumerate(data["zones"], 1):
        zone.update(name=f"Zone {i}", stores=[names[name] for name in zone["stores"]])
    for i, supplier in enumerate(data["suppliers"], 1):
        supplier["name"] = f"Drill {i}"

    rng = random.Random(seed)
    stores = rng.sample(list(names.values()), 40)
    if kind == "dominant_zone":
        zones(data, partition(stores, [8] + [4] * 8), [40] + [1] * 8)
    elif kind == "rich_and_poor":
        zones(data, partition(stores, [4, 4, 5] + [3] * 9), [12] * 3 + [1] * 9)
    elif kind == "three_zones_per_site":
        groups = [stores[i::10] + stores[(i + 1) % 10::10] + stores[(i + 4) % 10::10] for i in range(10)]
        zones(data, groups)
    elif kind == "pure_monopolies":
        zones(data, partition(stores, [1] * 40), [rng.randint(2, 20) for _ in stores])
    elif kind == "twin_outposts":
        groups = partition(stores, [2] * 20)
        zones(data, groups, [rng.randint(5, 15) for _ in groups])
    elif kind == "crowded_centre":
        groups = [stores[:21], stores[7:28], *partition(stores[28:], [3] * 4)]
        zones(data, groups, [10, 10, 1, 1, 1, 1])
    elif kind == "uneven_shelves":
        zones(data, partition(stores, [5] * 8), [8, 9, 8, 9, 8, 9, 8, 9])
        for store in data["stores"]:
            store["shelfCapacity"] = rng.randint(55, 440)
    elif kind == "inverted_shelves":
        demand = site_demand(data)
        for i, store in enumerate(sorted(data["stores"], key=lambda s: demand[s["name"]])):
            store["shelfCapacity"] = 800 - 19 * i
    elif kind == "equal_sites":
        zones(data, partition(stores, [4] * 10))
    elif kind == "one_jewel":
        zones(data, partition(stores, [1] + [3] * 13), [18] + [2] * 13)
    elif kind == "two_jewels":
        zones(data, partition(stores, [1, 1, 2] + [4] * 9), [8, 8, 1] + [2] * 9)
    elif kind == "one_crowded_zone":
        zones(data, partition(stores, [15] + [1] * 25), [18] + [1] * 25)
    elif kind == "cheap_scarce_supply":
        for supplier, price, capacity in zip(data["suppliers"], [8, 11, 33, 39], [160, 240, 4600, 6200], strict=True):
            supplier.update(pricePerUnit=price, capacityPerTick=capacity)
    elif kind == "five_zones":
        zones(data, partition(stores, [8] * 5), [3, 5, 6, 8, 10])
    elif kind == "thirty_zones":
        zones(data, partition(stores, [1] * 20 + [2] * 10), [rng.randint(5, 15) for _ in range(30)])
    elif kind == "one_shared_market":
        zones(data, [stores])
    elif kind == "two_shared_markets":
        zones(data, partition(stores, [20, 20]))
    elif kind == "hub_and_spokes":
        zones(data, [stores[:10] + branch for branch in partition(stores[10:], [3] * 10)],
              [rng.randint(7, 13) for _ in range(10)])
    elif kind == "large_tiny_shelf":
        zones(data, [stores])
        for store in data["stores"]:
            store["shelfCapacity"] = 30
    elif kind == "bimodal_shelves":
        small = set(stores[:20])
        for store in data["stores"]:
            store["shelfCapacity"] = 85 if store["name"] in small else 850
    return data


def renderer_data(kind, data):
    if kind != "crowded_centre":
        return mapgen._renderer_data(data)
    outline, stores, zones_geo = mapgen._renderer_data(data)
    outline["bbox"] = {"minLng": 0, "maxLng": .4, "minLat": 0, "maxLat": .4}
    positions = [(.18, .2), (.22, .2), (.05, .05), (.35, .05), (.35, .35), (.05, .35)]
    centers = {}
    for zone, center in zip(zones_geo, positions, strict=True):
        zone["center"] = list(center)
        centers[zone["name"]] = center
    for store in stores:
        points = [centers[zone] for zone in store["zones"]]
        store["lng"] = sum(point[0] for point in points) / len(points)
        store["lat"] = sum(point[1] for point in points) / len(points)
    return outline, stores, zones_geo
