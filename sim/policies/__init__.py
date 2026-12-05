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
from .versions.ours_opus1 import Ours as OpusRoundOne

REGISTRY["ours"] = Ours
REGISTRY["ours_opus1"] = OpusRoundOne
INITIAL_EDGES = (
    "edge_rating_upside", "edge_passed_lots", "edge_quiet_close",
    "edge_refund_float", "edge_spare_drill", "edge_headroom", "edge_runway",
    "edge_growth_term", "edge_coast", "edge_supply_frontier",
)
FOLLOWUP_EDGES = (
    "edge_wallet_option", "edge_priority_ladder", "edge_sister_quote",
    "edge_refinance", "edge_price_impact", "edge_first_till",
    "edge_twin_bid", "edge_release_wave",
)
EDGE_POLICIES = INITIAL_EDGES + FOLLOWUP_EDGES + (
    "edge_class_position", "edge_twin_ladder", "edge_local_receipts",
    "edge_selective_second", "edge_selective_twin_ladder", "edge_portfolio", "edge_refinance_portfolio",
)
for name in EDGE_POLICIES:
    REGISTRY[name] = import_module(f".{name}", __name__).Policy
for name in (
    "rival_best",
    "anti_auction_cap",
    "anti_second_bait",
    "anti_qualification",
    "anti_parallel_fallback",
    "anti_capacity",
    "anti_queue",
    "anti_renewal",
    "anti_dump",
    "anti_rating",
    "anti_price_signal",
    "anti_demand_band",
    "anti_tail",
):
    REGISTRY[name] = import_module(f".{name}", __name__).Policy
for version in sorted(Path(__file__).with_name("versions").glob("ours_v[0-9]*.py")):
    REGISTRY[version.stem] = import_module(f".versions.{version.stem}", __name__).Ours
REGISTRY["ours_atlas"] = import_module(".ours_atlas", __name__).make_policy
REGISTRY["ours_atlas2"] = import_module(".ours_atlas2", __name__).Policy
# Fable challenger, frozen copy of second_opinion.py (sha256 eac977d3…) for the 5 Dec test.
REGISTRY["fable_frozen"] = import_module(".fable_frozen", __name__).Policy
REGISTRY["switch_fable"] = import_module(".switch_fable", __name__).Policy
REGISTRY["hybrid_pricing"] = import_module(".hybrid_pricing", __name__).Policy
REGISTRY["hybrid_firm"] = import_module(".hybrid_pricing", __name__).Firm
REGISTRY["hybrid_auction"] = import_module(".hybrid_auction", __name__).Policy

# Bots written by independent teams (sim/policies/team_*.py). A broken file must never break this
# package: long runs import it at every chunk. Failures are kept in TEAM_ERRORS instead of raised.
TEAM_ERRORS = {}
for _team in sorted(Path(__file__).parent.glob("team_*.py")):
    try:
        REGISTRY[_team.stem] = import_module(f".{_team.stem}", __name__).Policy
    except (Exception, SystemExit):  # noqa: BLE001
        import traceback
        TEAM_ERRORS[_team.stem] = traceback.format_exc()
REGISTRY["petru4_hybrid"] = import_module(".petru4_hybrid", __name__).Policy
REGISTRY["petru4_safe"] = import_module(".petru4_hybrid", __name__).Safe
for _name in ("any", "half", "open", "bargain"):   # Hybrid Pricing that goes for two outposts
    REGISTRY[f"hybrid_two_{_name}"] = getattr(import_module(".hybrid_two", __name__), _name.capitalize())
REGISTRY["petru5_safe"] = import_module(".petru5_safe", __name__).Policy
REGISTRY["petru5_safe_late"] = import_module(".petru5_safe", __name__).Late
REGISTRY["petru5_safe_last"] = import_module(".petru5_safe", __name__).Last

# Replicas of the styles seen in the 5 Dec practice recording (sim/policies/rival_*.py). They are only
# reachable by name (tools/game15_replay.py, or a field plan that lists them); a broken file is skipped.
RIVAL_ERRORS = {}
for _rival in sorted(Path(__file__).parent.glob("rival_*.py")):
    if _rival.stem in REGISTRY:
        continue
    try:
        REGISTRY[_rival.stem] = import_module(f".{_rival.stem}", __name__).Policy
    except (Exception, SystemExit):  # noqa: BLE001
        import traceback
        RIVAL_ERRORS[_rival.stem] = traceback.format_exc()
