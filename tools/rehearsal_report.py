#!/usr/bin/env python3
"""Private-cup rehearsal report: how real latency affects the live bot, and whether it adapts.

    python3 -I tools/rehearsal_report.py record     # spectator stream recorder on the server (zero latency)
    python3 -I tools/rehearsal_report.py report     # rewrite docs/REHEARSAL-PRIVATE.md from all private-* cups

`record` keeps the arena's spectator stream (auction OPEN/CLOSED frames and ticks) with the server's own
receive time in logs/rehearsal/stream.jsonl. The server re-broadcasts an auction frame only when the high
bid or leader changes (250 ms poll), so a new leader's bid landed at most ~250 ms before we saw it.

`report` reads cup results through tools/arena.py (admin secret stays inside that module, never printed),
the recorded stream, and the laptops' client traces from the trial/* branches (fetched and unpacked into
logs/rehearsal/trial/<branch>, treated as untrusted data). Nothing in the arena is changed.
"""
import argparse, io, json, re, statistics, subprocess, sys, tarfile, time
from datetime import datetime, timezone, timedelta
from pathlib import Path
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from tools import arena  # noqa: E402

OUT = ROOT / "logs" / "rehearsal"
STREAM = OUT / "stream.jsonl"
DOC = ROOT / "docs" / "REHEARSAL-PRIVATE.md"
EET = timezone(timedelta(hours=2))
# Where each seat's bot runs in this rehearsal (houses are filled in from `arena.py house list`).
REMOTE = {
    "Team Alpha": ("live (renew-rating)", "MacBook, home internet"),
    "Team Delta": ("live (renew-rating)", "laptop, venue Wi-Fi"),
    "Team Eta": ("steroizi", "laptop, venue Wi-Fi"),
    "Team Theta": ("grace_split", "laptop, venue Wi-Fi"),
}
# Laptop seat -> the bot folder its trace is written to (logs/trial/<bot>, config/trial/<bot>.toml).
TRACE_BOT = {"live": "Team Delta", "steroizi": "Team Eta", "grace_split": "Team Theta"}
TIMERS = (220, 480, 950, 1800)  # renew-rating's auction timers (ms before the lot ends)
SINCE = int(datetime(2026, 12, 6, 7, 0, tzinfo=timezone.utc).timestamp())  # 09:00 EET, rehearsal day
KEYLIKE = re.compile(r"[A-Za-z0-9_-]{24,}")


def mask(text):
    return KEYLIKE.sub("<masked>", str(text))


# ---------------------------------------------------------------- recorder

def record(args):
    OUT.mkdir(parents=True, exist_ok=True)
    while True:
        try:
            req = Request(arena.URL + "/stream", headers={"X-Api-Key": arena.SPECTATOR, "Accept": "text/event-stream"})
            with urlopen(req, timeout=30) as r, open(STREAM, "a", encoding="utf-8") as out:
                event, data = None, []
                for raw in r:
                    line = raw.decode("utf-8", "replace").rstrip("\r\n")
                    if line.startswith("event:"):
                        event = line[6:].strip()
                    elif line.startswith("data:"):
                        data.append(line[5:].lstrip())
                    elif not line:
                        if event in ("auction", "tick") and data:
                            try:
                                body = json.loads("\n".join(data))
                            except ValueError:
                                body = None
                            if body is not None:
                                out.write(json.dumps({"t": time.time_ns() // 1_000_000, "event": event, "data": body},
                                                     separators=(",", ":")) + "\n")
                                out.flush()
                        event, data = None, []
        except Exception as exc:  # reconnect; a finished game closes nothing, but restarts do
            print(f"{datetime.now(EET):%H:%M:%S} stream: {mask(exc)}", flush=True)
            time.sleep(2)


# ---------------------------------------------------------------- helpers

def ms(iso):
    if not iso:
        return None
    return int(datetime.fromisoformat(iso.replace("Z", "+00:00")).timestamp() * 1000)


def hhmm(t):
    return datetime.fromtimestamp(t / 1000, EET).strftime("%H:%M:%S") if t else "?"


def pct(values, q):
    values = sorted(v for v in values if v is not None)
    if not values:
        return None
    k = min(len(values) - 1, max(0, round(q / 100 * (len(values) - 1))))
    return values[k]


def fmt(v, unit=""):
    if v is None:
        return "–"
    if isinstance(v, float):
        v = round(v)
    return f"{v:,}{unit}"


def stats(values):
    vals = [v for v in values if v is not None]
    if not vals:
        return "–"
    return f"p50 {fmt(pct(vals, 50))} / p95 {fmt(pct(vals, 95))} / max {fmt(max(vals))} (n={len(vals)})"


def cups():
    games = arena.call("GET", "/admin/games")
    out = []
    for g in games:
        if str(g.get("gameName", "")).startswith(("private-", "strong-")):
            out.append(g)
    return sorted(out, key=lambda g: g["gameId"])


def stream_window(t0, t1):
    rows = []
    if not STREAM.exists():
        return rows
    with open(STREAM, encoding="utf-8") as f:
        for line in f:
            try:
                r = json.loads(line)
            except ValueError:
                continue
            if t0 <= r["t"] <= t1:
                rows.append(r)
    return rows


# ---------------------------------------------------------------- server-side auction view

def server_auction(rows, teams):
    """Per team from the zero-latency spectator stream: lots won, prices, how close to the end new leads landed."""
    lots, seen = {}, {}
    per = {t: dict(leads=[], won=0, paid=[], outbid=[], last_bid={}) for t in teams}
    for r in rows:
        if r["event"] != "auction":
            continue
        a = r["data"]
        rid = a["roundId"]
        lot = lots.setdefault(rid, dict(store=a["storeName"], ends=a["endsAtEpochMs"], leaders=[], closed=None))
        leader, bid = a.get("currentLeader"), a.get("currentHighBid")
        if a.get("status") == "CLOSED":
            lot["closed"] = (leader, bid, a.get("winOutcome"))
            continue
        if leader and seen.get(rid) != (leader, bid):
            seen[rid] = (leader, bid)
            lot["leaders"].append((r["t"], leader, bid))
            if leader in per:
                per[leader]["leads"].append(a["endsAtEpochMs"] - r["t"])
                per[leader]["last_bid"][rid] = bid
    for rid, lot in lots.items():
        if not lot["closed"]:
            continue
        winner, price, _ = lot["closed"]
        if winner in per:
            per[winner]["won"] += 1
            per[winner]["paid"].append(price)
        for t, p in per.items():
            if t != winner and rid in p["last_bid"]:
                p["outbid"].append((p["last_bid"][rid], price))
    return lots, per


# ---------------------------------------------------------------- laptop traces

def fetch_trials():
    subprocess.run(["git", "fetch", "-q", "origin", "+refs/heads/trial/*:refs/remotes/origin/trial/*"],
                   cwd=ROOT, capture_output=True, timeout=120)
    refs = subprocess.run(["git", "for-each-ref", "--format=%(refname:short) %(committerdate:unix)",
                           "refs/remotes/origin/trial/"], cwd=ROOT, capture_output=True, text=True).stdout.split("\n")
    out = {}
    for line in filter(None, refs):
        ref, when = line.split()
        if int(when) < SINCE:  # branches from earlier trial games
            continue
        name = ref.split("trial/", 1)[1]
        dest = OUT / "trial" / re.sub(r"[^A-Za-z0-9_.-]", "-", name)
        stamp = dest / ".commit"
        commit = subprocess.run(["git", "rev-parse", ref], cwd=ROOT, capture_output=True, text=True).stdout.strip()
        if not (stamp.exists() and stamp.read_text() == commit):
            blob = subprocess.run(["git", "show", f"{ref}:trial-logs.tar.gz"], cwd=ROOT, capture_output=True).stdout
            if blob:
                dest.mkdir(parents=True, exist_ok=True)
                with tarfile.open(fileobj=io.BytesIO(blob), mode="r:gz") as tar:
                    tar.extractall(dest, filter="data")
                stamp.write_text(commit)
        out[name] = (dest, int(when))
    return out


def trace_records(folder, t0, t1):
    for f in sorted(folder.glob("live-*.jsonl")):
        with open(f, encoding="utf-8", errors="replace") as fh:
            for line in fh:
                if '"timeMs"' not in line:
                    continue
                try:
                    r = json.loads(line)
                except ValueError:
                    continue
                t = r.get("timeMs")
                if isinstance(t, int) and t0 <= t <= t1:
                    yield r


def client_trace(folder, t0, t1, server_ticks):
    """RTTs, errors, stream lag, frames, bid leads and the reconstructed policy timer from one bot's trace."""
    reqs, rtt, bids, errors, lag, offsets, frames = {}, {"bid": [], "rest": []}, [], [], [], [], 0
    ends, status_codes, fallbacks, timeouts = {}, {}, 0, 0
    calib = []
    for r in trace_records(folder, t0, t1):
        kind = r.get("kind")
        if kind == "request":
            reqs[r.get("id")] = r
        elif kind == "response":
            q = reqs.pop(r.get("id"), None)
            path = r.get("path", "")
            if path == "/stream":
                if r.get("status") is None:
                    errors.append(f"{hhmm(r['timeMs'])} stream: {mask(r.get('error'))[:80]}")
                continue
            st = r.get("status")
            status_codes[st] = status_codes.get(st, 0) + 1
            if st is None:
                timeouts += 1
                errors.append(f"{hhmm(r['timeMs'])} {r.get('method')} {path}: {mask(r.get('error'))[:80]}")
            elif st >= 500 or st == 429:
                errors.append(f"{hhmm(r['timeMs'])} {r.get('method')} {path}: HTTP {st}")
            if path == "/auction/bid" and q is not None:
                body = q.get("body") or {}
                bids.append(dict(t=q["timeMs"], rid=body.get("roundId"), amount=body.get("amount"), status=st,
                                 rtt=r.get("rttMs"), code=(r.get("body") or {}).get("code") if isinstance(r.get("body"), dict) else None))
                rtt["bid"].append(r.get("rttMs"))
            else:
                rtt["rest"].append(r.get("rttMs"))
        elif kind == "stream":
            frames += 1
            body = r.get("body") or {}
            if r.get("event") == "auction" and isinstance(body, dict):
                ends[body.get("roundId")] = body.get("endsAtEpochMs")
            elif r.get("event") == "tick" and isinstance(body, dict):
                st = server_ticks.get((body.get("tick"), body.get("phase")))
                if st is not None:
                    lag.append((r["timeMs"], st))
        elif kind == "auction_calibration":
            calib.append((r["timeMs"], r.get("rttMs"), r.get("offsetMs")))
            if isinstance(r.get("offsetMs"), (int, float)):
                offsets.append(r["offsetMs"])
        elif kind == "error":
            errors.append(f"{hhmm(r['timeMs'])} {mask(r.get('location'))}: {mask(r.get('error'))[:80]}")
        elif kind == "rest_fallback":
            fallbacks += 1
    offset = statistics.median(offsets) if offsets else 0.0

    def off_at(t):  # the bot's latest clock estimate (server = client + offset) before t
        best = None
        for when, _, o in calib:
            if when > t:
                break
            if isinstance(o, (int, float)):
                best = o
        return offset if best is None else best
    # Tick receive lag: client clock + offset vs the server's own receive time (zero-latency spectator).
    lag = [t + off_at(t) - st for t, st in lag]
    # Replay renew-rating's timing filter (on_bid_result): EWMA of measured send->result time, 409 floored
    # at the time left + poll interval; the timer chosen is the first of TIMERS above response+4*jitter+35.
    resp, jit, timeline = 180.0, 55.0, []
    for b in sorted(bids, key=lambda b: b["t"]):
        end = ends.get(b["rid"])
        b["lead"] = None if end is None else end - (b["t"] + off_at(b["t"]))
        measured = b["rtt"]
        if measured is None:
            continue
        if b["status"] == 409 and b["lead"] is not None:
            measured = max(measured, b["lead"] + 250)
        jit += .25 * (abs(measured - resp) - jit)
        resp += .25 * (measured - resp)
        margin = resp + 4 * jit + 35
        timer = next((m for m in TIMERS if m >= margin), TIMERS[-1])
        timeline.append((b["t"], round(resp), round(jit), timer))
    return dict(rtt=rtt, bids=bids, errors=errors, lag=lag, frames=frames, codes=status_codes, offset=offset,
                timeouts=timeouts, fallbacks=fallbacks, timeline=timeline, calib=calib)


# ---------------------------------------------------------------- report

def seat_table():
    lobby = {t["name"]: t for t in arena.call("GET", "/admin/lobby")["teams"]}
    houses = {team: label for label, team in arena.houses().items()}
    return lobby, houses


def where(team, houses):
    if team in REMOTE:
        return REMOTE[team]
    if team in houses:
        return (houses[team], "server (house bot)")
    return ("?", "?")


def cup_section(g, houses, trials, verdict_rows):
    res = arena.call("GET", f"/admin/game/{g['gameId']}/results")
    st = arena.call("GET", f"/admin/game/{g['gameId']}/status")
    t0 = ms(st.get("createdAt")) or 0
    t1 = ms(st.get("finishedAt")) or int(time.time() * 1000)
    L = [f"## {g['gameName']} (game {g['gameId']}, {hhmm(t0)}–{hhmm(ms(st.get('finishedAt')))}, {st.get('status')})", ""]
    standings = res.get("standings") or []
    present = {s["teamName"] for s in standings}
    L += ["| # | Seat | Bot | Runs on | Net worth | Balance | Outposts |", "|---|---|---|---|---:|---:|---:|"]
    for s in standings:
        bot, place = where(s["teamName"], houses)
        L.append(f"| {s['rank']} | {s['teamName']} | {bot} | {place} | {s['finalScore']:,} | {s['balance']:,} | {s['ownedStores']} |")
    missing = [t for t in REMOTE if t not in present]
    if missing:
        L.append(f"\nNot seated (not connected when the cup started): {', '.join(missing)}.")
    rows = stream_window(t0, t1)
    server_ticks = {}
    for r in rows:
        if r["event"] == "tick":
            server_ticks.setdefault((r["data"].get("tick"), r["data"].get("phase")), r["t"])
    lots, per = server_auction(rows, present)
    L += ["", "### Server-side auction (spectator stream on the server)", ""]
    if not lots:
        L.append("No stream recorded for this cup.")
    else:
        L.append(f"{len(lots)} lots. Lead = ms before the lot end at which the team's new high bid showed in the "
                 "server's 250 ms broadcast (a bid that is outbid inside one poll never shows).")
        L += ["", "| Seat | Runs on | Lots won | Paid p50 | New leads seen | Lead p50 / min | Lost lots: own last bid vs price |",
              "|---|---|---:|---:|---:|---|---|"]
        focus = [t for t in ("Team Alpha", "Team Delta", "Team Eta", "Team Theta") if t in present]
        others = sorted(present - set(focus), key=lambda t: -len(per[t]["paid"]))
        for t in focus + others:
            p = per[t]
            lost = "; ".join(f"{a:,}→{b:,}" for a, b in p["outbid"][:4]) + (" …" if len(p["outbid"]) > 4 else "")
            L.append(f"| {t} | {where(t, houses)[1]} | {p['won']} | {fmt(pct(p['paid'], 50))} | {len(p['leads'])} | "
                     f"{fmt(pct(p['leads'], 50))} / {fmt(min(p['leads']) if p['leads'] else None)} | {lost or '–'} |")
    # Client traces from the laptops.
    L += ["", "### Laptop client traces (trial/* branches)", ""]
    found = False
    for branch, (folder, pushed) in sorted(trials.items()):
        for bot, seat in TRACE_BOT.items():
            d = folder / "trial" / bot
            if not d.is_dir():
                continue
            c = client_trace(d, t0, t1, server_ticks)
            if not c["frames"] and not c["bids"]:
                continue
            found = True
            bids = c["bids"]
            ok = sum(b["status"] == 200 for b in bids)
            late = [b for b in bids if b["status"] == 409]
            other = [b for b in bids if b["status"] not in (200, 409)]
            codes = {}
            for b in other:
                k = b["code"] or str(b["status"])
                codes[k] = codes.get(k, 0) + 1
            tl = c["timeline"]
            timers = sorted({x[3] for x in tl})
            L += [f"**{seat} — {bot} on `{branch}`** (last push {hhmm(pushed * 1000)}; clock offset {fmt(c['offset'])} ms)", "",
                  f"- REST round trip ms: {stats(c['rtt']['rest'])}; bid POST: {stats(c['rtt']['bid'])}",
                  f"- Stream frames {c['frames']:,}; tick lag behind the server ms: {stats(c['lag'])}; REST fallbacks {c['fallbacks']}",
                  f"- Bids {len(bids)}: accepted {ok}, late/rejected 409 {len(late)}, other {len(other)} "
                  f"({', '.join(f'{k} {v}' for k, v in sorted(codes.items())) or 'none'}); request timeouts {c['timeouts']}",
                  f"- Bid lead at send ms (lot end − send time): {stats([b['lead'] for b in bids])}",
                  f"- Policy timing (replayed from bid round trips): response {tl[0][1] if tl else 180}→{tl[-1][1] if tl else 180} ms, "
                  f"jitter {tl[0][2] if tl else 55}→{tl[-1][2] if tl else 55} ms, timer {', '.join(map(str, timers)) or '220 (no bids)'} ms"]
            if c["errors"]:
                L.append(f"- Errors ({len(c['errors'])}): " + "; ".join(c["errors"][:5]) + (" …" if len(c["errors"]) > 5 else ""))
            L.append("")
            verdict_rows.append((g["gameName"], seat, c))
    if not found:
        L.append("No laptop trace covers this cup yet (branches: " + (", ".join(sorted(trials)) or "none") + ").")
    return L, per, standings


def report(args):
    trials = fetch_trials()
    lobby, houses = seat_table()
    sections, summary, verdict_rows = [], [], []
    for g in cups():
        if g.get("status") not in ("FINISHED", "CANCELLED") and not args.include_running:
            continue
        lines, per, standings = cup_section(g, houses, trials, verdict_rows)
        sections += lines + [""]
        rank = {s["teamName"]: s for s in standings}
        summary.append((g["gameName"], rank, per))
    now = datetime.now(EET).strftime("%d %b %H:%M")
    head = ["# Private rehearsal cups, 6 Dec", "",
            f"Updated {now} EET by `python3 -I tools/rehearsal_report.py report`.", ""]
    head += ["VERDICT", ""]
    if summary:
        head += ["| Cup | Team Alpha (Mac, live) | Team Delta (Wi-Fi, live) | Team Eta (Wi-Fi) | Team Theta (Wi-Fi) | Seats |",
                 "|---|---|---|---|---|---:|"]
        for name, rank, per in summary:
            cells = []
            for t in ("Team Alpha", "Team Delta", "Team Eta", "Team Theta"):
                s = rank.get(t)
                cells.append(f"{s['rank']}. {s['finalScore']:,} ({per[t]['won']} lots)" if s else "not seated")
            head.append(f"| {name} | " + " | ".join(cells) + f" | {len(rank)} |")
    head += ["", "Seats: Team Alpha = live bot on the home MacBook (internet, Funnel); Team Delta = the same live policy "
             "on a venue laptop (Wi-Fi); Team Eta = steroizi and Team Theta = grace_split on venue laptops; every "
             "other seat is a house bot on the server itself (zero latency). Cups: 1 round, 300 ticks of 1000 ms, "
             "5 s lots. The Mac's own client trace is not in this repo, so its auction timing below is server-side only.", ""]
    text = "\n".join(head + sections)
    if args.verdict:
        text = text.replace("VERDICT", Path(args.verdict).read_text().strip())
    else:
        text = text.replace("VERDICT\n\n", "")
    DOC.write_text(text.rstrip() + "\n")
    print(f"wrote {DOC.relative_to(ROOT)}: {len(summary)} cups, traces from {', '.join(sorted(trials)) or 'no branch'}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("record").set_defaults(fn=record)
    r = sub.add_parser("report"); r.set_defaults(fn=report)
    r.add_argument("--verdict", help="file with the plain-language verdict lines for the top of the doc")
    r.add_argument("--include-running", action="store_true")
    args = p.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
