"""Astra comparison using the field generator and three-round study match adapter."""
import argparse
from collections import Counter
from datetime import datetime
from functools import partial
import hashlib
import json
import os
from pathlib import Path
import random
import signal
import subprocess
import time

from ..engine import Engine, LONG_MAX
from ..field import admit, play
from ..field.runner import CONTEXT
from ..field.study import load_json, make_case as field_case, save_json, seed_for, text_json
from ..policies.astra_frozen import AstraFull, AstraPricing
from ..policies.astra_proven_frozen import GeneBot, genome_id
from ..run_match import competition_standings
from . import runner, study


INPUTS = load_json(Path(__file__).with_name("astra_inputs.json"))
GENES = INPUTS["proven_2"]["genes"]
PROVEN = "astra_proven_frozen"
PRICING = "astra_pricing_frozen"
FULL = "astra_frozen"
ARMS = {PROVEN: GeneBot, PRICING: AstraPricing, FULL: AstraFull}
MIXES = ("distinct", "strongest", "one_team_copied")
MAP_GROUPS = {
    "crowded supply": ("scarce_supply", "extreme_scarcity", "one_tight_supplier", "cheap_scarce_supply",
                       "fragmented_supply", "one_supplier"),
    "shared zones": ("high_overlap", "one_crowded_zone", "one_shared_market", "two_shared_markets",
                     "crowded_centre", "large_tiny_shelf", "hub_and_spokes", "five_zones"),
}
TOURNAMENT_PLAY = play.tournament.play
HIDDEN = dict(publicStoreVisibility=False, playerSupplierAssociationsVisibility=False,
              playerStoreRevenueVisibility=False, playerStoreRevenueSummaryVisibility=False)


class PairedEngine(Engine):
    """Reuse unchanged inventory and refund totals between callbacks of the same tick."""

    def _values(self):
        if getattr(self, "_asset_tick", -1) != self.tick:
            self._asset_tick = self.tick
            self._inventory_value = [sum(self.stock[s] for s in owned) * self.minimum for owned in self.owned]
            self._refund_cache = [None] * len(self.names)
        penalty = self.cfg["contractCancelPenaltyPercent"]
        refunds = []
        inventory = self._inventory_value
        for t, live in enumerate(self.live_by_team):
            # IDs only increase. With a fixed tick, a change to the live set
            # changes its size or its greatest ID. The next tick invalidates all.
            key = len(live), next(reversed(live), 0)
            cached = self._refund_cache[t]
            if cached is None or cached[0] != key:
                cached = key, sum(c.refund(self.tick, penalty) for c in live.values())
                self._refund_cache[t] = cached
            refunds.append(cached[1])
        scores = [b + v + r for b, v, r in zip(self.balance, inventory, refunds)]
        if any(s > LONG_MAX for s in scores):
            raise OverflowError("Score exceeds the supported range")
        return inventory, refunds, scores


def frozen_sources():
    sources = {}
    for label, digest in INPUTS["rival_sha256"].items():
        path = f"sim/policies/{label}.py"
        blob = subprocess.check_output(["git", "show", f'{INPUTS["revision"]}:{path}'], cwd=runner.ROOT)
        if hashlib.sha256(blob).hexdigest() != digest:
            raise ValueError(f"Frozen source hash mismatch for {label}")
        sources[label] = blob, digest
    return sources


def initialize(sources):
    play.tournament.play = partial(TOURNAMENT_PLAY, shared_snapshots=True)
    play.tournament.Engine = PairedEngine
    assert genome_id(GENES) == INPUTS["proven_2"]["genome"]
    for label, policy in ARMS.items():
        play.REGISTRY[label] = admit.guard(policy, label)
    study.initialize(sources, {})
    study.CHALLENGERS.update({label: (label, {"genes": GENES}) for label in ARMS})


def draw(number, namespace):
    plan = INPUTS["study"] | {"seed": namespace}
    # Round timing and seeds follow the copy-rounds study. Sample each mix and
    # pressure group in equal proportions, with independent maps each round.
    case = study.make_case(number, plan, sorted(INPUTS["rival_sha256"]))
    rng = random.Random(seed_for(case["seed"], "astra seat and pressure"))
    mix = MIXES[(number - 1) % len(MIXES)]
    groups = list(MAP_GROUPS.values())
    ordinary = [m for m in plan["maps"] if all(m not in group for group in groups)]
    groups.append(ordinary)
    rng.shuffle(groups)
    for spec, families in zip(case["rounds"], groups, strict=True):
        spec["map"] = rng.choices(families, [plan["maps"][m] for m in families])[0]
    table = field_case(plan, "astra-test", number, (mix, case["rounds"][0]["map"]),
                       {label: (None, sha) for label, sha in INPUTS["rival_sha256"].items()}, INPUTS["strongest"])
    seat, swap = rng.sample(range(study.SEATS), 2)
    return dict(case, rivals=table["rivals"], mix=mix, seat=seat, swap=swap)


def series(case, bots, tracked):
    rows, boards = [], []
    AstraFull.carry = {}
    try:
        for i, spec in enumerate(case["rounds"]):
            try:
                row, _, board = study.match(spec, tuple(map(study.Bot, bots)))
            except (play.Timeout, Exception) as error:
                raise RuntimeError(f"round {i + 1} ({spec['map']}), {type(error).__name__}: "
                                   f"{getattr(error, 'label', None) or error}") from error
            rows.append(row)
            boards.append(board)
    finally:
        AstraFull.carry = None
    overall = competition_standings(boards)
    summaries = []
    for seat in tracked:
        name = f"House {seat + 1:02}"
        mine = next(r for r in overall if r["teamName"] == name)
        qualified = mine["classificationStatus"] is None
        score = mine["overallScore"]
        rank = 1 + sum((r["classificationStatus"] is None, r["overallScore"]) > (qualified, score)
                       for r in overall)
        outposts = [r["outposts"][seat] for r in rows]
        paid = [sum(bid for _, owner, bid, _ in r["auction"] if owner == seat) for r in rows]
        summaries.append(dict(score=score, rank=rank, qualified=qualified, outposts=outposts, paid=paid,
                              scores=[r["scores"][seat] for r in rows]))
    return summaries, [r["errors"] for r in rows]


def worker(case):
    started = time.monotonic()
    seat, swap = case["seat"], case["swap"]
    field, duel, errors, failures = {}, [], {}, {}
    rivals = case["rivals"]
    for label in ARMS:
        bots = list(rivals)
        bots.insert(seat, label)
        try:
            [field[label]], errs = series(case, bots, [seat])
            errors[label] = errs
        except RuntimeError as error:
            failures[label] = str(error)

    for i, (astra_seat, proven_seat) in enumerate(((seat, swap), (swap, seat)), 1):
        # Remove the same rival in both orders. The 18 remaining seat IDs are invariant.
        bots = list(rivals)
        bots.insert(seat, FULL)
        bots[astra_seat], bots[proven_seat] = FULL, PROVEN
        try:
            scores, errs = series(case, bots, [astra_seat, proven_seat])
            duel.append(dict(full=scores[0], proven=scores[1]))
            errors[f"duel_{i}"] = errs
        except RuntimeError as error:
            failures[f"duel_{i}"] = str(error)
    return dict(case, v=study.VERSION, field=field, duel=duel, errors=errors,
                failures=failures, seconds=round(time.monotonic() - started, 3))


def hidden_smoke(namespace):
    """Time the repository's guarded callbacks and audit the actual private view."""
    sources = frozen_sources()
    initialize(sources)
    case = draw(1, namespace)
    results = {}
    for label, cls in ARMS.items():
        audits = Counter()

        class Samples(list):
            def append(self, elapsed):
                if admit.CURRENT[0] == label:
                    super().append(elapsed)

        class Audit(cls):
            def on_tick(self, view):
                name = view["me"]["teamName"]
                if self.announced is not None or any(k in view for k in ("playingTicks", "endTick", "supplierLinks")):
                    raise AssertionError("Unexpected announced end or supplier links")
                for row in view["storeDetails"]:
                    if row["owner"] != name and (row.get("pricing") or row.get("inventory")):
                        raise AssertionError("Unexpected rival prices or stock")
                if any(d.get("activeTeams") is not None for d in view["suppliers"]):
                    raise AssertionError("Unexpected supplier associations")
                actions = super().on_tick(view)
                audits["playing"] += view["phase"] == "PLAYING"
                audits["quotes"] += sum(a.get("type") == "price" and a["price"] < 1000000 for a in actions)
                return actions

        guarded = play.REGISTRY[label]
        play.REGISTRY[label] = admit.guard(Audit, label)
        trials = []
        for spec in case["rounds"]:
            audit_before = audits.copy()
            entries = [(1, label, {"genes": GENES})] + [
                (i, *play.rival(r)) for i, r in enumerate(case["rivals"], 2)]
            for rival in {r for r in case["rivals"] if r in sources}:
                admit.install(rival, sources[rival][0])
            game_map = study.prepared(spec["map"], spec["map_seed"])
            cfg = play.settings(300, spec["lot"]) | HIDDEN
            admit.begin_match(sample=True)
            admit.SAMPLES = Samples()
            started = time.monotonic()
            play.alarm(admit.SMOKE_WALL_S)
            try:
                rows = play.tournament.play(entries, None, cfg, spec["seed"], "seeded",
                                            announced=False, map_data=game_map)
            finally:
                play.alarm(0)
            mine = next(r for r in rows if r["team"] == "House 01")
            samples = sorted(admit.SAMPLES)
            trials.append(dict(map=spec["map"], seconds=round(time.monotonic() - started, 3),
                               outposts=mine["outposts_won"], sales=mine["units_sold"],
                               audit=dict(audits - audit_before), callback_errors=admit.ERRORS[label],
                               p99_ms=samples[int(.99 * (len(samples) - 1))] / 1e6,
                               max_ms=admit.SLOW[label][2] / 1e6, calls=len(samples)))
        play.REGISTRY[label] = guarded
        results[label] = trials
    return results


def run(folder, count, workers, namespace, deadline, *, first_set=1, short_rounds=False):
    folder.mkdir(parents=True, exist_ok=True)
    sources = frozen_sources()
    paths = [Path(__file__), Path(__file__).with_name("astra_inputs.json")]
    paths += [runner.ROOT / "sim/policies" / f"{stem}.py" for stem in
              ("astra_frozen", "astra_proven_frozen", "astra_proven_base", "common")]
    manifest = runner.manifest(INPUTS["study"], sources, INPUTS["rejected"])
    manifest.update(namespace=namespace, first_set=first_set, short_rounds=short_rounds,
                    inputs=manifest["inputs"] | {
        str(p.relative_to(runner.ROOT)): hashlib.sha256(p.read_bytes()).hexdigest() for p in paths})
    if (folder / "manifest.json").exists() and load_json(folder / "manifest.json") != manifest:
        raise ValueError("Frozen experiment inputs differ. Use a new output directory.")
    save_json(folder / "manifest.json", manifest)
    # Reuse the rounds study checkpoint format and worker lifecycle.
    with (folder / ".lock").open("a") as lock:
        runner.fcntl.flock(lock, runner.fcntl.LOCK_EX | runner.fcntl.LOCK_NB)
        with (folder / "rows.jsonl").open("a+b") as output:
            output.seek(0)
            completed = {row["id"] for row in runner.row_stream(output, repair=True)}
            pending = {}
            todo = iter(n for n in range(first_set, count + 1) if n not in completed)
            try:
                with CONTEXT.Pool(workers, initializer=initialize, initargs=(sources,)) as pool:
                    while True:
                        for number, result in list(pending.items()):
                            if not result.ready():
                                continue
                            row = result.get()
                            output.write((text_json(row) + "\n").encode())
                            output.flush()
                            os.fsync(output.fileno())
                            completed.add(number)
                            del pending[number]
                            print(f"{len(completed)}/{count} set {number}: {row['seconds']:.1f}s"
                                  f" ({len(row['failures'])} failed arms)", flush=True)
                        if time.time() >= deadline:
                            break
                        while len(pending) < workers and (number := next(todo, None)) is not None:
                            case = draw(number, namespace)
                            if short_rounds:
                                for spec in case["rounds"]:
                                    spec["ticks"] = min(INPUTS["study"]["ticks"])
                                case["short_rounds"] = True
                            pending[number] = pool.apply_async(worker, (case,))
                        if not pending:
                            break
                        time.sleep(.2)
            except KeyboardInterrupt:
                pass
    return len(completed)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--sets", type=int, default=300)
    parser.add_argument("--first-set", type=int, default=1)
    parser.add_argument("--short-rounds", action="store_true")
    parser.add_argument("--workers", type=int, default=2, choices=(1, 2))
    parser.add_argument("--deadline", type=datetime.fromisoformat)
    parser.add_argument("--smoke", action="store_true")
    args = parser.parse_args()
    if not 1 <= args.first_set <= args.sets:
        parser.error("--first-set must be between 1 and --sets")
    os.environ["PYTHONHASHSEED"] = "0"
    os.nice(max(0, 10 - os.nice(0)))
    signal.signal(signal.SIGTERM, runner.on_term)
    if args.smoke:
        data = hidden_smoke("astra-test-diagnostics-2026-12-05")
        save_json(args.out / "smoke.json", data)
        print(json.dumps(data, indent=2))
    else:
        deadline = args.deadline.timestamp() if args.deadline else float("inf")
        run(args.out, args.sets, args.workers, INPUTS["study"]["seed"], deadline,
            first_set=args.first_set, short_rounds=args.short_rounds)


if __name__ == "__main__":
    main()
