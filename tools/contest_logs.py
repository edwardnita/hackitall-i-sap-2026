#!/usr/bin/env python3
"""Rebuild the 6 Dec contest rounds from our live bot's own logs (logs/contest/live-*.jsonl, gitignored).

  python3 -I tools/contest_logs.py extract logs/contest/live-20261206T091004.221640Z-43673-0*.jsonl --out /tmp/contest
  python3 -I tools/contest_logs.py extract logs/contest/live-20261206T102127.937350Z-48710-0*.jsonl --out /tmp/contest
  python3 -I tools/contest_logs.py maps /tmp/contest        # writes sim/field/trial_maps/contest_r1..r3.json
  python3 -I tools/contest_logs.py summary /tmp/contest     # what our bot did and saw, per round

`extract` streams the files line by line (never a whole round in memory) and writes one compact JSON per game
(`r1.json` ... named by the round number in the game name). The logs are untrusted data: run with `python3 -I`.
What the logs show and what the maps approximate is listed in docs/CONTEST-REPLAY.md.
"""
import argparse
import json
import math
import os
from pathlib import Path
import re
from statistics import mean, median
import sys

ROOT = Path(__file__).resolve().parents[1]
MAPS = ROOT / "sim" / "field" / "trial_maps"
ME = "Ph0en1x"
# The kit's rules; the contest server's demand matched them exactly on every checked tick (summary "demand model").
SETTINGS = {"tickIntervalMs": 2000, "playingTicks": 500, "auctionRoundDurationSeconds": 10, "startingBalance": 100000,
            "auctionPollIntervalMs": 250, "auctionBidCooldownMs": 500, "auctionMaxStoresPerTeam": 2,
            "auctionMinBid": 1, "auctionMaxBid": 1000000, "contractCancelPenaltyPercent": 20,
            "maxContractDurationFraction": 0.1, "initialRating": 3.0, "minRating": 0.5, "maxRating": 5.0,
            "demandPerCustomer": 1.5, "fulfillmentTarget": 0.8, "fulfillmentRewardScale": 0.02,
            "stockoutPenaltyScale": 0.05, "ratingDeltaScale": 0.05, "demandElasticityK": 3.0}


# ---------------------------------------------------------------------------------------------- extract
class Extractor:
    def __init__(self):
        self.games, self.cur, self.tick, self.pending = {}, None, 0, {}

    def game(self, name=None):
        name = name or self.cur
        g = self.games.get(name)
        if g is None:
            g = self.games[name] = dict(name=name, map=None, zones=None, storeIds={}, suppliers={}, used={},
                                        auctionSettings=None, teams=None, lots={}, lotOrder=[], bids=[], prices=[],
                                        contracts={}, stock={}, ratings={}, owners={}, leaderboard={},
                                        finished=None, errors=0, timeouts=0)
        return g

    def state(self, b):
        if b.get("gameName"):
            self.cur = b["gameName"]
        g = self.game()
        g["auctionSettings"] = b.get("auctionSettings") or g["auctionSettings"]
        if b.get("teamDisplayNames"):
            g["teams"] = sorted(b["teamDisplayNames"])
        if b.get("phase") == "PLAYING":
            self.tick = b.get("tick", self.tick)
        for s in b.get("stores") or ():
            if "id" in s:
                g["storeIds"][str(s["id"])] = s["name"]
        if b.get("zones") and b["zones"][0].get("storeIds") is not None:
            g["zones"] = [dict(name=z["name"], population=z["population"], storeIds=z["storeIds"]) for z in b["zones"]]
        if b.get("phase") == "PLAYING" and b.get("stores"):
            # Ratings after tick `tick` for every owned outpost (rivals' too); ownership is public.
            g["ratings"][self.tick] = {s["name"]: round(s["rating"], 5) for s in b["stores"] if s.get("owner")}
            g["owners"] = {s["name"]: s["owner"] for s in b["stores"] if s.get("owner")}
        if isinstance(b.get("map"), dict) and b["map"].get("data"):
            g["map"] = b["map"]["data"]
        if isinstance(b.get("suppliers"), list):
            self.suppliers(g, b["suppliers"])
        if isinstance(b.get("market"), dict):
            self.market(g, b["market"])

    def suppliers(self, g, rows):
        for s in rows:
            prev = g["suppliers"].setdefault(s["name"], dict(name=s["name"], id=s["id"], pricePerUnit=s["pricePerUnit"],
                                                             capacityPerTick=s["capacityPerTick"]))
            if (prev["pricePerUnit"], prev["capacityPerTick"]) != (s["pricePerUnit"], s["capacityPerTick"]):
                prev.setdefault("changes", []).append([self.tick, s["pricePerUnit"], s["capacityPerTick"]])
                prev["pricePerUnit"], prev["capacityPerTick"] = s["pricePerUnit"], s["capacityPerTick"]
        if self.tick:  # capacity in use by all teams together
            g["used"][self.tick] = sum(s.get("usedCapacity") or 0 for s in rows)

    def market(self, g, m):
        if self.tick:
            g["stock"][self.tick] = {s["storeName"]: s.get("usedShelfSpace") for s in m.get("stores", [])}

    def auction(self, g, a, t):
        if not a or a.get("roundId") is None:
            return
        lot = g["lots"].get(a["roundId"])
        if lot is None:
            lot = g["lots"][a["roundId"]] = dict(roundId=a["roundId"], store=a.get("storeName"), shelf=a.get("shelfCapacity"),
                                                 zones=a.get("zoneNames"), ends=a.get("endsAtEpochMs"), seq=[],
                                                 outcome=None, final=None)
            g["lotOrder"].append(a["roundId"])
        lot["ends"] = a.get("endsAtEpochMs") or lot["ends"]
        key = [a.get("currentHighBid"), a.get("currentLeader")]
        if key[1] and (not lot["seq"] or lot["seq"][-1][1:] != key):
            lot["seq"].append([t] + key)  # first time we saw each new leader (stream or 250 ms poll)
        if a.get("winOutcome"):
            lot["outcome"], lot["final"] = a["winOutcome"], key

    def line(self, line):
        try:
            r = json.loads(line)
        except ValueError:
            return
        if not isinstance(r, dict):
            return
        kind, t, body, path = r.get("kind"), r.get("timeMs", 0), r.get("body"), r.get("path") or ""
        if kind == "response" and path == "/game/state" and isinstance(body, dict):
            self.state(body)
        elif kind == "view" and isinstance(body, dict):
            self.state(body)
            if self.cur and body.get("auction"):
                self.auction(self.game(), body["auction"], t)
        elif self.cur is None:
            return
        elif kind == "stream":
            g, event = self.game(), r.get("event")
            if event == "tick" and isinstance(body, dict) and (body.get("phase") == "PLAYING" or body.get("tick")):
                self.tick = body.get("tick", self.tick)
                g["leaderboard"][self.tick] = {row["teamName"]: [row["score"], row["balance"], row["totalRevenue"]]
                                               for row in body.get("leaderboard") or ()}
            elif event == "auction" and isinstance(body, dict):
                self.auction(g, body, t)
            elif event == "contracts" and isinstance(body, dict):
                for c in body.get("contracts", []):
                    g["contracts"][c["contractId"]] = c
            elif event == "market" and isinstance(body, dict):
                self.market(g, body)
        elif kind == "response" and path == "/game/map" and isinstance(body, dict) and body.get("data"):
            self.game()["map"] = body["data"]
        elif kind == "response" and path == "/suppliers" and isinstance(body, list):
            self.suppliers(self.game(), body)
        elif kind == "request" and path == "/auction/bid":
            self.pending[r.get("id")] = ("bids", dict(t=t, roundId=(body or {}).get("roundId"), amount=(body or {}).get("amount")))
        elif kind == "request" and r.get("method") == "PUT" and path.endswith("/pricing"):
            self.pending[r.get("id")] = ("prices", dict(t=t, tick=self.tick, store=path.split("/")[2],
                                                        price=(body or {}).get("price")))
        elif kind == "response" and r.get("id") in self.pending:
            key, d = self.pending.pop(r["id"])
            d.update(status=r.get("status"), rt=t, code=body.get("code") if isinstance(body, dict) else None)
            self.game()[key].append(d)
        elif kind == "error":
            g = self.game()
            g["errors"] += 1
            g["timeouts"] += "timed out" in str(r.get("error"))
        elif kind == "finished":
            self.game()["finished"] = {k: r.get(k) for k in ("game", "score", "outposts", "measurements")}


def extract(files, out):
    x = Extractor()
    for f in files:
        with open(f, encoding="utf-8", errors="replace") as fh:
            for line in fh:
                x.line(line)
        print(f"read {os.path.basename(f)}: {x.cur} tick {x.tick}", file=sys.stderr, flush=True)
    os.makedirs(out, exist_ok=True)
    for name, g in x.games.items():
        m = re.search(r"Round (\d+)", name or "")
        if not m or not g["finished"] or len(g["lots"]) < 10:
            continue  # leftovers of the previous round at a log's start
        path = os.path.join(out, f"r{m.group(1)}.json")
        with open(path, "w", encoding="utf-8") as fh:
            json.dump(g, fh)
        print(f"{path}: {name}, {len(g['lots'])} lots, {len(g['leaderboard'])} ticks, score {g['finished']['score']['score']}")


# ---------------------------------------------------------------------------------------------- helpers
def load(cache, rnd):
    return json.loads(Path(cache, f"r{rnd}.json").read_text(encoding="utf-8"))


def final_board(g):
    last = max(int(k) for k in g["leaderboard"])
    rows = sorted(((v[0], k, v[2]) for k, v in g["leaderboard"][str(last)].items()), key=lambda r: (-r[0], r[1]))
    ranks, prev = {}, None
    for i, (score, team, revenue) in enumerate(rows, 1):
        if score != prev:
            rank, prev = i, score
        ranks[team] = dict(rank=rank, score=score, revenue=revenue)
    return ranks


def jround(x):
    n = math.floor(x)
    return n + (x - n >= .5)


def lead(lot, t):
    return lot["ends"] - t if lot.get("ends") else None


# ---------------------------------------------------------------------------------------------- maps
def build_map(g, rnd):
    ids = g["storeIds"]
    by_name = {s["name"]: s for s in g["map"]["stores"]}
    order = sorted(ids, key=int)
    stores = [dict(name=ids[i], shelfCapacity=by_name[ids[i]]["shelfCapacity"]) for i in order]
    zones = [dict(name=z["name"], population=z["population"], stores=sorted(ids[str(i)] for i in z["storeIds"]))
             for z in g["zones"]]
    suppliers = [dict(name=s["name"], pricePerUnit=s["pricePerUnit"], capacityPerTick=s["capacityPerTick"])
                 for s in sorted(g["suppliers"].values(), key=lambda s: s["id"])]
    assert not any(s.get("changes") for s in g["suppliers"].values()), "a supplier changed during the game"
    board = final_board(g)
    owners = g["owners"]
    lots = [g["lots"][str(rid)] for rid in g["lotOrder"]]
    ours = {}
    for b in g["bids"]:
        ours.setdefault(b["roundId"], []).append(b)
    recorded_bids = {}
    for lot in lots:
        rows = [[team, amount, lead(lot, t)] for t, amount, team in lot["seq"] if team != ME]
        if lot["final"] and lot["final"][1] and lot["final"][1] != ME and not any(
                r[0] == lot["final"][1] and r[1] == lot["final"][0] for r in rows):
            rows.append([lot["final"][1], lot["final"][0], 0])
        rows += [[ME, b["amount"], lead(lot, b["t"]), b["status"]] for b in ours.get(lot["roundId"], ())]
        recorded_bids[lot["store"]] = rows
    data = dict(
        name=f"contest-r{rnd}",
        source=f"6 Dec contest, {g['name']} (our bot's logs, logs/contest)",
        stores=stores, zones=zones, suppliers=suppliers, settings=dict(SETTINGS),
        seats=sorted(g["teams"], key=lambda t: (board[t]["rank"], t)),
        auctionOrder=[lot["store"] for lot in lots],
        recordedAuction=[dict(store=lot["store"], winner=(lot["final"] or [0, None])[1], price=(lot["final"] or [0])[0],
                              outcome=lot["outcome"]) for lot in lots],
        # Every leading bid we saw per lot: [team, amount, ms before the close when we saw it (negative = after
        # the published close)], then our own bids [Ph0en1x, amount, ms before the close when sent, HTTP status].
        recordedBids=recorded_bids,
        recorded={t: dict(rank=board[t]["rank"], score=board[t]["score"], revenue=board[t]["revenue"],
                          outposts=sum(1 for o in owners.values() if o == t)) for t in g["teams"]},
    )
    if g["auctionSettings"]:
        a = g["auctionSettings"]
        assert (a["startingBalance"], a["roundDurationSeconds"], a["maxStoresPerTeam"]) == (100000, 10, 2)
    return data


def write_maps(cache):
    for rnd in (1, 2, 3):
        data = build_map(load(cache, rnd), rnd)
        path = MAPS / f"contest_r{rnd}.json"
        path.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"{path.relative_to(ROOT)}: {len(data['stores'])} outposts, {len(data['zones'])} zones, "
              f"{len(data['suppliers'])} drills, {len(data['seats'])} seats")


# ---------------------------------------------------------------------------------------------- summary
def demand_check(g):
    """Our revenue each tick against the kit demand model, on ticks where both our shelves had stock."""
    costs = [s["pricePerUnit"] for s in g["suppliers"].values()]
    reservation = 3 * sum(costs) / len(costs)
    ids = g["storeIds"]
    zones = [(z["population"], [ids[str(i)] for i in z["storeIds"]]) for z in g["zones"]]
    ours = [s for s, o in g["owners"].items() if o == ME]
    price, unsure, by_tick = dict.fromkeys(ours, 0), set(), {}
    for p in g["prices"]:
        by_tick.setdefault(p["tick"], []).append(p)
    exact = checked = 0
    lb, rat = g["leaderboard"], g["ratings"]
    for t in range(2, 501):
        for p in by_tick.get(t - 1, ()):
            name = ids[p["store"]]
            if p["status"] == 200:
                price[name] = p["price"]
                unsure.discard(name)
            else:
                unsure.add(name)  # timed out: maybe applied
        before, now, prev = rat.get(str(t - 1)), lb.get(str(t)), lb.get(str(t - 1))
        stock = g["stock"].get(str(t)) or {}
        if not (before and now and prev) or unsure or not all(stock.get(s) for s in ours):
            continue
        predicted = 0
        for s in ours:
            for population, members in zones:
                if s in members:
                    total = sum(before[m] for m in members if m in before)
                    predicted += price[s] * jround(jround(jround(population * before[s] / total) * 1.5)
                                                   * max(0., 1 - price[s] / reservation))
        checked += 1
        exact += predicted == now[ME][2] - prev[ME][2]
    return exact, checked


def summary(cache):
    for rnd in (1, 2, 3):
        g = load(cache, rnd)
        board = final_board(g)
        ids = g["storeIds"]
        ours = [s for s, o in g["owners"].items() if o == ME]
        costs = sorted(s["pricePerUnit"] for s in g["suppliers"].values())
        reservation = 3 * sum(costs) / len(costs)
        top = sorted(board.items(), key=lambda kv: kv[1]["rank"])
        print(f"\n===== {g['name']}: Ph0en1x {board[ME]['score']:,} (rank {board[ME]['rank']}); winner "
              f"{top[0][0]} {top[0][1]['score']:,}; 3rd {top[2][1]['score']:,}")
        pop = sum(z["population"] for z in g["zones"])
        cap = sum(s["capacityPerTick"] for s in g["suppliers"].values())
        print(f"map: {len(ids)} outposts, {len(g['zones'])} zones, population {pop:,}; {len(costs)} drills, list "
              f"{costs[0]}-{costs[-1]}, capacity {cap:,}/tick; choke price R = {reservation:.1f}")
        # auction
        by_round = {}
        for b in g["bids"]:
            by_round.setdefault(b["roundId"], []).append(b)
        spend = 0
        print("auction (lots we bid on): lot, zones, our bids (amount, ms before close, result), winner and price")
        for rid in g["lotOrder"]:
            lot = g["lots"][str(rid)]
            mine = by_round.get(rid, ())
            final = lot["final"] or [0, None]
            if final[1] == ME:
                spend += final[0]
            if not mine:
                continue
            bids = ", ".join(f"{b['amount']:,} @{lead(lot, b['t'])} ms {b.get('code') or b['status']}" for b in mine)
            after = [s for s in lot["seq"] if s[2] != ME and s[0] > min(b["t"] for b in mine)]
            print(f"  {rid - g['lotOrder'][0] + 1:>2} {lot['store'][:24]:<24} {len(lot['zones'])}z  {bids:<40} -> "
                  f"{'WON' if final[1] == ME else final[1]} {final[0]:,}"
                  + (f" (outbid {len(after)}x after our bid)" if after and final[1] != ME else ""))
        leads = [lead(g["lots"][str(b["roundId"])], b["t"]) for b in g["bids"]]
        print(f"  won {', '.join(ours)} for {spend:,}; bid lead before close: median {median(leads):.0f} ms, "
              f"range {min(leads)}-{max(leads)} ms; {len(g['lotOrder'])} lots, "
              f"{sum(1 for l in g['lots'].values() if l['outcome'] == 'NO_BIDS')} unsold")
        # selling prices
        print("selling price set (mean per fifth of the game) and stockout ticks (shelf empty after the tick)")
        for sid in sorted({p["store"] for p in g["prices"]}):
            name = ids[sid]
            cells = []
            for a in range(0, 500, 100):
                xs = [p["price"] for p in g["prices"] if p["store"] == sid and a <= p["tick"] < a + 100]
                cells.append(f"{mean(xs):.0f}" if xs else "-")
            empty = sum(1 for t, row in g["stock"].items() if int(t) > 5 and row.get(name) == 0)
            zones = [z["name"] for z in g["zones"] if int(sid) in z["storeIds"]]
            rivals = sorted({g["owners"][ids[str(i)]] for z in g["zones"] if int(sid) in z["storeIds"]
                             for i in z["storeIds"] if g["owners"].get(ids[str(i)]) not in (None, ME)})
            r = [g["ratings"].get(str(t), {}).get(name) for t in (100, 250, 500)]
            print(f"  {name[:24]:<24} {' | '.join(cells)}  stockouts {empty}; rating t100/250/500 "
                  f"{'/'.join(f'{x:.2f}' if x else '-' for x in r)}; zones {len(zones)}, rivals there {', '.join(rivals)}")
        # supply
        cs = list(g["contracts"].values())
        units = cost = 0
        for c in cs:
            if c.get("startTick") is not None and c["status"] == "ACTIVE":
                n = (min(c["endTick"], 500) - c["startTick"] + 1) * c["quantityPerTick"]
                units += n
                cost += n * c["offeredPrice"]
        drills = sorted({c["supplierName"] for c in cs})
        print(f"supply: {len(cs)} contracts seen ({sum(c['status'] == 'QUEUED' for c in cs)} last seen queued), "
              f"~{units:,} units at ~{cost / max(1, units):.1f}/unit from {len(drills)} drills; field uses "
              f"{mean(g['used'].values()) if g['used'] else 0:,.0f} of {cap:,}/tick on average")
        # field price, from total revenue over total units bought
        lb = g["leaderboard"]
        rev = sum(v[2] for v in lb[str(max(int(k) for k in lb))].values())
        bought = sum(g["used"].values())
        print(f"field: revenue {rev:,} over ~{bought:,} units bought -> average selling price ~{rev / max(1, bought):.1f}; "
              f"our revenue {board[ME]['revenue']:,}")
        # progress
        cells = []
        for t in (100, 200, 300, 400, 500):
            row = lb.get(str(t))
            if row:
                order = sorted(row, key=lambda k: -row[k][0])
                cells.append(f"t{t} {row[ME][0]:,} (#{order.index(ME) + 1})")
        print("score over time: " + "; ".join(cells))
        exact, checked = demand_check(g)
        print(f"demand model: our revenue matched the kit formula exactly on {exact} of {checked} checked ticks; "
              f"{g['errors']} request errors ({g['timeouts']} timeouts)")
        print("final: " + ", ".join(f"{k} {v['score']:,}" for k, v in top))


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=("extract", "maps", "summary"))
    parser.add_argument("paths", nargs="*")
    parser.add_argument("--out", default="/tmp/contest")
    args = parser.parse_args()
    if args.command == "extract":
        extract(sorted(p for p in args.paths if not os.path.basename(p).startswith("._")), args.out)
    elif args.command == "maps":
        write_maps(args.paths[0] if args.paths else args.out)
    else:
        summary(args.paths[0] if args.paths else args.out)


if __name__ == "__main__":
    main()
