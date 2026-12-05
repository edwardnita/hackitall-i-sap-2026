#!/usr/bin/env python3
"""Overnight autopilot for the field study (hackathon, 6 Dec 2026; safe to remove after 2026-12-06).

Runs every 10 minutes from spice-autopilot.timer. No AI: it keeps the helpers busy while no chat session is.

    python3 tools/autopilot.py          one cycle
    python3 tools/autopilot.py status   print the current plan's paired result, change nothing

Each cycle:
1. Reads every helper's rows for the current plan (origin/field/* branches) and pairs each challenger with the
   base (team_petru5-steroizi when it is a challenger, else the first one) on the same case.
2. A plan is settled when every challenger has 1,000 paired games, or 400 and each top-3 difference has a
   95% range that excludes zero or is narrower than +/-3 points, or the plan's end time has passed.
3. When settled: writes docs/reviews/field-plan-<v>.md, then publishes the first file of sim/field/next/
   (sorted by name) as plan <v+1> and moves it to sim/field/next/done/. Never changes config/bot.toml.
4. Recovery: if a plan it published has no rows 45 minutes later while helpers are still pushing, it puts the
   previous plan back and moves the failed file to sim/field/next/failed/.
Log: logs/autopilot.log. State: logs/autopilot.json.
"""
import datetime as dt
import fcntl
import glob
import json
import os
import shutil
import subprocess
import sys
import time
from collections import defaultdict

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLAN = os.path.join(REPO, "sim/field/plan.json")
NEXT = os.path.join(REPO, "sim/field/next")
STATE = os.path.join(REPO, "logs/autopilot.json")
LOG = os.path.join(REPO, "logs/autopilot.log")
BASE = "team_petru5-steroizi"
FULL, EARLY, TIGHT, STALL_MIN = 1000, 400, 0.03, 45


def say(text):
    line = f"{dt.datetime.now():%F %T} {text}"
    print(line)
    with open(LOG, "a") as f:
        f.write(line + "\n")


def git(*args, check=True):
    out = subprocess.run(["git", "-C", REPO, *args], capture_output=True, text=True)
    if check and out.returncode:
        raise RuntimeError(f"git {' '.join(args)}: {out.stderr.strip()[:300]}")
    return out.stdout


def branches():
    git("fetch", "-q", "origin", "+refs/heads/field/*:refs/remotes/origin/field/*", check=False)
    return [b.strip() for b in git("branch", "-r").splitlines() if b.strip().startswith("origin/field/")]


def rows_for(version):
    rows, fresh = [], {}
    for b in branches():
        fresh[b] = int(git("log", "-1", "--format=%ct", b, check=False).strip() or 0)
        for name in git("ls-tree", "-r", "--name-only", b).split():
            if f"rows-v{version}-" in name:
                for line in git("show", f"{b}:{name}", check=False).splitlines():
                    try:
                        rows.append(json.loads(line))
                    except ValueError:
                        pass
    return rows, fresh


def interval(diffs):
    n = len(diffs)
    m = sum(diffs) / n
    s = (sum((x - m) ** 2 for x in diffs) / max(1, n - 1)) ** 0.5
    return m, 1.96 * s / n ** 0.5


def table(plan, rows):
    names = list(plan["challengers"])
    base = BASE if BASE in names else names[0]
    cases = defaultdict(dict)
    for r in rows:
        if r.get("v") == plan["version"]:
            cases[r["id"]][r["challenger"]] = r["seats"][0]
    out = []
    for ch in names:
        if ch == base:
            continue
        for mix in ["ALL"] + list(plan["mixes"]):
            pairs = [(c[ch], c[base]) for cid, c in cases.items() if ch in c and base in c
                     and (mix == "ALL" or rows_mix.get(cid) == mix)]
            if len(pairs) < 2:
                continue
            m3, h3 = interval([(a[1] <= 3) - (b[1] <= 3) for a, b in pairs])
            m2, h2 = interval([(a[1] <= 2) - (b[1] <= 2) for a, b in pairs])
            out.append({"challenger": ch, "mix": mix, "n": len(pairs),
                        "top3": sum(a[1] <= 3 for a, b in pairs) / len(pairs),
                        "base_top3": sum(b[1] <= 3 for a, b in pairs) / len(pairs),
                        "d3": m3, "h3": h3, "d2": m2, "h2": h2,
                        "net": sum(a[2] - b[2] for a, b in pairs) / len(pairs),
                        "empty": sum(a[3] == 0 for a, b in pairs), "base_empty": sum(b[3] == 0 for a, b in pairs)})
    return base, out


rows_mix = {}


def settled(plan, lines):
    overall = [x for x in lines if x["mix"] == "ALL"]
    if len(overall) < len(plan["challengers"]) - 1:
        return False, "not every challenger has pairs yet"
    least = min(x["n"] for x in overall)
    if least >= FULL:
        return True, f"{least} paired games each"
    if least >= EARLY and all(abs(x["d3"]) > x["h3"] or x["h3"] < TIGHT for x in overall):
        return True, f"{least} paired games each, every range decided"
    end = plan.get("end")
    if end and dt.datetime.now(dt.timezone.utc) > dt.datetime.fromisoformat(end):
        return True, "end time passed"
    return False, f"{least} paired games each so far"


def report(plan, base, lines, reason):
    p = lambda x: f"{100 * x:+.1f}"
    out = [f"# Field plan {plan['version']}: result", "",
           f"Written by tools/autopilot.py at {dt.datetime.now():%d %b %H:%M} ({reason}). Base: {base}."
           + (f" Network delay model: {plan['latency']}." if plan.get("latency") else ""), "",
           "| Challenger | Mix | Games | Top 3 | Base top 3 | Top-3 difference (95% range) | Top-2 difference | Net worth per round | Empty rounds |",
           "|---|---|---|---|---|---|---|---|---|"]
    for x in lines:
        out.append(f"| {x['challenger']} | {x['mix']} | {x['n']} | {100 * x['top3']:.1f}% | {100 * x['base_top3']:.1f}% "
                   f"| {p(x['d3'])} [{p(x['d3'] - x['h3'])}, {p(x['d3'] + x['h3'])}] "
                   f"| {p(x['d2'])} [{p(x['d2'] - x['h2'])}, {p(x['d2'] + x['h2'])}] "
                   f"| {x['net'] / 1e3:+,.0f}k | {x['empty']} vs {x['base_empty']} |")
    path = os.path.join(REPO, f"docs/reviews/field-plan-{plan['version']}.md")
    with open(path, "w") as f:
        f.write("\n".join(out) + "\n")
    return path


def log_overnight(text):
    path = os.path.join(REPO, "docs/OVERNIGHT.md")
    with open(path) as f:
        s = f.read().rstrip("\n")
    with open(path, "w") as f:
        f.write(s + f"\n- {dt.datetime.now():%H:%M} autopilot: {text}\n")


def commit(paths, message):
    for attempt in range(6):
        if os.path.exists(os.path.join(REPO, ".git/index.lock")):
            time.sleep(10)
            continue
        try:
            git("add", "-A", "--", *paths)
            git("commit", "-q", "-m", message + "\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>")
            git("pull", "-q", "--rebase", "--autostash")
            git("push", "-q")
            return True
        except RuntimeError as err:
            say(f"commit try {attempt + 1}: {err}")
            time.sleep(15)
    return False


def main():
    os.makedirs(os.path.join(REPO, "logs"), exist_ok=True)
    lock = open(os.path.join(REPO, "logs/autopilot.lock"), "w")
    try:
        fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        return 0
    git("pull", "-q", "--rebase", "--autostash", check=False)
    with open(PLAN) as f:
        plan = json.load(f)
    state = json.load(open(STATE)) if os.path.exists(STATE) else {}
    rows, fresh = rows_for(plan["version"])
    rows_mix.update({r["id"]: r["mix"] for r in rows})
    base, lines = table(plan, rows)
    done, reason = settled(plan, lines)
    if len(sys.argv) > 1 and sys.argv[1] == "status":
        for x in lines:
            if x["mix"] == "ALL":
                print(f"{x['challenger']:32} n={x['n']:5} d3 {100 * x['d3']:+5.1f} ±{100 * x['h3']:.1f}  "
                      f"net {x['net'] / 1e3:+.0f}k  empty {x['empty']} vs {x['base_empty']}")
        print("plan", plan["version"], "settled" if done else "running", "-", reason)
        return 0
    now = time.time()
    active = sum(1 for t in fresh.values() if now - t < 20 * 60)
    say(f"plan {plan['version']}: {len(rows)} rows, {reason}; helpers pushing in the last 20 min: {active}")

    # Recovery: a plan we published that nobody plays.
    if (state.get("published") == plan["version"] and not rows and active
            and now - state.get("published_at", now) > STALL_MIN * 60 and state.get("previous")):
        os.makedirs(os.path.join(NEXT, "failed"), exist_ok=True)
        with open(os.path.join(NEXT, "failed", f"plan-{plan['version']}.json"), "w") as f:
            json.dump(plan, f, indent=2)
        with open(PLAN, "w") as f:
            json.dump(state["previous"], f, indent=2)
            f.write("\n")
        log_overnight(f"plan {plan['version']} gave no rows in {STALL_MIN} minutes; plan "
                      f"{state['previous']['version']} is back, the failed plan is in sim/field/next/failed/.")
        if commit(["sim/field/plan.json", "sim/field/next", "docs/OVERNIGHT.md"],
                  f"Autopilot: plan {plan['version']} gave no rows, back to plan {state['previous']['version']}"):
            state.update(published=None, reverted=plan["version"])
            json.dump(state, open(STATE, "w"))
            say("reverted")
        return 0

    if not done:
        return 0
    path = None
    if state.get("reported") != plan["version"]:
        path = report(plan, base, lines, reason)
        best = max((x for x in lines if x["mix"] == "ALL"), key=lambda x: x["d3"], default=None)
        summary = (f"plan {plan['version']} settled ({reason}); best {best['challenger']} "
                   f"{100 * best['d3']:+.1f} top-3 points [{100 * (best['d3'] - best['h3']):+.1f}, "
                   f"{100 * (best['d3'] + best['h3']):+.1f}] over {base}" if best else f"plan {plan['version']} settled")
        log_overnight(summary + f", table in docs/reviews/field-plan-{plan['version']}.md.")
    queue = sorted(f for f in glob.glob(os.path.join(NEXT, "*.json")))
    paths = ["docs/OVERNIGHT.md"] + ([os.path.relpath(path, REPO)] if path else [])
    message = f"Autopilot: plan {plan['version']} result"
    if queue:
        with open(queue[0]) as f:
            new = json.load(f)
        new["version"] = plan["version"] + 1
        new.setdefault("end", "2026-12-06T20:00:00+02:00")
        if new["end"] in ("END", None):
            new["end"] = "2026-12-06T20:00:00+02:00"
        with open(PLAN, "w") as f:
            json.dump(new, f, indent=2)
            f.write("\n")
        os.makedirs(os.path.join(NEXT, "done"), exist_ok=True)
        shutil.move(queue[0], os.path.join(NEXT, "done", f"plan-{new['version']}-" + os.path.basename(queue[0])))
        log_overnight(f"published plan {new['version']} from {os.path.basename(queue[0])}: "
                      + ", ".join(new["challengers"]) + ".")
        paths += ["sim/field/plan.json", "sim/field/next"]
        message += f", plan {new['version']} published"
    elif state.get("reported") == plan["version"]:
        return 0
    if commit(paths, message):
        state["reported"] = plan["version"]
        if queue:
            state.update(published=plan["version"] + 1, published_at=time.time(), previous=plan)
        json.dump(state, open(STATE, "w"))
        say(message)
    return 0


if __name__ == "__main__":
    sys.exit(main())
