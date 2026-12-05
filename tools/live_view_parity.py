"""Compare captured live views and policy decisions with sim.run_match.view."""
import argparse
import json
from pathlib import Path

from sim.atlas2.genome import GeneBot
from sim.engine import Contract, Engine
from sim.run_match import view


def typed(value):
    """Compare nested keys, lengths and types without depending on wire row order."""
    if isinstance(value, dict):
        return ("dict", tuple((key, typed(value[key])) for key in sorted(value)))
    if isinstance(value, list):
        return ("list", tuple(sorted((typed(item) for item in value), key=repr)))
    return type(value).__name__


def engine_for(frame):
    details = frame["storeDetails"]
    market = {s["storeId"]: s for s in frame["market"]["stores"]}
    geometry = frame["map"]["data"] or {}
    members = {z["name"]: [s["name"] for s in geometry.get("stores", []) if z["name"] in s["zones"]]
               for z in frame["zones"]}
    zones = [{**z, "stores": members[z["name"]]} for z in frame["zones"]]
    teams = list(frame["teamDisplayNames"])
    public = any(s["owner"] != frame["me"]["teamName"] and s["pricing"] is not None for s in frame["stores"])
    settings = dict(name=frame["gameName"] or "Archived", mapId=frame["mapId"],
                    publicStoreVisibility=public, playerStoreRevenueVisibility=frame["storeRevenueVisible"],
                    playerStoreRevenueSummaryVisibility=frame["storeRevenueSummaryVisible"],
                    playerSupplierAssociationsVisibility=frame["supplierAssociationsVisible"],
                    exposeQueuedDemand=any("queuedQuantity" in s for s in frame["suppliers"]))
    for key, value in frame["auctionSettings"].items():
        settings[key if key == "startingBalance" else "auction" + key[0].upper() + key[1:]] = value
    engine = Engine(dict(stores=details, zones=zones, suppliers=frame["suppliers"]), settings, teams)
    engine.phase, engine.tick, engine.now = frame["phase"], frame["tick"], frame["nowMs"]
    engine.map_geometry = frame["map"]["data"]
    index = {name: i for i, name in enumerate(teams)}
    me = index[frame["me"]["teamName"]]
    for team in frame.get("lobbyTeams", ()):
        engine.connected[index[team["name"]]] = team["connected"]
    for row in frame["leaderboard"]:
        team = index[row["teamName"]]
        engine.balance[team] = row["balance"]
        engine.revenue[team] = row["totalRevenue"]
    engine.balance[me] = frame["me"]["balance"]
    for store in details:
        sid = store["id"]
        i = engine.si[sid]
        if store["owner"]:
            owner = index[store["owner"]]
            engine.owner[i] = owner
            engine.owned[owner].append(i)
        engine.rating[i] = store["rating"]
        engine.price[i] = (store.get("pricing") or [{"price": 0}])[0]["price"]
        inventory = market.get(sid, store).get("inventory", [])
        engine.has_stock_row[i] = bool(inventory)
        engine.stock[i] = sum(row["quantity"] for row in inventory)
        row = store.get("financials") or {}
        engine.store_revenue[i] = row.get("totalRevenue", 0)
        engine.history[i][engine.tick % 10] = row.get("recentRevenue", 0)
        engine.history[i][(engine.tick - 5) % 10] = row.get("previousRevenue", 0)

    contracts = frame["contracts"]
    for row in contracts["contracts"]:
        c = Contract(row["contractId"], me, engine.si[row["storeId"]], engine.pi[row["supplierId"]],
                     row["quantityPerTick"], row["offeredPrice"], row["durationTicks"], row["endTick"],
                     row["startTick"], row["status"])
        engine.live[c.id] = engine.live_by_team[me][c.id] = c
    engine.expired[me] = contracts.get("expired", [])
    engine.cancelled[me] = contracts.get("cancelled", [])
    for i, link in enumerate(frame.get("supplierLinks") or [], 1):
        engine.live[-i] = Contract(-i, index[link["teamName"]], engine.si[link["storeId"]],
                                   engine.pi[link["supplierId"]], 0, 0, 1, engine.tick + 1,
                                   engine.tick, "ACTIVE")
    for row in frame["suppliers"]:
        supplier = engine.pi[row["id"]]
        engine.used[supplier] = row["usedCapacity"]
        # The public total includes rivals whose individual queued contracts
        # are hidden. Give the engine only their observed aggregate quantity.
        own_queued = sum(c.qty for c in engine.live_by_team[me].values()
                         if c.supplier == supplier and c.start is None)
        queued = row.get("queuedQuantity", 0) - own_queued
        if queued > 0:
            cid = -1000 - supplier
            engine.live[cid] = Contract(cid, me, 0, supplier, queued, 0, 1, engine.tick + 1, None, "QUEUED")
    return engine, me


def replay_reply(policies, request, response):
    status = response["status"]
    if status is None:
        return
    body = request.get("body")
    if request["path"] == "/auction/bid":
        for policy in policies:
            policy.on_bid_result(body["roundId"], body["amount"], status)
    elif request["method"] in {"POST", "DELETE", "PUT"}:
        action = {"method": request["method"], "path": request["path"], "body": body}
        for policy in policies:
            policy.on_response(action, status, response.get("body"))


def compare(folder):
    genes = json.loads(Path("sim/field/plan.json").read_text())["challengers"]["proven_2"]["genes"]
    counts = {"LOBBY": 0, "AUCTION": 0, "PLAYING": 0, "FINISHED": 0}
    policy = baseline = None
    requests = {}
    for target in sorted(folder.glob("live-*.jsonl")):
        with target.open() as file:
            for line in file:
                record = json.loads(line)
                callback = record.get("callback")
                if record["kind"] == "request" and record["method"] != "GET":
                    requests[record["id"]] = record
                if record["kind"] == "response" and record["id"] in requests and policy is not None:
                    replay_reply((policy, baseline), requests.pop(record["id"]), record)
                if record["kind"] != "view":
                    continue
                actual = record["body"]
                if callback not in {"reset", "on_auction", "on_tick"} and actual["phase"] != "FINISHED":
                    continue
                engine, team = engine_for(actual)
                lots = []
                for lot in actual["auctions"]:
                    rid = lot["roundId"]
                    engine.open_round(rid, engine.by_name[lot["storeName"]], lot["endsAtEpochMs"])
                    if lot["currentLeader"] is not None:
                        engine.bids[rid].append((lot["currentHighBid"], engine.now, engine.names.index(lot["currentLeader"])))
                    lots.append(engine.auction_event(rid) | {"restricted": lot["restricted"]})
                current = next((lot for lot in lots if lot["roundId"] == (actual["auction"] or {}).get("roundId")), None)
                expected = dict(view(engine, team, current, [[0, 0] for _ in engine.names], lots))
                if set(actual) != set(expected):
                    raise AssertionError(f"{callback} tick {engine.tick} keys {actual.keys() ^ expected.keys()}")
                for key in expected:
                    if typed(actual[key]) != typed(expected[key]):
                        raise AssertionError(f"{callback} tick {engine.tick} nested shape differs for {key}")
                if callback == "reset":
                    policy, baseline = GeneBot(genes), GeneBot(genes)
                    policy.reset(actual)
                    baseline.reset(expected)
                elif callback is not None:
                    got = getattr(policy, callback)(actual)
                    want = getattr(baseline, callback)(expected)
                    if got != want:
                        raise AssertionError(f"{callback} tick {engine.tick} emitted different actions")
                counts[engine.phase] += 1
    if not all(counts.values()):
        raise AssertionError("capture must include all four phases")
    return counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("log_directory", type=Path)
    args = parser.parse_args()
    print(json.dumps(compare(args.log_directory), sort_keys=True))


if __name__ == "__main__":
    main()
