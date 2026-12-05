"""Fixed-roster Fable comparison using the field and copy-rounds studies."""
from argparse import ArgumentParser
from collections import Counter
from datetime import datetime
import fcntl
from functools import partial
import hashlib
import json
from math import ceil
import multiprocessing as mp
import os
from pathlib import Path
import random
import signal
import time

from ..engine import Engine, LONG_MAX
from ..field import admit, play
from ..field.study import make_case as field_case, seed_for, text_json
from ..run_match import stable_seed
from . import study

FABLE = "fable_frozen"
PROVEN = "proven_2_frozen"
OURS = "ours_v2"
FOLLOWERS = {FABLE, PROVEN, OURS}
FABLE_SHA = "eac977d3406f10bd40bbab9a64e9876fa47802082d8e92fa5f549dd7fc23ca3f"
PLAN = Path(__file__).with_name("fable_test_plan.json")
FIELDS = {
    "distinct": ("default_like", "few_big_zones", "many_small_zones", "cheap_vs_expensive_suppliers"),
    "strongest": ("default_like", "few_big_zones", "many_small_zones", "cheap_vs_expensive_suppliers"),
    "crowded_supply": ("scarce_supply", "cheap_scarce_supply", "one_tight_supplier", "extreme_scarcity"),
    "shared_zones": ("high_overlap", "crowded_centre", "three_zones_per_site", "two_shared_markets"),
    "copy_heavy": ("default_like", "high_overlap", "scarce_supply", "few_big_zones"),
    "followers": ("default_like", "high_overlap", "few_big_zones", "equal_sites"),
    "head_to_head": ("default_like", "few_big_zones", "many_small_zones", "high_overlap", "scarce_supply"),
}
PRIMARY = tuple(FIELDS)[:5]
# The author's house table, with a second focal seat taking one of its three Proven seats.
HOUSE = ([OURS] * 3 + [PROVEN] * 2 + ["consensus"] * 3 + ["ours_atlas2"] * 2
         + ["team_x3"] * 3 + ["team_x2"] * 3 + ["team_x4"] * 2)
CALLBACKS = ("reset", "on_auction", "on_bid_result", "on_award", "on_tick", "on_response")
TUNING_SEEDS = {stable_seed("team match", 1, i) for i in range(1, 17)} | set(range(1001, 1017))


class SnapshotEngine(Engine):
    """Reuse a contract's refund value until the next simulated tick."""

    def _values(self):
        cache_tick, next_contract, refunds_by_contract = getattr(self, "_refund_snapshot", (-1, 0, {}))
        penalty = self.cfg["contractCancelPenaltyPercent"]
        # Delivery can start only inside step(), after the tick increments.
        # Between steps, newly signed contracts get new IDs and cancelled ones leave the live books.
        if cache_tick != self.tick:
            refunds_by_contract = {cid: c.refund(self.tick, penalty) for cid, c in self.live.items()}
        else:
            for cid in range(next_contract, self.next_contract):
                contract = self.live.get(cid)
                if contract is not None:
                    refunds_by_contract[cid] = contract.refund(self.tick, penalty)
        self._refund_snapshot = self.tick, self.next_contract, refunds_by_contract
        lookup = refunds_by_contract.__getitem__
        refunds = [sum(map(lookup, contracts)) for contracts in self.live_by_team]
        inventory = [0] * len(self.names)
        for site, owner in enumerate(self.owner):
            if owner >= 0:
                inventory[owner] += self.stock[site] * self.minimum
        scores = [b + v + r for b, v, r in zip(self.balance, inventory, refunds)]
        if any(s > LONG_MAX for s in scores):
            raise OverflowError("Score exceeds the supported range")
        return inventory, refunds, scores


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def read_inputs():
    from .runner import manifest

    plan = json.loads(PLAN.read_bytes())
    sources = {}
    for name, expected in plan["admitted"].items():
        raw = (admit.POLICIES / f"{name}.py").read_bytes()
        if digest(raw) != expected or admit.static_check(raw.decode("utf-8-sig")):
            raise ValueError(f"Frozen roster mismatch for {name}; use the report's source commit")
        sources[name] = raw, expected
    fable = (admit.POLICIES / f"{FABLE}.py").read_bytes()
    if digest(fable) != FABLE_SHA or admit.static_check(fable.decode()):
        raise ValueError("Frozen Fable hash or source check failed")
    meta = manifest(plan, sources, {})
    for path in (PLAN, Path(__file__), *(admit.POLICIES / f"{name}.py" for name in
                (FABLE, PROVEN, "proven_2_base_frozen", "common", "ours_atlas2"))):
        meta["inputs"][str(path.relative_to(admit.ROOT))] = digest(path.read_bytes())
    driver = meta["inputs"].pop(str(Path(__file__).relative_to(admit.ROOT)))
    return plan, sources, fable, meta, driver


def instrument(base):
    """Measure guarded wall time and inspect the actual Fable trading view once per match."""
    class Measured(base):
        def on_tick(self, view):
            if not VISIBILITY and view["market"]["stores"] and view["tick"] > 0:
                name = view["me"]["teamName"]
                rivals = [s for s in view["storeDetails"] if s["owner"] and s["owner"] != name]
                own = [s for s in view["storeDetails"] if s["owner"] == name]
                if not rivals or any(s.get("pricing") or s.get("inventory") for s in rivals):
                    raise AssertionError("Unexpected rival visibility")
                if not any("inventory" in s for s in own) or not view.get("zone-stats"):
                    raise AssertionError("Own stock or public ratings missing")
                if "playingTicks" in view or self.announced != 500:
                    raise AssertionError("Round horizon was announced to Fable")
                VISIBILITY.append(True)
            return super().on_tick(view)

    def wrap(name):
        callback = getattr(Measured, name)

        def measured(self, *args):
            started = time.perf_counter_ns()
            try:
                return callback(self, *args)
            finally:
                # Downsample storage by bucketing to 1 microsecond. Preserve the exact maximum.
                elapsed = time.perf_counter_ns() - started
                TIMES[name][elapsed // 1000] += 1
                MAXIMUM[name] = max(MAXIMUM[name], elapsed)

        setattr(Measured, name, measured)
    for name in CALLBACKS:
        if hasattr(Measured, name):
            wrap(name)
    return Measured


def initialize(sources, plan, fable):
    from ..policies.proven_2_frozen import GeneBot, Ours

    # The pinned rivals read the public snapshots and sort their own lists.
    play.tournament.play = partial(play.tournament.play, shared_snapshots=True)
    play.tournament.Engine = SnapshotEngine
    admit.install(FABLE, fable)
    fable_key = admit.PREFIX + FABLE
    play.REGISTRY[fable_key] = instrument(play.REGISTRY[fable_key])
    play.REGISTRY[PROVEN] = GeneBot
    # The v2 follower is the very same frozen parent, with v2 defaults.
    play.REGISTRY[OURS] = Ours
    study.initialize(sources, plan["challengers"] | {OURS: {"fixed": OURS}})
    study.CHALLENGERS[PROVEN] = PROVEN, {"genes": plan["challengers"][PROVEN]["genes"]}


def build_case(field, number, plan, sources):
    case = study.make_case(number, plan | {"seed": f'{plan["seed"]}/{field}'}, sorted(sources))
    rng = random.Random(case["seed"])
    mix = {"strongest": "strongest", "copy_heavy": "one_team_copied"}.get(field, "distinct")
    rivals = field_case(plan, "fable-test", number, (mix, FIELDS[field][0]),
                        sources, plan["strongest"])["rivals"]
    if field == "followers":
        rivals = [PROVEN] * 9 + [OURS] * 8 + [FABLE] * 2
    elif field == "head_to_head":
        rivals = HOUSE.copy()
    rng.shuffle(rivals)
    lengths = rng.sample(plan["ticks"], 3)
    for index, spec in enumerate(case["rounds"]):
        spec["map"] = rng.choice(FIELDS[field])
        spec["ticks"] = lengths[index]
        if spec["seed"] in TUNING_SEEDS or spec["map_seed"] in TUNING_SEEDS:
            raise ValueError("Tuning seed collision")
    return field, number, case["rounds"], rivals


def arm(boards, rounds, seat):
    overall = study.competition_standings(boards)
    name = f"House {seat + 1:02}"
    idx, focal = next((idx, row) for idx, row in enumerate(overall) if row["teamName"] == name)
    rank = 1 + sum((row["classificationStatus"], row["overallScore"]) !=
                   (focal["classificationStatus"], focal["overallScore"]) for row in overall[:idx])
    outposts = [row["outposts"][seat] for row in rounds]
    return [int(rank == 1), int(rank <= 3), int(rank <= 7), focal["overallScore"],
            sum(outposts), outposts.count(0)]


def follower_neighbors(spec, row, seat):
    data, _ = study.prepared(spec["map"], spec["map_seed"])
    owners = {data["stores"][site]["name"]: owner for site, owner, *_ in row["auction"]}
    neighbors = set()
    for zone in data["zones"]:
        participants = {owners[name] for name in zone["stores"]}
        if seat in participants:
            neighbors.update(participants - {None, seat})
    labels = sorted({row["bots"][rival] for rival in neighbors})
    return labels if labels and set(labels) <= FOLLOWERS else []


def replay(specs, labels, focal_fable):
    rounds, boards, follower = [], [], []
    bots = tuple(map(study.Bot, labels))
    for spec in specs:
        VISIBILITY.clear()
        row, _, board = study.match(spec, bots)
        rounds.append(row)
        boards.append(board)
        if focal_fable is not None:
            follower.append(follower_neighbors(spec, row, focal_fable))
        visibility = bool(VISIBILITY)
        if not visibility and any(label == FABLE and row["outposts"][seat] for seat, label in enumerate(labels)):
            raise AssertionError("Missing hidden-visibility check for a trading Fable")
        row["visibility_checked"] = visibility
    return rounds, boards, follower


def worker(case):
    try:
        return play_set(case)
    except play.Timeout as error:
        return dict(field=case[0], id=case[1], timeout=error.label or "simulator")


def play_set(case):
    global TIMES, MAXIMUM, VISIBILITY
    field, number, specs, rivals = case
    started = time.monotonic()
    cpu = time.process_time()
    TIMES, MAXIMUM, VISIBILITY = {}, {}, []
    for name in CALLBACKS:
        TIMES[name], MAXIMUM[name] = Counter(), 0
    fables, provens, rounds, followers = [], [], [], []
    if field == "head_to_head":
        for mine, other in ((0, 1), (1, 0)):
            labels = ([FABLE, PROVEN] if mine == 0 else [PROVEN, FABLE]) + rivals
            played, boards, sharing = replay(specs, labels, mine)
            fables.append(arm(boards, played, mine))
            provens.append(arm(boards, played, other))
            rounds.extend(played)
            followers.extend(sharing)
    else:
        for bot, measures in ((FABLE, fables), (PROVEN, provens)):
            played, boards, sharing = replay(specs, [bot] + rivals, 0 if bot == FABLE else None)
            measures.append(arm(boards, played, 0))
            rounds.extend(played)
            followers.extend(sharing)
    # Store cross-arm round data for the follower-only subset and reproducibility audits.
    slim = [{key: row[key] for key in ("scores", "outposts", "places", "errors", "visibility_checked")}
            for row in rounds]
    return dict(field=field, id=number, specs=specs, rivals=rivals, fable=fables, proven=provens,
                followers=followers, rounds=slim, timings=TIMES, max_ns=MAXIMUM,
                elapsed=time.monotonic() - started, cpu=time.process_time() - cpu, refund_cache=True)


def on_term(_signal, _frame):
    raise KeyboardInterrupt


def task_order(sets):
    # Keep the primary strata balanced and complete the field and seat-swap comparisons
    # before spending the remaining time on more follower stress sets.
    field_target = ceil(sets / len(PRIMARY))
    quotas = {field: field_target for field in PRIMARY} | {"head_to_head": sets}
    core = [(i / n, field, i) for field, n in quotas.items() for i in range(1, n + 1)]
    yield from ((field, i) for _, field, i in sorted(core))
    yield from (("followers", i) for i in range(1, sets + 1))
    yield from ((field, i) for i in range(field_target + 1, sets + 1) for field in PRIMARY)


def run(folder, sets, workers, deadline, exact_cases=None):
    if os.nice(0) < 5:
        os.nice(5 - os.nice(0))
    if os.environ.get("PYTHONHASHSEED") != "0":
        raise ValueError("Set PYTHONHASHSEED=0 for reproducible simulation")
    plan, sources, fable, meta, driver = read_inputs()
    folder.mkdir(parents=True, exist_ok=True)
    metadata = folder / "manifest.json"
    signal.signal(signal.SIGTERM, on_term)
    with (folder / "rows.jsonl").open("a+b") as output:
        fcntl.flock(output, fcntl.LOCK_EX | fcntl.LOCK_NB)
        if metadata.exists():
            existing = json.loads(metadata.read_bytes())
            saved_driver = existing["inputs"].pop("sim/rounds/fable_test.py", None)
            permitted = {driver, "095a75f785c3ea581ae9c1986333733b46e311e1b882210837c3c51ac56d601b"}
            if existing != meta or saved_driver not in permitted:
                raise ValueError("Existing rows have different frozen inputs")
        else:
            meta["inputs"]["sim/rounds/fable_test.py"] = driver
            metadata.write_text(json.dumps(meta, indent=2) + "\n")
        output.seek(0)
        done = set()
        while True:
            position = output.tell()
            line = output.readline()
            if not line:
                break
            if not line.endswith(b"\n"):
                output.truncate(position)
                break
            row = json.loads(line)
            key = row["field"], row["id"]
            if key in done:
                raise ValueError(f"Duplicate result for {key}")
            done.add(key)
        schedule = task_order(sets) if exact_cases is None else exact_cases
        tasks = (key for key in schedule if key not in done)
        cases = (build_case(field, i, plan, sources) for field, i in tasks)
        context = mp.get_context("spawn")
        with context.Pool(workers, initializer=initialize, initargs=(sources, plan, fable)) as pool:
            results = pool.imap_unordered(worker, cases, chunksize=1)
            while deadline is None or time.time() < deadline:
                try:
                    row = results.next(timeout=1)
                except mp.TimeoutError:
                    continue
                except StopIteration:
                    break
                key = row["field"], row["id"]
                if "timeout" in row:
                    with (folder / "timeouts.jsonl").open("a") as faults:
                        faults.write(text_json(row) + "\n")
                    print(f"{key} timed out in {row['timeout']}; eligible for retry", flush=True)
                    continue
                done.add(key)
                output.write((text_json(row) + "\n").encode())
                output.flush()
                if row["id"] == 1 or row["id"] % 10 == 0:
                    print(f'{row["field"]} set {row["id"]}/{sets}', flush=True)
            print(f"{len(done)} complete sets", flush=True)


def parse_cases(groups):
    cases = []
    for group in groups:
        field, sep, ids = group.partition("=")
        if not sep or field not in FIELDS:
            raise ValueError(f"Unknown table in {group!r}")
        for run in ids.split(","):
            start, _, stop = run.partition("-")
            first, last = int(start), int(stop or start)
            if first < 1 or last < first:
                raise ValueError(f"Bad set ID range {run!r}")
            cases.extend((field, i) for i in range(first, last + 1))
    if len(cases) != len(set(cases)):
        raise ValueError("Repeated set IDs")
    return cases


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("--sets", type=int, default=300)
    parser.add_argument("--workers", type=int, choices=(1, 2), default=2)
    parser.add_argument("--deadline", type=datetime.fromisoformat)
    parser.add_argument("--cases", nargs="+", metavar="TABLE=IDS", help="replay exact checkpoint IDs or ranges")
    args = parser.parse_args()
    if args.sets < 1:
        parser.error("--sets must be positive")
    deadline = args.deadline.timestamp() if args.deadline else None
    try:
        cases = parse_cases(args.cases) if args.cases else None
    except ValueError as error:
        parser.error(str(error))
    run(args.folder, args.sets, args.workers, deadline, cases)


if __name__ == "__main__":
    main()
