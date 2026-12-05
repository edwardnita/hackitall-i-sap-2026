#!/usr/bin/env python3
"""Play one team bot in a 20-team match and print how it did.

    python3 tools/team_match.py team_<label> [--rivals reference|self|mixed|house] [--map default|varied]
                                             [--ticks 500] [--matches 4] [--workers 2] [--seed 1]
                                             [--unannounced]

The team bot takes one seat. The other 19 seats are reference bots, copies of the team bot, or
nine copies and ten reference bots, or `house`: the team's own best bots (v2, proven_2,
consensus, atlas2) and the three strongest bots written blind overnight (x3, x2, x4). `default` is the kit's Default map (24 outposts); `varied`
plays generated maps with 40 outposts, a different one per match. The same --seed replays the
same maps and seating, so two versions of a bot can be compared match by match.
"""
import argparse
import sys
import time
import traceback
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

FAMILIES = ("default_like", "high_overlap", "no_overlap", "scarce_supply", "many_small_zones",
            "few_big_zones", "abundant_supply", "cheap_vs_expensive_suppliers")
TEAMS = 20
# --rivals house: our current bots and the strongest blind-written ones, 19 seats in all.
HOUSE = (["ours_v2"] * 3 + ["proven_2"] * 3 + ["consensus"] * 3 + ["ours_atlas2"] * 2
         + ["team_x3"] * 3 + ["team_x2"] * 3 + ["team_x4"] * 2)


def house_entry(name):
    """(registry name, params) for a house seat; proven_2 and consensus are gene settings from the field plan."""
    if not name.startswith(("proven_", "consensus", "ours_atlas2")):
        return name, {}
    import json
    from sim.policies import REGISTRY
    spec = json.loads((ROOT / "sim/field/plan.json").read_text())["challengers"][name]
    if "champion" in spec:
        return "ours_atlas2", {"champion": spec["champion"]}
    if "field_genome" not in REGISTRY:
        from sim.atlas2.genome import GeneBot
        REGISTRY["field_genome"] = GeneBot
    return "field_genome", {"genes": spec["genes"]}


def job(task):
    label, rivals, kind, ticks, index, base, announced = task
    try:
        from sim import mapgen
        from sim.run_match import stable_seed
        from sim.tournament import freeze, play

        seed = stable_seed("team match", base, index)
        field = [(1, label, {})]
        if rivals == "house":
            field += [(seat, *house_entry(name)) for seat, name in enumerate(HOUSE, 2)]
        else:
            copies = {"reference": 0, "self": TEAMS - 1, "mixed": (TEAMS - 1) // 2}[rivals]
            field += [(seat, label if seat - 2 < copies else "reference", {}) for seat in range(2, TEAMS + 1)]
        rival_group = "house bots" if rivals == "house" else "reference bots"
        settings = dict(playingTicks=ticks, auctionStrategy="SEQUENTIAL", auctionRoundDurationSeconds=10,
                        auctionMaxStoresPerTeam=2, startingBalance=100000)
        name, map_data = "default", None
        if kind == "varied":
            family = FAMILIES[(base + index) % len(FAMILIES)]
            data = mapgen.generate(base * 1000 + index, TEAMS, family=family, outposts_per_team=2)
            outline, stores, zones = mapgen._renderer_data(data)
            map_data = data, freeze(dict(outline=outline, stores=stores, zones=zones))
            name = f"{family} ({len(data['stores'])} outposts)"
        started = time.perf_counter()
        rows, extra = play(field, "default", settings, seed, "seeded", announced=announced,
                           trace=True, map_data=map_data)
        mine = next(r for r in rows if r["team"] == "House 01")
        groups = {"copies": [], rival_group: []}
        for r in rows:
            if r is not mine:
                groups["copies" if r["policy"] == label and rivals != "house" else rival_group].append(r["net_worth"])
        if rivals == "house":
            groups["best house bot"] = [max(r["net_worth"] for r in rows if r is not mine)]
        slowest = max(extra["callback_ns"][k]["max"] for k in ("auction", "tick")) / 1e6
        return dict(index=index, map=name, seconds=time.perf_counter() - started, slowest=slowest,
                    groups={k: mean(v) for k, v in groups.items() if v},
                    **{k: mine[k] for k in ("net_worth", "rank", "outposts_won", "auction_spend",
                                            "units_sold", "mean_final_rating")})
    except Exception:  # noqa: BLE001
        return dict(index=index, error=traceback.format_exc())


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("bot", help="team_<label>, the file name in sim/policies without .py")
    parser.add_argument("--rivals", choices=("reference", "self", "mixed", "house"), default="reference")
    parser.add_argument("--map", choices=("default", "varied"), default="default")
    parser.add_argument("--ticks", type=int, default=500)
    parser.add_argument("--matches", type=int, default=4)
    parser.add_argument("--workers", type=int, default=2)
    parser.add_argument("--seed", type=int, default=1)
    parser.add_argument("--unannounced", action="store_true",
                        help="do not pass the round length to the bot's constructor")
    args = parser.parse_args()
    label = args.bot.removesuffix(".py")
    if not label.startswith("team_"):
        label = "team_" + label

    from sim.policies import REGISTRY, TEAM_ERRORS
    if label in TEAM_ERRORS:
        print(f"{label} failed to import:\n{TEAM_ERRORS[label]}", file=sys.stderr)
        return 1
    if label not in REGISTRY:
        print(f"No sim/policies/{label}.py with a class Policy", file=sys.stderr)
        return 2
    if not 1 <= args.ticks <= 5000 or not 1 <= args.matches <= 40:
        parser.error("--ticks must be 1..5000 and --matches 1..40")

    tasks = [(label, args.rivals, args.map, args.ticks, i, args.seed, not args.unannounced)
             for i in range(1, args.matches + 1)]
    workers = max(1, min(2, args.workers, len(tasks)))
    started = time.perf_counter()
    if workers == 1:
        results = [job(task) for task in tasks]
    else:
        with ProcessPoolExecutor(workers) as pool:
            results = list(pool.map(job, tasks))
    failed = [r for r in results if "error" in r]
    done = [r for r in results if "error" not in r]
    print(f"{label} against {args.rivals} rivals, {args.map} map, {args.ticks} ticks")
    for r in done:
        rating = r["mean_final_rating"]
        print(f"match {r['index']}: net worth {r['net_worth']:>9,}  rank {r['rank']:>2}/{TEAMS}  outposts {r['outposts_won']}"
              f"  auction spend {r['auction_spend']:>7,}  units sold {r['units_sold']:>7,}"
              f"  rating {rating if rating == '' else format(rating, '.2f'):>4}"
              f"  slowest decision {r['slowest']:.2f} ms  map {r['map']}")
    if done:
        ratings = [r["mean_final_rating"] for r in done if r["mean_final_rating"] != ""]
        line = (f"mean:    net worth {mean(r['net_worth'] for r in done):>9,.0f}  rank {mean(r['rank'] for r in done):.1f}/{TEAMS}"
                f"  outposts {mean(r['outposts_won'] for r in done):.2f}"
                f"  auction spend {mean(r['auction_spend'] for r in done):>7,.0f}"
                f"  units sold {mean(r['units_sold'] for r in done):>7,.0f}"
                f"  rating {format(mean(ratings), '.2f') if ratings else '-'}")
        print(line)
        for group in ("copies", "reference bots", "house bots", "best house bot"):
            values = [r["groups"][group] for r in done if group in r["groups"]]
            if values:
                print(f"         mean net worth of the {group} in the same matches: {mean(values):,.0f}")
        print(f"{len(done)} matches in {time.perf_counter() - started:.0f} s")
    for r in failed:
        print(f"match {r['index']} stopped with an error:\n{r['error']}", file=sys.stderr)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
