"""What is it worth to know which outposts stand in which zone before the auction?

The organisers announced (4 Dec) that /game/state will list, for every zone, the ids of its outposts
(`zones[].storeIds`). Until then that list was only certain lot by lot, when a lot opened. This plays the
same Sunday-shaped matches of the train gauntlet in four worlds and compares our result:

    all     every bot knows the map from the start   (the new API; what the simulator always assumed)
    none    no bot knows it; each learns a lot's zones when the lot opens   (old API, no map served)
    ours    only our bot knows it                     (old API, we alone had worked the map out)
    rivals  every rival knows it, we do not           (old API, we alone had failed to)

    python3 tools/storeids_impact.py [--cells 50] [--workers 4] [--challenger ours]

No AI, no game server. Prints a table and writes logs/storeids-impact.json.
"""
import argparse
import json
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

WORLDS = ("all", "none", "ours", "rivals")


def blind(bot):
    """This bot starts without the map: it sees a lot's zones only when the lot opens."""
    reset = bot.reset

    def without_map(view):
        view = dict(view)
        view["map"] = dict(view.get("map") or {}, data=None)
        return reset(view)
    bot.reset = without_map


def job(task):
    from sim import gauntlet, tournament
    world, cell, args = task
    real_auction = tournament.auction

    def auction(e, bots, geometry, seed, *rest, **more):
        for name, bot in zip(e.names, bots):
            ours = name == "House 01"
            if world == "none" or (world == "ours" and not ours) or (world == "rivals" and ours):
                blind(bot)
        return real_auction(e, bots, geometry, seed, *rest, **more)
    tournament.auction = auction
    try:
        row = gauntlet.job((cell, args))
    finally:
        tournament.auction = real_auction
    return world, cell["id"], cell["field"], row["ratio"], row["dnq"], row["win"], row["ours"]["outposts_won"], \
        row["ours"]["net_worth"]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cells", type=int, default=50)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--challenger", default="ours")
    opts = ap.parse_args()
    from sim import gauntlet
    spec = json.loads((ROOT / "sim/experiments/gauntlet_train.json").read_text())
    by_field = {}
    for cell in spec["cells"]:
        if cell.get("slice") == "sunday":
            by_field.setdefault(cell["field"], []).append(cell)
    per_field = max(1, opts.cells // len(by_field))
    cells = [c for group in by_field.values() for c in group[:: max(1, len(group) // per_field)][:per_field]]
    tasks = [(w, c, gauntlet.arguments(spec, c, opts.challenger)) for c in cells for w in WORLDS]
    start = time.monotonic()
    rows = []
    with ProcessPoolExecutor(opts.workers) as pool:
        for i, row in enumerate(pool.map(job, tasks), 1):
            rows.append(row)
            if i % 20 == 0:
                print(f"{i}/{len(tasks)} matches, {time.monotonic() - start:.0f}s", file=sys.stderr, flush=True)
    out = {"challenger": opts.challenger, "cells": len(cells), "seconds": round(time.monotonic() - start),
           "rows": rows, "worlds": {}}
    base = {r[1]: r for r in rows if r[0] == "all"}
    print(f"{opts.challenger}, {len(cells)} Sunday-shaped matches per world, same matches in every world\n")
    print("world   | mean / best rival | worst 10% | wins | no outpost | outposts | net worth | better / worse than 'all'")
    for world in WORLDS:
        group = [r for r in rows if r[0] == world]
        ratios = sorted(r[3] for r in group)
        diffs = [r[3] - base[r[1]][3] for r in group]
        summary = dict(mean=round(mean(ratios), 4), p10=round(ratios[int(0.1 * (len(ratios) - 1))], 4),
                       wins=round(mean(r[5] for r in group), 3), dnq=sum(r[4] for r in group),
                       outposts=round(mean(r[6] for r in group), 2), net_worth=round(mean(r[7] for r in group)),
                       against_all=round(mean(diffs), 4), better=sum(d > 0.005 for d in diffs),
                       worse=sum(d < -0.005 for d in diffs),
                       fields={f: round(mean(r[3] for r in group if r[2] == f), 3) for f in by_field})
        out["worlds"][world] = summary
        print(f"{world:7} | {summary['mean']:.3f} | {summary['p10']:.3f} | {summary['wins']:.0%} | {summary['dnq']} | "
              f"{summary['outposts']:.2f} | {summary['net_worth']:,} | {summary['against_all']:+.3f} "
              f"({summary['better']} better, {summary['worse']} worse)   {summary['fields']}")
    (ROOT / "logs/storeids-impact.json").write_text(json.dumps(out, separators=(",", ":")), encoding="utf-8")


if __name__ == "__main__":
    main()
