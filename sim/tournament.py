"""Run a reproducible field: python3 -m sim.tournament sim/experiments/baseline_field.json."""
import argparse
from collections import ChainMap, defaultdict
from concurrent.futures import ProcessPoolExecutor
import csv
import gc
from functools import lru_cache
from itertools import product
import json
import math
import os
from pathlib import Path
import random
import re
import inspect
from statistics import mean
import sys
import time
import tomllib
from types import MappingProxyType

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    __package__ = "sim"
from .engine import Engine, load_map
from .mapgen import _renderer_data, sunday_map
from .policies import EDGE_POLICIES, NAMES, REGISTRY
from .policies.common import Model
from . import run_match
from .run_match import view, apply_actions, competition_standings, price_awards, stable_seed

ROOT = Path(__file__).resolve().parents[1]
MAPS = ROOT / "sim/maps"
OUTPUT = ROOT / "data/tournaments"
READONLY = MappingProxyType
BUILTIN_TYPES = frozenset(REGISTRY[name] for name in NAMES)


def uses_ours_adapter(policy):
    return (policy in EDGE_POLICIES or policy in ("ours", "ours_opus1")
            or re.fullmatch(r"ours_v\d+", policy) is not None)


def freeze(obj):
    if isinstance(obj, dict):
        return READONLY({k: freeze(v) for k, v in obj.items()})
    if isinstance(obj, (tuple, list)):
        return tuple(map(freeze, obj))
    return obj


@lru_cache(maxsize=8)
def game_map(filename):
    if filename == "default":
        return load_map(), None
    sunday = re.fullmatch(r"sunday-(\w+)-t20-s(\d+)\.json", filename)
    data = sunday_map(int(sunday[2]), sunday[1]) if sunday else json.loads((MAPS / filename).read_text())
    outline, stores, zones = _renderer_data(data)
    return data, freeze(dict(outline=outline, stores=stores, zones=zones))


def auction(e, bots, geometry, seed, history=None, *, shared_snapshots=False, timeline=None):
    """Call on changed SSE snapshots and deterministic local deadline/cooldown timers."""
    cursor = [[0, 0] for _ in bots]
    builtins = [getattr(b, "compact_auction", type(b) in BUILTIN_TYPES) for b in bots]
    for t, b in enumerate(bots):
        initial = view(e, t, None, cursor)
        initial["map"]["data"] = geometry
        b.reset(initial)
    e.start_auction()
    go_iteration = random.Random(stable_seed(seed, "map iteration"))
    rid = 1
    duration = e.cfg["auctionRoundDurationSeconds"] * 1000
    poll, cool = e.cfg["auctionPollIntervalMs"], e.cfg["auctionBidCooldownMs"]
    if min(poll, cool) <= 0:
        raise ValueError("auction clock intervals must be positive")
    timers = {duration - ms for b in bots for ms in getattr(b, "timers", ()) if 0 < ms <= duration}
    offsets = sorted(set(range(0, duration, poll)) | timers | set(range(0, duration, cool)))
    for batch in e.batches():
        start = e.now
        rids = range(rid, rid + len(batch))
        rid += len(batch)
        for i, s in zip(rids, batch):
            e.open_round(i, s, start + duration)
            if timeline is not None:
                timeline.append([start,"open",i,s])
        # Ownership, cash and topology do not change between opens and settlement.
        market = [dict(me=dict(teamName=e.names[t], displayName=e.names[t], balance=e.balance[t])) for t in range(len(bots))]
        stores = freeze([dict(name=s["name"], id=s["id"], owner=e.owner_name(i)) for i, s in enumerate(e.stores)])
        for data in market:
            data["stores"] = stores
        changed = True
        rounds = ()
        for offset in offsets:
            e.now = start + offset
            publish = offset % poll == 0 and changed
            if publish:
                rounds = freeze([e.auction_event(i) for i in rids])
                changed = False
            if not publish and offset not in timers and (len(batch) == 1 or offset % cool):
                continue
            for t in e.order:
                b = bots[t]
                if getattr(b, "event_only", False) and not publish:
                    continue
                if len(e.owned[t]) >= e.cfg["auctionMaxStoresPerTeam"] and not getattr(b, "event_only", False):
                    continue
                data = market[t]
                data.update(nowMs=e.now, auctions=rounds)
                ordering = rounds
                if getattr(b, "event_only", False) and len(rounds) > 1:
                    # Go deliberately leaves map iteration order unspecified.
                    ordering = go_iteration.sample(rounds, len(rounds))
                for a in ordering:
                    data["auction"] = a
                    snapshot = data if builtins[t] else view(e, t, a, cursor, rounds, detached=not shared_snapshots)
                    amount = b.on_auction(snapshot)
                    if amount is not None:
                        status, _ = run_match.dispatch(e, t, "POST", "/auction/bid", dict(roundId=a["roundId"], amount=amount))
                        callback = getattr(b, "on_bid_result", None)
                        if callback:
                            callback(a["roundId"], amount, status)
                        if timeline is not None and status==200:
                            timeline.append([e.now,"bid",a["roundId"],t,amount])
                        changed |= status == 200
        e.now = start + math.ceil(duration / poll) * poll
        if history is not None:
            history.append([dict(round=rid, store=e.rounds[rid][0], bids=list(e.bids[rid]))
                            for rid in rids])
        closed=e.close_batch()
        if timeline is not None:
            for event in closed:
                timeline.append([e.now,"close",event["roundId"],event["winOutcome"]])
        price_awards(e, bots, batch, cursor)


class TradingFeed:
    """Reuse the public SSE rows, private market rows and live contract records across ticks."""
    def __init__(self, e):
        self.cursor = [[0, 0] for _ in e.names]
        self.expose_queue = e.cfg["exposeQueuedDemand"]
        self.active_names = [set() for _ in e.suppliers] if e.cfg["playerSupplierAssociationsVisibility"] else []
        self.public_details = []
        self.public_prices = []
        self.public_stock = []
        self.public_financials = []
        if e.cfg["publicStoreVisibility"]:
            for index in range(len(e.stores)):
                detail = e.detail(index, -2)
                price = dict(productCategory="PRODUCE", qualityTier="STANDARD", price=e.price[index])
                stock = dict(productCategory="PRODUCE", qualityTier="STANDARD", quantity=e.stock[index])
                self.public_prices.append((price, (READONLY(price),)))
                self.public_stock.append((stock, (READONLY(stock),)))
                detail["pricing"] = self.public_prices[-1][1] if e.price[index] else ()
                detail["inventory"] = self.public_stock[-1][1] if e.has_stock_row[index] else ()
                financials = detail["financials"]
                self.public_financials.append(financials)
                if financials is not None:
                    detail["financials"] = READONLY(financials)
                self.public_details.append(detail)
        public_details = tuple(map(READONLY, self.public_details))
        self.team = []
        self.drills = e.supplier_view()
        public_drills = tuple(map(READONLY, self.drills))
        zones = e.zone_stats()
        self.ratings = [(row, e.si[row["storeId"]]) for z in zones["zones"] for row in z["stores"] if row["ownerTeam"]]
        for z in zones["zones"]:
            z["stores"] = tuple(map(READONLY, z["stores"]))
        zones = READONLY(dict(zones=tuple(map(READONLY, zones["zones"]))))
        self.private = []
        self.me = []
        self.contracts = []
        self.live_rows = {}
        for t in range(len(e.names)):
            initial = view(e, t, None, self.cursor)
            details = public_details or freeze(initial["storeDetails"])
            market = e.market(t)["stores"]
            self.private.extend((row, e.si[row["storeId"]]) for row in market)
            me = initial["me"].copy()
            own_contracts = {"contracts": ()}
            self.me.append(me)
            self.contracts.append(own_contracts)
            self.team.append(dict(phase="PLAYING", tick=0, me=READONLY(me), stores=freeze(initial["stores"]),
                                  storeDetails=details, market=READONLY(dict(stores=tuple(map(READONLY, market)))),
                                  contracts=READONLY(own_contracts), suppliers=public_drills))
        self.zones = zones
        self.last_count = [-1] * len(e.names)
        self.last_id = [-1] * len(e.names)
        self.scheduled = [0] * len(e.stores)
        self.sold = [0] * len(e.names)
        self.waste = [0] * len(e.names)

    def sync(self, e):
        for row, i in self.ratings:
            row["rating"] = e.rating[i]
        for row, s in self.private:
            row["usedShelfSpace"] = e.stock[s]
            row["rating"] = e.rating[s]
            self.sold[e.owner[s]] += e.sold[s]
            self.waste[e.owner[s]] += self.scheduled[s] - e.delivered[s]
            self.scheduled[s] = 0
            if e.has_stock_row[s]:
                if not row["inventory"]:
                    row["inventory"] = [dict(productCategory="PRODUCE", qualityTier="STANDARD", quantity=0)]
                row["inventory"][0]["quantity"] = e.stock[s]
        self.sync_suppliers(e)
        if self.public_details:
            self.sync_public_stores(e, e.trading)
        for t, buf in enumerate(self.team):
            self.me[t]["balance"] = e.balance[t]
            buf["tick"] = e.tick
            if e.tick:
                buf["zone-stats"] = self.zones
            live = e.live_by_team[t]
            for c in live.values():
                if c.id not in self.live_rows:
                    row = dict(contractId=c.id, supplierId=e.suppliers[c.supplier]["id"], supplierName=e.suppliers[c.supplier]["name"],
                        storeId=e.stores[c.store]["id"], quantityPerTick=c.qty, offeredPrice=c.offer, durationTicks=c.duration,
                        startTick=c.start, endTick=c.end, status=c.status)
                    self.live_rows[c.id] = row, READONLY(row)
                row = self.live_rows[c.id][0]
                row["startTick"], row["status"] = c.start, c.status
            own = self.contracts[t]
            # Every insert receives a higher ID. A deletion alone reduces the count.
            highest = next(reversed(live), 0)
            if len(live) != self.last_count[t] or highest != self.last_id[t]:
                own["contracts"] = tuple(self.live_rows[cid][1] for cid in live)
                self.last_count[t] = len(live)
                self.last_id[t] = highest

    def sync_suppliers(self, e):
        for p, row in enumerate(self.drills):
            row["usedCapacity"] = e.used[p]
            if self.expose_queue:
                row["queuedQuantity"] = 0
            if self.active_names:
                self.active_names[p].clear()
        if self.expose_queue or self.active_names:
            for c in e.live.values():
                if c.start is None and self.expose_queue:
                    self.drills[c.supplier]["queuedQuantity"] += c.qty
                elif c.start is not None and self.active_names:
                    self.active_names[c.supplier].add(e.names[c.team])
            for p, names in enumerate(self.active_names):
                previous = self.drills[p]["activeTeams"]
                if len(names) != len(previous) or not names.issuperset(previous):
                    self.drills[p]["activeTeams"] = tuple(sorted(names))

    def sync_public_stores(self, e, indexes):
        for s in indexes:
            row = self.public_details[s]
            row["rating"] = e.rating[s]
            price, pricing = self.public_prices[s]
            price["price"] = e.price[s]
            row["pricing"] = pricing if e.price[s] else ()
            stock, inventory = self.public_stock[s]
            stock["quantity"] = e.stock[s]
            row["inventory"] = inventory if e.has_stock_row[s] else ()
            financials = self.public_financials[s]
            if financials is not None and financials["tick"] != e.tick:
                financials["tick"] = e.tick
                if "totalRevenue" in financials:
                    financials["totalRevenue"] = e.store_revenue[s]
                if "recentRevenue" in financials:
                    history = e.history[s]
                    recent = sum(history[(e.tick - i) % 10] for i in range(5))
                    financials["recentRevenue"] = recent
                    financials["previousRevenue"] = sum(history) - recent

    def before_step(self, e):
        for c in e.live.values():
            if c.start is not None:
                self.scheduled[c.store] += c.qty


def time_decisions(bot):
    """Measure challenger callback CPU time only on diagnostic replays."""
    timings = {"auction": [], "tick": []}
    for phase in ("auction", "tick"):
        samples = timings[phase]
        with_gc = timings[phase + "_including_gc"] = []
        name = "on_" + phase
        callback = getattr(bot, name)

        def timed(view, decide=callback, observations=samples, gross=with_gc):
            # A real adapter has already decoded these API payloads. Materialize
            # the simulator's lazy copy before measuring the decision itself.
            for key in ("stores", "suppliers", "market", "contracts", "zone-stats",
                        "auctions", "auction", "leaderboard"):
                view.get(key)
            collection_started = collection_ns = 0

            def collection(phase, _info):
                nonlocal collection_started, collection_ns
                if phase == "start":
                    collection_started = time.thread_time_ns()
                else:
                    collection_ns += time.thread_time_ns() - collection_started

            gc.callbacks.append(collection)
            try:
                start = time.thread_time_ns()
                answer = decide(view)
                elapsed = time.thread_time_ns() - start
            finally:
                gc.callbacks.remove(collection)
            gross.append(elapsed)
            observations.append(max(0, elapsed - collection_ns))
            return answer

        setattr(bot, name, timed)
    return timings


def play(field, filename, settings, seed, pin, roster_seed=None, *, announced=True, horizon_prior=None, trace=False, map_data=None, meter=None, auction_only=False, shared_snapshots=False):
    rng = random.Random(stable_seed("seating", seed if roster_seed is None else roster_seed))
    field = list(field)
    rng.shuffle(field)
    # Anonymous names avoid giving bots information about competitor identities.
    names = [f"House {entry[0]:02}" for entry in field]
    bots = []
    for seat, policy, params in field:
        factory = REGISTRY[policy]
        model = isinstance(factory, type) and issubclass(factory, Model)
        args = {"seed": stable_seed("private decisions", seed, seat)} if model else {}
        parameters = inspect.signature(factory).parameters
        horizon = settings["playingTicks"] if horizon_prior is None else horizon_prior
        if announced:
            if model or "ticks" in parameters:
                args["ticks"] = horizon
            elif "playing_ticks" in parameters:
                args["playing_ticks"] = horizon
        if uses_ours_adapter(policy):
            tuning = dict(params.get("params", params))
            if announced:
                tuning["playing_ticks"] = horizon
            args["params"] = tuning
            bots.append(factory(**args))
        else:
            bots.append(factory(**(args | params)))
    if trace:
        challenger = next(i for i, entry in enumerate(field) if entry[0] == 1)
        timings = time_decisions(bots[challenger])
    gm, geometry = map_data if map_data is not None else game_map(filename)
    e = Engine(gm, settings, names, seed)
    e.map_geometry = geometry
    e.connected = [policy!="disconnected" for _,policy,_ in field]
    auctions = [] if trace or meter is not None else None
    timeline=[] if auction_only and meter is not None else None
    auction(e, bots, geometry, seed, auctions, shared_snapshots=shared_snapshots,timeline=timeline)
    auction_spend = [e.cfg["startingBalance"] - b for b in e.balance]
    e.start_play()
    if meter is not None:
        meter.start(e, names.index("House 01"), auctions)
        meter.timeline=timeline
    if auction_only:
        return []
    pinned = set()
    ends = set()
    for seat_pin in (() if pin == "seeded" else pin.split(",")):
        end, policy = seat_pin.split(":", 1)
        if end not in ("first", "last"):
            raise ValueError(f"Unknown pin {pin}")
        candidates = [i for i, entry in enumerate(field) if entry[1] == policy]
        if not candidates:
            raise ValueError(f"Pinned policy {policy} has no seat in this field")
        t = min(candidates, key=lambda i: field[i][0])
        if end in ends or names[t] in pinned:
            raise ValueError(f"Conflicting pins {pin}")
        e.order.remove(t)
        e.order.insert(0 if end == "first" else len(e.order), t)
        ends.add(end)
        pinned.add(names[t])
    feed = TradingFeed(e)
    full_view = [not getattr(b, "compact_trade", type(b) in BUILTIN_TYPES) for b in bots]
    observers = [getattr(bot, "on_response", None) for bot in bots]
    receipts = [{} for _ in bots]
    for t, (_, policy, _) in enumerate(field):
        if uses_ours_adapter(policy):
            def receive(action, status, body, inbox=receipts[t]):
                if status == 400 and body and "duration must not exceed" in body.get("error", ""):
                    inbox["contractError"] = body
            observers[t] = receive
    history = []
    active = [t for t in e.order if e.owned[t] or full_view[t] or (meter is not None and t==meter.team)]
    while True:
        feed.sync(e)
        if e.phase == "FINISHED":
            break
        for t in active:
            if meter is not None and t==meter.team:
                meter.arrival_id = e.next_contract
                if not e.owned[t] and not full_view[t]:
                    continue
            if not e.tick and not getattr(bots[t], "tick_zero", False):
                continue
            v = view(e, t, None, feed.cursor, detached=not shared_snapshots) if full_view[t] else feed.team[t]
            if receipts[t]:
                v = ChainMap(receipts[t].copy(), v)
                receipts[t].clear()
            actions = bots[t].on_tick(v)
            if actions:
                apply_actions(e, t, actions, observers[t])
                # Same-tick cancellations free used capacity immediately for later teams.
                feed.sync_suppliers(e)
                if feed.public_details:
                    feed.sync_public_stores(e, e.owned[t])
        if meter is not None:
            meter.capacity(e)
        feed.before_step(e)
        e.step()
        if meter is not None:
            meter.shop(e)
        if trace:
            history.append(dict(tick=e.tick, balance=e.balance.copy(), prices=e.price.copy(),
                                sold=e.sold.copy(), delivered=e.delivered.copy(), stock=e.stock.copy(),
                                demand=e.demand.copy(), rating=e.rating.copy()))
    gross = [0] * len(names)
    for c in e.contracts.values():
        gross[c.team] += c.qty * c.offer * c.duration
    by_name = {r["teamName"]: r for r in e.standings()}
    rows = []
    for t, (_, policy, params) in enumerate(field):
        r = by_name[names[t]]
        owned = e.owned[t]
        spent = e.cfg["startingBalance"] - auction_spend[t] + e.revenue[t] - e.balance[t]
        rows.append(dict(team=names[t], team_id=e.ids[t], policy=policy, params_id=json.dumps(params, sort_keys=True, separators=(",", ":")),
            pinned=int(names[t] in pinned), net_worth=r["finalScore"], rank=r["rank"], classification="OK" if owned else "DNQ",
            outposts_won=len(owned), auction_spend=auction_spend[t], contract_spend=gross[t], contract_refunds=gross[t] - spent,
            revenue=e.revenue[t], mean_final_rating=round(mean(e.rating[s] for s in owned), 6) if owned else "",
            neighbors=" ".join(sorted({e.names[e.owner[o]] for _, members, _, _ in e.markets
                if any(e.owner[s] == t for s in members) for o in members if e.owner[o] != t})),
            units_sold=feed.sold[t], units_wasted=feed.waste[t], terminal_units=sum(e.stock[s] for s in owned),
            inventory_value=r["inventoryValue"], live_refund=r["contractRefundValue"]))
    if trace:
        return rows, dict(names=names, owners=e.owner, auctions=auctions, history=history, shelves=e.shelves,
                          callback_ns={k: {"max": max(v, default=0),
                                           "p99": sorted(v)[int(.99*(len(v)-1))] if v else 0}
                                       for k, v in timings.items()},
                          zones=[(pop, members) for pop, members, _, _ in e.markets],
                          reservation=e.reservation, minimum=e.minimum,
                          demand_per_customer=e.cfg["demandPerCustomer"],
                          initial_rating=e.cfg["initialRating"],
                          queue_expiry=[sum(c.qty * c.offer * c.duration for c in e.contracts.values()
                                            if c.team == t and c.start is None and c.status == "EXPIRED")
                                        for t in range(len(names))],
                          queue_penalty=[sum(c.qty * c.offer * c.duration * e.cfg["contractCancelPenaltyPercent"] // 100
                                             for c in e.contracts.values() if c.team == t and c.start is None
                                             and c.status == "CANCELLED") for t in range(len(names))])
    return rows


def roster(spec, seed, challenger):
    field = []
    for entry in spec["field"]:
        entry = {"policy": entry} if isinstance(entry, str) else entry
        name = entry["policy"]
        if name == "$challenger":
            if isinstance(challenger, dict):
                entry = entry | challenger
                name = entry["policy"]
            else:
                name = challenger
        count = entry.get("count", 1)
        if type(count) is not int or count < 0:
            raise ValueError(f"Invalid seat count for {name}: {count}")
        for _ in range(count):
            field.append((name, entry.get("params", {})))
    for group in spec.get("pools", []):
        pool = group["policies"]
        # Balanced cyclic sample, varying the remainder across seeds.
        if not pool or type(group["seats"]) is not int or group["seats"] < 0:
            raise ValueError(f"Invalid roster pool {group}")
        start = (seed * group["seats"]) % len(pool)
        field.extend((pool[(start + i) % len(pool)], {}) for i in range(group["seats"]))
    for name, params in field:
        if name not in REGISTRY or not isinstance(params, dict):
            raise ValueError(f"Unknown policy or invalid parameters: {name} {params}")
    return [(i + 1, name, params) for i, (name, params) in enumerate(field)]


def jobs(spec):
    if "fields" in spec:
        serial = 0
        for field in spec["fields"]:
            variant = dict(spec, field=field)
            del variant["fields"]
            for _, *args in jobs(variant):
                serial += 1
                yield serial, *args
        return
    filters = spec.get("maps", "default")
    if filters == "default":
        maps = [{"file": "default", "family": "kit_default", "teams": None, "seed": 0}]
    else:
        unknown = set(filters) - {"family", "teams", "seed", "cycle"}
        if unknown:
            raise ValueError(f"Unknown map filters: {sorted(unknown)}")
        maps = json.loads((MAPS / "index.json").read_text())
        for key in ("family", "teams", "seed"):
            allowed = filters.get(key)
            if allowed is not None:
                allowed = allowed if isinstance(allowed, list) else [allowed]
                maps = [m for m in maps if m[key] in allowed]
    seeds = spec.get("seeds", 1)
    seeds = list(range(1, seeds + 1)) if isinstance(seeds, int) else seeds
    settings = spec.get("settings", {})
    axes = spec.get("sweep", {})
    serial = 0
    def values(value):
        return value if isinstance(value, (list, tuple)) else [value]

    combinations = product(
        product(*(values(axis) for axis in axes.values())),
        seeds,
        values(spec.get("challengers", [""])),
        values(spec.get("tick_order", "seeded")),
        values(spec.get("round_lengths", settings.get("playingTicks", 50))),
        values(spec.get("auction_modes", settings.get("auctionStrategy", "SEQUENTIAL"))),
    )
    for vals, seed, challenger, pin, ticks, mode in combinations:
        field = roster(spec, seed, challenger)
        cfg = settings | dict(playingTicks=ticks, auctionStrategy=mode) | dict(zip(axes, vals))
        eligible = [m for m in maps if m["teams"] in (None, len(field))]
        if not eligible:
            raise ValueError(f"No maps match {len(field)} seats and {filters}")
        if isinstance(filters, dict) and filters.get("cycle", False):
            families = sorted({m["family"] for m in eligible})
            groups = [[m for m in eligible if m["family"] == f] for f in families]
            eligible = [g[seeds.index(seed) % len(g)] for g in groups]
        for m in eligible:
            serial += 1
            yield serial, field, m, cfg, seed, pin, challenger, spec.get("competition", False)


def worker(job):
    serial, field, m, cfg, seed, pin, challenger, competition = job
    label = challenger.get("label", challenger["policy"]) if isinstance(challenger, dict) else challenger
    rows, rounds = [], []
    for rnd in range(1, 4 if competition else 2):
        game_seed = stable_seed(seed, rnd, m["file"])
        teams = play(field, m["file"], cfg, game_seed, pin, stable_seed(seed, m["file"]) if competition else None)
        avg = mean(x["net_worth"] for x in teams)
        for r in teams:
            r.update(match=f"{serial}.{rnd}", competition=serial if competition else "", round=rnd, map=m["file"],
                family=m["family"], map_seed=m["seed"], teams=len(field), ticks=cfg["playingTicks"], mode=cfg["auctionStrategy"],
                seed=seed, game_seed=game_seed, tick_order=pin, challenger=label, relative=r["net_worth"] / avg if avg else 1,
                settings_id=json.dumps(cfg, sort_keys=True, separators=(",", ":")))
        rows += teams
        if competition:
            rounds.append({"standings": [dict(teamName=r["team"], teamId=r["team_id"], finalScore=r["net_worth"],
                                 classificationStatus=None if r["classification"] == "OK" else r["classification"]) for r in teams]})
    if competition:
        standings = competition_standings(rounds)
        ranks, previous = {}, None
        for i, r in enumerate(standings, 1):
            key = r["classificationStatus"], r["overallScore"]
            if key != previous:
                rank, previous = i, key
            ranks[r["teamName"]] = rank, r["overallScore"], r["classificationStatus"] or "OK"
        for r in rows:
            r["competition_rank"], r["competition_score"], r["competition_classification"] = ranks[r["team"]]
    return rows


def summary_tables(groups, level="##"):
    lines = []
    for axis in ("All", "family", "ticks", "teams"):
        splits = {s for k, s, _ in groups if k == axis}
        for split in sorted(splits, key=int if axis in ("ticks", "teams") else str):
            heading = f"{axis} {split}" if axis != "All" else "Overall"
            lines.extend([f"{level} {heading}", "",
                          "| Policy | N | Mean rank | Relative worth | Wins | Top 3 | DNQ | Tail |",
                          "|---|---:|---:|---:|---:|---:|---:|---:|"])
            parsed = []
            for (k, s, policy), samples in groups.items():
                if (k, s) != (axis, split):
                    continue
                ranks, rel, dnqs = zip(*samples)
                tail = mean(sorted(rel)[:math.ceil(.1 * len(rel))])
                wins = mean(r == 1 for r in ranks)
                podiums = mean(r <= 3 for r in ranks)
                rank = mean(ranks)
                row = (f"| {policy} | {len(ranks)} | {rank:.2f} | {mean(rel):.3f} | "
                       f"{wins:.1%} | {podiums:.1%} | {mean(dnqs):.1%} | {tail:.3f} |")
                parsed.append((rank, row))
            lines.extend(row for _, row in sorted(parsed))
            lines.append("")
    return lines


def add_sample(groups, row, sample):
    for axis in ("All", "family", "ticks", "teams"):
        groups[(axis, row.get(axis, "all"), row["policy"])].append(sample)


def summarize(path, destination=None):
    groups = defaultdict(list)
    competitions = defaultdict(list)
    with path.open() as f:
        for row in csv.DictReader(f):
            sample = (int(row["rank"]), float(row["relative"]), row["classification"] == "DNQ")
            add_sample(groups, row, sample)
            if row.get("competition") and row["round"] == "1":
                competitions[row["competition"]].append(row)
    lines = [
        "# Tournament summary", "",
        "Ranks are per match. Relative worth is score divided by the match mean. Tail is the mean "
        "relative worth of the lowest 10% of team appearances, rounded up. Each team at a qualifying "
        "rank receives full win or top-three credit, including ties. Rates include DNQs.", "",
    ]
    lines.extend(summary_tables(groups))
    if competitions:
        groups.clear()
        for teams in competitions.values():
            avg = mean(int(r["competition_score"]) for r in teams)
            for row in teams:
                relative = int(row["competition_score"]) / avg if avg else 1
                add_sample(groups, row, (int(row["competition_rank"]), relative,
                                         row["competition_classification"] == "DNQ"))
        lines.extend(["## Three-round competitions", "",
                      "Each house contributes once per competition. Relative worth uses "
                      "summed score and DNQ is the worst classification across all three rounds.", ""])
        lines.extend(summary_tables(groups, "###"))
    (destination or path.with_name("summary.md")).write_text("\n".join(lines))


def run(spec, workers=None):
    name = spec["name"]
    if not name or Path(name).name != name or name in (".", ".."):
        raise ValueError("Name must be a directory basename")
    out = OUTPUT / name
    out.mkdir(parents=True, exist_ok=True)
    if os.name == "nt":
        return run_grid(spec, workers, out)
    import fcntl
    fd = os.open(out, os.O_RDONLY)
    try:
        # Same-name invocations serialize even when they use different specs.
        fcntl.flock(fd, fcntl.LOCK_EX)
        return run_grid(spec, workers, out)
    finally:
        os.close(fd)


def run_grid(spec, workers, out):
    name = spec["name"]
    tasks = list(jobs(spec))
    if not tasks:
        raise ValueError("Empty experiment")
    if workers is None:
        workers = spec.get("workers", max(1, (os.cpu_count() or 1) - 1))
    if workers < 1:
        raise ValueError("workers must be positive")
    path = out / "results.csv"
    start = time.monotonic()
    count = 0
    with ProcessPoolExecutor(min(workers, len(tasks))) as pool, path.with_suffix(".partial").open("w") as f:
        writer = None
        for rows in pool.map(worker, tasks, chunksize=1):
            if writer is None:
                writer = csv.DictWriter(f, fieldnames=rows[0])
                writer.writeheader()
            writer.writerows(rows)
            count += rows[-1]["round"]
            if count % 30 == 0:
                print(f"{name} {count} matches in {time.monotonic()-start:.1f}s", flush=True)
    partial = path.with_suffix(".partial")
    summary = out / "summary.partial"
    summarize(partial, summary)
    partial.replace(path)
    summary.replace(out / "summary.md")
    elapsed = time.monotonic() - start
    if os.name == "nt":
        print(f"{name}: {count} matches in {elapsed:.2f}s", flush=True)
        return
    import resource
    peak = resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss
    parent_peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    print(f"{name}: {count} matches, {workers} workers, {elapsed:.2f}s, {60*count/elapsed:.2f} matches/min, "
          f"conservative RSS bound {(peak*min(workers,len(tasks))+parent_peak)/1024:.0f} MiB", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("spec", type=Path, nargs="+")
    parser.add_argument("--workers", type=int)
    args = parser.parse_args()
    for path in args.spec:
        data = path.read_text()
        run(tomllib.loads(data) if path.suffix == ".toml" else json.loads(data), args.workers)


if __name__ == "__main__":
    main()
