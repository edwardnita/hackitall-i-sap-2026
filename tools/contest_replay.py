#!/usr/bin/env python3
"""Replay a 6 Dec contest round (sim/field/trial_maps/contest_r<N>.json, built by tools/contest_logs.py) with any
policy in Ph0en1x's seat.

Rival seats replay the auction bids we saw them make (amount and moment before the close; a team that already
holds two outposts or lacks the cash is skipped, as on the server) and trade with the replica of their tier in
sim/field/contest_pool.json. `--live-auction` lets the replicas bid for themselves instead. The lot order is the
recorded one. Our seat is ranked against the simulated field (sim#) and against the real final scores of the other
19 teams (real#), which do not depend on the rivals' simulated trading.

  python3 tools/contest_replay.py --round 2                                           # contest bot, one seed
  python3 tools/contest_replay.py --round 2 --pin-auction                             # same outposts as live
  python3 tools/contest_replay.py --round 2 --pin-auction --timeouts live             # plus the live write timeouts
  python3 tools/contest_replay.py --round 3 --replace "Ph0en1x=team_petru5-steroizi" --seeds 3 --quiet
  python3 tools/contest_replay.py --round 1 --seat-policy "Databaes=rival_p_andrei"   # change one rival's trading
  python3 tools/contest_replay.py --list

One process, one match at a time (20-90 s each). Approximations: docs/CONTEST-REPLAY.md.
"""
import argparse
import inspect
import json
from pathlib import Path
import random
from statistics import mean
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
from practice_replay import RecordedOrder  # noqa: E402
from sim import run_match, tournament  # noqa: E402
from sim.engine import Engine  # noqa: E402
from sim.mapgen import _renderer_data  # noqa: E402
from sim.policies import REGISTRY  # noqa: E402

MAPS = ROOT / "sim" / "field" / "trial_maps"
POOL = ROOT / "sim" / "field" / "contest_pool.json"
ME = "Ph0en1x"
# The bots that played the round live (config/bot.toml on 6 Dec).
CONTEST_BOT = {1: "team_petru5-steroizi-renew-rating", 2: "team_petru5-steroizi-renew-rating",
               3: "team_petru5-steroizi-renew-rating-late"}

# Share of our contract and pricing writes that timed out live (logs: 119/545 and 84/429 in round 1, 181/443 and
# 176/435 in round 2, 142/357 and 156/492 in round 3). The contracts were created anyway: every POST that did not
# get a 4xx later showed up in the contracts stream.
LIVE_TIMEOUTS = {1: 0.21, 2: 0.40, 3: 0.35}
WRITES = ("/contracts", "/pricing")
DISPATCH = run_match.dispatch


def record(rnd):
    return json.loads((MAPS / f"contest_r{rnd}.json").read_text(encoding="utf-8"))


class RecordedSeat:
    """A rival seat: the bids we saw this team make, then the trading of an inner policy."""
    compact_auction = True
    event_only = False
    tick_zero = False

    def __init__(self, inner, bids, duration_ms, cooldown_ms, shadow=False):
        self.inner, self.shadow = inner, shadow
        # store -> [(amount, ms before the close)], earliest first. A bid is seen only after it was placed, so bids
        # seen after the published close land 1 ms before it, and an earlier bid moves earlier to respect the
        # server's per-team bid cooldown.
        self.bids = {}
        for store, rows in bids.items():
            placed, after = [], 0
            for amount, lead in sorted(rows, key=lambda b: (b[1] if b[1] is not None else 0, -b[0])):
                lead = max(1, int(lead or 0), after + cooldown_ms + 1 if placed else 1)
                placed.append((amount, min(duration_ms - 1, lead)))
                after = lead
            self.bids[store] = placed[::-1]
        self.timers = tuple(sorted({lead for rows in self.bids.values() for _, lead in rows}, reverse=True))
        if shadow:  # --pin-auction: the policy still sees every snapshot (it builds state there); its bids are dropped
            self.compact_auction = getattr(inner, "compact_auction", type(inner) in tournament.BUILTIN_TYPES)
            self.timers = tuple(sorted(set(self.timers) | set(getattr(inner, "timers", ())), reverse=True))
        self.compact_trade = getattr(inner, "compact_trade", type(inner) in tournament.BUILTIN_TYPES)
        self.tick_zero = getattr(inner, "tick_zero", False)
        self.placed = set()

    def __getattr__(self, name):  # trading hooks (on_tick, on_response, shield_at_award, on_award ...)
        return getattr(self.inner, name)

    def reset(self, view):
        self.inner.reset(view)

    def on_auction(self, v):
        if self.shadow:
            self.inner.on_auction(v)
        a = v.get("auction")
        if not a or a.get("status", "OPEN") != "OPEN":
            return None
        left = a["endsAtEpochMs"] - v["nowMs"]
        for amount, lead in self.bids.get(a["storeName"], ()):
            key = (a["roundId"], amount)
            if lead >= left and key not in self.placed:
                self.placed.add(key)
                if amount > (a.get("currentHighBid") or 0) and amount <= v["me"]["balance"]:
                    return amount
        return None

    def on_bid_result(self, *args):
        pass


def pool(rnd):
    return json.loads(POOL.read_text(encoding="utf-8"))[f"r{rnd}"]


def lineup(rnd, data, overrides):
    seats = {seat: pool(rnd).get(seat, "rival_p_andrei") for seat in data["seats"]}
    seats[ME] = CONTEST_BOT[rnd]
    for item in overrides:
        seat, _, policy = (x.strip() for x in item.partition("="))
        if seat not in seats:
            raise SystemExit(f"Unknown seat {seat!r}; seats: {', '.join(seats)}")
        if policy not in REGISTRY:
            raise SystemExit(f"Unknown policy {policy!r}")
        seats[seat] = policy
    return seats


def lossy(house, rate, seed):
    """run_match.dispatch where our seat's contract/pricing writes still apply but `rate` of them answer as timeouts."""
    rng, send = random.Random(f"timeouts {seed}"), run_match.dispatch

    def dispatch(engine, team, method, path, body=None):
        status, answer = send(engine, team, method, path, body)
        if engine.names[team] == house and (path.endswith(WRITES) or path.startswith("/contracts/")) \
                and rng.random() < rate:
            return None, None
        return status, answer
    return dispatch


def play(data, seats, seed, live_auction=False, pin_auction=False, timeouts=0.0):
    settings = dict(data["settings"], auctionStrategy="SEQUENTIAL", playingTicks=data["settings"]["playingTicks"])
    duration = settings["auctionRoundDurationSeconds"] * 1000
    RecordedOrder.lot_order = data["auctionOrder"]
    labels = list(seats)
    names = {}
    for i, label in enumerate(labels, 1):
        policy = seats[label]
        factory = REGISTRY[policy]
        if (label != ME and not live_auction) or (label == ME and pin_auction):
            bids = {}
            for store, rows in data["recordedBids"].items():
                mine = [(r[1], r[2]) for r in rows if r[0] == label]
                if mine:
                    bids[store] = mine

            def make(ticks=500, seed=None, factory=factory, bids=bids, label=label):
                kwargs = {}
                params = inspect.signature(factory).parameters
                if "ticks" in params:
                    kwargs["ticks"] = ticks
                if "seed" in params and seed is not None:
                    kwargs["seed"] = seed
                return RecordedSeat(factory(**kwargs), bids, duration, settings["auctionBidCooldownMs"],
                                    shadow=label == ME)
            name = f"contest_seat_{i}"
            REGISTRY[name] = make
            names[label] = name
        else:
            names[label] = policy
    field = [(i, names[label], {"seed": seed * 100 + i} if names[label].startswith(("rival_", "contest_seat_"))
              and "seed" in inspect.signature(REGISTRY[names[label]]).parameters else {})
             for i, label in enumerate(labels, 1)]
    geometry = tournament.freeze(dict(zip(("outline", "stores", "zones"), _renderer_data(data))))
    tournament.Engine = RecordedOrder
    if timeouts:
        run_match.dispatch = lossy(f"House {labels.index(ME) + 1:02}", timeouts, seed)
    try:
        rows = tournament.play(field, None, settings, seed, "seeded", announced=True, map_data=(data, geometry))
    finally:
        tournament.Engine = Engine
        run_match.dispatch = DISPATCH
        RecordedOrder.lot_order = None
        for name in names.values():
            if name.startswith("contest_seat_"):
                REGISTRY.pop(name, None)
    by_house = {f"House {i:02}": label for i, label in enumerate(labels, 1)}
    for row in rows:
        row["seat"] = by_house[row["team"]]
        row["policy"] = seats[row["seat"]]
    return rows


def real_rank(data, seat, score):
    """Where `score` would have finished among the real final scores of the other seats."""
    return 1 + sum(1 for team, rec in data["recorded"].items() if team != seat and rec["score"] > score)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--round", type=int, choices=(1, 2, 3))
    parser.add_argument("--replace", action="append", default=[], metavar='"Ph0en1x=policy"',
                        help="put a policy in our seat (default: the bot that played the round live)")
    parser.add_argument("--seat-policy", action="append", default=[], metavar='"SEAT=policy"',
                        help="change a rival seat's trading policy (repeatable)")
    parser.add_argument("--live-auction", action="store_true", help="rivals bid with their replica, not the recording")
    parser.add_argument("--pin-auction", action="store_true",
                        help="our seat also replays its recorded bids, so it trades the outposts it really won")
    parser.add_argument("--timeouts", metavar="RATE|live", default="0",
                        help="that share of our contract/pricing writes still apply but answer as timeouts "
                             "(live: the round's logged rate)")
    parser.add_argument("--seeds", type=int, default=1)
    parser.add_argument("--first-seed", type=int, default=1)
    parser.add_argument("--json", metavar="FILE", help="write every seed's rows as JSON")
    parser.add_argument("--quiet", action="store_true", help="only the summary")
    parser.add_argument("--list", action="store_true")
    args = parser.parse_args()
    if args.list:
        for rnd in (1, 2, 3):
            data = record(rnd)
            print(f"r{rnd}: {data['source']}")
            for seat, policy in lineup(rnd, data, []).items():
                rec = data["recorded"][seat]
                print(f"  {rec['rank']:>2} {seat:<16} {rec['score']:>10,} {policy}")
        return
    if not args.round:
        parser.error("--round is required")
    data = record(args.round)
    timeouts = LIVE_TIMEOUTS[args.round] if args.timeouts == "live" else float(args.timeouts)
    seats = lineup(args.round, data, args.seat_policy + args.replace)
    games = []
    for seed in range(args.first_seed, args.first_seed + args.seeds):
        started = time.monotonic()
        rows = play(data, seats, seed, args.live_auction, args.pin_auction, timeouts)
        games.append(rows)
        mine = next(r for r in rows if r["seat"] == ME)
        print(f"seed {seed} ({time.monotonic() - started:.0f} s): {ME} {mine['policy']} {mine['net_worth']:,} sim#{mine['rank']} "
              f"real#{real_rank(data, ME, mine['net_worth'])} outposts {mine['outposts_won']} paid {mine['auction_spend']:,} "
              f"sold {mine['units_sold']:,}", flush=True)
        if not args.quiet:
            for row in sorted(rows, key=lambda r: r["rank"]):
                rec = data["recorded"][row["seat"]]
                print(f"  {row['rank']:>2} {row['seat']:<16} {row['policy']:<38} {row['net_worth']:>10,} (real {rec['score']:>10,} "
                      f"#{rec['rank']:>2}) outposts {row['outposts_won']} paid {row['auction_spend']:>6,}")
    if args.json:
        Path(args.json).write_text(json.dumps(games), encoding="utf-8")
    mine = [next(r for r in rows if r["seat"] == ME) for rows in games]
    worth = mean(r["net_worth"] for r in mine)
    rec = data["recorded"][ME]
    print(f"r{args.round} {seats[ME]}: {len(games)} seed(s), mean {worth:,.0f}, sim rank {mean(r['rank'] for r in mine):.1f}, "
          f"real-field rank {mean(real_rank(data, ME, r['net_worth']) for r in mine):.1f} "
          f"(contest: {rec['score']:,}, #{rec['rank']})")


if __name__ == "__main__":
    main()
