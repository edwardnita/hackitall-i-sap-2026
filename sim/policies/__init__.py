"""Rival factory registry. Each call creates an independent player."""
from importlib import import_module

NAMES = (
    "reference",
    "blind_opus",
    "blind_astra",
    "blind_sol",
    "monopoly_fixed",
    "zone_follower",
    "undercutter",
    "price_dumper",
    "rating_drain",
    "rating_raid",
    "reputation_buyer",
    "drill_hoarder",
    "cheap_drill_lock",
    "capacity_buyer",
    "parallel_fallback",
    "auction_spoiler",
    "deadline_sniper",
    "auction_whale",
    "late_starter",
    "random_bot",
    "idle",
)
REGISTRY = {name: import_module(f".{name}", __name__).Policy for name in NAMES}

# These policies use the complete player API snapshot, unlike the compact rival feed.
from pathlib import Path
from .ours import Ours

REGISTRY["ours"] = Ours
REGISTRY["rival_best"] = import_module(".rival_best", __name__).Policy
for version in sorted(Path(__file__).with_name("versions").glob("ours_v[0-9]*.py")):
    REGISTRY[version.stem] = import_module(f".versions.{version.stem}", __name__).Ours
