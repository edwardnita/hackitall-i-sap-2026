"""Practice arena: the organisers' game server running on our server, for live bot-vs-bot cups.

    python3 tools/arena.py status                      # phase, seats, who is connected
    python3 tools/arena.py name "Team Alpha" "Proven 2" # display name on the boards (lobby only)
    python3 tools/arena.py house add proven_2          # one of our bots takes a free seat here
    python3 tools/arena.py house add team_x --policy sim.policies.team_x:Policy
    python3 tools/arena.py house list | house stop NAME | house stop all
    python3 tools/arena.py cup --rounds 3 --tick-ms 1000 --ticks 300 --lot-s 5 [--map varied] [--all]

The server is the unit `spice-arena` (data/arena, port 4700, tailnet https :10020). The admin secret
lives in data/arena/admin.env (git-ignored) and is never printed. Seats are the kit's demo teams;
their keys are public in the kit README. A cup plays N games under one competition label, so the
kit's competition leaderboard sums net worth across rounds, as on Sunday.
"""
import argparse, json, os, re, subprocess, sys, time
from datetime import datetime
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
ARENA = ROOT / "data" / "arena"
URL = "http://127.0.0.1:4700"
SPECTATOR = "spectator00000000000000000000000"
sys.path.insert(0, str(ROOT))


def secret():
    text = (ARENA / "admin.env").read_text()
    return re.search(r"^ADMIN_SECRET=(.+)$", text, re.M).group(1).strip()


def call(method, path, body=None, key=None, raw=None, ctype=None):
    headers = {"X-Api-Key": key} if key else {"X-Admin-Secret": secret()}
    data = raw if raw is not None else (json.dumps(body).encode() if body is not None else None)
    if data is not None:
        headers["Content-Type"] = ctype or "application/json"
    try:
        with urlopen(Request(URL + path, data, headers, method=method), timeout=15) as r:
            text = r.read()
            return json.loads(text) if text else None
    except HTTPError as e:
        raise SystemExit(f"{method} {path}: HTTP {e.code} {e.read()[:300].decode(errors='replace')}")


EXTRA_KEYS = ARENA / "extra-teams.json"   # git-ignored, mode 600; keys are never printed


def demo_keys():
    from tools.localkit import team_keys
    keys = team_keys()
    if EXTRA_KEYS.exists():
        keys.update(json.loads(EXTRA_KEYS.read_text()))
    return keys


def seats(args):
    """Register extra houses until the arena has args.count player seats (20 on Sunday)."""
    lobby = call("GET", "/admin/lobby")["teams"]
    players = [t["name"] for t in lobby if t["name"] != "Spectator"]
    known = demo_keys()
    missing = [t for t in players if t not in known]
    if missing:
        raise SystemExit(f"seats without a saved key: {', '.join(missing)}")
    names, n = [], len(players)
    while n + len(names) < args.count:
        name = f"House {n + len(names) + 1:02}"
        if name not in players:
            names.append(name)
    if not names:
        print(f"{n} seats already")
        return
    created = call("POST", "/admin/teams/named-bulk", {"names": names})
    extra = json.loads(EXTRA_KEYS.read_text()) if EXTRA_KEYS.exists() else {}
    extra.update({c["name"]: c["apiKey"] for c in created})
    EXTRA_KEYS.touch(mode=0o600)
    EXTRA_KEYS.write_text(json.dumps(extra))
    print(f"added {len(created)} seats: {', '.join(c['name'] for c in created)}; now {n + len(created)}")


def houses():
    """{house name: team name} for running house bots."""
    out = {}
    for f in (ARENA / "house").glob("*/seat.json"):
        seat = json.loads(f.read_text())
        unit = f"spice-house-{f.parent.name}"
        if subprocess.run(["systemctl", "--user", "is-active", "--quiet", unit]).returncode == 0:
            out[f.parent.name] = seat["team"]
    return out


def status(_):
    st = call("GET", "/admin/status")
    lobby = call("GET", "/admin/lobby")
    taken = {v: k for k, v in houses().items()}
    print(f"phase {st['phase']}  tick {st.get('tick')}  stream connections {st.get('sseConnections')}")
    for t in lobby["teams"]:
        if t["name"] == "Spectator":
            continue
        who = f"house bot {taken[t['name']]}" if t["name"] in taken else ("connected" if t["connected"] else "free")
        print(f"  {t['name']:<13} {t['displayName']:<20} {who}")


def speed(args):
    st = call("GET", "/admin/status")
    gid = st.get("gameId")
    if gid is None:
        sys.exit("no game")
    r = call("POST", f"/admin/game/{gid}/tick-interval", {"tickIntervalMs": args.ms})
    print(f"game {gid} ({st.get('gameStatus')}): tick interval {r['tickIntervalMs']} ms")


def name(args):
    key = demo_keys()[args.team]
    call("PUT", "/teams/me", {"displayName": args.display}, key=key)
    print(f"{args.team} shows as {args.display}")


CODE = ARENA / "code"   # detached worktree at origin/main: house bots run teammates' latest pushed code


def refresh_code():
    """Bring the arena's own checkout to origin/main without touching the lab's working tree."""
    subprocess.run(["git", "fetch", "-q", "origin", "main"], cwd=ROOT, timeout=120, check=True)
    if not CODE.exists():
        subprocess.run(["git", "worktree", "add", "-q", "--detach", str(CODE), "origin/main"], cwd=ROOT, check=True)
    else:
        subprocess.run(["git", "checkout", "-q", "-f", "--detach", "origin/main"], cwd=CODE, check=True)


TEAMMATE_BOT = re.compile(r"team_(?!c\d+$|x\d+$)[a-z0-9_]{1,30}")


def sync(_args):
    """Seat every teammate bot on origin/main (new or changed) while no game is running."""
    from hashlib import sha256
    from sim.field.admit import static_check
    if call("GET", "/admin/status")["phase"] in ("AUCTION", "PLAYING"):
        print("a game is running; seating waits for the next sync")
        return
    refresh_code()
    for label in list(houses()):   # a teammate retired the bot from main: free its seat
        if TEAMMATE_BOT.fullmatch(label) and not (CODE / "sim/policies" / f"{label}.py").exists():
            subprocess.run(["systemctl", "--user", "stop", f"spice-house-{label}"])
            print(f"{label}: retired from main, seat freed")
    running = houses()
    for f in sorted((CODE / "sim/policies").glob("team_*.py")):
        label = f.stem
        if not TEAMMATE_BOT.fullmatch(label):
            continue
        text = f.read_text(encoding="utf-8-sig")
        digest = sha256(text.encode()).hexdigest()[:16]
        seat = ARENA / "house" / label / "seat.json"
        if label in running and seat.exists() and json.loads(seat.read_text()).get("source") == digest:
            continue
        reasons = static_check(text)
        if reasons:
            print(f"{label}: refused ({'; '.join(reasons)[:200]})")
            continue
        try:
            house(argparse.Namespace(action="add", name=label, policy=f"sim.policies.{label}:Policy", team=None,
                                     source=digest))
        except SystemExit as e:
            print(f"{label}: not seated ({e})")


def house(args):
    if args.action == "sync":
        return sync(args)
    if args.action == "list":
        for h, team in houses().items():
            print(f"{h:<20} {team}")
        return
    if args.action == "stop":
        names = list(houses()) if args.name == "all" else [args.name]
        for h in names:
            subprocess.run(["systemctl", "--user", "stop", f"spice-house-{h}"])
            print(f"stopped {h}")
        return
    label = args.name
    if not re.fullmatch(r"[a-z0-9_]{1,40}", label):
        raise SystemExit("house name: lowercase letters, digits, _")
    lobby = {t["name"]: t for t in call("GET", "/admin/lobby")["teams"]}
    busy = set(houses().values())
    prior = ARENA / "house" / label / "seat.json"
    if not args.team and prior.exists():   # a re-seat keeps its seat
        args.team = json.loads(prior.read_text())["team"]
    team = args.team or next((t for t in demo_keys() if t not in busy and not lobby.get(t, {}).get("connected")), None)
    if not team:
        raise SystemExit("no free seat")
    folder = ARENA / "house" / label
    (folder / "logs").mkdir(parents=True, exist_ok=True)
    plan = json.loads((ROOT / "sim/field/plan.json").read_text())["challengers"]
    if args.policy:
        policy = f'class = "{args.policy}"'
    elif label in plan and "fixed" in plan[label]:
        policy = f'class = "unused:Policy"\ngenes = "{folder / "plan.json"}#{label}"'
    elif label in plan:
        policy = f'class = "sim.atlas2.genome:GeneBot"\ngenes = "{folder / "plan.json"}#{label}"'
    else:
        raise SystemExit(f"{label} is not a plan challenger; pass --policy module:Class")
    (folder / "plan.json").write_text(json.dumps({"challengers": plan}))   # frozen at seat time
    (folder / "bot.toml").write_text(f"[policy]\n{policy}\n\n[play]\nsafety_net = false\ngames = 1000\n\n"
                                     f"[network]\ntimeout = 0.85\npoll_interval = 0.15\n\n"
                                     f'[logging]\ndirectory = "{folder / "logs"}"\nrotate_bytes = 33554432\n')
    (folder / "seat.json").write_text(json.dumps({"team": team, "source": getattr(args, "source", None)}))
    subprocess.run(["systemctl", "--user", "stop", f"spice-house-{label}"], stderr=subprocess.DEVNULL)
    subprocess.run(["systemctl", "--user", "reset-failed", f"spice-house-{label}"], stderr=subprocess.DEVNULL)
    subprocess.run(["systemd-run", "--user", "--quiet", "--unit", f"spice-house-{label}", "--nice=5",
                    f"--working-directory={CODE if CODE.exists() else ROOT}", "-p", "MemoryMax=300M",
                    f"--setenv=GAME_URL={URL}", f"--setenv=TEAM_API_KEY={demo_keys()[team]}",
                    f"--setenv=BOT_LOG_DIR={folder / 'logs'}",
                    "-p", f"StandardOutput=append:{folder / 'console.log'}",
                    "-p", f"StandardError=append:{folder / 'console.log'}",
                    sys.executable, "-m", "bot.supervisor", "--config", str(folder / "bot.toml")], check=True)
    if call("GET", "/admin/status")["phase"] == "LOBBY":
        try:
            call("PUT", "/teams/me", {"displayName": label.replace("_", " ").title()[:30]}, key=demo_keys()[team])
        except SystemExit as e:
            print(f"display name not set: {e}")
    print(f"{label} plays as {team}")


def upload_map(seed, seats):
    from io import BytesIO
    from sim.mapgen import generate, to_zip
    archive = BytesIO()
    to_zip(generate(seed, teams=seats, outposts_per_team=2), archive)  # Sunday: 40 outposts for 20 houses
    b = "spice-arena-map"
    body = (f'--{b}\r\nContent-Disposition: form-data; name="file"; filename="map.zip"\r\n'
            "Content-Type: application/zip\r\n\r\n").encode() + archive.getvalue() + f"\r\n--{b}--\r\n".encode()
    return call("POST", "/admin/map/upload", raw=body, ctype=f"multipart/form-data; boundary={b}")["mapId"]


def wait_phase(want, limit):
    end = time.time() + limit
    while time.time() < end:
        if call("GET", "/admin/status")["phase"] in want:
            return True
        time.sleep(2)
    return False


def cup(args):
    label = args.label or datetime.now().strftime("cup-%H%M")
    if call("GET", "/admin/status")["phase"] in ("AUCTION", "PLAYING"):
        raise SystemExit("a game is running; wait for it or cancel it in Game Management")
    lobby = call("GET", "/admin/lobby")["teams"]
    seats = [t for t in lobby if t["name"] != "Spectator" and (args.all or t["connected"])]
    if len(seats) < 2:
        raise SystemExit("fewer than 2 bots connected")
    print(f"{label}: {len(seats)} houses: " + ", ".join(t["displayName"] for t in seats), flush=True)
    default_map = call("GET", "/admin/maps")[0]["id"]
    totals = {}
    for rnd in range(1, args.rounds + 1):
        map_id = default_map if args.map == "default" else upload_map(int(time.time()) % 100000 + rnd, len(seats))
        game = call("POST", "/admin/game/init", dict(
            name=f"{label} round {rnd}", competitionLabel=label, tickIntervalMs=args.tick_ms,
            playingTicks=args.ticks, auctionRoundDurationSeconds=args.lot_s, startingBalance=args.balance,
            participatingTeamIds=[t["id"] for t in seats], mapId=map_id))["gameId"]
        call("POST", f"/admin/game/{game}/publish")
        for house_label, team in houses().items():  # names can only change in the lobby
            try:
                call("PUT", "/teams/me", {"displayName": house_label.replace("_", " ").title()[:30]}, key=demo_keys()[team])
            except SystemExit as e:
                print(f"display name for {house_label} not set: {e}", flush=True)
        time.sleep(args.lobby_s)
        call("POST", f"/admin/game/{game}/start-auction")
        print(f"round {rnd}: game {game} auction started", flush=True)
        if not wait_phase({"FINISHED", "LOBBY"}, 3600 + args.ticks * args.tick_ms / 1000):
            raise SystemExit("round did not finish in time")
        res = call("GET", f"/admin/game/{game}/results")
        for s in res["standings"]:
            totals[s["teamName"]] = totals.get(s["teamName"], 0) + s["finalScore"]
            print(f"  {s['rank']:>2}. {s['teamName']:<20} {s['finalScore']:>12,}  outposts {s['ownedStores']}", flush=True)
        time.sleep(args.gap_s)
    # The kit's competition classification showed every team as DNQ here, so sum the rounds ourselves.
    print("cup standings (net worth summed over rounds):", flush=True)
    for i, (team, score) in enumerate(sorted(totals.items(), key=lambda kv: -kv[1]), 1):
        print(f"  {i:>2}. {team:<20} {score:>12,}", flush=True)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("status").set_defaults(fn=status)
    st = sub.add_parser("seats"); st.add_argument("count", type=int); st.set_defaults(fn=seats)
    n = sub.add_parser("name"); n.add_argument("team"); n.add_argument("display"); n.set_defaults(fn=name)
    h = sub.add_parser("house"); h.add_argument("action", choices=["add", "stop", "list", "sync"])
    h.add_argument("name", nargs="?", default="all"); h.add_argument("--policy"); h.add_argument("--team")
    h.set_defaults(fn=house)
    sp = sub.add_parser("speed"); sp.add_argument("ms", type=int); sp.set_defaults(fn=speed)
    c = sub.add_parser("cup"); c.set_defaults(fn=cup)
    c.add_argument("--rounds", type=int, default=3); c.add_argument("--tick-ms", type=int, default=1000)
    c.add_argument("--ticks", type=int, default=300); c.add_argument("--lot-s", type=int, default=5); c.add_argument("--balance", type=int, default=100000)
    c.add_argument("--map", choices=["default", "varied"], default="default")
    c.add_argument("--all", action="store_true", help="seat every demo team, not only connected ones")
    c.add_argument("--label"); c.add_argument("--lobby-s", type=int, default=5); c.add_argument("--gap-s", type=int, default=15)
    args = p.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
