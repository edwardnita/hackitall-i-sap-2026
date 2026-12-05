"""Bound the run, reuse field admission, and checkpoint one complete block per line."""
from datetime import datetime
import fcntl
import hashlib
import json
import multiprocessing as mp
import os
import re
import signal
import time

from ..field import admit
from ..field.runner import smoke_pool
from ..field.study import DATA as FIELD_DATA, ROOT, load_json, read_plan, save_json, text_json
from . import study

DATA = ROOT / "data/rounds"
ROWS = DATA / "rows.jsonl"
META = DATA / "run.json"
STATUS = DATA / "status.json"
TARGET = 300


def row_stream(file, *, repair=False):
    seen = set()
    while True:
        start = file.tell()
        line = file.readline()
        if not line:
            break
        if not line.endswith(b"\n"):
            if repair:
                file.truncate(start)
            break
        row = json.loads(line)
        number = row["id"]
        if row["v"] != study.VERSION or number in seen:
            raise ValueError(f"Unexpected version or repeated block {number} at byte {start}")
        seen.add(number)
        yield row


def admitted(workers):
    local = DATA / "admission.json"
    previous = load_json(local, {})
    cached = load_json(FIELD_DATA / "admission.json", {})
    checks = {}
    for item in (cached, previous):
        if item.get("version") == admit.CACHE_VERSION:
            checks.update(item["checks"])
    save_json(local, dict(version=admit.CACHE_VERSION, checks=checks))
    deadline = time.monotonic() + 300
    sources, rejected, pending = admit.admit(local, lambda tasks: smoke_pool(tasks, workers, deadline))
    pattern = re.compile(r"team_(?:x.*|c.*|m_.*)")
    sources = {name: pair for name, pair in sources.items() if pattern.fullmatch(name)}
    if not sources or any(pattern.fullmatch(name) for name in pending):
        raise ValueError(f"Admission incomplete or no eligible rivals. Pending checks: {pending}")
    return sources, {name: reason for name, reason in rejected.items() if pattern.fullmatch(name)}


def manifest(plan, sources, rejected):
    # Guard the common simulation inputs against accidental mixing on resume.
    project = ROOT / "sim"
    paths = [project / name for name in ("engine.py", "tournament.py", "run_match.py", "mapgen.py",
                                        "maps.py", "policies/versions/ours_v2.py", "atlas2/genome.py",
                                        "field/play.py", "field/maps.py", "field/admit.py", "field/study.py",
                                        "rounds/study.py", "rounds/visible.py")]
    return dict(v=study.VERSION, plan=plan, admitted={name: digest for name, (_, digest) in sources.items()},
                rejected=rejected, inputs={str(p.relative_to(ROOT)): hashlib.sha256(p.read_bytes()).hexdigest()
                                           for p in paths}, hash_seed="0")


def on_term(_signal, _frame):
    raise KeyboardInterrupt


def run(minutes, workers):
    os.setpriority(os.PRIO_PROCESS, 0, max(10, os.getpriority(os.PRIO_PROCESS, 0)))
    # Spawned workers inherit a stable Python hash seed as well as the niceness.
    os.environ["PYTHONHASHSEED"] = "0"
    signal.signal(signal.SIGTERM, on_term)
    DATA.mkdir(parents=True, exist_ok=True)
    with (DATA / ".run.lock").open("a") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise ValueError("A rounds run is already writing these results") from None
        plan = read_plan()
        sources, rejected = admitted(workers)
        metadata = manifest(plan, sources, rejected)
        existing = load_json(META)
        if existing and existing != metadata:
            raise ValueError("Round inputs changed since the saved run. Preserve data/rounds before starting a new study.")
        if not existing:
            if ROWS.exists() and ROWS.stat().st_size:
                raise ValueError("Saved rows are missing the run manifest")
            save_json(META, metadata)
        with ROWS.open("a+b") as output:
            output.seek(0)
            completed = {row["id"] for row in row_stream(output, repair=True)}
            return collect(output, completed, minutes, workers, plan, sources)


def collect(output, completed, minutes, workers, plan, sources):
    started = time.monotonic()
    deadline = started + minutes * 60
    roster = sorted(sources)
    before = len(completed)
    pending = {}
    failed = []
    number = 0
    next_notice = started + 30
    initial = load_json(STATUS, {})
    wall_before = initial.get("match_minutes", 0)
    started_at = datetime.now().astimezone().isoformat(timespec="seconds")

    def publish(state):
        elapsed = (time.monotonic() - started) / 60
        save_json(STATUS, dict(state=state, started_at=started_at, workers=workers, nice=os.nice(0),
                               blocks=len(completed), this_run=len(completed) - before,
                               failed=failed, match_minutes=round(wall_before + elapsed, 3)))

    print(f"Copy rounds | {len(roster)} admitted rivals | {len(completed)} blocks saved | "
          f"{workers} workers at nice {os.nice(0)} for up to {minutes:g} min", flush=True)
    publish("running")
    state = "ended"
    try:
        context = mp.get_context("spawn")
        with context.Pool(workers, initializer=study.initialize, initargs=(sources, plan["challengers"])) as pool:
            while True:
                for block, result in list(pending.items()):
                    if not result.ready():
                        continue
                    del pending[block]
                    row, error = result.get()
                    if error:
                        failed.append([block, error])
                        print(f"Block {block} discarded: {error}", flush=True)
                        if len(failed) >= 5 and len(completed) == before:
                            raise ValueError("Repeated timeouts before a block could complete")
                        continue
                    output.write((text_json(row) + "\n").encode("utf-8"))
                    output.flush()
                    os.fsync(output.fileno())
                    completed.add(block)
                now = time.monotonic()
                if now >= deadline:
                    break
                if now >= next_notice:
                    publish("running")
                    print(f"{len(completed)} complete blocks per field | {len(failed)} failed blocks | "
                          f"{(now - started) / 60:.1f} min", flush=True)
                    next_notice = now + 60
                while len(pending) < workers:
                    number += 1
                    if number not in completed:
                        case = study.make_case(number, plan, roster)
                        pending[number] = pool.apply_async(study.worker, (case,))
                time.sleep(min(.2, max(0, deadline - now)))
    except KeyboardInterrupt:
        state = "interrupted"
    except Exception:
        state = "failed"
        raise
    finally:
        publish(state)
        print(f"{state.capitalize()} | {len(completed)} complete blocks per field | {len(failed)} failed blocks", flush=True)
    return 0
