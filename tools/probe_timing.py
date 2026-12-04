"""Timing probe on the local server: when exactly does PLAYING open, when do ticks fire,
how early is a contract accepted, and what do the request limits do under load.
Usage: python3 tools/probe_timing.py <port> <out.jsonl> [tickMs] [roundSeconds]"""
import json, sys, threading, time
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from localkit import Conn, admin_secret, sse, team_keys

PORT = int(sys.argv[1]); OUT = sys.argv[2]
TICK_MS = int(sys.argv[3]) if len(sys.argv) > 3 else 2000
ROUND_S = int(sys.argv[4]) if len(sys.argv) > 4 else 2
ADMIN = {"X-Admin-Secret": admin_secret()}
KEYS = dict(list(team_keys().items())[:3])
A, B, G = list(KEYS)
conn = Conn("127.0.0.1", PORT)
lock = threading.Lock(); logf = open(OUT, "w")


def log(kind, **kw):
    with lock:
        logf.write(json.dumps({"t": round(time.time(), 4), "kind": kind, **kw}) + "\n"); logf.flush()


def team(name, method, path, body=None, note="", quiet=False):
    sent = time.time()
    st, res, ms, hd = conn.call(method, path, {"X-Api-Key": KEYS[name]}, body)
    if not quiet:
        log("action", team=name, method=method, path=path, body=body, status=st, res=res, ms=round(ms, 2), sent=round(sent, 4), note=note)
    return st, res, ms, hd, sent


S = {"phase": "LOBBY", "tick": 0, "auction": None, "closed": set(), "opens": {}, "ticks": [], "contracts": {}}
ev_flag = threading.Event()


def on_event(name):
    def h(ev, d, now):
        if ev == "contracts":
            S["contracts"][name] = d
            log("sse", team=name, ev=ev, d=d)
        if name != A:
            return
        if ev == "auction":
            if d["status"] == "CLOSED": S["closed"].add(d["roundId"])
            elif d["roundId"] not in S["opens"]:
                S["opens"][d["roundId"]] = (now, d["endsAtEpochMs"])
            S["auction"] = d
            log("sse", team=name, ev=ev, recv=round(now, 4), d={k: d.get(k) for k in ("roundId", "status", "storeName", "endsAtEpochMs", "highBid", "leader")})
        elif ev == "tick":
            S["phase"] = d["phase"]; S["tick"] = d["tick"]; S["ticks"].append((d["tick"], now))
            log("sse", team=name, ev=ev, recv=round(now, 4), tick=d["tick"], phase=d["phase"])
        elif ev in ("market", "zone-stats"):
            pass
        ev_flag.set()
    return h


for n in KEYS:
    threading.Thread(target=sse, args=("127.0.0.1", PORT, KEYS[n], on_event(n)), daemon=True).start()
time.sleep(1)
conn.call("POST", "/admin/reset", ADMIN)
st, g, _, _ = conn.call("POST", "/admin/game/init", ADMIN, {"name": "timing", "tickIntervalMs": TICK_MS, "playingTicks": 12,
    "auctionRoundDurationSeconds": ROUND_S, "startingBalance": 100000, "participatingTeamIds": [1, 2, 3], "mapId": None,
    "maxContractDurationFraction": 0.5})
gid = g["gameId"]
S["tick"] = 0; S["ticks"].clear(); S["phase"] = "LOBBY"   # forget the snapshot of an earlier game
conn.call("POST", f"/admin/game/{gid}/publish", ADMIN)
for n in KEYS: team(n, "GET", "/teams/me", quiet=True)
t_call = time.time()
st, _, ms, _ = conn.call("POST", f"/admin/game/{gid}/start-auction", ADMIN)
log("info", start_auction_sent=round(t_call, 4), returned=round(t_call + ms / 1000, 4))
st, gs, *_ = team(A, "GET", "/game/state", quiet=True)
name2id = {s["name"]: s["id"] for s in gs["stores"]}
n_rounds = len(name2id)
st, sups, *_ = team(A, "GET", "/suppliers", quiet=True)
cheap = min(sups, key=lambda s: s["pricePerUnit"])
log("info", rounds=n_rounds, cheapest=cheap)

# ---- auction: A, B, G each take one of the first three stores; the last round is left without bids
owned = {}; seen = set()
while len(seen) < n_rounds:
    ev_flag.wait(1); ev_flag.clear()
    a = S["auction"]
    if not a or a["status"] != "OPEN" or a["roundId"] in seen: continue
    seen.add(a["roundId"])
    who = next((n for n in KEYS if n not in owned), None)
    if who and len(seen) < n_rounds:
        time.sleep(0.05)
        st, *_ = team(who, "POST", "/auction/bid", {"roundId": a["roundId"], "amount": 1000}, note="bid " + a["storeName"])
        if st == 200: owned[who] = name2id[a["storeName"]]
last = S["auction"]; ends = last["endsAtEpochMs"] / 1000
log("info", owned=owned, last_round=last["roundId"], last_ends=ends)
for n in owned:  # shield during the auction
    team(n, "PUT", f"/stores/{owned[n]}/pricing", {"productCategory": "PRODUCE", "qualityTier": "STANDARD", "price": 500}, quiet=True)

# ---- the race into PLAYING
first_ok = {}
def spam(name, start_at, gap):
    """Send the first contract repeatedly from start_at until one is accepted."""
    body = {"supplierId": cheap["id"], "storeId": owned[name], "quantityPerTick": 50, "offeredPrice": cheap["pricePerUnit"], "durationTicks": 6}
    time.sleep(max(0, start_at - time.time())); n = 0
    while time.time() < ends + 3:
        st, res, ms, hd, sent = team(name, "POST", "/contracts", body, quiet=True); n += 1
        if st == 200:
            first_ok[name] = sent
            log("race", team=name, how="spam", attempts=n, sent=round(sent, 4), ms=round(ms, 2), after_deadline_ms=round((sent - ends) * 1000, 2)); return
        if st == 429:
            log("race", team=name, how="spam", attempt=n, status=429, res=res, retry=hd.get("Retry-After"), budget=hd.get("X-Limit-Budget"))
        time.sleep(gap)
def poll(name):
    """Poll /game/state every 10 ms, then send the contract."""
    body = {"supplierId": cheap["id"], "storeId": owned[name], "quantityPerTick": 50, "offeredPrice": cheap["pricePerUnit"], "durationTicks": 6}
    time.sleep(max(0, ends - 0.05 - time.time()))
    while time.time() < ends + 3:
        st, res, *_ = team(name, "GET", "/game/state", quiet=True)
        if st == 200 and res["phase"] == "PLAYING":
            st, res, ms, hd, sent = team(name, "POST", "/contracts", body, quiet=True)
            first_ok[name] = sent
            log("race", team=name, how="poll", status=st, sent=round(sent, 4), ms=round(ms, 2), after_deadline_ms=round((sent - ends) * 1000, 2)); return
        time.sleep(0.01)
# prediction, made before the event: PLAYING opens at the first auction poll after the last deadline,
# the first tick fires on the tick grid that started with the schedulers
POLL = 0.25
ops = [e / 1000 - ROUND_S for _, (_, e) in sorted(S["opens"].items())]
g0 = ops[1] - POLL * int((ops[1] - ops[0]) / POLL)          # scheduler start
gap = sorted(ops[i + 1] - (ops[i] + ROUND_S) for i in range(1, len(ops) - 1))[len(ops) // 2 - 1]  # deadline -> next open
play_pred = ends + gap
import math
tick_pred = g0 + math.ceil((play_pred - g0 - 0.005) / (TICK_MS / 1000)) * (TICK_MS / 1000)
log("predict", g0=round(g0, 4), gap_ms=round(gap * 1000, 1), playing_opens_after_deadline_ms=round((play_pred - ends) * 1000, 1),
    first_tick_after_deadline_ms=round((tick_pred - ends) * 1000, 1), window_ms=round((tick_pred - play_pred) * 1000, 1))
done_flag = threading.Event()
def spam3(name, k):
    """Three staggered connections, so one request is always waiting at the server when PLAYING opens."""
    body = {"supplierId": cheap["id"], "storeId": owned[name], "quantityPerTick": 50, "offeredPrice": cheap["pricePerUnit"], "durationTicks": 6}
    time.sleep(max(0, play_pred - 0.03 + k * 0.002 - time.time())); n = 0
    while time.time() < ends + 3 and not done_flag.is_set():
        st, res, ms, hd, sent = team(name, "POST", "/contracts", body, quiet=True); n += 1
        if st == 200 and not done_flag.is_set():
            done_flag.set(); first_ok[name] = sent
            log("race", team=name, how="spam3", conn=k, attempts=n, sent=round(sent, 4), ms=round(ms, 2), after_deadline_ms=round((sent - ends) * 1000, 2),
                done_after_deadline_ms=round((sent - ends) * 1000 + ms, 2)); return
        if st == 429: log("race", team=name, how="spam3", status=429, res=res)
        time.sleep(0.002)
ths = [threading.Thread(target=spam3, args=(A, k)) for k in range(3)] + [threading.Thread(target=poll, args=(B,))]
for t in ths: t.start()
for t in ths: t.join()

# ---- the schedule: where do round openings and ticks sit relative to the first round's start?
opens = sorted(S["opens"].items())
t0 = opens[0][1][1] / 1000 - ROUND_S
log("schedule", t0=round(t0, 4), start_auction_sent=round(t_call, 4),
    open_offsets_ms=[round(((e / 1000 - ROUND_S) - t0) * 1000, 1) for _, (_, e) in opens],
    open_event_delay_ms=[round((r - (e / 1000 - ROUND_S)) * 1000, 1) for _, (r, e) in opens])
while S["tick"] < 3: ev_flag.wait(1); ev_flag.clear()
log("schedule", ticks=[(k, round(t, 4), round(((t - t0) * 1000) % TICK_MS, 1)) for k, t in S["ticks"] if k <= 3],
    playing_open_guess_ms_after_deadline={n: round((v - ends) * 1000, 1) for n, v in first_ok.items()},
    first_tick_after_deadline_ms=round((next(t for k, t in S["ticks"] if k == 1) - ends) * 1000, 1))

# ---- request limits under load (team G, price writes): 4 threads as fast as they go for 4 s
res429 = []; counts = {"ok": 0, "429": 0, "other": 0}; t_start = time.time(); first429 = [None]
def hammer():
    while time.time() - t_start < 4:
        st, res, ms, hd, sent = team(G, "PUT", f"/stores/{owned[G]}/pricing", {"productCategory": "PRODUCE", "qualityTier": "STANDARD", "price": 500}, quiet=True)
        with lock:
            if st == 200: counts["ok"] += 1
            elif st == 429:
                counts["429"] += 1
                if first429[0] is None:
                    first429[0] = (round(sent - t_start, 3), counts["ok"], res, hd.get("Retry-After"), hd.get("X-Limit-Budget"))
            else: counts["other"] += 1
hs = [threading.Thread(target=hammer) for _ in range(4)]
for h in hs: h.start()
for h in hs: h.join()
log("limits", phase="hammer 4s", counts=counts, first429=first429[0])
# does it recover, and how fast? one write every 100 ms for 3 s
rec = []
for i in range(30):
    st, res, ms, hd, sent = team(G, "PUT", f"/stores/{owned[G]}/pricing", {"productCategory": "PRODUCE", "qualityTier": "STANDARD", "price": 500}, quiet=True)
    rec.append(st); time.sleep(0.1)
log("limits", phase="recovery, 1 write per 100 ms", statuses=rec)
# reads while writes are throttled share which budget? 300 fast reads
rd = {"200": 0, "429": 0}
for i in range(300):
    st, *_ = team(G, "GET", "/teams/me", quiet=True); rd[str(st)] = rd.get(str(st), 0) + 1
log("limits", phase="300 fast reads", counts=rd)
while S["phase"] != "FINISHED": ev_flag.wait(1); ev_flag.clear()
for n in KEYS: log("contracts_final", team=n, d=S["contracts"].get(n))
log("done")
