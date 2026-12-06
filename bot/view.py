"""Project live REST and SSE payloads onto the simulator's policy view."""
import hashlib
import json

from sim.run_match import View, copy_payload


STATE = ("phase", "gameName", "mapId", "auctionSettings", "teamDisplayNames", "tick",
         "storeRevenueVisible", "storeRevenueSummaryVisible", "supplierAssociationsVisible")
STORE = ("id", "name", "rating", "owner", "pricing", "financials")
ZONE = ("id", "name", "population")
AUCTION = ("roundId", "storeName", "shelfCapacity", "zoneNames", "currentHighBid", "currentLeader",
           "endsAtEpochMs", "restricted", "status", "winOutcome")
CONTRACT = ("contractId", "supplierId", "supplierName", "storeId", "quantityPerTick",
            "offeredPrice", "durationTicks", "startTick", "endTick", "status")
PHASES = {"LOBBY", "AUCTION", "PLAYING", "FINISHED"}


class LiveView(View):
    def trace_payload(self):
        # Public fields are copied on policy access. Freeze the three fields
        # the policy can modify directly before the trace worker sees them.
        return self._data | {key: copy_payload(self._data[key]) for key in ("me", "market", "contracts")}


def select(row, keys):
    return {key: row[key] for key in keys}


def game_signature(state):
    identity = [state["gameName"], state["mapId"], sorted(state["teamDisplayNames"]),
                sorted(s["id"] for s in state["stores"]), state["auctionSettings"]]
    if state.get("gameId") is not None:
        identity.append(state["gameId"])
    return hashlib.sha256(json.dumps(identity, sort_keys=True).encode()).hexdigest()


def map_for_policy(state, geometry):
    data = geometry.get("data")
    if any("storeIds" not in z for z in state["zones"]):
        return geometry
    by_name = {s["name"]: s["id"] for s in state["stores"]}
    by_store = {sid: [] for sid in by_name.values()}
    for zone in state["zones"]:
        for sid in zone["storeIds"]:
            if sid in by_store:
                by_store[sid].append(zone["name"])
    if data is None:
        # The real server sends no map data, only each zone's storeIds. Every simulation gave the
        # policies the map, so rebuild the part they read: which zones each outpost serves.
        return geometry | {"data": {"stores": [
            {"id": sid, "name": name, "zones": sorted(by_store[sid])} for name, sid in by_name.items()
        ]}}
    return geometry | {"data": data | {"stores": [
        row | {"zones": sorted(by_store[by_name[row["name"]]])}
        if row["name"] in by_name else row for row in data["stores"]
    ]}}


def zone_stats(state, geometry=None):
    rows = {r["id"]: r for r in state["stores"]}
    geometry = (geometry or {}).get("data") or {}
    members = {}
    for store in geometry.get("stores", []):
        for zone in store["zones"]:
            members.setdefault(zone, set()).add(store["name"])

    return {"zones": [
        dict(zoneId=z["id"], zoneName=z["name"], population=z["population"], stores=[
            dict(storeId=r["id"], storeName=r["name"], rating=r["rating"], ownerTeam=r["owner"])
            for i, r in rows.items()
            if (i in z["storeIds"] if "storeIds" in z else r["name"] in members.get(z["name"], ()))
        ]) for z in state["zones"]
    ]}


def project(state, geometry, details, suppliers, leaderboard, me, market, contracts, now,
            *, stats=None, links=None, auction=None, auctions=None, live_bid_due=None):
    common = select(state, STATE)
    if live_bid_due is not None:
        common["liveBidDue"] = live_bid_due
    common["zones"] = [select(z, ZONE) for z in state["zones"]]
    common["map"] = map_for_policy(state, geometry)
    if state["phase"] == "LOBBY":
        common["lobbyTeams"] = state["lobbyTeams"]
    if state["tick"]:
        common["zone-stats"] = stats if stats is not None else zone_stats(state, geometry)
    if state["supplierAssociationsVisible"]:
        common["supplierLinks"] = links
    common["suppliers"] = [dict(activeTeams=None) | row for row in suppliers]
    common["leaderboard"] = [dict(classificationStatus=None, dsqReason=None) | row for row in leaderboard]

    own_market = {s["storeId"]: s for s in market["stores"]}
    stores, store_details, shelves = [], [], []
    for row in state["stores"]:
        store = select(row, STORE)
        stores.append(store)
        sid = store["id"]
        metadata = details[sid]
        detail = {k: v for k, v in store.items() if k != "pricing"}
        detail["shelfCapacity"] = metadata["shelfCapacity"]
        if store["pricing"] is not None:
            detail["pricing"] = store["pricing"]
        if store["owner"] == me["teamName"]:
            inventory = copy_payload(own_market.get(sid, metadata).get("inventory", []))
            detail["inventory"] = inventory
            shelves.append(dict(storeId=sid, storeName=store["name"], rating=store["rating"],
                                shelfCapacity=detail["shelfCapacity"], inventory=inventory,
                                usedShelfSpace=sum(r["quantity"] for r in inventory)))
        elif store["pricing"] is not None:
            detail["inventory"] = metadata.get("inventory", []) if state["tick"] else []
        store_details.append(detail)

    common["storeDetails"] = store_details
    own = dict(me=select(me, ("teamName", "displayName", "balance")), stores=stores,
               market={"stores": shelves}, contracts=copy_payload(contracts), nowMs=int(now),
               auction=auction, auctions=auctions or [])
    return LiveView(common, own)
