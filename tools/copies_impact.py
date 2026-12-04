"""What happens when other teams play exactly our strategy?

Plays the same Sunday-shaped matches of the train gauntlet twice:

    normal   the field as the gauntlet built it
    copies   the same field, with N rivals (default 4) replaced by copies of our bot

and compares our seat, the copies, and the whole table: net worth, rank, outposts, auction prices,
units sold, teams left without an outpost.

    python3 tools/copies_impact.py [--cells 40] [--copies 4] [--workers 3] [--challenger ours]

No AI, no game server. Prints a table and writes logs/copies-impact.json.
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

KEEP = ("team", "policy", "net_worth", "rank", "classification", "outposts_won", "auction_spend", "contract_spend",
        "revenue", "units_sold", "units_wasted", "mean_final_rating", "neighbors")


def with_copies(field, challenger, copies):
    """The same field with `copies` rivals, evenly spread over the seats, replaced by our bot."""
    rivals = [i for i, (seat, policy, params) in enumerate(field) if i and policy != challenger]
    chosen = {rivals[round(k * (len(rivals) - 1) / max(1, copies - 1))] for k in range(copies)}
    return [(seat, challenger, {}) if i in chosen else (seat, policy, params)
            for i, (seat, policy, params) in enumerate(field)]


def job(task):
    from sim import gauntlet
    world, cell, args = task
    start = time.monotonic()
    rows = gauntlet.play(*args, announced=cell["announced"])
    return world, cell["id"], cell["field"], round(time.monotonic() - start, 1), [{k: r[k] for k in KEEP} for r in rows]


def summary(matches, challenger):
    """One line of numbers for a world: our seat, the other copies of us, and everybody."""
    us, copies, everyone, shared, best_copy = [], [], [], [], []
    for rows in matches:
        ours = next(r for r in rows if r["team"] == "House 01")
        same = [r for r in rows if r["policy"] == challenger and r is not ours]
        rivals = [r for r in rows if r is not ours]
        best = max(r["net_worth"] for r in rivals)
        us.append(dict(ours, ratio=min(2, ours["net_worth"] / best) if best else 1))
        copies.extend(same)
        everyone.extend(rows)
        if same:
            near = {"House " + n.strip() for n in ours["neighbors"].split("House ")[1:]}
            shared.append(bool(near & {r["team"] for r in same}))
            best_copy.append(ours["net_worth"] >= max(r["net_worth"] for r in same))

    def block(rows):
        if not rows:
            return None
        won = [r for r in rows if r["outposts_won"]]
        return dict(net_worth=round(mean(r["net_worth"] for r in rows)), rank=round(mean(r["rank"] for r in rows), 2),
                    outposts=round(mean(r["outposts_won"] for r in rows), 2),
                    no_outpost=round(mean(not r["outposts_won"] for r in rows), 3),
                    price_per_outpost=round(sum(r["auction_spend"] for r in won) /
                                            max(1, sum(r["outposts_won"] for r in won))),
                    units_sold=round(mean(r["units_sold"] for r in rows)),
                    sold_nothing=sum(1 for r in won if not r["units_sold"]),
                    rating=round(mean(r["mean_final_rating"] for r in won), 2) if won else None)
    ratios = sorted(r["ratio"] for r in us)
    return dict(matches=len(matches), ours=block(us), copies=block(copies), table=block(everyone),
                ratio_mean=round(mean(ratios), 3), ratio_p10=round(ratios[int(.1 * (len(ratios) - 1))], 3),
                top3=round(mean(r["rank"] <= 3 for r in us), 3), top7=round(mean(r["rank"] <= 7 for r in us), 3),
                first=round(mean(r["rank"] == 1 for r in us), 3),
                next_to_a_copy=round(mean(shared), 3) if shared else None,
                best_of_the_copies=round(mean(best_copy), 3) if best_copy else None)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--cells", type=int, default=40)
    ap.add_argument("--copies", type=int, default=4)
    ap.add_argument("--workers", type=int, default=3)
    ap.add_argument("--challenger", default="ours")
    opts = ap.parse_args()
    from sim import gauntlet
    spec = json.loads((ROOT / "sim/experiments/gauntlet_train.json").read_text())
    by_field = {}
    for cell in spec["cells"]:
        if cell.get("slice") == "sunday" and cell["field"] != "mirror":  # mirror already holds copies of an old us
            by_field.setdefault(cell["field"], []).append(cell)
    per_field = max(1, opts.cells // len(by_field))
    cells = [c for group in by_field.values() for c in group[:: max(1, len(group) // per_field)][:per_field]]
    tasks = []
    for cell in cells:
        field, *rest = gauntlet.arguments(spec, cell, opts.challenger)
        tasks.append(("normal", cell, (field, *rest)))
        tasks.append(("copies", cell, (with_copies(field, opts.challenger, opts.copies), *rest)))
    start = time.monotonic()
    done = []
    with ProcessPoolExecutor(opts.workers) as pool:
        for i, row in enumerate(pool.map(job, tasks), 1):
            done.append(row)
            if i % 10 == 0:
                print(f"{i}/{len(tasks)} matches, {time.monotonic() - start:.0f}s", file=sys.stderr, flush=True)
    out = {"challenger": opts.challenger, "copies": opts.copies, "cells": len(cells),
           "seconds": round(time.monotonic() - start), "worlds": {}, "fields": {}, "rows": done}
    for world in ("normal", "copies"):
        out["worlds"][world] = summary([d[4] for d in done if d[0] == world], opts.challenger)
        for name in by_field:
            out["fields"][f"{world}/{name}"] = summary([d[4] for d in done if d[0] == world and d[2] == name],
                                                       opts.challenger)
    out["slowest_match_seconds"] = max(d[3] for d in done)
    print(json.dumps({k: v for k, v in out.items() if k != "rows"}, indent=1))
    (ROOT / "logs/copies-impact.json").write_text(json.dumps(out, separators=(",", ":")), encoding="utf-8")


if __name__ == "__main__":
    main()
