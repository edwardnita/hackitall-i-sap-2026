#!/usr/bin/env python3
"""Replay one of the 6 Dec practice games (games 7, 12, 13, 17, 20; 19-20 seats, 40 outposts, 500 ticks) in the simulator.

The map, suppliers, settings, lot order and results come from sim/field/trial_maps/practice_g<N>.json, built from the
organisers' recordings (docs/briefs/practice-games.md). Every recorded seat is played by a policy from
sim.policies.REGISTRY: its replica in sim/field/practice_pool.json ({"g12": {"Diana 2": "rival_p_diana2"}}) when
registered, else the closest game-15 replica by seat name, else a filler (sim.field.study.practice_seats).

  python3 tools/practice_replay.py --game 12                                   # one match, the default line-up
  python3 tools/practice_replay.py --game 12 --seeds 5 --quiet                 # mean score and rank per seat
  python3 tools/practice_replay.py --game 17 --seat-policy "Diana 2=rival_p_diana2" --seeds 3
  python3 tools/practice_replay.py --game 20 --replace "Diana 3=team_petru5-steroizi" --seeds 5
  python3 tools/practice_replay.py --list                                      # games, seats and default policies

It always runs in ONE process; a match takes roughly 20-90 s depending on the line-up.
"""
import argparse
import inspect
import json
from pathlib import Path
from statistics import mean
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from sim import tournament  # noqa: E402
from sim.engine import Engine  # noqa: E402
from sim.field.maps import PRACTICE_GAMES, practice_record  # noqa: E402
from sim.field.study import practice_pool, practice_seats  # noqa: E402
from sim.mapgen import _renderer_data  # noqa: E402
from sim.policies import REGISTRY  # noqa: E402


class RecordedOrder(Engine):
    """The engine with the recording's lot order instead of a shuffled one."""
    lot_order = None

    def batches(self):
        if not self.lot_order:
            return super().batches()
        return [[self.by_name[name]] for name in self.lot_order]


def lineup(game, overrides):
    seats = practice_seats(game, registered=REGISTRY)
    for seat, policy in practice_pool().get(game, {}).items():
        if policy not in REGISTRY and seat in seats:
            print(f"warning: {policy} is not registered; {seat} plays {seats[seat]}", file=sys.stderr)
    for item in overrides:
        seat, _, policy = item.partition("=")
        seat, policy = seat.strip(), policy.strip()
        if seat not in seats:
            raise SystemExit(f"Unknown seat {seat!r} in g{game[1:]}; seats: {', '.join(seats)}")
        if policy not in REGISTRY:
            raise SystemExit(f"Unknown policy {policy!r}")
        seats[seat] = policy
    return seats


def play(data, seats, seed, shuffle_lots=False):
    settings = dict(data["settings"], auctionStrategy="SEQUENTIAL")
    RecordedOrder.lot_order = None if shuffle_lots else data["auctionOrder"]
    tournament.Engine = RecordedOrder
    labels = list(seats)
    # Replicas draw their private randomness from the match seed, when they accept one.
    field = [(i, seats[label], {"seed": seed * 100 + i} if seats[label].startswith("rival_")
              and "seed" in inspect.signature(REGISTRY[seats[label]]).parameters else {})
             for i, label in enumerate(labels, 1)]
    geometry = tournament.freeze(dict(zip(("outline", "stores", "zones"), _renderer_data(data))))
    try:
        rows = tournament.play(field, None, settings, seed, "seeded", announced=True, map_data=(data, geometry))
    finally:
        tournament.Engine = Engine
    by_house = {f"House {i:02}": label for i, label in enumerate(labels, 1)}
    for row in rows:
        row["seat"] = by_house[row["team"]]
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--game", type=int, help="practice game number: " + ", ".join(g[1:] for g in PRACTICE_GAMES))
    parser.add_argument("--seat-policy", action="append", default=[], metavar='"SEAT=policy"',
                        help='override one seat, e.g. "Diana 2=rival_p_diana2" (repeatable)')
    parser.add_argument("--replace", action="append", default=[], metavar='"SEAT=policy"',
                        help='put our bot in a seat, e.g. "Diana 3=team_petru5-steroizi" (repeatable; marked *)')
    parser.add_argument("--seeds", type=int, default=1, help="number of seeds (private randomness and seat order)")
    parser.add_argument("--first-seed", type=int, default=1)
    parser.add_argument("--shuffle-lots", action="store_true", help="shuffle the lot order per seed instead of the recorded order")
    parser.add_argument("--json", metavar="FILE", help="write every seed's rows as JSON")
    parser.add_argument("--quiet", action="store_true", help="only the summary table")
    parser.add_argument("--list", action="store_true", help="list the games, their seats and default policies")
    args = parser.parse_args()
    if args.list:
        for game in PRACTICE_GAMES:
            record = practice_record(game)
            print(f"{game}: {record['source']}")
            for seat, policy in lineup(game, []).items():
                print(f"  {record['recorded'][seat]['rank']:>2} {seat:<28} {policy}")
        return
    game = f"g{args.game}"
    if game not in PRACTICE_GAMES:
        raise SystemExit(f"Unknown game {args.game}; games: {', '.join(g[1:] for g in PRACTICE_GAMES)}")
    data = practice_record(game)
    seats = lineup(game, args.seat_policy + args.replace)
    ours = {item.partition("=")[0].strip() for item in args.replace}
    games = []
    for seed in range(args.first_seed, args.first_seed + args.seeds):
        started = time.monotonic()
        rows = play(data, seats, seed, args.shuffle_lots)
        games.append(rows)
        if not args.quiet:
            print(f"\nseed {seed} ({time.monotonic() - started:.0f} s)")
            for row in sorted(rows, key=lambda r: r["rank"]):
                print(f"  {row['rank']:>2} {row['seat']:<28} {row['policy']:<24} {row['net_worth']:>9,} "
                      f"outposts {row['outposts_won']} paid {row['auction_spend']:>6,} sold {row['units_sold']:>7,}")
    if args.json:
        Path(args.json).write_text(json.dumps(games), encoding="utf-8")
    recorded = data["recorded"]
    print(f"\n{game} ({data['source']}), {len(games)} seed(s), recorded lot order: {not args.shuffle_lots}")
    print(f"  {'seat':<28} {'policy':<24} {'recorded':>9} {'rec#':>4} {'rec out':>7}   {'sim mean':>9} {'sim#':>5} "
          f"{'sim out':>7} {'delta':>9}")
    summary = []
    for seat in seats:
        mine = [next(r for r in rows if r["seat"] == seat) for rows in games]
        worth = mean(r["net_worth"] for r in mine)
        summary.append((recorded[seat]["rank"], seat, mine[0]["policy"], worth, mean(r["rank"] for r in mine),
                        mean(r["outposts_won"] for r in mine)))
    for _, seat, policy, worth, rank, outposts in sorted(summary):
        rec = recorded[seat]
        label = seat + (" *" if seat in ours else "")
        print(f"  {label:<28} {policy:<24} {rec['score']:>9,} {rec['rank']:>4} {rec['outposts']:>7}   {worth:>9,.0f} "
              f"{rank:>5.1f} {outposts:>7.1f} {worth - rec['score']:>+9,.0f}")


if __name__ == "__main__":
    main()
