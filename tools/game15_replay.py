#!/usr/bin/env python3
"""Replay the 5 Dec practice game ("Game 5 - Standard 26", 13 seats, 26 outposts, 500 ticks) in the simulator.

The map, suppliers, settings and lot order come from the organisers' recording (sim/field/trial_maps/game15.json).
Every recorded seat is played by a policy from sim.policies.REGISTRY; the defaults are the replicas
sim/policies/rival_<style>.py, with our own seat played by Vlad 1 as on the day.

  python3 tools/game15_replay.py                                   # one match, the recorded line-up
  python3 tools/game15_replay.py --seeds 10                        # ten seeds, mean net worth and rank per seat
  python3 tools/game15_replay.py --seat-policy "EduardNita 1=team_petru5-steroizi" --seeds 10
  python3 tools/game15_replay.py --seat-policy "Diana 1=rival_diana1" --seat-policy "Moto 2=reference"
  python3 tools/game15_replay.py --trace /tmp/trace.json            # per-outpost price/sold/stock/rating by tick

A seat whose policy is not registered yet falls back to --placeholder (printed as a warning).
It always runs in ONE process; a match takes roughly 10-60 s depending on the line-up.
"""
import argparse
import inspect
import json
from pathlib import Path
from statistics import mean, median
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from sim import tournament  # noqa: E402
from sim.engine import Engine  # noqa: E402
from sim.mapgen import _renderer_data  # noqa: E402
from sim.policies import REGISTRY  # noqa: E402

MAP = ROOT / "sim/field/trial_maps/game15.json"
LINEUP = {
    "Diana 1": "rival_diana1", "Diana 2": "rival_diana2", "Ra7van 1": "rival_ra7van", "Ra7van 2": "rival_ra7van",
    "EduardNita 1": "team_vlad", "Moto 1": "rival_moto1", "Moto 2": "rival_moto2",
    "Andrei 1": "rival_andrei1", "Andrei 2": "rival_andrei2", "Andrei 3": "rival_andrei3",
    "Yolooo 1": "rival_yolooo", "Wildcard 1": "rival_wildcard1", "Wildcard 2": "rival_wildcard2",
}
RECORDED = {"Diana 1": 2542873, "Andrei 2": 2290785, "Diana 2": 2278838, "Wildcard 2": 2241754, "Andrei 3": 2177324,
            "Moto 2": 1905596, "Ra7van 2": 1712482, "Wildcard 1": 1614451, "Ra7van 1": 1542337, "Andrei 1": 1440152,
            "Yolooo 1": 1136686, "EduardNita 1": 1110209, "Moto 1": 508113}


class RecordedOrder(Engine):
    """The engine with the recording's lot order instead of a shuffled one."""
    lot_order = None

    def batches(self):
        if not self.lot_order:
            return super().batches()
        return [[self.by_name[name]] for name in self.lot_order]


def lineup(overrides, placeholder):
    seats = dict(LINEUP)
    for item in overrides:
        seat, _, policy = item.partition("=")
        if seat.strip() not in seats:
            raise SystemExit(f"Unknown seat {seat!r}; seats: {', '.join(seats)}")
        seats[seat.strip()] = policy.strip()
    missing = sorted({p for p in seats.values() if p not in REGISTRY})
    for policy in missing:
        print(f"warning: {policy} is not registered; its seats play {placeholder}", file=sys.stderr)
    return {seat: (policy if policy in REGISTRY else placeholder) for seat, policy in seats.items()}


def play(seats, seed, shuffle_lots=False, trace=False, focus=None):
    data = json.loads(MAP.read_text(encoding="utf-8"))
    settings = dict(data["settings"], auctionStrategy="SEQUENTIAL")
    RecordedOrder.lot_order = None if shuffle_lots else data["auctionOrder"]
    tournament.Engine = RecordedOrder
    labels = list(seats)
    if focus in labels:   # the traced seat must be seat 1
        labels.remove(focus)
        labels.insert(0, focus)
    # Replicas draw their private randomness from the match seed, when they accept one.
    field = [(i, seats[label], {"seed": seed * 100 + i} if seats[label].startswith("rival_")
              and "seed" in inspect.signature(REGISTRY[seats[label]]).parameters else {})
             for i, label in enumerate(labels, 1)]
    geometry = tournament.freeze(dict(zip(("outline", "stores", "zones"), _renderer_data(data))))
    try:
        result = tournament.play(field, None, settings, seed, "seeded", announced=True,
                                 map_data=(data, geometry), trace=trace)
    finally:
        tournament.Engine = Engine
    rows, extra = result if trace else (result, None)
    by_house = {f"House {i:02}": label for i, label in enumerate(labels, 1)}
    for row in rows:
        row["seat"] = by_house[row["team"]]
    if extra:
        extra["seats"] = [by_house[name] for name in extra["names"]]
        extra["stores"] = [s["name"] for s in data["stores"]]
    return rows, extra


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--seat-policy", action="append", default=[], metavar='"SEAT=policy"',
                        help='override one seat, e.g. "EduardNita 1=team_petru5-steroizi" (repeatable)')
    parser.add_argument("--seeds", type=int, default=1, help="number of seeds (private randomness and seat order)")
    parser.add_argument("--first-seed", type=int, default=1)
    parser.add_argument("--shuffle-lots", action="store_true", help="shuffle the lot order per seed instead of the recorded order")
    parser.add_argument("--placeholder", default="reference", help="policy for seats whose replica is missing")
    parser.add_argument("--trace", metavar="FILE", help="write the first seed's per-tick history as JSON")
    parser.add_argument("--focus", default="EduardNita 1", help="seat whose decision time is measured with --trace")
    parser.add_argument("--json", metavar="FILE", help="write every seed's rows as JSON")
    parser.add_argument("--quiet", action="store_true", help="only the summary table")
    args = parser.parse_args()
    seats = lineup(args.seat_policy, args.placeholder)
    games = []
    for seed in range(args.first_seed, args.first_seed + args.seeds):
        started = time.monotonic()
        rows, extra = play(seats, seed, args.shuffle_lots, bool(args.trace) and seed == args.first_seed, args.focus)
        games.append(rows)
        if extra and args.trace:
            Path(args.trace).write_text(json.dumps(extra | {"rows": rows}, default=list), encoding="utf-8")
        if not args.quiet:
            print(f"\nseed {seed} ({time.monotonic() - started:.0f} s)")
            for row in sorted(rows, key=lambda r: r["rank"]):
                print(f"  {row['rank']:>2} {row['seat']:<13} {row['policy']:<28} {row['net_worth']:>9,} "
                      f"outposts {row['outposts_won']} paid {row['auction_spend']:>6,} sold {row['units_sold']:>7,} "
                      f"rating {row['mean_final_rating'] or '-'}")
    if args.json:
        Path(args.json).write_text(json.dumps(games), encoding="utf-8")
    print(f"\n{len(games)} seed(s), recorded lot order: {not args.shuffle_lots}")
    print(f"  {'seat':<13} {'policy':<28} {'mean':>9} {'median':>9} {'min':>9} {'max':>9} {'rank':>5} {'top3':>5} {'recorded':>9}")
    summary = []
    for seat in seats:
        mine = [next(r for r in rows if r["seat"] == seat) for rows in games]
        worth = [r["net_worth"] for r in mine]
        ranks = [r["rank"] for r in mine]
        summary.append((mean(worth), seat, mine[0]["policy"], worth, ranks))
    for average, seat, policy, worth, ranks in sorted(summary, reverse=True):
        print(f"  {seat:<13} {policy:<28} {average:>9,.0f} {median(worth):>9,.0f} {min(worth):>9,} {max(worth):>9,} "
              f"{mean(ranks):>5.1f} {sum(r <= 3 for r in ranks) / len(ranks):>5.0%} {RECORDED[seat]:>9,}")


if __name__ == "__main__":
    main()
