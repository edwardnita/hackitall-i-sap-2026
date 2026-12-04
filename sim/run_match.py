"""Policy-driven simulator. Example: python -m sim.run_match --teams 20 --seed 41."""
import argparse
from collections.abc import Iterable, Mapping
import hashlib
import importlib
import json
from pathlib import Path
import random
from time import perf_counter
from typing import Protocol

# Support both module and direct script invocation.
if __package__ in (None, ""):
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    __package__ = "sim"

from .engine import Engine, SKU, load_map


class Policy(Protocol):
    def reset(self, view: Mapping) -> None: ...
    def on_auction(self, view: Mapping) -> int | None: ...
    def on_tick(self, view: Mapping) -> Iterable[dict] | None: ...


def copy_payload(value):
    # All payloads are acyclic JSON with immutable scalar leaves.
    if type(value) is list:
        return [copy_payload(v) for v in value]
    if type(value) is dict:
        return {k: copy_payload(v) for k, v in value.items()}
    return value


class View(Mapping):
    """Detached API payloads. Materialize a policy's private copy of a field on access."""

    def __init__(self, public, own):
        self._data = public | own
        self._read = {k: own[k] for k in ("me", "market", "contracts")}

    def __getitem__(self, key):
        if key not in self._read:
            self._read[key] = copy_payload(self._data[key])
        return self._read[key]

    def __iter__(self):
        return iter(self._data)

    def __len__(self):
        return len(self._data)


def view(e, t, current, cursor, rounds=(), *, detached=True):
    if e._public is None:
        # Project a public-only state. No engine object reaches a callback.
        details = [e.detail(s, -2) for s in range(len(e.stores))]
        common = e.state(-2, details)
        common["map"] = {"mapId": e.cfg["mapId"], "data": getattr(e, "map_geometry", None)}
        common["storeDetails"] = details
        if e.tick:
            common["zone-stats"] = e.zone_stats()
        e._public = common
    if e._contracts_changed:
        e._public.update(leaderboard=e.leaderboard(), suppliers=e.supplier_view())
        if e.view_cfg["playerSupplierAssociationsVisibility"]:
            e._public["supplierLinks"] = e.supplier_links()
        e._contracts_changed = False
    public = e._public
    stores, details = public["stores"], public["storeDetails"]
    if e.owned[t] and not e.view_cfg["publicStoreVisibility"]:
        stores, details = stores.copy(), details.copy()
        for s in e.owned[t]:
            stores[s] = stores[s] | {"pricing": e.pricing(s)}
            details[s] = e.detail(s, t)
    contracts = e.contract_event(t, *cursor[t])
    cursor[t] = [len(e.expired[t]), len(e.cancelled[t])]
    own = dict(me=dict(teamName=e.names[t], displayName=e.names[t], balance=e.balance[t]),
               stores=stores, storeDetails=details, market=e.market(t), contracts=contracts,
               auction=current, auctions=rounds or [], nowMs=e.now)
    # Atlas registry policies only read these freshly projected API payloads.
    # Other callers retain detached, lazily copied player views.
    return View(public, own) if detached else public | own


def policy_action(action):
    if "method" in action:
        return action["method"], action["path"], action.get("body")
    kind = action["type"]
    if kind == "contract":
        return "POST", "/contracts", {k: v for k, v in action.items() if k != "type"}
    if kind == "cancel":
        return "DELETE", f"/contracts/{action['contractId']}", None
    if kind == "price":
        return "PUT", f"/stores/{action['storeId']}/pricing", {k: v for k, v in action.items() if k not in ("type", "storeId")}
    raise ValueError(f"Unknown policy action {kind}")


def stable_seed(*parts):
    return int.from_bytes(hashlib.sha256(json.dumps(parts).encode()).digest()[:8], "big")


def dispatch(engine, team, method, path, body=None):
    """Single admission point for policy writes, including bids and award pricing."""
    return engine.action(team, method, path, body)


def apply_actions(engine, team, actions, observe=None):
    """Policies that yield dependent requests receive each real HTTP status."""
    if hasattr(actions, "send"):
        try:
            action = next(actions)
            while True:
                status, body = dispatch(engine, team, *policy_action(action))
                if observe:
                    observe(action, status, body)
                action = actions.send(status)
        except StopIteration:
            return
    for action in actions or ():
        status, body = dispatch(engine, team, *policy_action(action))
        if observe:
            observe(action, status, body)


def price_awards(engine, policies, batch, cursor):
    winners = dict.fromkeys(engine.owner[s] for s in batch if engine.owner[s] >= 0)
    for team in winners:
        policy = policies[team]
        if getattr(policy, "shield_at_award", False):
            apply_actions(engine, team, policy.on_award(view(engine, team, None, cursor)))


def run_match(game_map, settings, policies, seed=0, *, names=None, pin_first=None, pin_last=None, trace=False):
    """Rules and map use server field names. Pins accept a team name or zero-based index."""
    names = names or [f"Team {n+1}" for n in range(len(policies))]
    if len(policies) != len(names):
        raise ValueError("Provide one policy per team")
    e = Engine(game_map, settings, names, seed)
    pins = [names.index(p) if isinstance(p, str) else p for p in (pin_first, pin_last)]
    if pins[0] is not None and pins[0] == pins[1]:
        raise ValueError("Cannot pin the same team first and last")
    for pos, t in enumerate(pins):
        if t is not None:
            e.order.remove(t)
            e.order.insert(0 if pos == 0 else len(e.order), t)
    cursor = [[0, 0] for _ in policies]
    history = []
    from .mapgen import FAMILIES, _renderer_data
    name = game_map.get("name") or ""
    if any(name.startswith(family + "-t") for family in FAMILIES) and len(e.stores) == len(game_map["stores"]):
        outline, stores, zones = _renderer_data(game_map)
        e.map_geometry = {"outline": outline, "stores": stores, "zones": zones}
    for t in e.order:
        policies[t].reset(view(e, t, None, cursor))
    e.start_auction()
    go_iteration = random.Random(stable_seed(seed, "map iteration"))
    rid = 1
    duration = e.cfg["auctionRoundDurationSeconds"] * 1000
    cooldown = e.cfg["auctionBidCooldownMs"]
    for batch in e.batches():
        start = e.now
        round_ids = list(range(rid, rid + len(batch)))
        rid += len(batch)
        for i, s in zip(round_ids, batch):
            e.open_round(i, s, start + duration)
        poll = e.cfg["auctionPollIntervalMs"]
        offsets = set(range(0, duration, cooldown))
        for policy in policies:
            for ms in getattr(policy, "timers", ()):
                if 0 < ms <= duration:
                    offsets.add(duration - ms)
        rounds = []
        for offset in sorted(offsets.union(range(0, duration, poll))):
            e.now = start + offset
            published = False
            if offset % poll == 0:
                snapshot = [e.auction_event(i) for i in round_ids]
                published = snapshot != rounds
                rounds = snapshot
            for t in e.order:
                event_only = getattr(policies[t], "event_only", False)
                if (event_only and not published) or (not event_only and offset not in offsets):
                    continue
                order = go_iteration.sample(rounds, len(rounds)) if event_only and len(rounds) > 1 else rounds
                for current in order:
                    amount = policies[t].on_auction(view(e, t, current, cursor, rounds))
                    if amount is not None:
                        rid_current = current["roundId"]
                        status, _ = dispatch(e, t, "POST", "/auction/bid", dict(roundId=rid_current, amount=amount))
                        if hasattr(policies[t], "on_bid_result"):
                            policies[t].on_bid_result(rid_current, amount, status)
        e.now = start + ((duration + poll - 1) // poll) * poll
        e.close_batch()
        price_awards(e, policies, batch, cursor)
    e.start_play()
    for t in e.order:
        if getattr(policies[t], "tick_zero", False):
            apply_actions(e, t, policies[t].on_tick(view(e, t, None, cursor)), getattr(policies[t], "on_response", None))
    while e.phase == "PLAYING":
        e.step()
        if trace:
            history.append(dict(tick=e.tick, balance=e.balance.copy(), totalRevenue=e.revenue.copy(),
                                score=[r["finalScore"] for r in sorted(e.standings(), key=lambda r: names.index(r["teamName"]))],
                                unitsSold=e.sold.copy()))
        for t in e.order:
            apply_actions(e, t, policies[t].on_tick(view(e, t, None, cursor)), getattr(policies[t], "on_response", None))
    standings = e.standings()
    for r in standings:
        r["classificationStatus"] = None if r["ownedStores"] else "DNQ"
    result = {"standings": standings}
    if trace:
        result["trace"] = history
    return result


def competition_standings(matches):
    """GameService competition classification for completed matches in game ID order."""
    matches = list(matches)
    status_rank = {None: 0, "DNQ": 1, "DNS": 2, "DSQ": 3}
    teams = {}
    for i, match in enumerate(matches):
        for result in sorted(match["standings"], key=lambda r: r["teamId"]):
            name = result["teamName"]
            if name not in teams:
                teams[name] = dict(teamName=name, overallScore=0, classificationStatus=None,
                                   roundScores=[dict(score=None, inProgress=False, classificationStatus=None)
                                                for _ in matches])
            team = teams[name]
            status = result["classificationStatus"]
            team["roundScores"][i].update(score=result["finalScore"], classificationStatus=status)
            team["overallScore"] += result["finalScore"]
            if status_rank[status] > status_rank[team["classificationStatus"]]:
                team["classificationStatus"] = status
    return sorted(teams.values(), key=lambda r: (status_rank[r["classificationStatus"]], -r["overallScore"]))


class ExamplePolicy:
    """Fixed-price supplier customer used by the CLI and throughput measurement."""

    def __init__(self, duration=5):
        self.duration = duration

    def reset(self, view):
        self.last_order = 0

    def on_auction(self, view):
        round_info = view["auction"]
        if round_info["currentHighBid"] == 0:
            return 10
        return None

    def on_tick(self, view):
        tick = view["tick"]
        if tick < self.last_order or view["phase"] != "PLAYING":
            return []
        stores = view["market"]["stores"]
        if not stores:
            return []
        supplier = min(view["suppliers"], key=lambda p: p["pricePerUnit"] if p["capacityPerTick"] - p["usedCapacity"] >= 16 else 10**9)
        self.last_order = tick + self.duration
        actions = []
        for s in stores:
            actions.extend([dict(type="contract", storeId=s["storeId"], supplierId=supplier["id"], quantityPerTick=16,
                                 durationTicks=self.duration, offeredPrice=supplier["pricePerUnit"]),
                            dict(type="price", storeId=s["storeId"], **SKU, price=32)])
        return actions


def benchmark(n=20, ticks=2000):
    game_map = load_map()
    duration = max(1, min(25, int(ticks * .1)))
    start = perf_counter()
    result = run_match(game_map, {"playingTicks": ticks, "auctionRoundDurationSeconds": 1},
                       [ExamplePolicy(duration) for _ in range(n)], 81024)
    end_to_end = ticks / (perf_counter() - start)
    # Isolate the per-tick state machine with steady deliveries and nonzero sales.
    e = Engine(game_map, dict(playingTicks=ticks, maxContractDurationFraction=1., startingBalance=10000000),
               [f"Bench {i}" for i in range(n)])
    e.start_auction()
    for s in range(len(e.stores)):
        t = s % n
        e.open_round(s+1, s, e.now + 1000)
        dispatch(e, t, "POST", "/auction/bid", dict(roundId=s+1, amount=1))
        e.close_round(s+1)
        e.now += 1000
    e.start_play()
    for s, t in enumerate(e.owner):
        if t < 0:
            continue
        p = s % len(e.suppliers)
        sid = e.stores[s]["id"]
        e.action(t, "PUT", f"/stores/{sid}/pricing", SKU | {"price": 28 + s % 9})
        status, _ = e.action(t, "POST", "/contracts", dict(storeId=sid, supplierId=e.suppliers[p]["id"],
                             quantityPerTick=20, offeredPrice=e.cost[p], durationTicks=ticks))
        if status != 200:
            raise ValueError("Benchmark contract exceeds team's starting balance")
    start = perf_counter()
    for _ in range(ticks):
        e.step()
    print(f"{ticks} ticks, {n} teams, {len(e.trading)} trading stores: {ticks / (perf_counter()-start):,.0f} engine ticks/s, "
          f"{end_to_end:,.0f} end-to-end ticks/s (including auction and policy views), "
          f"{sum(r['totalRevenue'] for r in result['standings']):,} policy match revenue")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--map", type=Path, help="JSON map, otherwise kit YAML")
    parser.add_argument("--settings", type=json.loads, default={})
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--teams", type=int, default=3)
    parser.add_argument("--policy", action="append", help="module:factory, once per team")
    parser.add_argument("--trace", action="store_true")
    parser.add_argument("--benchmark", action="store_true")
    args = parser.parse_args()
    if args.benchmark:
        return benchmark(args.teams, args.settings.get("playingTicks", 2000))
    policies = []
    for spec in args.policy or ():
        module, factory = spec.split(":")
        policies.append(getattr(importlib.import_module(module), factory)())
    result = run_match(json.loads(args.map.read_text()) if args.map else load_map(), args.settings,
                       policies or [ExamplePolicy() for _ in range(args.teams)], args.seed, trace=args.trace)
    print(json.dumps(result))


if __name__ == "__main__":
    main()
