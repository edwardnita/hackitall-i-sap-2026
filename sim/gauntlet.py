"""Run a fixed defender spec, or reproduce its scoreboard from the saved results."""
import argparse
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
from itertools import cycle, islice
import json
from math import floor
from pathlib import Path
import random
from statistics import mean
import sys
import time

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    __package__ = "sim"
from .tournament import OUTPUT, ROOT, REGISTRY, play, roster

EXPERIMENTS = ROOT / "sim/experiments"
BLIND = ["blind_astra", "blind_sol", "blind_opus"]
HOSTILE = ["undercutter", "price_dumper", "rating_drain", "rating_raid", "reputation_buyer",
           "drill_hoarder", "cheap_drill_lock", "capacity_buyer", "parallel_fallback",
           "auction_spoiler", "deadline_sniper", "auction_whale"]
WEAK = ["reference", "late_starter", "monopoly_fixed", "zone_follower", "idle", "random_bot"]


def rotated(items, count, offset):
    offset %= len(items)
    return list(islice(cycle(items[offset:] + items[:offset]), count))


def field_for(cell, challenger, mirrors, attackers, mixed):
    n, seed, label = cell["teams"] - 1, cell["seed"], cell["field"]
    if label == "mixed":
        # Replace one rotating pool seat; proportionally scale the same composition at 8/12.
        pool_size = round(n * 8 / 19)
        base = roster(dict(field=mixed["field"]), seed, "")
        base = [entry[1] for entry in base]
        rng = random.Random(seed)
        rivals = rng.sample(base, n - pool_size)
        rivals += rotated(mixed["pools"][0]["policies"], pool_size, seed)
    elif label == "blind":
        rivals = rotated(BLIND, n, seed)
    elif label == "weak":
        rivals = BLIND + rotated(WEAK, n - len(BLIND), seed)
    elif label == "mirror":
        rivals = rotated(mirrors, 4, seed) + rotated(BLIND, n - 4, seed)
    elif label == "hostile":
        policies = list(HOSTILE)
        for name, factory in REGISTRY.items():
            if getattr(factory, "hostile", False) and name not in policies:
                policies.append(name)
        # The manifest selects measured attacks. Keep other registered variants
        # callable for experiments without changing the defender's field.
        index = {name: i for i, name in enumerate(policies)}
        for entry in attackers:
            name = entry if isinstance(entry, str) else entry["policy"]
            if name in index:
                policies[index[name]] = entry
            else:
                index[name] = len(policies)
                policies.append(entry)
        # All hostile cells have 20 teams. If the manifest eventually exceeds the
        # available seats, rotate it reproducibly and retain a blind opponent.
        count = min(n - 1, len(policies))
        rivals = rotated(policies, count, seed) + rotated(BLIND, n - count, seed)
    else:
        raise ValueError(f"Unknown field {label}")
    return roster(dict(field=[challenger, *rivals]), seed, "")


def arguments(spec, cell, challenger="ours"):
    manifest = EXPERIMENTS / "attackers.json"
    attackers = json.loads(manifest.read_text()) if manifest.exists() else []
    mixed = json.loads((EXPERIMENTS / "baseline_field.json").read_text())
    field = field_for(cell, challenger, spec["mirrors"], attackers, mixed)
    family = cell.get("profile", cell["family"])
    filename = f'{family}-t{cell["teams"]}-s{cell["map_seed"]}.json'
    if cell.get("slice", cell["family"]) == "sunday":
        filename = "sunday-" + filename
    cfg = dict(playingTicks=cell["ticks"], auctionStrategy=cell["mode"],
               maxContractDurationFraction=cell["fraction"]) | cell["settings"]
    return (field, filename, cfg, cell["seed"], "seeded")


def job(task):
    cell, args = task
    rows = play(*args, announced=cell["announced"])
    ours = next(r for r in rows if r["team"] == "House 01")
    rivals = [r for r in rows if r is not ours]
    best = max(rivals, key=lambda r: r["net_worth"])
    worth = ours["net_worth"]
    ratio = min(2, worth / best["net_worth"]) if best["net_worth"] else (2 if worth else 1)
    return cell | dict(ratio=ratio, relative=worth / mean(r["net_worth"] for r in rows),
                       win=int(worth >= best["net_worth"] and ours["outposts_won"] > 0),
                       dnq=int(ours["outposts_won"] == 0), ours=ours, best=best)


def metrics(rows):
    ratios = sorted(r["ratio"] for r in rows)
    pos = (len(rows)-1) * .1
    lower = floor(pos)
    p10 = ratios[lower] + (pos-lower) * (ratios[min(lower+1, len(rows)-1)] - ratios[lower])
    return (len(rows), sum(r["dnq"] for r in rows), mean(ratios), p10,
            mean(r["relative"] for r in rows), mean(r["win"] for r in rows))


def scoreboard(rows):
    lines = ["| Slice | Matches | DNQ | Mean / best | P10 / best | Relative worth | Wins |",
             "|---|---:|---:|---:|---:|---:|---:|"]
    def add(label, group):
        n, dnq, ratio, p10, relative, win = metrics(group)
        lines.append(f"| {label} | {n} | {dnq} | {ratio:.4f} | {p10:.4f} | {relative:.4f} | {win:.1%} |")
    add("All", rows)
    if "slice" in rows[0]:
        for label in ("sunday", "robustness"):
            group = [r for r in rows if r["slice"] == label]
            add(label, group)
            for field in sorted({r["field"] for r in group}):
                add(f"{label} {field}", [r for r in group if r["field"] == field])
    for axis in ("field", "ticks", "teams", "mode", "family", "announced"):
        groups = defaultdict(list)
        for row in rows:
            groups[row[axis]].append(row)
        for value in sorted(groups):
            add(f"{axis} {value}", groups[value])
    lines.extend(["", "| Worst cell | Field | Map (seed) | Teams | Ticks | Mode | Fraction | Announced | Settings | Game seed | Rival | Ratio |",
                  "|---:|---|---|---:|---:|---|---:|---|---|---:|---|---:|"])
    for r in sorted(rows, key=lambda r: r["ratio"])[:15]:
        lines.append(f'| {r["id"]} | {r["field"]} | {r["family"]} {r.get("profile","")} ({r["map_seed"]}) '
                     f'| {r["teams"]} | {r["ticks"]} | {r["mode"]} | {r["fraction"]} | {r["announced"]} '
                     f'| {json.dumps(r["settings"],separators=(",",":"))} | {r["seed"]} | {r["best"]["policy"]} | {r["ratio"]:.4f} |')
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("spec", type=Path)
    parser.add_argument("--workers", type=int, default=8)
    parser.add_argument("--challenger", default="ours")
    parser.add_argument("--output", type=Path)
    parser.add_argument("--score-only", action="store_true")
    parser.add_argument("--trace-cell", type=int)
    args = parser.parse_args()
    spec = json.loads(args.spec.read_text())
    path = args.output or OUTPUT / spec["name"] / f"{args.challenger}.jsonl"
    if args.trace_cell is not None:
        cell = next(c for c in spec["cells"] if c["id"] == args.trace_cell)
        rows, trace = play(*arguments(spec, cell, args.challenger), announced=cell["announced"], trace=True)
        print(json.dumps(dict(cell=cell, rows=rows, trace=trace)))
        return
    if args.score_only:
        rows = [json.loads(line) for line in path.read_text().splitlines()]
    else:
        tasks = [(c, arguments(spec, c, args.challenger)) for c in spec["cells"]]
        path.parent.mkdir(parents=True, exist_ok=True)
        partial = path.with_suffix(".partial")
        start = time.monotonic()
        rows = []
        with ProcessPoolExecutor(args.workers) as pool, partial.open("w") as out:
            for i, row in enumerate(pool.map(job, tasks), 1):
                rows.append(row)
                out.write(json.dumps(row, separators=(",", ":")) + "\n")
                if i % 60 == 0:
                    out.flush()
                    print(f"{i}/{len(tasks)} matches, {time.monotonic()-start:.0f}s", file=sys.stderr, flush=True)
        partial.replace(path)
        print(f"Finished in {time.monotonic()-start:.1f}s", file=sys.stderr)
    if len(rows) != len(spec["cells"]) or any(
            any(row.get(k) != v for k, v in cell.items()) for row, cell in zip(rows, spec["cells"])):
        raise ValueError("Saved rows do not match the fixed cell schedule")
    print(scoreboard(rows))


if __name__ == "__main__":
    main()
