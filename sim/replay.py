"""Replay JSONL probes. Run with python -m sim.replay [file ...]."""
from collections import Counter
import argparse
import json
from pathlib import Path

# Support both module and direct script invocation.
if __package__ in (None, ""):
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    __package__ = "sim"

from .engine import DEFAULTS, Engine


class Checks:
    def __init__(self):
        self.errors = []
        self.count = 0

    def equal(self, where, expected, actual):
        if isinstance(expected, dict) and isinstance(actual, dict):
            for k in sorted(expected.keys() | actual.keys()):
                if k not in actual or k not in expected:
                    self.errors.append(f"{where}.{k}: missing or extra field")
                else:
                    self.equal(f"{where}.{k}", expected[k], actual[k])
        elif isinstance(expected, list) and isinstance(actual, list):
            if len(expected) != len(actual):
                self.errors.append(f"{where}: lengths {len(expected)} vs {len(actual)}")
            for i, (x, y) in enumerate(zip(expected, actual)):
                self.equal(f"{where}[{i}]", x, y)
        else:
            self.count += 1
            if expected != actual:
                self.errors.append(f"{where}: expected {expected!r}, got {actual!r}")


def read(e, t, path):
    if path == "/teams/me":
        return dict(teamName=e.names[t], displayName=e.names[t], balance=e.balance[t])
    if path == "/game/state":
        return e.state(t)
    if path == "/leaderboard":
        return [{k: v for k, v in row.items() if v is not None} for row in e.leaderboard()]
    if path == "/suppliers":
        return e.supplier_view()
    if path.startswith("/stores/"):
        return e.detail(e.si[int(path.split("/")[2])], t)
    raise ValueError(f"Unknown read {path}")


def recorded_map(rows, name):
    zones = next(r["d"]["zones"] for r in rows if r.get("ev") == "zone-stats")
    capacities = {r["d"]["storeName"]: r["d"]["shelfCapacity"] for r in rows if r.get("ev") == "auction"}
    stores = {s["storeId"]: dict(id=s["storeId"], name=s["storeName"], shelfCapacity=capacities[s["storeName"]])
              for z in zones for s in z["stores"]}
    suppliers = next(r["res"] for r in rows if r.get("path") == "/suppliers")
    return dict(name=name, stores=list(stores.values()),
                zones=[dict(id=z["zoneId"], name=z["zoneName"], population=z["population"],
                            stores=[s["storeName"] for s in z["stores"]]) for z in zones],
                suppliers=[{k: p[k] for k in ("id", "name", "productCategory", "qualityTier", "pricePerUnit", "capacityPerTick")}
                           for p in suppliers])


def replay(path):
    rows = [json.loads(line) for line in Path(path).read_text().splitlines()]
    result = next(r["res"][1] for r in rows if r.get("step") == "results")
    g = result["game"]
    settings = {k: g[k] for k in DEFAULTS if k in g}
    teams = g["participatingTeams"]
    settings.update(name=g["gameName"], participatingTeamIds=[t["teamId"] for t in teams])
    check, timing = Checks(), []
    published = next(i for i, r in enumerate(rows) if r.get("step") == "publish")
    # Initial stream snapshots precede this game's publication (sometimes from an older game).
    rows = rows[published:]
    e = Engine(recorded_map(rows, g["mapName"]), settings, [t["name"] for t in teams])
    ids = [cid for r in rows if r.get("ev") == "contracts" for cid in
           ([c["contractId"] for c in r["d"]["contracts"]] + r["d"].get("expired", []) + r["d"].get("cancelled", []))]
    e.next_contract = min(ids, default=1)
    events = []
    opened = set()
    streams = Counter()
    seen_terminal = [[0, 0] for _ in teams]
    for i, r in enumerate(rows):
        ms = r["t"] * 1000
        if r.get("ev") == "auction":
            d = r["d"]
            rid = d["roundId"]
            if rid not in opened:
                events.append((d["endsAtEpochMs"] - g["auctionRoundDurationSeconds"] * 1000, -1, "open", d))
                opened.add(rid)
        # Tickless private feeds have independent delivery times. Pair the Nth
        # market/contract tick frame on each connection with the Nth global tick.
        if r.get("ev") in ("zone-stats", "market", "contracts") and not r["d"].get("cancelled"):
            key = (r["team"], r["ev"])
            streams[key] += 1
            r["frame"] = streams[key]
        if r.get("ev") == "contracts" and r["d"].get("cancelled"):
            # A cancellation response can arrive after its after-commit SSE notification.
            delivery = next((a["t"] for a in rows if a.get("method") == "DELETE"
                             and int(a["path"].split("/")[-1]) in r["d"]["cancelled"]), None)
            if delivery is not None:
                ms = max(ms, delivery * 1000 + .01)
        events.append((ms, i, "record", r))
    closed_ids = {r["d"]["roundId"] for r in rows if r.get("ev") == "auction" and r["d"]["status"] == "CLOSED"}
    for at, index, kind, d in list(events):
        if kind == "open" and d["roundId"] not in closed_ids:
            events.append((d["endsAtEpochMs"], index, "missing_close", d))
    bid_intervals = {}
    snapshots = {}
    observed_stock = {}
    for ms, _, kind, r in sorted(events, key=lambda x: x[:2]):
        if kind == "missing_close":
            e.close_round(r["roundId"])
            continue
        if kind == "open":
            e.open_round(r["roundId"], e.by_name[r["storeName"]], r["endsAtEpochMs"])
            continue
        ev, step = r.get("ev"), r.get("step")
        t = e.names.index(r["team"]) if r.get("team") in e.names else 0
        tag = f"tick {e.tick} {r.get('team', '')} {ev or r.get('path',step)}"
        if step == "start-auction":
            e.start_auction()
        elif ev == "auction":
            d = r["d"]
            rid = d["roundId"]
            actual = e.close_round(rid) if d["status"] == "CLOSED" else e.auction_event(rid)
            check.equal(tag + f" round {rid}", d, actual)
            if d["status"] == "CLOSED" and rid == max(opened):
                e.start_play()
        elif ev == "tick":
            e.step()
            check.equal(tag, r["d"], dict(tick=e.tick, phase=e.phase, leaderboard=e.leaderboard()))
            snapshots[e.tick] = {"zone-stats": e.zone_stats()}
            for team in range(len(teams)):
                snapshots[e.tick][team, "market"] = e.market(team)
                snapshots[e.tick][team, "contracts"] = e.contract_event(team, *seen_terminal[team])
                seen_terminal[team] = [len(e.expired[team]), len(e.cancelled[team])]
                snapshots[e.tick][team, "sold"] = {e.stores[s]["id"]: (e.delivered[s], e.sold[s]) for s in e.owned[team]}
        elif ev in ("zone-stats", "market", "contracts"):
            if "frame" in r:
                # Compare after parsing: one stream can precede Alpha's tick on the wire.
                continue
            actual = e.contract_event(t, *seen_terminal[t])
            check.equal(tag, r["d"], actual)
            seen_terminal[t] = [len(e.expired[t]), len(e.cancelled[t])]
        elif r["kind"] == "action":
            if r["method"] == "GET":
                check.equal(tag, r["status"], 200)
                check.equal(tag, r["res"], read(e, t, r["path"]))
                continue
            status, body = e.action(t, r["method"], r["path"], r["body"], round(ms))
            expected = r["res"]
            if r["path"] == "/auction/bid" and "ms" in r:
                # The log records client completion and elapsed time, not admission time.
                interval = (ms - r["ms"] - .5, ms + .5)
                previous = bid_intervals.get(t)
                if status != 429:
                    bid_intervals[t] = interval
                rid = r["body"]["roundId"]
                deadline = e.rounds.get(rid, (None, float("inf")))[1]
                codes = {(expected or {}).get("code"), (body or {}).get("code")}
                if status != r["status"] and codes == {"INSUFFICIENT_FUNDS", "ROUND_EXPIRED"} and interval[0] <= deadline <= interval[1]:
                    timing.append(f"{tag} round {rid}: {codes}, deadline inside measured request interval")
                    continue
                if status == r["status"] == 429 and expected.get("code") == (body or {}).get("code") == "BID_RATE_LIMITED":
                    if body["retryAfterMs"] != expected["retryAfterMs"] and previous is not None:
                        cooldown = e.cfg["auctionBidCooldownMs"]
                        if not (cooldown + previous[0] - interval[1] - 1 <= expected["retryAfterMs"]
                                <= cooldown + previous[1] - interval[0] + 1):
                            check.errors.append(tag + ": logged cooldown outside possible server admission interval")
                        timing.append(f"{tag} round {rid}: retryAfterMs {expected['retryAfterMs']} vs {body['retryAfterMs']}")
                    body = dict(body, retryAfterMs=expected["retryAfterMs"])
            check.equal(tag + " HTTP", r["status"], status)
            check.equal(tag + " body", expected, body)
    prior_live = {}
    for r in rows:
        if r.get("ev") == "contracts":
            t = e.names.index(r["team"])
            tick = r.get("frame")
            if tick is None:
                tick = max((k for k, team in prior_live if team == t), default=0)
            prior_live[tick, t] = r["d"]["contracts"]
    for r in rows:
        if "frame" not in r:
            continue
        tick, ev = r["frame"], r["ev"]
        t = e.names.index(r["team"])
        tag = f"tick {tick} {r['team']} {ev}"
        actual = snapshots.get(tick, {}).get(ev if ev == "zone-stats" else (t, ev))
        check.equal(tag, r["d"], actual)
        if ev == "market" and actual is not None:
            for store in r["d"]["stores"]:
                sid, stock = store["storeId"], store["usedShelfSpace"]
                delivered, sold = snapshots[tick][t, "sold"][sid]
                # Reconstruct accepted deliveries from the *logged* previous live contracts
                # and shelf space, independently of the engine's delivery count.
                previous = observed_stock.get(sid, 0)
                active = prior_live.get((tick - 1, t), []) if tick > 1 else []
                quantity = sum(c["quantityPerTick"] for c in active if c["storeId"] == sid and c["status"] == "ACTIVE")
                supply = min(store["shelfCapacity"] - previous, quantity)
                check.equal(tag + f" store {sid} deliveries", supply, delivered)
                check.equal(tag + f" store {sid} units sold", previous + supply - stock, sold)
                observed_stock[sid] = stock
    check.equal("completed ticks", g["playingTicks"], e.tick)
    for t in e.names:
        for ev in ("market", "contracts"):
            check.equal(f"{t} {ev} frame count", e.tick, streams[t, ev])
    check.equal("zone frame count", e.tick, sum(n for (_, ev), n in streams.items() if ev == "zone-stats"))
    for key, actual in e.results().items():
        check.equal("results." + key, result[key], actual)
    return check, timing, e.tick


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="*", type=Path)
    failures = 0
    paths = parser.parse_args().paths or sorted((Path(__file__).resolve().parents[1] / "data/probe-logs").glob("run*.jsonl"))
    if not paths:
        parser.error("No replay files found")
    for path in paths:
        check, timing, ticks = replay(path)
        print(f"{path.name}: {ticks} ticks, {check.count} fields, {len(check.errors)} mismatches, {len(timing)} timing ambiguities")
        for msg in check.errors + timing:
            print(" ", msg)
        failures += len(check.errors)
    raise SystemExit(bool(failures))


if __name__ == "__main__":
    main()
