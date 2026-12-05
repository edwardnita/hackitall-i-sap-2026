"""Progress summary for the lab page (index.html): writes logs/dashboard.json.

Run once: python3 tools/dashboard.py   (the timer spice-dash runs it every minute)
Reads only local files: the pipeline state, the lab and save logs, the gauntlet result files.
"""
import glob, json, math, os, re, subprocess, time
from datetime import datetime, timezone
from pathlib import Path

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
NIGHT = "logs/night"
PLAN = [  # id, label
    ("lab-1-defender", "Cycle 1: improve our bot (Astra)"),
    ("lab-1-attacker", "Cycle 1: attack our bot (Sol)"),
    ("opus-wait", "Opus round (Claude, separate tab)"),
    ("duel", "Score Astra's bot against Opus's bot"),
    ("edge-hunt", "Hunt for unusual plays"),
    ("atlas-build", "Atlas 1 (Codex): build"),
    ("atlas-run", "Atlas 1: play every strategy (8 h, no AI)"),
    ("atlas-analyse", "Atlas 1: choose the best strategy"),
    ("atlas2-build", "Atlas 2 (Opus): build"),
    ("atlas2-run", "Atlas 2: play every strategy (until Saturday 06:30, no AI)"),
    ("playground", "Build the playground page"),
] + [(f"lab-{n}-{r}", f"Cycle {n}: {'improve' if r == 'defender' else 'attack'} our bot") for n in range(2, 8) for r in ("defender", "attacker")]


def codex_limit():
    """Percent of Codex's weekly limit used, from its newest session file."""
    home = os.environ.get("CODEX_HOME") or os.path.join(os.path.expanduser("~"), ".codex")
    files = sorted(glob.glob(os.path.join(home, "sessions", "*", "*", "*", "*.jsonl")), key=os.path.getmtime)[-1:]
    for f in files:
        hit = [l for l in read(f).splitlines() if '"rate_limits"' in l]
        if hit:
            m = re.findall(r'"used_percent":\s*([0-9.]+)', hit[-1])
            if m:
                return str(int(max(float(x) for x in m)))
    return read(f"{NIGHT}/codex-limit").strip() or "?"


def read(path, default=""):
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            return f.read()
    except OSError:
        return default


def active(unit):
    try:
        return subprocess.run(["systemctl", "--user", "is-active", unit], capture_output=True, text=True, timeout=5).stdout.strip()
    except Exception:
        return "unknown"


def stamp(line):
    m = re.match(r"(\d{4}-\d\d-\d\d \d\d:\d\d:\d\d) (.*)", line)
    return (datetime.strptime(m.group(1), "%Y-%m-%d %H:%M:%S"), m.group(2)) if m else (None, line)


def last_message(log_path, limit=700):
    """The newest thing Codex said in its log (the text after its last 'codex' marker)."""
    try:
        size = os.path.getsize(log_path)
        with open(log_path, "rb") as f:
            f.seek(max(0, size - 400_000))
            lines = f.read().decode(errors="replace").splitlines()
    except OSError:
        return ""
    for i in range(len(lines) - 1, -1, -1):
        if lines[i].strip() == "codex":
            out = []
            for l in lines[i + 1:]:
                if l.strip() in ("exec", "codex", "thinking") or l.startswith("tokens used"):
                    break
                out.append(l)
            text = "\n".join(out).strip()
            if text:
                return text[-limit:]
    return ""


def p10(xs):
    xs = sorted(xs)
    if not xs:
        return None
    k = (len(xs) - 1) * 0.1
    lo = int(k)
    hi = min(lo + 1, len(xs) - 1)
    return xs[lo] + (xs[hi] - xs[lo]) * (k - lo)


def rows_of(path):
    out = []
    for l in read(path).splitlines():
        if l.endswith("}"):
            try:
                r = json.loads(l)
            except ValueError:
                continue
            if "ratio" in r:
                out.append(r)
    return out


def score(rows):
    res = {}
    for sl in ("sunday", "robustness"):
        g = [r for r in rows if r.get("slice") == sl]
        if not g:
            continue
        ratios = [min(2.0, r["ratio"]) for r in g]
        res[sl] = {
            "n": len(g),
            "dnq": sum(1 for r in g if r.get("dnq")),
            "mean": round(sum(ratios) / len(ratios), 3),
            "p10": round(p10(ratios), 3),
            "win": round(100 * sum(1 for r in g if r.get("win")) / len(g), 1),
        }
    return res


def runs():
    """Every Sunday-shape gauntlet result file, finished or still being written."""
    total = {}
    for spec in ("train", "holdout"):
        try:
            total[spec] = len(json.load(open(f"sim/experiments/gauntlet_{spec}.json"))["cells"])
        except Exception:
            total[spec] = None
    out = []
    files = glob.glob("data/tournaments/gauntlet_*/*.jsonl") + glob.glob("data/tournaments/gauntlet_*/*.partial") \
        + glob.glob(".arena/*/data/tournaments/gauntlet_*/*.jsonl") + glob.glob(".arena/*/data/tournaments/gauntlet_*/*.partial")
    for f in files:
        if "trace" in os.path.basename(f):
            continue
        rows = rows_of(f)
        if not rows or "slice" not in rows[0]:
            continue  # older gauntlet shape, not comparable
        spec = "holdout" if "holdout" in f else "train"
        who = "Opus" if f.startswith(".arena/opus") else "Codex"
        name = os.path.basename(f).rsplit(".", 1)[0]
        out.append({"file": f, "name": name, "who": who, "spec": spec, "done": f.endswith(".jsonl"),
                    "n": len(rows), "total": total.get(spec), "mtime": os.path.getmtime(f),
                    "score": score(rows), "_rows": rows})
    # a run in progress is compared with a finished run on exactly the same matches
    for r in out:
        if r["done"]:
            continue
        ids = {(x["id"], x["seed"]) for x in r["_rows"]}
        base = [b for b in out if b["done"] and b["who"] == r["who"] and b["spec"] == r["spec"]
                and b["mtime"] < r["mtime"]]
        base.sort(key=lambda b: b["mtime"], reverse=True)
        for b in base:
            same = [x for x in b["_rows"] if (x["id"], x["seed"]) in ids]
            if len(same) >= 0.9 * len(ids):
                r["paired"] = {"against": b["name"], "score": score(same)}
                break
    for r in out:
        r.pop("_rows")
    out.sort(key=lambda r: r["mtime"], reverse=True)
    return out[:10]


def steps():
    status_lines = read(f"{NIGHT}/status").splitlines()
    lab_lines = read("logs/lab.status").splitlines()
    current = None
    night_on = active("spice-night") == "active"
    lab_on = active("spice-lab") == "active"
    if lab_on and lab_lines:
        t, what = stamp(lab_lines[-1])
        m = re.match(r"start (lab-\d+-\w+)", what)
        if m:
            current = (m.group(1), t, f"logs/{m.group(1)}.log")
    if night_on and not current:
        for l in reversed(status_lines):
            t, what = stamp(l)
            m = re.match(r"start (\S+)", what)
            if m:
                sid = m.group(1)
                if not os.path.exists(f"{NIGHT}/{sid}.ok") and not os.path.exists(f"{NIGHT}/{sid}.failed"):
                    current = (sid, t, f"{NIGHT}/{sid}.log")
                break
            if what.startswith("atlas run:"):
                current = ("atlas-run", t, "logs/atlas-run.log")
                break
    out = []
    for sid, label in PLAN:
        if sid.startswith("atlas2-"):
            out.append(atlas2_step(sid, label))
            continue
        if read(f"{NIGHT}/{sid}.ok").startswith("skipped"):
            continue  # taken out of the night by the owner (see on_hold)
        if os.path.exists(f"{NIGHT}/{sid}.ok") or any(f"done {sid}" in l for l in lab_lines):
            state = "done"
        elif os.path.exists(f"{NIGHT}/{sid}.failed"):
            state = "given up"
        elif current and current[0] == sid:
            state = "running"
        else:
            state = "waiting"
        item = {"id": sid, "label": label, "state": state}
        if state == "running":
            item["since"] = current[1].strftime("%H:%M") if current[1] else ""
            item["minutes"] = int((datetime.now() - current[1]).total_seconds() // 60) if current[1] else None
            item["says"] = last_message(current[2]) if sid != "atlas-run" else read("logs/atlas.status").strip()[-500:]
        if sid == "opus-wait" and state != "done":
            item["state"] = "done" if os.path.exists(".arena/opus/logs/round.done") else "running"
        if sid == "atlas-run":
            secs = read(f"{NIGHT}/atlas-run.secs").strip()
            if secs.isdigit():
                item["hours_done"] = round(int(secs) / 3600, 1)
        out.append(item)
    return out, night_on, lab_on


def status_file(path):
    """A status.json as a dict, or None. Other machines write these: bounded read, parsed as JSON only."""
    try:
        with Path(path).open("rb") as f:
            raw = f.read(65_537)
        status = json.loads(raw.decode("utf-8")) if len(raw) <= 65_536 else None
        return status if isinstance(status, dict) else None
    except (OSError, ValueError):
        return None


def age_of(status):
    updated = datetime.fromisoformat(str(status["updated"]))
    if updated.tzinfo is None:
        updated = updated.replace(tzinfo=timezone.utc)
    return max(0, int((datetime.now(timezone.utc) - updated).total_seconds()))


def on_hold():
    """Night steps the owner took out (their .ok marker says 'skipped'), as one sentence."""
    n = sum(1 for sid, _ in PLAN if read(f"{NIGHT}/{sid}.ok").startswith("skipped"))
    return f"On hold: {n} rewrite and attack {'step' if n == 1 else 'steps'} of cycles 2 to 7. The atlas comes first." if n else ""


def atlas2_step(sid, label):
    status = status_file("data/atlas2/status.json") or {}
    try:
        alive = age_of(status) < 900
    except (KeyError, TypeError, ValueError):
        alive = False
    if sid == "atlas2-build":
        built = os.path.exists("pc-atlas2.ready") or bool(status)
        return {"id": sid, "label": label, "state": "done" if built else "waiting"}
    item = {"id": sid, "label": label, "state": "running" if alive else "waiting"}
    if alive:
        item["says"] = str(status.get("phase", ""))[:200]
    elif status and datetime.now() >= datetime(2026, 12, 5, 6, 30):
        item["state"] = "done"
    return item


def atlas2_machines():
    """One row per machine of the second atlas: data/atlas2/status.json (this server) and
    data/atlas2-in/*/status.json (copies of the other machines' folders)."""
    rows = []
    sources = [("server", Path("data/atlas2/status.json"))]
    sources += [(p.parent.name, p) for p in sorted(Path("data/atlas2-in").glob("*/status.json"))]
    for name, path in sources[:64]:
        status = status_file(path)
        if not status:
            continue
        try:
            age = age_of(status)
            rate = float(status["matches_per_second"])
            if not math.isfinite(rate) or rate < 0:
                continue
            rows.append({
                "machine": name[:64], "doing": str(status.get("phase", ""))[:120],
                "workers": max(0, int(status["workers"])), "matches": max(0, int(status["matches"])),
                "auction_only": max(0, int(status.get("auction_only", 0))),
                "errors": max(0, int(status.get("errors", 0))),
                "matches_per_second": round(rate, 2), "age_seconds": age, "alive": age < 900,
                "coverage": str(status.get("coverage", ""))[:400],
            })
        except (KeyError, TypeError, ValueError, OverflowError):
            continue
    rows.sort(key=lambda r: (not r["alive"], r["machine"] != "server", -r["matches"], r["machine"]))
    return rows


def go_ahead(path):
    """When the server told the other machines to start (HH:MM), or None."""
    if not os.path.exists(path):
        return None
    try:
        return datetime.fromisoformat(str(json.loads(read(path))["ready"])).strftime("%H:%M")
    except (KeyError, TypeError, ValueError):
        return time.strftime("%H:%M", time.localtime(os.path.getmtime(path)))


def coverage_of(text, names):
    """'cells 38/64, families 12/12' -> [{label, done, total}] for the names we can put in plain words."""
    out = []
    for pattern, label in names:
        found = re.search(pattern, text)
        if found:
            done, total = sum(int(x) for x in found.groups()[0::2]), sum(int(x) for x in found.groups()[1::2])
            if total > 0:
                out.append({"label": label, "done": min(done, total), "total": total})
    return out


COVERAGE_1 = [(r"(\d+)/(\d+) planned units", "Planned tests played"), (r"(\d+)/(\d+) map families", "Map types"),
              (r"pressure (\d+)/(\d+) requested", "Pressure situations planned"),
              (r"(\d+)/(\d+) measured", "Pressure situations seen in matches")]
COVERAGE_2 = [(r"families (\d+)/(\d+)", "Map types"), (r"fields (\d+)/(\d+)", "Field types"),
              (r"cells (\d+)/(\d+)", "Pressure situations planned"),
              (r"met (\d+)/(\d+)", "Pressure situations seen in matches"),
              (r"ranges (\d+)/(\d+)", "Strategy settings tried"),
              (r"cap1 (\d+)/(\d+), cap2 (\d+)/(\d+)", "Auction price steps")]


REPORT_2 = [("map families", "Map types"), ("field types", "Field types"), ("pressure cells planned", "Pressure situations planned"),
            ("pressure cells met", "Pressure situations seen in matches"), ("switch options and ranges", "Strategy settings tried")]


def pooled_coverage_2():
    """Coverage over every machine of the second atlas, from the report it rewrites after each chunk
    (docs/reviews/atlas2-tables.md), and the time of that report. ([], None) when it cannot be read."""
    text = read("docs/reviews/atlas2-tables.md")
    rows = {}
    for line in text.partition("## Coverage")[2].splitlines()[:40]:
        cells = [c.strip() for c in line.split("|")]
        if len(cells) >= 3 and cells[1].isdigit() and cells[2].isdigit():
            rows[cells[0]] = (int(cells[1]), int(cells[2]))
    out = [{"label": label, "done": min(rows[name]), "total": rows[name][1]} for name, label in REPORT_2
           if name in rows and rows[name][1] > 0]
    caps = [rows[name] for name in ("auction-only cap1 steps", "auction-only cap2 steps") if name in rows]
    if len(caps) == 2:
        out.append({"label": "Auction price steps", "done": sum(c[0] for c in caps), "total": sum(c[1] for c in caps)})
    when = re.search(r"report` at \S+ (\d\d:\d\d)", text[:400])
    return out, when.group(1) if when else None


def collected(path):
    """When the server last looked for other machines' results, and how many it found."""
    lines = read(path).splitlines()
    found = re.search(r"^(\S+) .*fetched (\d+) peers", lines[-1]) if lines else None
    if not found:
        return None
    try:
        return {"at": datetime.fromisoformat(found.group(1)).astimezone().strftime("%H:%M"), "peers": int(found.group(2))}
    except ValueError:
        return None


def atlases(first):
    """Both atlases for the pool section: state in words, go-ahead, coverage, machines with their share of the matches."""
    for row in first:
        row["doing"] = f"{row['role']}, stage {row['stage']}"
    second = atlas2_machines()
    if os.path.exists(f"{NIGHT}/atlas-run.ok"):
        state1 = "finished"
    elif os.path.exists(f"{NIGHT}/atlas-build.ok"):
        state1 = "playing matches" if any(r["alive"] for r in first) else "built, starting"
    elif os.path.exists(f"{NIGHT}/atlas-build.failed"):
        state1 = "build failed"
    elif os.path.exists(f"{NIGHT}/atlas-build.started"):
        state1 = "being built"
        first = []  # status files from the builder's own trial runs are not the pool
    else:
        state1 = "playing matches" if any(r["alive"] for r in first) else ("stopped" if first else "not started")
    if any(r["alive"] for r in second):
        state2 = "playing matches"
    else:
        state2 = "not started" if not second else ("finished" if datetime.now() >= datetime(2026, 12, 5, 6, 30) else "stopped")
    lines = read("logs/atlas.status").splitlines()
    cover1 = coverage_of(lines[-1], COVERAGE_1) if lines and first else []
    cover2, cover2_at = pooled_coverage_2() if len(second) > 1 else ([], None)
    if not cover2:  # the server alone, or no report yet: its own line
        cover2, cover2_at = coverage_of(next((r["coverage"] for r in second if r["machine"] == "server"), ""), COVERAGE_2), None
    out = []
    for key, name, by, state, rows, ready, cover, sync in (
            (1, "Atlas 1", "Codex", state1, first, go_ahead("pc-atlas.ready"), cover1, "logs/sync.status"),
            (2, "Atlas 2", "Opus", state2, second, go_ahead("pc-atlas2.ready"), cover2, "logs/atlas2-mirror.log")):
        total = sum(r["matches"] for r in rows)
        for r in rows:
            r["share_of_matches"] = round(100 * r["matches"] / total) if total else None
        alive = [r for r in rows if r["alive"]]
        out.append({"id": key, "name": name, "by": by, "state": state, "go_ahead": ready, "machines": rows,
                    "matches": total, "working": len(alive), "workers": sum(r["workers"] for r in alive),
                    "matches_per_second": round(sum(r["matches_per_second"] for r in alive), 1),
                    "coverage": cover, "coverage_at": cover2_at if key == 2 else None, "collected": collected(sync)})
    return out


NEEDED = 1300  # matches per finalist to tell apart two that differ by 2% (spread of one paired match: 0.365)
ROUND = 12  # matches every finalist plays in one final round (sim/atlas2/search.py, normal scale)


def where(first, second):
    """The top of the page in plain words: search finished, finalists being compared, analysis, the first atlas.
    None until the finalists of the second atlas are published."""
    try:
        doc = json.loads(read("sim/atlas2/finalists.json") or "{}")
        made = datetime.fromisoformat(doc["made"]).astimezone().strftime("%H:%M")
        searched, finalists = int(doc["source"]["race_rows"]), len(doc["genomes"]) + 1  # and the house bot
    except (KeyError, TypeError, ValueError):
        return None
    rounds = [int(found.group(1)) - 1 for found in (re.match(r"final round (\d+)", r["doing"]) for r in second) if found]
    page = "docs/reviews/strategy-base.md"
    leader = next((r for r in first if r["role"] == "leader"), None)
    return {"search": {"at": made, "matches": searched},
            "final": {"finalists": finalists, "each": ROUND * sum(rounds), "needed": NEEDED, "machines": len(rounds)},
            "analysis": {"page": page, "at": time.strftime("%H:%M", time.localtime(os.path.getmtime(page)))
                         if os.path.exists(page) else None},
            "first": {"stage": leader["stage"], "finished": os.path.exists(f"{NIGHT}/atlas-run.ok")} if leader else None}


def atlas_machines():
    """One row per atlas machine: data/atlas/status.json (this server) and data/atlas-in/*/status.json
    (copies of the other machines' folders, written by their owners: read as bounded JSON text only)."""
    now = datetime.now(timezone.utc)
    rows = []
    sources = [("server", Path("data/atlas/status.json"))]
    sources += [(p.parent.name, p) for p in sorted(Path("data/atlas-in").glob("*/status.json"))]
    for name, path in sources[:64]:
        try:
            with path.open("rb") as f:
                raw = f.read(65_537)
            if len(raw) > 65_536:
                continue
            status = json.loads(raw.decode("utf-8"))
            updated = datetime.fromisoformat(str(status["updated"]))
            if updated.tzinfo is None:
                updated = updated.replace(tzinfo=timezone.utc)
            age = max(0, int((now - updated).total_seconds()))
            rate = float(status["matches_per_second"])
            if not math.isfinite(rate) or rate < 0:
                continue
            rows.append({
                "machine": name[:64], "role": str(status["role"])[:20],
                "stage": str(status["stage"])[:20], "plan": str(status.get("plan", ""))[:200],
                "workers": max(0, int(status["workers"])), "matches": max(0, int(status["matches"])),
                "matches_per_second": round(rate, 2), "age_seconds": age, "alive": age < 900,
                "units_done_here": max(0, int(status["units_done_here"])),
                "units_done_all": max(0, int(status["units_done_all"])),
            })
        except (OSError, KeyError, TypeError, ValueError, OverflowError, AttributeError):
            continue  # missing, half-written or not a status file
    current = next((r for r in rows if r["role"] == "leader"), rows[0] if rows else {})
    for row in rows:
        row["share_percent"] = None
        if row["stage"] == current["stage"] and row["plan"] == current["plan"]:
            done = max(current["units_done_all"], row["units_done_all"])
            if done > 0:
                row["share_percent"] = min(100, round(100 * row["units_done_here"] / done))
    # the server first, then the busiest; machines not heard from for 15 minutes last
    rows.sort(key=lambda r: (not r["alive"], r["machine"] != "server", -r["matches"], r["machine"]))
    return rows


def pool_total(rows):
    alive = [r for r in rows if r["alive"]]
    if not alive:
        return None
    rate = sum(r["matches_per_second"] for r in alive)
    server = next((r["matches_per_second"] for r in alive if r["machine"] == "server"), 0)
    return {"machines": len(alive), "workers": sum(r["workers"] for r in alive),
            "matches_per_second": round(rate, 1), "times_server": round(rate / server, 1) if server > 0 else None}


SECRET = re.compile(r"(sk-[A-Za-z0-9_-]{8,}|gh[pous]_[A-Za-z0-9]{8,}|Bearer\s+\S+|[A-Za-z0-9_+/=-]{32,}|(?i:(key|token|secret|password|passwd)\s*[=:]\s*\S+))")


def clean(text, limit=300):
    """One short, key-free line of someone else's text."""
    text = SECRET.sub("[hidden]", re.sub(r"\s+", " ", text.replace("**", "").replace("`", "")).strip())
    return text if len(text) <= limit else text[:limit - 1].rstrip() + "…"


def intro(path, lines=2):
    """The first few sentences of a report after its title (headings and tables left out)."""
    out = [l.strip() for l in read(path).splitlines()[1:40] if l.strip() and not l.startswith(("#", "|", "-", "```"))]
    return [clean(l, 200) for l in out[:lines]]


def job(unit, name, label, due, report=None):
    """A Codex job today: running while its unit is active, done when its .done file says exit code 0."""
    done = read(f"logs/codex-{name}.done").strip()
    state = "running" if active(unit) == "active" else ("done" if done == "0" else "failed" if done else "waiting")
    item = {"id": name, "label": label, "state": state, "due": due, "detail": ""}
    if state == "running":
        try:
            began = datetime.fromtimestamp(os.path.getmtime(f"logs/codex-{name}.prompt.md"))
            item["detail"] = f"running for {int((datetime.now() - began).total_seconds() // 60)} min"
        except OSError:
            pass
        item["says"] = clean(last_message(f"logs/codex-{name}.log"))
    elif state == "failed":
        item["detail"] = "stopped with an error"
    if report and state != "running" and os.path.exists(report) and state == "done":
        item["detail"] = "report written " + time.strftime("%H:%M", time.localtime(os.path.getmtime(report)))
    return item


def today():
    steps_ = []
    live = job("spice-live-bot", "live-bot", "Live bot build", None, "docs/reviews/live-bot-report.md")
    if live["state"] == "waiting" and os.path.exists("docs/reviews/live-bot-report.md") and not read("logs/codex-live-bot.done"):
        live["state"] = "done"
    steps_.append(live)
    review = "docs/reviews/live-bot-review.md"
    verdict = next((clean(re.search(r"[^.]*ready for contest[^.]*\.?", l, re.I).group(0).strip("* "), 120) for l in read(review).splitlines() if "ready for contest" in l.lower()), "")
    steps_.append({"id": "live-review", "label": "Live bot review", "due": None,
                   "state": "done" if os.path.exists(review) else "waiting",
                   "detail": verdict or ("written " + time.strftime("%H:%M", time.localtime(os.path.getmtime(review))) if os.path.exists(review) else "")})
    steps_.append(job("spice-live-bot-fixes", "live-bot-fixes", "Live bot fixes", "15:00"))
    steps_.append(job("spice-fable-test", "fable-test", "Fable test", "13:30", "docs/reviews/fable-test.md"))
    steps_.append(job("spice-astra-test", "astra-test", "Astra test", "13:30", "docs/reviews/astra-test.md"))
    st = status_file("data/field/status.json") or {}
    version = st.get("plan_version") or 0
    field = {"id": "field", "label": "Field plan 6 on the MacBooks: Fable vs Proven 2", "due": None, "state": "waiting", "detail": "not started yet"}
    if version >= 6:
        pairs, target = st.get("completed_pairs", 0), st.get("target_pairs", 0)
        field["state"] = "done" if st.get("state") == "quota_met" else "running"
        field["detail"] = f"{pairs:,} of {target:,} match pairs"
        if st.get("matches_per_second"):
            field["detail"] += f", {st['matches_per_second']} matches a second"
        field["progress"] = round(100 * pairs / target) if target else None
    elif version:
        field["detail"] = f"plan {version} is finished; plan 6 not started yet"
    steps_.append(field)
    teams = len(glob.glob("sim/policies/team_*.py"))
    checks = (status_file("data/field/admission.json") or {}).get("checks", {})
    passed = sum(1 for c in checks.values() if isinstance(c, dict) and c.get("ok"))
    detail = f"{teams} bots collected" + (f", {passed} of {len(checks)} pass the safety check" if checks else "")
    steps_.append({"id": "teams", "label": "Teammates' bots", "due": "13:00", "state": "running" if teams else "waiting", "detail": detail if teams else "none yet"})
    steps_.append({"id": "windows", "label": "Windows run.bat check, dress rehearsal and final of the top strategies", "due": "18:00", "state": "waiting", "detail": ""})
    steps_.append({"id": "freeze", "label": "Code freeze", "due": "22:00", "state": "waiting", "detail": ""})
    return steps_


def field_machines():
    """Helpers in the field pool. Hostnames hold personal names, so they become 'MacBook 1', 'MacBook 2', 'Server'."""
    st = status_file("data/field/status.json") or {}
    counts = st.get("per_machine", {}) if isinstance(st.get("per_machine"), dict) else {}
    names = sorted(p.name for p in Path("data/field-in").iterdir() if p.is_dir()) if os.path.isdir("data/field-in") else []
    sources = [("server", "Server", "data/field/run.json")]
    seen = {}
    for n in (n for n in names if n != "server"):
        kind = "MacBook" if "macboo" in n.lower() else "Windows PC" if n.lower().startswith("desktop-") else "Computer"
        seen[kind] = seen.get(kind, 0) + 1
        sources.append((n, f"{kind} {seen[kind]}", f"data/field-in/{n}/run.json"))
    rows = []
    for raw, shown, path in sources:
        run = status_file(path) or {}
        at = run.get("at")
        age = int(time.time() - at) if isinstance(at, (int, float)) else None
        rows.append({"machine": shown, "matches": int(counts.get(raw, 0)), "workers": run.get("workers"), "age_seconds": age,
                     "alive": age is not None and age < 1800})
    return rows, st.get("matches_per_second")


def main():
    night_on = active("spice-night") == "active"
    events = [l for l in (read("logs/lab.status").splitlines()[-4:] + read(f"{NIGHT}/status").splitlines()[-12:])]
    events.sort()
    machines, rate = field_machines()
    st = status_file("data/field/status.json") or {}
    data = {
        "updated": datetime.now().strftime("%H:%M:%S"),
        "codex_limit": codex_limit(),
        "overnight": "running" if night_on else "done",
        "today": today(),
        "strategy": {"name": "Hybrid Pricing (live config since 13:55; Proven 2 auction and supply, Fable pricing)", "fable": intro("docs/reviews/fable-test.md"), "astra": intro("docs/reviews/astra-test.md")},
        "machines": machines,
        "pool": {"matches_per_second": rate, "matches": st.get("matches"), "plan": st.get("plan_version")},
        "events": [clean(e, 160) for e in events[-8:]],
    }
    tmp = "logs/dashboard.json.tmp"
    with open(tmp, "w") as f:
        json.dump(data, f)
    os.replace(tmp, "logs/dashboard.json")


if __name__ == "__main__":
    main()
