"""Measure registered game-policy changes in unchanged gauntlet cells.

The control has ours_v2 in the challenger seat and rival_best in the measured
rival seats. Every treatment keeps the same names, seeds and surrounding field.
"""
import argparse
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor, as_completed
import json
from pathlib import Path
import random
import time

from .gauntlet import BLIND, EXPERIMENTS, HOSTILE, arguments, job, rotated
from .tournament import play, roster

ATTACKS = (
    "anti_auction_cap", "anti_second_bait", "anti_qualification", "anti_parallel_fallback",
    "anti_capacity", "anti_queue", "anti_renewal", "anti_dump", "anti_rating",
    "anti_price_signal", "anti_tail",
)

ABLATIONS = {
    "broad_auction": {"auction": "broad"},
    "short_supply": {"supply": "short"},
    "no_rating": {"rating": False},
}


def sample(cells, offset):
    sunday = defaultdict(list)
    robustness = defaultdict(list)
    for cell in cells:
        if cell["slice"] == "sunday":
            sunday[cell["field"], cell["family"]].append(cell)
        elif cell["mode"] == "ZONE_PARALLEL" or cell["announced"]:
            robustness[cell["mode"], cell["field"]].append(cell)
    picked = [group[offset] for group in sunday.values()]
    # Keep short, long, parallel and announced non-default economies in the screen.
    for group in robustness.values():
        group.sort(key=lambda c: (c["family"] != "few_outposts", c["id"]))
        picked.extend(group[offset * 2:offset * 2 + 2])
    return sorted(picked, key=lambda cell: cell["id"])


def original_field(spec, cell, challenger):
    args = arguments(spec, cell, challenger)
    if cell["field"] != "hostile":
        return args
    n, seed = cell["teams"] - 1, cell["seed"]
    count = min(n - 1, len(HOSTILE))
    rivals = rotated(HOSTILE, count, seed) + rotated(BLIND, n - count, seed)
    return (roster({"field": [challenger, *rivals]}, seed, ""), *args[1:])


def measurements(cell, args, replacements, policy, copies):
    field, *match = args
    names = {f"House {seat:02}" for seat in replacements}
    field = [(seat, policy, {}) if seat in replacements else (seat, base, params)
             for seat, base, params in field]
    rows = play(field, *match, announced=cell["announced"])
    by_name = {r["team"]: r for r in rows}
    return {
        "id": cell["id"], "field": cell["field"], "slice": cell["slice"],
        "family": cell["family"], "mode": cell["mode"], "seed": cell["seed"],
        "tick_limit": cell["ticks"], "announced": cell["announced"],
        "policy": policy, "copies": copies, "attacker_seats": sorted(names),
        "rows": by_name,
    }


def run_task(task):
    cell, args, policy, settings = task
    if isinstance(settings, dict):
        field, *match = args
        changed = [(seat, name, settings if seat == 1 else params) for seat, name, params in field]
        return job((cell, (changed, *match))) | {"variant": policy}
    copies = settings
    possible = [seat for seat, name, _ in args[0] if seat != 1 and not name.startswith("ours_v")]
    random.Random(cell["seed"]).shuffle(possible)
    return measurements(cell, args, possible[:copies], policy, copies)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--spec", type=Path, default=EXPERIMENTS / "gauntlet_train.json")
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--offset", type=int, default=0, choices=range(3))
    parser.add_argument("--copies", type=int, default=1, choices=(1, 3))
    parser.add_argument("--policy", choices=ATTACKS, action="append")
    parser.add_argument("--ablations", action="store_true")
    parser.add_argument("--sunday-only", action="store_true")
    args = parser.parse_args()
    if args.ablations and (args.policy or args.copies != 1):
        parser.error("--ablations has its own challenger policies")
    spec = json.loads(args.spec.read_text())
    cells = sample(spec["cells"], args.offset)
    if args.ablations or args.sunday_only:
        cells = [c for c in cells if c["slice"] == "sunday"]
    if args.ablations:
        variants = ABLATIONS
        challenger = "rival_best"
    else:
        selected = args.policy or ATTACKS
        variants = dict.fromkeys(("rival_best", *selected), args.copies)
        challenger = "ours_v2"
    tasks = [(cell, original_field(spec, cell, challenger), name, setting)
             for cell in cells for name, setting in variants.items()]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    partial = args.output.with_suffix(".partial")
    started = time.monotonic()
    with ProcessPoolExecutor(8) as pool, partial.open("w") as out:
        futures = [pool.submit(run_task, task) for task in tasks]
        for i, future in enumerate(as_completed(futures), 1):
            print(json.dumps(future.result(), separators=(",", ":")), file=out, flush=True)
            if i % 60 == 0:
                print(f"{i}/{len(tasks)} matches, {time.monotonic() - started:.0f}s", flush=True)
    partial.replace(args.output)
    print(f"{len(tasks)} matches in {time.monotonic() - started:.1f}s", flush=True)


if __name__ == "__main__":
    main()
