"""Generate deterministic Spice Rush maps and export server upload archives."""

import argparse
from dataclasses import dataclass, replace
from hashlib import sha256
import json
import math
import os
from pathlib import Path
import random
import re
from zipfile import ZIP_DEFLATED, ZipFile


MAPS_DIR = Path(__file__).with_name("maps")
KIT_DIR = Path(os.environ.get("SPICERUSH_KIT", Path(__file__).resolve().parents[2] / "SpiceRush"))
KIT_CONFIG = KIT_DIR / "game-server/src/main/resources/config"
DEMAND_PER_CUSTOMER = 1.66
TEAM_COUNTS = (4, 8, 12, 20)
SEEDS = range(1, 6)

FAMILIES = {
    "default_like": {},
    "scarce_supply": {"capacity_multiplier": 0.35},
    "abundant_supply": {"capacity_multiplier": 2.5},
    "few_big_zones": {"outposts_per_zone": 10},
    "many_small_zones": {"outposts_per_zone": 2},
    "high_overlap": {"two_zone_share": 0.8},
    "no_overlap": {"two_zone_share": 0},
    "cheap_vs_expensive_suppliers": {"supplier_price_spread": 0.85},
    "tiny_shelves": {"shelf_scale": 0.1},
    "huge_shelves": {"shelf_scale": 4},
    "few_outposts": {"outposts_per_team": 0.75},
    "one_supplier": {"supplier_count": 1},
}


@dataclass(frozen=True)
class Settings:
    outposts_per_team: float = 3
    people_per_team: int = 335
    outposts_per_zone: float = 4
    two_zone_share: float = 0.21
    population_spread: float = 0.37
    supplier_count: int = 7
    capacity_multiplier: float = 1.13
    base_price: int = 22
    supplier_price_spread: float = 0.2
    supplier_capacity_spread: float = 0.2
    shelf_remaining_demand_share: float = 0.45
    shelf_scale: float = 1
    demand_per_customer: float = DEMAND_PER_CUSTOMER

    def __post_init__(self):
        for field in ("people_per_team", "supplier_count", "base_price"):
            value = getattr(self, field)
            if type(value) is not int or value < 1:
                raise ValueError(f"{field} must be a positive integer")
        for field in ("outposts_per_team", "outposts_per_zone", "capacity_multiplier",
                      "shelf_scale", "demand_per_customer"):
            value = getattr(self, field)
            if not math.isfinite(value) or value <= 0:
                raise ValueError(f"{field} must be finite and positive")
        for field in ("two_zone_share", "population_spread", "supplier_price_spread",
                      "supplier_capacity_spread", "shelf_remaining_demand_share"):
            if not 0 <= getattr(self, field) <= 1:
                raise ValueError(f"{field} must be between 0 and 1")


def _round(value):
    return math.floor(value + 0.5)


def _deviations(rng, count):
    draws = [rng.uniform(-1, 1) for _ in range(count)]
    mean = sum(draws) / count
    centered = [draw - mean for draw in draws]
    scale = max(1, max(map(abs, centered)))
    return [draw / scale for draw in centered]


def _apportion(total, weights):
    weight_sum = sum(weights)
    quotas = [total * weight / weight_sum for weight in weights]
    parts = [math.floor(quota) for quota in quotas]
    order = sorted(range(len(parts)), key=lambda i: quotas[i] - parts[i], reverse=True)
    for i in order[:total - sum(parts)]:
        parts[i] += 1
    return parts


def generate(seed, teams=20, *, family="default_like", allow_monopoly=False, allow_duopoly=True,
             starting_demand_spread=0, allow_complete_shelf=True, **params) -> dict:
    """Return a map using a family preset with optional Settings field overrides."""
    if type(teams) is not int or teams < 1:
        raise ValueError("teams must be a positive integer")
    if family not in FAMILIES:
        raise ValueError(f"Unknown map family: {family}")
    if type(seed) is not int:
        raise ValueError("seed must be an integer")
    preset = Settings(**FAMILIES[family])
    settings = replace(preset, **params)
    rng = random.Random(seed)
    suffix = f"t{teams}-s{seed}"
    if settings != preset:
        digest = sha256(repr(settings).encode()).hexdigest()[:12]
        suffix += f"-{digest}"
    name = f"{family}-{suffix}"

    store_count = max(1, _round(teams * settings.outposts_per_team))
    overlap_count = _round(store_count * settings.two_zone_share) if store_count > 1 else 0
    total_links = store_count + overlap_count
    population = teams * settings.people_per_team
    target_zones = math.ceil(total_links / settings.outposts_per_zone)
    minimum_members = 3 if not allow_duopoly else (1 if allow_monopoly else 2)
    max_zones = max(1, min(total_links // minimum_members, population))
    zone_count = min(max_zones, max(2 if overlap_count else 1, target_zones))
    zones = [{"name": f"{name} Zone {i + 1}", "stores": []} for i in range(zone_count)]
    store_names = [f"{name} Outpost {i + 1}" for i in range(store_count)]
    shuffled_stores = rng.sample(store_names, store_count)
    for i, store_name in enumerate(shuffled_stores):
        candidates = rng.sample(zones, zone_count)
        candidates.sort(key=lambda zone: len(zone["stores"]))
        for zone in candidates[:2 if i < overlap_count and zone_count > 1 else 1]:
            zone["stores"].append(store_name)

    # Use tens like the kit when the average permits it, and conserve the exact total.
    weights = [1 + settings.population_spread * d for d in _deviations(rng, zone_count)]
    step = 10 if population >= 10 * zone_count else 1
    steps, remainder = divmod(population, step)
    # Given an extreme override, reserve a unit for any zone rounded to zero.
    parts = _apportion(steps, weights)
    for i, part in enumerate(parts):
        if part == 0:
            largest = max(range(zone_count), key=parts.__getitem__)
            parts[largest] -= 1
            parts[i] = 1
    for i, (zone, part) in enumerate(zip(zones, parts, strict=True)):
        zone["population"] = part * step + (remainder if i == 0 else 0)

    shelf_by_store = dict.fromkeys(store_names, 0)
    for zone in zones:
        total_demand = zone["population"] * settings.demand_per_customer
        equal_share = total_demand / len(zone["stores"])
        shelf = equal_share + settings.shelf_remaining_demand_share * (total_demand - equal_share)
        if starting_demand_spread:
            shelf *= 1 + rng.uniform(-starting_demand_spread, starting_demand_spread)
        shelf = math.ceil(shelf * settings.shelf_scale / 10) * 10
        if not allow_complete_shelf:
            shelf = min(shelf, max(1, math.ceil(total_demand) - 1))
        for store_name in zone["stores"]:
            shelf_by_store[store_name] = max(shelf_by_store[store_name], shelf)
    stores = [{"name": store_name, "shelfCapacity": shelf_by_store[store_name]}
              for store_name in store_names]

    demand = population * settings.demand_per_customer
    total_capacity = max(settings.supplier_count, _round(demand * settings.capacity_multiplier))
    deviations = _deviations(rng, settings.supplier_count)
    weights = [1 + settings.supplier_capacity_spread * d for d in deviations]
    capacities = _apportion(total_capacity - settings.supplier_count, weights)
    suppliers = [
        {
            "name": f"{name} Drill {i + 1}",
            "pricePerUnit": max(1, _round(settings.base_price * (1 + settings.supplier_price_spread * d))),
            "capacityPerTick": capacity + 1,
        }
        for i, (d, capacity) in enumerate(zip(deviations, capacities, strict=True))
    ]
    return {"name": name, "stores": stores, "zones": zones, "suppliers": suppliers}


def sunday_map(seed, profile):
    """Apply a map-maker profile to Sunday's fixed 38 outposts and 20 teams."""
    data = generate(seed, 20, family=profile, outposts_per_team=38 / 20)
    data["name"] = f"sunday-{profile}-t20-s{seed}"
    return data


def _renderer_data(map_data):
    zones = map_data["zones"]
    columns = math.ceil(math.sqrt(len(zones)))
    rows = math.ceil(len(zones) / columns)
    bounds = {"minLng": 0, "maxLng": columns / 10, "minLat": 0, "maxLat": rows / 10}
    outline = {"name": map_data["name"], "bbox": bounds}
    memberships = {store["name"]: [] for store in map_data["stores"]}
    zone_geo = []
    colors = ("#617dd1", "#b46536", "#4d9479", "#a760a1", "#b18a35")
    for i, zone in enumerate(zones):
        row, column = divmod(i, columns)
        center = [(column + 0.5) / 10, (row + 0.5) / 10]
        zone_geo.append({"name": zone["name"], "population": zone["population"],
                         "center": center, "radiusMeters": 4300, "c": colors[i % len(colors)]})
        for store_name in zone["stores"]:
            memberships[store_name].append(zone_geo[-1])

    store_geo = []
    offset_rng = random.Random(0)
    for store in map_data["stores"]:
        linked_zones = memberships[store["name"]]
        lng, lat = (sum(coords) / len(coords) for coords in zip(
            *(z["center"] for z in linked_zones), strict=True
        ))
        store_geo.append({
            **store,
            "lng": round(lng + offset_rng.uniform(-0.027, 0.027), 6),
            "lat": round(lat + offset_rng.uniform(-0.027, 0.027), 6),
            "zones": [zone["name"] for zone in linked_zones],
        })
    return outline, store_geo, zone_geo


def to_zip(map, path):
    """Write the gameplay documents and renderer assets to a path or binary stream."""
    outline, stores_geo, zones_geo = _renderer_data(map)
    suppliers = [{**s, "productCategory": "PRODUCE", "qualityTier": "STANDARD"}
                 for s in map["suppliers"]]
    documents = {
        "map.yaml": {"name": map["name"]},
        "stores.yaml": {"stores": map["stores"]},
        "zones.yaml": {"zones": map["zones"]},
        "suppliers.yaml": {"suppliers": suppliers},
        "outline.json": outline,
        "stores-geo.json": stores_geo,
        "zones-geo.json": zones_geo,
    }
    with ZipFile(path, "w", ZIP_DEFLATED) as archive:
        for filename, document in documents.items():
            # JSON quoting and flow collections are accepted by the server's YAML parser.
            archive.writestr(filename, json.dumps(document, ensure_ascii=False, allow_nan=False))


def _read_kit_yaml(path, section):
    """Read the fixed list/mapping subset used by the bundled config YAML files."""
    lines = path.read_text(encoding="utf-8").splitlines()
    if not lines or lines[0].strip() != f"{section}:":
        raise ValueError(f"{path}: expected top-level {section} list")
    rows = []
    for lineno, line in enumerate(lines[1:], 2):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if match := re.fullmatch(r"  - name: (.+)", line):
            rows.append({"name": match[1]})
        elif rows and (match := re.fullmatch(r"    (shelfCapacity|population|pricePerUnit|capacityPerTick): (\d+)", line)):
            rows[-1][match[1]] = int(match[2])
        elif rows and section == "zones" and line == "    stores:":
            rows[-1]["stores"] = []
        elif rows and "stores" in rows[-1] and (match := re.fullmatch(r"      - (.+)", line)):
            rows[-1]["stores"].append(match[1])
        elif section == "suppliers" and line in ("    productCategory: PRODUCE", "    qualityTier: STANDARD"):
            continue
        else:
            raise ValueError(f"{path}:{lineno}: unexpected YAML")
    return rows


def load_kit_default() -> dict:
    """Load the gameplay map bundled with the local Spice Rush kit."""
    if os.environ.get("SPICE_NO_KIT") == "1" or not KIT_CONFIG.is_dir():
        return json.loads((Path(__file__).with_name("kit") / "map.json").read_text(encoding="utf-8"))
    return {"name": "Default", **{
        section: _read_kit_yaml(KIT_CONFIG / f"{section}.yaml", section)
        for section in ("stores", "zones", "suppliers")
    }}


def statistics(map_data, demand_per_customer=DEMAND_PER_CUSTOMER):
    population = sum(zone["population"] for zone in map_data["zones"])
    capacity = sum(supplier["capacityPerTick"] for supplier in map_data["suppliers"])
    return {
        "stores": len(map_data["stores"]),
        "zones": len(map_data["zones"]),
        "total_population": population,
        "total_supplier_capacity": capacity,
        "capacity_demand_ratio": round(capacity / (population * demand_per_customer), 6),
        "cheapest_supplier_price": min(supplier["pricePerUnit"] for supplier in map_data["suppliers"]),
    }


def _write_suite():
    MAPS_DIR.mkdir(exist_ok=True)
    index = []
    for family in FAMILIES:
        for teams in TEAM_COUNTS:
            for seed in SEEDS:
                map_data = generate(seed, teams, family=family)
                filename = f'{map_data["name"]}.json'
                (MAPS_DIR / filename).write_text(json.dumps(map_data, indent=2) + "\n", encoding="utf-8")
                index.append({"file": filename, "family": family, "teams": teams, "seed": seed,
                              **statistics(map_data)})
    (MAPS_DIR / "index.json").write_text(json.dumps(index, indent=2) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--suite", action="store_true", help="regenerate sim/maps and its index")
    parser.add_argument("--family", choices=FAMILIES, default="default_like")
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--teams", type=int, default=20)
    parser.add_argument("--zip", type=Path, help="write the generated map as an upload ZIP")
    args = parser.parse_args()
    if args.suite:
        _write_suite()
        return
    map_data = generate(args.seed, args.teams, family=args.family)
    if args.zip:
        to_zip(map_data, args.zip)
    else:
        print(json.dumps(map_data, indent=2))


if __name__ == "__main__":
    main()
