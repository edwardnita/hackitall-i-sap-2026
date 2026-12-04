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
    ("atlas-build", "Build the strategy atlas"),
    ("atlas-run", "Atlas: play every strategy (8 h, no AI)"),
    ("atlas-analyse", "Atlas: choose the best strategy"),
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


def main():
    plan, night_on, lab_on = steps()
    events = [l for l in (read("logs/lab.status").splitlines()[-4:] + read(f"{NIGHT}/status").splitlines()[-12:])]
    events.sort()
    api = "docs/reviews/api-dissection.md"
    data = {
        "updated": datetime.now().strftime("%H:%M:%S"),
        "pipeline": "running" if night_on else "stopped",
        "codex_limit": codex_limit(),
        "plan": plan,
        "runs": runs(),
        "events": events[-12:],
        "opus": {
            "round_done": os.path.exists(".arena/opus/logs/round.done"),
            "api_dissection": time.strftime("%H:%M", time.localtime(os.path.getmtime(api))) if os.path.exists(api) else None,
        },
        "saves": read("logs/save.status").splitlines()[-3:],
    }
    data.update(machines=[], pool=None, sync_status="")
    try:
        lines = read("logs/sync.status").splitlines()
        data["sync_status"] = lines[-1][:400] if lines else ""
        data["machines"] = atlas_machines()
        data["pool"] = pool_total(data["machines"])
    except Exception:
        pass  # transport or atlas data must never interrupt the progress page
    tmp = "logs/dashboard.json.tmp"
    with open(tmp, "w") as f:
        json.dump(data, f)
    os.replace(tmp, "logs/dashboard.json")


if __name__ == "__main__":
    main()
