"""Allocate and supervise work. Only the parent writes the result shards."""
from collections import Counter, deque
import multiprocessing as mp
import random
import time

from . import admit
from .study import (DATA, INCOMING, Coverage, Shards, end_time, load_json, make_case,
                    match_rows, read_plan, save_json, seed_for)

CONTEXT = mp.get_context("spawn")
POLL_SECONDS = 0.1


def smoke_pool(tasks, workers, deadline):
    waiting = dict(tasks)
    while waiting and time.monotonic() < deadline:
        with CONTEXT.Pool(min(workers, len(waiting))) as pool:
            jobs = {}
            while waiting and time.monotonic() < deadline:
                for label in waiting:
                    if len(jobs) >= workers:
                        break
                    if label not in jobs:
                        jobs[label] = (pool.apply_async(admit.smoke, waiting[label]),
                                       time.monotonic() + admit.SMOKE_WALL_S + 5)
                for label, (job, expires) in list(jobs.items()):
                    if job.ready():
                        del jobs[label], waiting[label]
                        try:
                            result = job.get()
                        except Exception as error:
                            result = dict(ok=False, reason=f"smoke worker failed ({type(error).__name__})")
                        yield label, result
                    elif time.monotonic() >= expires:
                        del waiting[label]
                        yield label, dict(ok=False, reason="smoke worker timed out")
                        break
                else:
                    pause(deadline)
                    continue
                break  # Kill the stalled pool and retry its other pending smokes.


def pause(deadline):
    time.sleep(max(0, min(POLL_SECONDS, deadline - time.monotonic())))


def run_chunk(args):
    begun = time.monotonic()
    plan = read_plan()
    deadline = begun + min(args.minutes * 60, end_time(plan) - time.time())
    if deadline <= begun:
        print("Field study end time reached.", flush=True)
        return 0
    data = args.data_dir
    data.mkdir(parents=True, exist_ok=True)
    incoming = args.in_dir if args.in_dir is not None else INCOMING
    coverage = Coverage(plan)
    helper = args.machine != "server"
    extra = DATA if helper and data.name == "field-pc" else None
    for row in match_rows(data, incoming, plan, extra=extra):
        coverage.add(row)
    if extra is not None:
        coverage.merge_shared(load_json(extra / "status.json", {}))
    summary = {"version": plan["version"], "machine": args.machine, "workers": args.workers,
               "at": time.time(), "end": plan["end"], "state": "running", "chunk_matches": 0}
    prior = load_json(data / "run.json", {})
    strikes = Counter(prior.get("strikes", {}))
    serial = coverage.max_case[args.machine]
    if prior.get("version") == plan["version"] and prior.get("machine") == args.machine:
        serial = max(serial, prior.get("last_serial", 0))
    summary.update(admitted=prior.get("admitted", {}), rejected=prior.get("rejected", {}),
                   admission_pending=prior.get("admission_pending", []))

    def publish(state, matches=0, failures=0, play_seconds=0.):
        wall = max(.001, time.monotonic() - begun)
        summary.update(state=state, chunk_matches=matches, chunk_failures=failures, chunk_seconds=round(wall, 2),
                       matches_per_second=round(matches / max(.001, play_seconds), 3),
                       chunk_matches_per_second=round(matches / wall, 3),
                       pooled_cases=coverage.total - coverage.remaining(), target_cases=coverage.total,
                       strikes=dict(strikes), last_serial=serial, at=time.time())
        save_json(data / "run.json", summary)
        print(f"Field study {state}. {matches} matches in {wall:.1f} s "
              f"({summary['matches_per_second']:.3f} matches/s playing); "
              f"{summary['pooled_cases']}/{coverage.total} paired cases, {failures} failed.", flush=True)

    if not coverage.remaining():
        publish("quota_met")
        return 0

    sources, rejected, deferred = admit.admit(
        data / "admission.json", lambda tasks: smoke_pool(tasks, args.workers, deadline), strikes
    )
    summary.update(admitted={label: digest for label, (_, digest) in sources.items()},
                   rejected=rejected, admission_pending=deferred)
    save_json(data / "run.json", summary)
    if time.monotonic() >= deadline:
        publish("ended" if time.time() >= end_time(plan) else "running")
        return 0

    print(f"Field study plan {plan['version']}, {args.workers} workers, "
          f"{len(sources)} admitted, {len(rejected)} rejected, {len(deferred)} pending.", flush=True)
    from . import play

    rng = random.Random(seed_for(plan["seed"], args.machine, serial, "allocation"))
    shard = Shards(data, plan["version"], args.machine)
    plays_begun = time.monotonic()
    completed = failures = 0
    pending = Counter()
    jobs = {}
    ready = deque()
    remaining = {}
    unavailable = set()
    active_hashes = summary["admitted"].copy()

    def queue(case, labels):
        ready.extend((case, label) for label in labels)
        remaining[case["id"]] = len(labels)
        pending[case["mix"], case["map"]] += 1

    def close_case(case):
        del remaining[case["id"]]
        pending[case["mix"], case["map"]] -= 1

    for case in coverage.partial.values():
        cell = case["mix"], case["map"]
        if (case["machine"] != args.machine or coverage.counts[cell] + pending[cell] >= coverage.required[cell]
                or any(active_hashes.get(label) != digest for label, digest in case["hashes"].items())):
            continue
        found = coverage.cases[case["id"]]
        queue(case, [label for label, bit in coverage.bits.items() if not found & bit])

    with CONTEXT.Pool(args.workers, initializer=play.initialize, initargs=(sources, plan["challengers"])) as pool:
        while jobs or time.monotonic() < deadline:
            for task, (case, result, expires) in list(jobs.items()):
                if not result.ready() and time.monotonic() < expires:
                    continue
                del jobs[task]
                try:
                    row, team, error = result.get(timeout=0)
                except Exception as exc:
                    row, team, error = None, None, type(exc).__name__
                if row is not None:
                    shard.append(row)
                    coverage.add(row)
                    completed += 1
                    if case["id"] in remaining:
                        remaining[case["id"]] -= 1
                        if remaining[case["id"]] == 0:
                            close_case(case)
                    continue
                failures += 1
                if case["id"] in remaining:
                    close_case(case)
                print(f"Case {case['id']} / {task[1]} failed ({error or 'unknown failure'})"
                      + (f" in {team}." if team else "."), flush=True)
                if team in sources:
                    digest = sources[team][1]
                    strikes[f"{team}|{digest}"] += 1
                    if strikes[f"{team}|{digest}"] >= 3:
                        unavailable.add(team)
                        summary["admitted"].pop(team, None)
                        summary["rejected"][team] = "timed out or failed to import in three matches"
                if not result.ready() or failures >= 8 and completed == 0:
                    publish("failed", completed, failures, time.monotonic() - plays_begun)
                    return 1
            if time.monotonic() >= deadline:
                break
            while len(jobs) < args.workers:
                if not ready:
                    cell = coverage.next_cell(pending, rng)
                    if cell is None:
                        break
                    serial += 1
                    active = {label: item for label, item in sources.items() if label not in unavailable}
                    case = make_case(plan, args.machine, serial, cell, active, coverage.strongest(active))
                    queue(case, list(plan["challengers"]))
                case, label = ready.popleft()
                if case["id"] not in remaining:
                    continue
                if unavailable & case["hashes"].keys():
                    close_case(case)
                    continue
                jobs[case["id"], label] = (case, pool.apply_async(play.play_match, (case, label)),
                                            time.monotonic() + 55)
            if not jobs:
                break
            pause(deadline)
    state = "quota_met" if not coverage.remaining() else "ended" if time.time() >= end_time(plan) else "running"
    publish(state, completed, failures, time.monotonic() - plays_begun)
    return 0
