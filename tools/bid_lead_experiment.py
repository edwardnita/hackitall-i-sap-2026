#!/usr/bin/env python3
"""How early should the final bid be sent? Auction-only matches with network delay (sim/latency.py).

Seat 1 is Steroizi with a single bid timer `lead` ms before the close; the other seats are a fixed pool.
Every seat gets delays from the same profile. One process, auction only, a few seconds per lead.

  python3 tools/bid_lead_experiment.py                       # leads 50/100/150/250/400, profiles venue and venue_spiky
  python3 tools/bid_lead_experiment.py --seeds 40 --leads 200,250,300 --profile venue_spiky --scale 1.5
"""
import argparse
from collections import Counter
import json
from pathlib import Path
from statistics import mean
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from sim import latency, tournament  # noqa: E402
from sim.mapgen import _renderer_data  # noqa: E402
from sim.policies import REGISTRY  # noqa: E402

POOL = ["team_petru5", "team_petru5-auction-timed", "team_vlad", "team_vlad7", "team_laur_god", "team_laur_catan3_v2",
        "team_x1", "team_petru4", "reference", "reference", "team_laur_primu_v2", "team_petru3"]
FOCUS = "team_petru5-steroizi"


def run(lead, profile, seeds, pool, base):
    name = f"lead_{lead}" if lead else base
    if lead:
        REGISTRY[name] = type(name, (REGISTRY[base],), {"timers": (lead,)})
    data = json.loads((ROOT / "sim/field/trial_maps/game15.json").read_text(encoding="utf-8"))
    settings = dict(data["settings"], auctionStrategy="SEQUENTIAL")
    geometry = tournament.freeze(dict(zip(("outline", "stores", "zones"), _renderer_data(data))))
    field = [(1, name, {})] + [(i, policy, {}) for i, policy in enumerate(pool, 2)]
    model = latency.Latency(profile, seed=1)
    for seed in seeds:
        latency.play(field, None, settings, seed, "seeded", announced=True, map_data=(data, geometry),
                     auction_only=True, latency=model)
    me = "House 01"
    out = Counter()
    prices = []
    for lot in model.lots:
        mine = [b for b in model.bids if b["match"] == lot["match"] and b["round"] == lot["round"] and b["seat"] == me]
        if not mine:
            continue
        out["lots bid on"] += 1
        accepted = [b["amount"] for b in mine if b["status"] == 200]
        if lot["winner"] == me:
            out["won"] += 1
            prices.append(lot["price"])
        elif accepted:
            winning = next(b for b in model.bids if b["match"] == lot["match"] and b["round"] == lot["round"]
                           and b["seat"] == lot["winner"] and b["amount"] == lot["price"] and b["status"] == 200)
            out["seen and answered" if winning["seen_high"] >= max(accepted) else "outbid unseen"] += 1
        elif all(b["code"] == "ROUND_EXPIRED" for b in mine):
            out["late"] += 1
        else:
            out["too low on arrival"] += 1
    stats = model.stats[me]
    return dict(lead=lead or "stock", matches=len(seeds), sent=stats["sent"], late_bids=stats["late"], **{
        key: out[key] for key in ("lots bid on", "won", "late", "seen and answered", "outbid unseen", "too low on arrival")},
        mean_price=round(mean(prices)) if prices else 0)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--leads", default="50,100,150,250,400", help="comma-separated ms before the close; 0 = the stock timers")
    parser.add_argument("--profile", action="append", choices=sorted(latency.PROFILES), help="repeatable; default venue and venue_spiky")
    parser.add_argument("--scale", type=float, default=1., help="multiply every delay")
    parser.add_argument("--seeds", type=int, default=12)
    parser.add_argument("--focus", default=FOCUS)
    parser.add_argument("--pool", default=",".join(POOL))
    parser.add_argument("--json", metavar="FILE")
    args = parser.parse_args()
    rows = []
    for label in args.profile or ["venue", "venue_spiky"]:
        print(f"\n{label} x{args.scale:g}, {args.seeds} matches per lead, focus {args.focus}")
        print(f"  {'lead':>5} {'bid on':>6} {'won':>4} {'late':>5} {'answered':>8} {'unseen':>6} {'too low':>7} {'price':>7}")
        for lead in (int(x) for x in args.leads.split(",")):
            row = run(lead, latency.PROFILES[label].scaled(args.scale), range(1, args.seeds + 1), args.pool.split(","), args.focus)
            rows.append(dict(profile=label, scale=args.scale, **row))
            print(f"  {row['lead']:>5} {row['lots bid on']:>6} {row['won']:>4} {row['late']:>5} {row['seen and answered']:>8} "
                  f"{row['outbid unseen']:>6} {row['too low on arrival']:>7} {row['mean_price']:>7,}")
    if args.json:
        Path(args.json).write_text(json.dumps(rows, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
