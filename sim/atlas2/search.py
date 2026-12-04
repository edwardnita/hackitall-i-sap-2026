"""The second atlas's search: racing evolution on paired cases, an auction lab, then a final stage.

Design (see docs/reviews/atlas2-build-report.md):
  race   generation g: a population of genomes meets the same cases (common random numbers) in
         blocks; after each block a genome whose paired score is clearly below the leader's is
         dropped (racing). Survivors breed the next generation (crossover by block, mutation inside
         or next to a range) plus fresh space-filling genomes. Numeric ranges where neighbouring
         ranges score differently beyond the noise are split in two for the next generation.
  lab    after every generation: the auction alone, our current leader with its first- and
         second-outpost caps swept from 0 to 100,000 on steps of 1,000 (5,000 on a small budget),
         refined to steps of 250 where what we win changes.
  final  the best genomes, the fixed house and edge policies and the AI-written rivals, all on
         the same final cases: every field type, every pressure cell, known and varied settings,
         plus an invasion table (one copy of X among 19 of Y). It repeats until the time is up:
         a bigger pool buys more cases, not an earlier finish.
Every decision is a pure function of the rows on disk, so a stopped run resumes where it was.
"""
from concurrent.futures import FIRST_COMPLETED, ProcessPoolExecutor, wait
from concurrent.futures.process import BrokenProcessPool
import hashlib
import json
import math
import multiprocessing
import os
from pathlib import Path
import shutil
import socket
import sys
import time

from .cases import Draw, FIELD_TYPES, make_case, pressure_cell, stable
from .genome import SWITCHES, clean, edge_genes, genome_id, initial_ranges, range_index, v2_genes

ROOT = Path(__file__).resolve().parents[2]
FORMAT = 1
ROTATE = 3_500_000
MIN_FREE = 5 * 1024 ** 3
GAMES = ("race", "final", "invade")
FIXED = ["ours_v2", "edge_portfolio", "edge_selective_twin_ladder", "edge_refinance_portfolio",
         "blind_astra", "blind_opus", "blind_sol", "rival_best"]
SCALES = {
    "small": dict(pop=8, block=2, blocks=3, keep=3, children=3, fresh=1, final_cases=4, final_genomes=3,
                  final_fixed=3, invaders=2, lab_step=5000, race_share=.5),
    "normal": dict(pop=16, block=4, blocks=6, keep=5, children=8, fresh=2, final_cases=12, final_genomes=8,
                   final_fixed=8, invaders=4, lab_step=1000, race_share=.6),
}


FINALISTS = Path(__file__).with_name("finalists.json")


def published_finalists():
    """Genomes every machine plays in the final stage, written once from all machines' race rows by
    `python -m sim.atlas2.finalists`. While the file is there, the race ends and the final stage starts."""
    data = read_json(FINALISTS, {}) or {}
    out = []
    for entry in data.get("genomes", []) if isinstance(data, dict) else []:
        genes = entry.get("genes") if isinstance(entry, dict) else None
        if isinstance(genes, dict) and clean(genes) not in out:
            out.append(clean(genes))
    return out


def lower_bound(values):
    """Mean minus two standard errors: what a genome is worth at least, so a lucky short record does not win."""
    n = len(values)
    if n < 2:
        return -9.
    m = sum(values) / n
    return m - 2 * math.sqrt(sum((x - m) ** 2 for x in values) / (n - 1) / n)


def default_machine():
    return "m-" + hashlib.sha256(socket.gethostname().encode()).hexdigest()[:8]


def default_seed(machine):
    return int.from_bytes(hashlib.sha256(("atlas2|" + machine).encode()).digest()[:4], "big")


def unit_id(kind, strategy, case, extra=None):
    text = json.dumps([kind, strategy, case["id"], extra], sort_keys=True, separators=(",", ":"))
    return "u" + hashlib.sha256(text.encode()).hexdigest()[:12]


def score(row):
    return row["r"] - (1.0 if row["o"] == 0 else 0.)


# --------------------------------------------------------------------------------- storage --
class Rows:
    """Append-only JSON lines, rotated before 4 MB; a cut-off last line is ignored on reading."""

    def __init__(self, folder, machine):
        self.folder = Path(folder)
        self.folder.mkdir(parents=True, exist_ok=True)
        self.machine = machine
        existing = sorted(self.folder.glob(f"{machine}-*.jsonl"))
        self.index = int(existing[-1].stem.rsplit("-", 1)[1]) if existing else 0
        self.handle = None

    def path(self):
        return self.folder / f"{self.machine}-{self.index:04d}.jsonl"

    def append(self, row):
        path = self.path()
        if path.exists() and path.stat().st_size > ROTATE:
            self.close()
            self.index += 1
            path = self.path()
        if self.handle is None:
            # A line cut off by a kill would glue onto the next one: start on a fresh line.
            if path.exists() and path.stat().st_size:
                with path.open("rb") as f:
                    f.seek(-1, 2)
                    tail = f.read(1)
                if tail != b"\n":
                    with path.open("ab") as f:
                        f.write(b"\n")
            self.handle = path.open("a", encoding="utf-8")
        self.handle.write(json.dumps(row, separators=(",", ":")) + "\n")
        self.handle.flush()

    def close(self):
        if self.handle:
            self.handle.close()
            self.handle = None


def read_rows(folder, limit_bytes=2 * 10 ** 9):
    rows = []
    folder = Path(folder)
    if not folder.is_dir():
        return rows
    used = 0
    for path in sorted(folder.glob("*.jsonl")):
        size = path.stat().st_size
        if used + size > limit_bytes:
            break
        used += size
        with path.open(encoding="utf-8", errors="replace") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                try:
                    row = json.loads(line)
                except ValueError:
                    continue
                if isinstance(row, dict) and "u" in row:
                    rows.append(row)
    return rows


def write_json(path, data):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, separators=(",", ":")), encoding="utf-8")
    os.replace(tmp, path)


def read_json(path, default=None):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return default


# ---------------------------------------------------------------------------------- genomes --
def draw_value(d, lo, hi, step):
    if step == "mult" and lo > 0:
        return d.log(lo, hi)
    if step == "mult":
        return d.uniform(lo, hi) if d.u() < .5 else d.log(max(1e-6, hi / 100), hi)
    return d.uniform(lo, hi)


def rounded(name, value):
    return int(round(value)) if name in ("opening_bid", "cap1", "cap2", "end_stop") else round(value, 4)


def space_filling(count, ranges, *seed):
    """Latin-hypercube genomes: every option or range of every switch gets its share of slots."""
    genomes = [dict() for _ in range(count)]
    for name, (block, kind, options, step, _) in SWITCHES.items():
        d = Draw("lhs", *seed, name)
        cells = ranges[name] if kind == "num" else options
        slots = [cells[i % len(cells)] for i in range(count)]
        order = sorted(range(count), key=lambda i: d.u())
        for genome, i in zip(genomes, order):
            cell = slots[i]
            genome[name] = rounded(name, draw_value(d, cell[0], cell[1], step)) if kind == "num" else cell
    return [clean(g) for g in genomes]


def mutate(genes, ranges, d, rate=.2):
    out = dict(genes)
    for name, (block, kind, options, step, _) in SWITCHES.items():
        if d.u() >= rate:
            continue
        if kind == "cat":
            out[name] = d.choice(options)
        else:
            cells = ranges[name]
            i = range_index(ranges, name, out[name])
            if d.u() >= .5:
                i = max(0, min(len(cells) - 1, i + d.choice([-1, 1])))
            out[name] = rounded(name, draw_value(d, cells[i][0], cells[i][1], step))
    return clean(out)


def crossover(a, b, d):
    blocks = sorted({spec[0] for spec in SWITCHES.values()})
    take = {blk: d.u() < .5 for blk in blocks}
    return clean({k: (a if take[SWITCHES[k][0]] else b)[k] for k in SWITCHES})


def refine(ranges, rows_by_genome, genomes, log, gen):
    """Split neighbouring ranges whose case-centred scores differ beyond the noise."""
    for name, (block, kind, options, step, _) in SWITCHES.items():
        if kind != "num":
            continue
        cells = ranges[name]
        stats = [[] for _ in cells]
        for gid, values in rows_by_genome.items():
            genes = genomes.get(gid)
            if genes is None:
                continue
            stats[range_index(ranges, name, genes[name])].extend(values)
        initial = SWITCHES[name][2]
        width0 = min(hi - lo for lo, hi in initial)
        split = set()
        for i in range(len(cells) - 1):
            a, b = stats[i], stats[i + 1]
            if len(a) < 40 or len(b) < 40:
                continue
            ma, mb = sum(a) / len(a), sum(b) / len(b)
            va = sum((x - ma) ** 2 for x in a) / (len(a) - 1)
            vb = sum((x - mb) ** 2 for x in b) / (len(b) - 1)
            if abs(ma - mb) > 2 * math.sqrt(va / len(a) + vb / len(b)):
                split.update((i, i + 1))
        new = []
        for i, (lo, hi) in enumerate(cells):
            if i in split and hi - lo > width0 / 8:
                mid = math.sqrt(lo * hi) if step == "mult" and lo > 0 else (lo + hi) / 2
                mid = rounded(name, mid) if name in ("opening_bid", "cap1", "cap2", "end_stop") else round(mid, 4)
                if lo < mid < hi:
                    new += [[lo, mid], [mid, hi]]
                    log.append(dict(gen=gen, switch=name, range=[lo, hi], into=[[lo, mid], [mid, hi]]))
                    continue
            new.append([lo, hi])
        ranges[name] = new
    return ranges


def centred(rows):
    """Score minus the v2 genome's score on the same case (v2 plays every case of every generation and
    is never raced out), so genomes are compared to one reference whatever racing left alive; the
    case mean only where v2 did not play."""
    from .genome import genome_id as _gid
    centre = _gid(v2_genes())
    by_case, ref = {}, {}
    for r in rows:
        by_case.setdefault(r["c"], []).append(score(r))
        if r["s"] == centre:
            ref[r["c"]] = score(r)
    means = {c: ref.get(c, sum(v) / len(v)) for c, v in by_case.items()}
    out = {}
    for r in rows:
        out.setdefault(r["s"], []).append(score(r) - means[r["c"]])
    return out


# ----------------------------------------------------------------------------------- runner --
class Runner:
    def __init__(self, data_dir, workers, case_seed, machine, hours=None, matches=None, start_method="spawn",
                 status_log=None, quiet=False, stop_after=None):
        self.dir = Path(data_dir)
        self.full_dir = self.dir.with_name(self.dir.name + "-full")
        self.workers = workers
        self.machine = machine
        self.case_seed = case_seed
        self.quiet = quiet
        self.status_log = status_log
        self.dir.mkdir(parents=True, exist_ok=True)
        state = read_json(self.dir / "state.json", {}) or {}
        now = time.time()
        if state.get("case_seed") not in (None, case_seed):
            raise SystemExit(f"{self.dir} belongs to case seed {state['case_seed']}; use another --data-dir")
        state.setdefault("format", FORMAT)
        state.setdefault("case_seed", case_seed)
        state.setdefault("machine", machine)
        state.setdefault("started", now)
        state.setdefault("elapsed", 0.)
        if "scale" not in state:
            estimate = (matches if matches is not None else 0.45 * workers * 3600 * (hours or 0))
            state["scale"] = "small" if estimate < 4000 else "normal"
        self.state = state
        self.scale = SCALES[state["scale"]]
        self.session_start = now
        self.elapsed0 = state["elapsed"]
        self.hours = hours
        self.match_budget = matches
        self.stop_after = stop_after  # hours this invocation may run; the plan still spans --hours
        # A run's planned length: what was used before plus what this invocation may use.
        self.total = (self.elapsed0 + hours * 3600) if hours is not None else None
        self.rows = Rows(self.dir / "rows", machine)
        self.full = Rows(self.full_dir / "rows", machine)
        self.full_on = True
        self.done = {}
        for row in read_rows(self.dir / "rows"):
            self.done[row["u"]] = row
        self.played_now = 0
        self.recent = []
        self.phase = "starting"
        self.pool = None
        self.start_method = start_method
        self.stopped = False
        self.stuck = False
        self.last_status = 0.

    # --- budget ------------------------------------------------------------------------------
    def elapsed(self):
        return self.elapsed0 + time.time() - self.session_start

    def used(self):
        """Share of the run's budget used: time, or matches in test mode."""
        if self.match_budget is not None:
            return len(self.done) / max(1, self.match_budget)
        return self.elapsed() / max(1., self.total)

    def out_of_budget(self):
        return self.used() >= 1. or self.session_over()

    def session_over(self):
        return self.stop_after is not None and time.time() - self.session_start >= self.stop_after * 3600

    # --- pool ---------------------------------------------------------------------------------
    def open_pool(self):
        if self.pool is None:
            from .match import worker_init
            ctx = multiprocessing.get_context(self.start_method)
            self.pool = ProcessPoolExecutor(self.workers, mp_context=ctx, initializer=worker_init)

    def drop_pool(self):
        """Stop the workers now (a hung or broken pool): kill the processes, do not wait for them."""
        if self.pool is None:
            return
        for proc in list(getattr(self.pool, "_processes", {}).values()):
            try:
                proc.terminate()
            except Exception:
                pass
        try:
            self.pool.shutdown(wait=False, cancel_futures=True)
        except Exception:
            pass
        self.pool = None

    def close(self):
        if self.pool is not None:
            if self.stuck:
                self.drop_pool()
            else:
                self.pool.shutdown(wait=True, cancel_futures=True)
                self.pool = None
        self.rows.close()
        self.full.close()
        self.save_state()

    def run_units(self, units):
        """Play the units not yet on disk. Returns False when the budget ran out first."""
        todo = [u for u in units if u["id"] not in self.done]
        if not todo:
            return True
        if self.out_of_budget():
            return False
        from .match import play_unit
        self.open_pool()
        pending = set()
        queue = list(todo)
        pending_units = {}
        idle_since = None
        while queue or pending:
            while queue and len(pending) < self.workers * 2 and not self.out_of_budget():
                unit = queue.pop(0)
                try:
                    future = self.pool.submit(play_unit, unit)
                except BrokenProcessPool:
                    queue.insert(0, unit)
                    self.drop_pool()
                    self.open_pool()
                    continue
                pending.add(future)
                pending_units[future] = unit
            if not pending:
                break
            finished, pending = wait(pending, timeout=30, return_when=FIRST_COMPLETED)
            if not finished:
                # Out of time and nothing finishing for 10 minutes: a match hangs. Leave; resume replays it.
                if self.out_of_budget():
                    idle_since = idle_since or time.time()
                    if time.time() - idle_since > 600:
                        self.stuck = True
                        return False
                continue
            idle_since = None
            broken = False
            for future in finished:
                unit = pending_units.pop(future)
                try:
                    compact, full = future.result()
                except BrokenProcessPool:
                    # A worker died (memory?): not the unit's fault. Play it again on a fresh pool.
                    queue.insert(0, unit)
                    broken = True
                    continue
                except (ValueError, KeyError, IndexError, TypeError, AttributeError, ZeroDivisionError,
                        RuntimeError, AssertionError) as err:
                    # A crash in one match must not stop the night: record it (reported), go on.
                    from .match import strategy_id
                    compact = dict(u=unit["id"], k="err", s=strategy_id(unit["strategy"]), c=unit["case"]["id"],
                                   f=unit["case"]["field"], kn=int(unit["case"]["known"]),
                                   e=f"{type(err).__name__}: {err}"[:200])
                    full = compact
                compact["m"] = self.machine
                self.rows.append(compact)
                if self.full_on:
                    if shutil.disk_usage(self.full_dir).free < MIN_FREE:
                        self.full_on = False
                    else:
                        self.full.append(full | {"m": self.machine})
                self.done[compact["u"]] = compact
                self.played_now += 1
                self.recent.append((time.time(), 1 if compact["k"] in GAMES else .15))
                if time.time() - self.last_status > 60:
                    self.write_status()
            if broken:
                for future in pending:
                    queue.insert(0, pending_units.pop(future))
                pending = set()
                self.drop_pool()
                self.open_pool()
            if self.match_budget is not None and self.out_of_budget():
                queue.clear()
        self.write_status()
        return not queue and all(u["id"] in self.done for u in todo)

    # --- status ------------------------------------------------------------------------------
    def save_state(self):
        self.state["elapsed"] = self.elapsed()
        self.state["updated"] = time.time()
        write_json(self.dir / "state.json", self.state)

    def speed(self):
        now = time.time()
        self.recent = [(t, w) for t, w in self.recent if now - t < 600]
        if len(self.recent) < 2:
            return 0.
        span = max(1., now - self.recent[0][0])
        return sum(1 for _, w in self.recent if w == 1) / span

    def coverage_line(self):
        from .coverage import coverage_line
        return coverage_line(self.dir, list(self.done.values()))

    def write_status(self):
        self.last_status = time.time()
        self.save_state()
        status = dict(machine=self.machine, workers=self.workers, matches=sum(1 for r in self.done.values() if r["k"] in GAMES),
                      errors=sum(1 for r in self.done.values() if r["k"] == "err"),
                      auction_only=sum(1 for r in self.done.values() if r["k"] == "lab"),
                      matches_per_second=round(self.speed(), 3),
                      updated=time.strftime("%Y-%m-%dT%H:%M:%S%z"), phase=self.phase,
                      used=round(min(1., self.used()), 4), full_tier="on" if self.full_on else "off: under 5 GB free",
                      coverage=self.coverage_line())
        write_json(self.dir / "status.json", status)
        if self.status_log:
            try:
                Path(self.status_log).write_text(json.dumps(status, separators=(",", ":")) + "\n", encoding="utf-8")
            except OSError:
                pass
        if not self.quiet:
            print(f'{status["updated"]} {status["phase"]}: {status["matches"]} matches, '
                  f'{status["matches_per_second"]}/s', flush=True)

    # --- the search --------------------------------------------------------------------------
    def plan_path(self, name):
        return self.dir / "plan" / f"{name}.json"

    def case(self, stream, index, **kw):
        return make_case(self.case_seed, stream, index, **kw)

    def generation_plan(self, g):
        path = self.plan_path(f"gen-{g:03d}")
        plan = read_json(path)
        if plan is not None:
            return plan
        sc = self.scale
        if g == 0:
            ranges = initial_ranges()
            pop = [v2_genes(), edge_genes()] + space_filling(sc["pop"] - 2, ranges, self.case_seed, 0)
            log = []
        else:
            prev = self.generation_plan(g - 1)
            ranges = json.loads(json.dumps(prev["ranges"]))
            log = list(prev.get("refined", []))
            race = [r for r in self.done.values() if r["k"] == "race"]
            genomes = {}
            for k in range(g):
                for genes in self.generation_plan(k)["population"]:
                    genomes[genome_id(genes)] = genes
            refine(ranges, centred(race), genomes, log, g)
            ranked = self.ranking(prev)
            elites = [genomes[s] for s in ranked if genomes[s] != v2_genes()][:sc["keep"]]
            d = Draw("breed", self.case_seed, g)
            children = []
            for i in range(sc["children"]):
                if len(elites) >= 2:
                    a, b = d.sample(elites, 2)
                    child = mutate(crossover(a, b, d), ranges, d)
                else:
                    child = mutate(elites[0] if elites else v2_genes(), ranges, d, .4)
                children.append(child)
            pop = [v2_genes()] + elites + children + space_filling(sc["fresh"], ranges, self.case_seed, g)
            seen, unique = set(), []
            for genes in pop:
                gid = genome_id(genes)
                if gid not in seen:
                    seen.add(gid)
                    unique.append(genes)
            pop = unique
        cases = [self.case("race", g * 1000 + i) for i in range(sc["block"] * sc["blocks"])]
        plan = dict(format=FORMAT, kind="race", gen=g, case_seed=self.case_seed, population=pop, ranges=ranges,
                    refined=log, cases=cases, block=sc["block"], blocks=sc["blocks"])
        write_json(path, plan)
        return plan

    def ranking(self, plan):
        """Genome ids of a generation, best first, by mean case-centred score on its cases."""
        ids = {c["id"] for c in plan["cases"]}
        rows = [r for r in self.done.values() if r["k"] == "race" and r["c"] in ids]
        cent = centred(rows)
        means = {s: sum(v) / len(v) for s, v in cent.items() if v}
        order = sorted(means, key=lambda s: (-means[s], s))
        return order

    def alive(self, plan, upto_block):
        """Racing: genomes still in after the blocks before `upto_block`."""
        ids = [genome_id(g) for g in plan["population"]]
        centre = genome_id(v2_genes())
        alive = list(ids)
        for b in range(1, upto_block):
            if b < 2:
                continue
            cases = {c["id"] for c in plan["cases"][: b * plan["block"]]}
            rows = [r for r in self.done.values() if r["k"] == "race" and r["c"] in cases and r["s"] in alive]
            per = {}
            for r in rows:
                per.setdefault(r["s"], {})[r["c"]] = score(r)
            means = {s: sum(v.values()) / len(v) for s, v in per.items() if v}
            if not means:
                continue
            leader = max(means, key=lambda s: (means[s], s))
            keep = []
            for s in alive:
                if s in (leader, centre) or s not in per:
                    keep.append(s)
                    continue
                common = [c for c in per[s] if c in per[leader]]
                diffs = [per[s][c] - per[leader][c] for c in common]
                if len(diffs) < 3:
                    keep.append(s)
                    continue
                m = sum(diffs) / len(diffs)
                sd = math.sqrt(sum((x - m) ** 2 for x in diffs) / (len(diffs) - 1))
                if m + 2 * sd / math.sqrt(len(diffs)) >= 0:
                    keep.append(s)
            floor_n = self.scale["keep"] + 1
            if len(keep) < floor_n:
                order = sorted(alive, key=lambda s: -means.get(s, -9))
                keep = list(dict.fromkeys(keep + order))[:floor_n]
            alive = [s for s in alive if s in keep]
        return alive

    def run_generation(self, g):
        plan = self.generation_plan(g)
        genes = {genome_id(x): x for x in plan["population"]}
        for b in range(plan["blocks"]):
            self.phase = f"race gen {g} block {b + 1}/{plan['blocks']}"
            alive = self.alive(plan, b + 1)
            cases = plan["cases"][b * plan["block"]:(b + 1) * plan["block"]]
            units = [dict(id=unit_id("race", s, c), kind="race", case=c, strategy={"genes": genes[s]})
                     for c in cases for s in alive]
            if not self.run_units(units):
                return False
        return True

    def leader(self):
        race = [r for r in self.done.values() if r["k"] == "race"]
        cent = centred(race)
        means = {s: sum(v) / len(v) for s, v in cent.items() if len(v) >= 4}
        genomes = self.all_genomes()
        if not means:
            return v2_genes()
        best = max(means, key=lambda s: (means[s], s))
        return genomes.get(best, v2_genes())

    def all_genomes(self):
        genomes = {}
        for path in sorted((self.dir / "plan").glob("gen-*.json")):
            plan = read_json(path, {})
            for genes in plan.get("population", []):
                genomes[genome_id(genes)] = genes
        return genomes

    def run_lab(self, k):
        """Auction alone: sweep the leader's caps from 0 to 100,000, then refine where the result changes."""
        path = self.plan_path(f"lab-{k:03d}")
        plan = read_json(path)
        if plan is None:
            base = self.leader()
            plan = dict(format=FORMAT, kind="lab", index=k, base=base,
                        case=self.case("lab", k, sunday=True), step=self.scale["lab_step"])
            write_json(path, plan)
        self.phase = f"auction lab {k}"
        case, base, step = plan["case"], plan["base"], plan["step"]

        def unit(which, cap):
            genes = clean(base | {which: cap, ("cap2" if which == "cap1" else "cap1"): 100000})
            return dict(id=unit_id("lab", genome_id(genes), case, [which, cap]), kind="lab", case=case,
                        strategy={"genes": genes}, lab=[which, cap])

        coarse = [unit(w, c) for w in ("cap1", "cap2") for c in range(0, 100001, step)]
        if not self.run_units(coarse):
            return False
        fine = []
        for which in ("cap1", "cap2"):
            got = [self.done[u["id"]] for u in coarse if u["lab"][0] == which and self.done[u["id"]]["k"] == "lab"]
            got.sort(key=lambda r: r["lab"][1])
            for a, b in zip(got, got[1:]):
                if (a["o"], round(a["cu"]), a["sp"] > 0) != (b["o"], round(b["cu"]), b["sp"] > 0):
                    lo, hi = a["lab"][1], b["lab"][1]
                    fine += [unit(which, c) for c in range(lo + 250, hi, 250)][:40]
        return self.run_units(fine)

    def final_plan(self):
        path = self.plan_path("final")
        plan = read_json(path)
        if plan is not None:
            return plan
        sc = self.scale
        race = [r for r in self.done.values() if r["k"] == "race"]
        cent = centred(race)
        genomes = self.all_genomes()
        chosen = published_finalists() if self.match_budget is None else []  # test runs keep their own pick
        if not chosen:
            # Own pick: genomes met again on new cases (two generations or more), by their lower bound.
            tested = {s: lower_bound(v) for s, v in cent.items() if len(v) >= 2 * sc["block"] * sc["blocks"]}
            if len(tested) < sc["final_genomes"]:
                tested = {s: sum(v) / len(v) for s, v in cent.items() if len(v) >= 4}
            for s in sorted(tested, key=lambda s: (-tested[s], s)):
                if s in genomes and genomes[s] not in chosen:
                    chosen.append(genomes[s])
                if len(chosen) >= sc["final_genomes"]:
                    break
        if v2_genes() not in chosen:
            chosen.append(v2_genes())
        strategies = [{"genes": g} for g in chosen] + [{"fixed": f} for f in FIXED[:sc["final_fixed"]]]
        plan = dict(format=FORMAT, kind="final", case_seed=self.case_seed, strategies=strategies,
                    invaders=[strategies[i] for i in range(min(sc["invaders"], len(chosen)))] +
                             [{"fixed": f} for f in FIXED[:2]])
        write_json(path, plan)
        return plan

    def final_cases(self, k):
        """Round k of the final stage: every field type, pressure cells walked in a space-filling order."""
        n = self.scale["final_cases"]
        types = [t for t, _ in FIELD_TYPES]
        cases = []
        for i in range(n):
            index = k * n + i
            field = types[index % len(types)] if index % 3 else "pressure"
            known = (index % 4) != 3
            cell = pressure_cell(index // 3) if field == "pressure" else None
            cases.append(self.case("final", index, field=field, cell=cell, known=known))
        return cases

    def run_final(self, k):
        plan = self.final_plan()
        self.phase = f"final round {k + 1}"
        cases = self.final_cases(k)
        from .match import strategy_id
        units = [dict(id=unit_id("final", strategy_id(s), c), kind="final", case=c, strategy=s)
                 for c in cases for s in plan["strategies"]]
        c = cases[k % len(cases)]
        inv = plan["invaders"]
        for x in inv:
            for y in inv:
                units.append(dict(id=unit_id("invade", [strategy_id(x), strategy_id(y)], c), kind="invade",
                                  case=c, strategy=x, host=y))
        return self.run_units(units)

    def run(self):
        try:
            g = 0
            lab = 0
            while (self.plan_path(f"gen-{g:03d}")).exists() and (self.plan_path(f"gen-{g + 1:03d}")).exists():
                g += 1
            while (self.plan_path(f"lab-{lab:03d}")).exists() and (self.plan_path(f"lab-{lab + 1:03d}")).exists():
                lab += 1
            race_share = self.scale["race_share"]
            in_final = self.plan_path("final").exists()
            while not in_final and not self.out_of_budget():
                if (self.used() >= race_share or (self.match_budget is None and published_finalists())) and g >= 2:
                    break
                if not self.run_generation(g):
                    break
                if not self.run_lab(lab):
                    break
                g += 1
                lab += 1
            k = int(self.state.get("final_round", 0))
            while not self.out_of_budget():
                if not self.run_final(k):
                    break
                k += 1
                self.state["final_round"] = k
                # Every third final round, an auction lab on the final leader (own index range).
                if k % 3 == 0 and not self.run_lab(100 + k // 3):
                    break
            self.phase = "finished" if self.used() >= 1. else "paused" if self.session_over() else "stopped"
        finally:
            self.write_status()
            self.close()
