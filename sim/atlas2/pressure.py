"""PressureBot: a rival defined by the pressure it puts on us, not by trying to win.

It touches our net worth only through three channels:
  1. the auction     (a_*): what lots cost, whether any are left;
  2. the drills      (d_*): how much capacity it holds, when, at what offered price;
  3. shared zones    (o_*): its price, stock and so its rating in our zones.

Player-visible data only (the `view` mapping the simulator passes). Stdlib only.
Parameters live in one flat JSON dict `params`; every key is optional.

Defaults (name: default, meaning)
  seed 0              int, all randomness is derived from it with sha256 (never hash()).
  a_want 1            0|1|2 outposts it tries to own (counts owned plus currently leading).
  a_cap 0.10          per-lot cap as a share of its starting cash (0.005..1).
  a_value_mult None   float or null; if set cap = min(share cap, mult * lot value),
                      lot value = shelfCapacity * (sum of zone populations * 1.5 / zone store count)
                      (zone store count from the map geometry; 1 when unknown).
  a_lots "early"      early (any lot) | best (value in top third of the map) |
                      late (only once fewer than half of the lots remain) |
                      hot (zones with high closing prices so far, or lot already contested) |
                      random (each lot with probability 0.3, seeded per lot).
  a_style "raise"     open_high (one bid at the cap as soon as the lot opens) |
                      raise (minimum raises up to the cap) |
                      late (one bid at the cap in the last second before endsAtEpochMs).
  d_share 0.0         0..3, units per tick it tries to hold as a share of the TOTAL capacity of all
                      drills (0 = only what its own outposts sell; above 1 = more than exists, queues).
  d_which "cheap"     cheap | spread (round robin) | busy (drill with most usedCapacity).
                      Layer one fills a drill up to its capacity, then the next; beyond that it stacks.
  d_when "free"       tick0 (orders at tick 0 and in renewal waves every d_len ticks) |
                      stagger (own outposts start at a seeded tick in 0..39, extra holding ramps over 40 ticks) |
                      free (every tick, only sizes that activate at once on free capacity).
  d_len 0.5           0.1..1 share of the maximum contract duration.
  d_premium 0.0       0..0.5 share above list price offered.
  d_cancel False      cancel queued orders that did not activate within 3 ticks, then re-order.
  o_level 0.8         about -0.9..1.5: price = cost + level * (monopoly - cost), cost = cheapest list price,
                      monopoly = (reservation + cost) / 2, reservation = 3 * mean list price.
  o_move "fixed"      fixed | slide (level to -0.5 over the round) | undercut (1 below the cheapest visible
                      rival price in its zones, else fixed) | follow (mean visible rival price, else fixed) |
                      saw (period 20: level down to level-0.6) | shock (price 1 for 10 ticks at a seeded
                      time) | dump_end (price 1 for the last 10% of the round).
  o_stock "full"      full (keeps its shelf supplied with its estimated sales) | sparse (a third of that).
Constructor: PressureBot(params=None, playing_ticks=None); 500 ticks and fraction 0.1 are assumed when
unknown, and a "duration must not exceed the limit of N ticks" reply is learned through on_response.
"""
from __future__ import annotations

import hashlib
import json
import math
import random
import re

DEFAULTS = dict(
    seed=0, a_want=1, a_cap=0.10, a_value_mult=None, a_lots="early", a_style="raise",
    d_share=0.0, d_which="cheap", d_when="free", d_len=0.5, d_premium=0.0, d_cancel=False,
    o_level=0.8, o_move="fixed", o_stock="full",
)
CHOICES = dict(
    a_lots=("early", "best", "late", "hot", "random"),
    a_style=("open_high", "raise", "late"),
    d_which=("cheap", "spread", "busy"),
    d_when=("tick0", "stagger", "free"),
    o_move=("fixed", "slide", "undercut", "follow", "saw", "shock", "dump_end"),
    o_stock=("full", "sparse"),
)
LIMIT = re.compile(r"duration must not exceed the limit of (\d+) ticks")
ELASTICITY_K = 3.0
DEMAND_PER_CUSTOMER = 1.5


def _rng(*parts):
    digest = hashlib.sha256(json.dumps(parts).encode()).digest()
    return random.Random(int.from_bytes(digest[:8], "big"))


def _num(value, lo, hi, default):
    try:
        x = float(value)
    except (TypeError, ValueError):
        return default
    if x != x:
        return default
    return min(hi, max(lo, x))


def clean_params(params):
    p = dict(DEFAULTS)
    raw = params if isinstance(params, dict) else {}
    for key, default in DEFAULTS.items():
        if key in raw:
            p[key] = raw[key]
    p["seed"] = int(_num(p["seed"], -2**62, 2**62, 0))
    p["a_want"] = int(_num(p["a_want"], 0, 2, 1))
    p["a_cap"] = _num(p["a_cap"], 0.005, 1.0, 0.10)
    if p["a_value_mult"] is not None:
        p["a_value_mult"] = _num(p["a_value_mult"], 0.0, 1e9, None)
    p["d_share"] = _num(p["d_share"], 0.0, 3.0, 0.0)
    p["d_len"] = _num(p["d_len"], 0.1, 1.0, 0.5)
    p["d_premium"] = _num(p["d_premium"], 0.0, 0.5, 0.0)
    p["d_cancel"] = bool(p["d_cancel"])
    p["o_level"] = _num(p["o_level"], -0.9, 1.5, 0.8)
    for key, options in CHOICES.items():
        if p[key] not in options:
            p[key] = DEFAULTS[key]
    return p


class PressureBot:
    tick_zero = True

    def __init__(self, params=None, playing_ticks=None):
        self.p = clean_params(params)
        self.T = int(playing_ticks) if playing_ticks else 500
        self.T_known = bool(playing_ticks)
        self.maxdur = max(1, min(self.T, math.floor(self.T * 0.1)))
        self.timers = (1000,) if self.p["a_style"] == "late" else ()
        self.name = ""
        self.balance_start = 100000
        self.cooldown = 500
        self.min_bid, self.max_bid = 1, 1000000
        self.shelf, self.pop, self.zones_of, self.members = {}, {}, {}, {}
        self.value, self.threshold = {}, 0.0
        self.total_lots = 0
        self.seen_lots, self.last_high, self.lot_zones, self.closings = {}, {}, {}, []
        self.zone_close = {}
        self.done_rounds, self.decision, self.last_bid_ms = set(), {}, float("-inf")
        self.drills, self.total_cap, self.cap_of, self.list_of = [], 0, {}, {}
        self.reservation, self.cost_min = 1.0, 1
        self.last_price, self.queued_since = {}, {}
        self.snap, self.snap_tick, self.rr = {}, -99, 0
        self.stagger_at = {}
        self.shock_at = _rng(self.p["seed"], "shock").randint(20, max(21, self.T - 30))
        self.stale = False

    # ---------------------------------------------------------------- setup
    def reset(self, view):
        try:
            self._reset(view)
        except Exception:
            self.stale = True

    def _reset(self, view):
        self.name = view["me"]["teamName"]
        settings = view.get("auctionSettings") or {}
        self.balance_start = settings.get("startingBalance", 100000)
        self.cooldown = settings.get("bidCooldownMs", 500)
        self.min_bid = settings.get("minBid", 1)
        self.max_bid = settings.get("maxBid", 1000000)
        self.shelf = {r["name"]: r["shelfCapacity"] for r in view["storeDetails"]}
        self.total_lots = len(self.shelf)
        self.pop = {z["name"]: z["population"] for z in view["zones"]}
        geometry = (view.get("map") or {}).get("data") or {}
        for s in geometry.get("stores", ()):
            self.zones_of[s["name"]] = tuple(s.get("zones", ()))
        self._members()
        self._drills(view)
        for n in self.shelf:
            self.value[n] = self._lot_value(n, self.shelf[n], self.zones_of.get(n, ()))
        vals = sorted(self.value.values())
        self.threshold = vals[(2 * len(vals)) // 3] if vals else 0.0
        rng = _rng(self.p["seed"], "stagger")
        self.stagger_at = {n: rng.randint(0, 39) for n in sorted(self.shelf)}

    def _members(self):
        self.members = {}
        for name, zs in self.zones_of.items():
            for z in zs:
                self.members.setdefault(z, []).append(name)

    def _drills(self, view):
        rows = sorted(view["suppliers"], key=lambda d: (d["pricePerUnit"], d["id"]))
        self.drills = [d["id"] for d in rows]
        self.cap_of = {d["id"]: d["capacityPerTick"] for d in rows}
        self.list_of = {d["id"]: d["pricePerUnit"] for d in rows}
        self.total_cap = sum(self.cap_of.values())
        if rows:
            self.cost_min = rows[0]["pricePerUnit"]
            self.reservation = max(1.0, ELASTICITY_K * sum(self.list_of.values()) / len(rows))

    def _lot_value(self, name, shelf, zone_names):
        total = sum(self.pop.get(z, 0) for z in zone_names)
        members = max(1, min((len(self.members.get(z, ())) or 1 for z in zone_names), default=1))
        return shelf * total * DEMAND_PER_CUSTOMER / members

    # ------------------------------------------------------------- auction
    def on_auction(self, view):
        try:
            return self._on_auction(view)
        except Exception:
            return None

    def _observe(self, rounds):
        open_ids = {a["roundId"] for a in rounds}
        for rid in [r for r in self.last_high if r not in open_ids]:
            high, zones = self.last_high.pop(rid)
            if high > 0:
                self.closings.append(high)
                for z in zones:
                    self.zone_close[z] = max(self.zone_close.get(z, 0), high)
        for a in rounds:
            self.last_high[a["roundId"]] = (a["currentHighBid"], tuple(a.get("zoneNames", ())))
            self.seen_lots.setdefault(a["storeName"], len(self.seen_lots))
            self.lot_zones[a["storeName"]] = tuple(a.get("zoneNames", ()))

    def _lot_ok(self, a, remaining_lots):
        mode, name = self.p["a_lots"], a["storeName"]
        if mode == "early":
            return True
        if mode == "random":
            return _rng(self.p["seed"], "lot", name).random() < 0.3
        value = self.value.get(name)
        if value is None:
            value = self._lot_value(name, a["shelfCapacity"], a.get("zoneNames", ()))
        if mode == "best":
            return value >= self.threshold
        if mode == "late":
            return remaining_lots * 2 < self.total_lots
        if a["currentHighBid"] > 0:
            return True
        if len(self.closings) < 2:
            return False
        zones = a.get("zoneNames", ())
        ranked = sorted(self.closings)
        median = ranked[len(ranked) // 2]
        prices = [self.zone_close[z] for z in zones if z in self.zone_close]
        return bool(prices) and max(prices) >= median

    def _cap(self, a, balance):
        cap = self.p["a_cap"] * self.balance_start
        if self.p["a_value_mult"] is not None:
            value = self.value.get(a["storeName"])
            if value is None:
                value = self._lot_value(a["storeName"], a["shelfCapacity"], a.get("zoneNames", ()))
            cap = min(cap, self.p["a_value_mult"] * value)
        return int(min(cap, balance, self.max_bid))

    def _on_auction(self, view):
        if self.stale or self.p["a_want"] <= 0:
            return None
        a = view["auction"]
        rounds = view.get("auctions") or [a]
        self._observe(rounds)
        rid = a["roundId"]
        if rid in self.done_rounds or a["currentLeader"] == self.name:
            return None
        owned = len(view["market"]["stores"])
        leading = sum(1 for r in rounds if r["currentLeader"] == self.name)
        if owned + leading >= self.p["a_want"]:
            return None
        now = view.get("nowMs")
        remaining_lots = self.total_lots - (len(self.seen_lots) - len(rounds))
        if self.p["a_lots"] == "hot":
            ok = self._lot_ok(a, remaining_lots)
        else:
            if rid not in self.decision:
                self.decision[rid] = self._lot_ok(a, remaining_lots)
            ok = self.decision[rid]
        if not ok:
            return None
        balance = view["me"]["balance"]
        cap = self._cap(a, balance)
        floor = max(self.min_bid, a["currentHighBid"] + 1)
        style = self.p["a_style"]
        if style == "late":
            left = a["endsAtEpochMs"] - now if now is not None else None
            if left is None or left > 1000:
                return None
            amount = cap
        elif style == "open_high":
            amount = cap
        else:
            if now is not None and now - self.last_bid_ms < self.cooldown:
                return None
            amount = floor
        if amount < floor or amount > cap:
            return None
        if now is not None:
            self.last_bid_ms = now
        return int(amount)

    def on_bid_result(self, rid, amount, status):
        if status == 200 and self.p["a_style"] != "raise":
            self.done_rounds.add(rid)

    # ---------------------------------------------------------------- play
    def on_response(self, action, status, body):
        try:
            if status == 400 and isinstance(body, dict):
                m = LIMIT.search(str(body.get("error", "")))
                if m:
                    self.maxdur = max(1, int(m[1]))
        except Exception:
            pass

    def on_tick(self, view):
        try:
            return self._on_tick(view)
        except Exception:
            return []

    def _on_tick(self, view):
        if view.get("phase") != "PLAYING" or self.stale:
            return []
        tick = view.get("tick") or 0
        mine = view["market"]["stores"]
        if not mine:
            return []
        self._refresh(view, tick)
        acts, prices = [], {}
        for s in mine:
            price = self._price(s, tick)
            prices[s["storeName"]] = price
            if self.last_price.get(s["storeId"]) != price:
                self.last_price[s["storeId"]] = price
                acts.append(dict(type="price", storeId=s["storeId"], price=price,
                                 productCategory="PRODUCE", qualityTier="STANDARD"))
        if self.T - tick >= 4 and self.drills:
            self._contracts(view, tick, mine, prices, acts)
        return acts

    def _refresh(self, view, tick):
        """Snapshot of every store (owner, rating, visible price); refreshed every 10 ticks, every 3 when prices are followed."""
        every = 3 if self.p["o_move"] in ("undercut", "follow") else 10
        if tick - self.snap_tick < every and self.snap:
            return
        self.snap_tick = tick
        self.snap = {s["name"]: s for s in view["stores"]}
        if not self.members:
            stats = view.get("zone-stats") or {}
            for z in stats.get("zones", ()):
                for s in z["stores"]:
                    self.zones_of[s["storeName"]] = self.zones_of.get(s["storeName"], ()) + (z["zoneName"],)
                self.pop.setdefault(z["zoneName"], z["population"])
            self._members()

    def _rivals(self, name):
        found = []
        for z in self.zones_of.get(name, ()):
            for other in self.members.get(z, ()):
                s = self.snap.get(other)
                if s and other != name and s.get("owner") not in (None, self.name):
                    for row in s.get("pricing") or ():
                        if row.get("price"):
                            found.append(row["price"])
        return found

    def _level_price(self, level):
        monopoly = (self.reservation + self.cost_min) / 2
        return max(1, min(1000000, int(round(self.cost_min + level * (monopoly - self.cost_min)))))

    def _price(self, store, tick):
        p, move, level = self.p, self.p["o_move"], self.p["o_level"]
        T = self.T
        if move == "slide":
            level = level + (-0.5 - level) * min(1.0, tick / max(1, T))
        elif move == "saw":
            level = level - 0.6 * ((tick % 20) / 20)
        elif move == "shock" and self.shock_at <= tick < self.shock_at + 10:
            return 1
        elif move == "dump_end" and tick >= 0.9 * T:
            return 1
        elif move in ("undercut", "follow"):
            seen = self._rivals(store["storeName"])
            if seen:
                if move == "undercut":
                    return max(1, min(seen) - 1)
                return max(1, int(round(sum(seen) / len(seen))))
        return self._level_price(level)

    def _need(self, store, price):
        """Estimated units per tick the store sells at this price (the engine's customer split)."""
        frac = max(0.0, 1.0 - price / self.reservation)
        name = store["storeName"]
        zones = self.zones_of.get(name)
        if not zones:
            return max(1, store["shelfCapacity"] // 10) * frac
        demand = 0.0
        for z in zones:
            total = 0.0
            for other in self.members.get(z, ()):
                s = self.snap.get(other)
                if other == name:
                    total += store["rating"]
                elif s and s.get("owner") is not None:
                    total += s["rating"]
            if total > 0:
                demand += self.pop.get(z, 0) * store["rating"] / total * DEMAND_PER_CUSTOMER
        return demand * frac

    def _contracts(self, view, tick, mine, prices, acts):
        p = self.p
        rows = view["contracts"]["contracts"]
        dur = max(1, int(p["d_len"] * self.maxdur))
        dur = min(dur, self.T - tick - 1)
        if dur < 1:
            return
        # Queued bookkeeping and optional cancellation.
        alive = set()
        kept = []
        for c in rows:
            cid = c["contractId"]
            alive.add(cid)
            if c["status"] == "QUEUED":
                first = self.queued_since.setdefault(cid, tick)
                if p["d_cancel"] and tick - first >= 3:
                    acts.append(dict(type="cancel", contractId=cid))
                    continue
            kept.append(c)
        for cid in [k for k in self.queued_since if k not in alive]:
            del self.queued_since[cid]
        if len(kept) >= 250:
            return
        held_store, held_drill, total_held = {}, {}, 0
        for c in kept:
            q = c["quantityPerTick"]
            held_store[c["storeId"]] = held_store.get(c["storeId"], 0) + q
            held_drill[c["supplierId"]] = held_drill.get(c["supplierId"], 0) + q
            total_held += q
        when = p["d_when"]
        if when == "tick0" and not (tick == 0 or tick % dur == 0):
            return
        scale = 1.0 if p["o_stock"] == "full" else 1 / 3
        plan = []
        for s in mine:
            if when == "stagger" and tick < self.stagger_at.get(s["storeName"], 0):
                continue
            need = math.ceil(self._need(s, prices[s["storeName"]]) * scale - 1e-9)
            deficit = need - held_store.get(s["storeId"], 0)
            if need > 0 and deficit >= max(1, math.ceil(0.15 * need)):
                plan.append((s["storeId"], deficit, False))
        hoard = p["d_share"] * self.total_cap
        if when == "stagger":
            hoard *= min(1.0, (tick + 1) / 40)
        extra = hoard - total_held - sum(q for _, q, _ in plan) if hoard > 0 else 0
        if extra >= 1:
            big = max(mine, key=lambda s: (s["shelfCapacity"], s["storeId"]))
            plan.append((big["storeId"], int(extra), True))
        if not plan:
            return
        used = {d["id"]: d["usedCapacity"] for d in view["suppliers"]}
        free_mode = when == "free"
        balance = view["me"]["balance"]
        for sid, qty, lumpy in plan:
            balance = self._place(sid, qty, dur, used, held_drill, balance, free_mode, acts,
                                  lumpy and tick % 10 != 0)

    def _order_of_drills(self, used, held):
        which = self.p["d_which"]
        ids = self.drills
        if which == "busy":
            return sorted(ids, key=lambda d: (-used.get(d, 0), self.list_of[d], d))
        if which == "spread":
            n = len(ids)
            return [ids[(self.rr + i) % n] for i in range(n)]
        return ids

    def _place(self, sid, qty, dur, used, held, balance, free_mode, acts, lumpy=False):
        # lumpy: extra holding is only bought in chunks of at least half the wanted size (avoids tiny contracts)
        mark = len(acts)
        while qty > 0 and len(acts) - mark < 40:
            order = self._order_of_drills(used, held)
            pick = room = None
            for d in order:
                cap = self.cap_of[d]
                left = cap - held.get(d, 0)
                if free_mode:
                    left = min(left, cap - used.get(d, 0))
                if left >= 1 and not (self.p["d_cancel"] and cap - used.get(d, 0) < 1):
                    pick, room = d, left
                    break
            if pick is None and not free_mode:
                pick, room = order[0], self.cap_of[order[0]]
            if pick is None:
                break
            offer = int(math.ceil(self.list_of[pick] * (1 + self.p["d_premium"]) - 1e-9))
            q = min(qty, room, max(0, balance // (offer * dur)))
            if q < 1 or (lumpy and q < min(qty, room) * 0.5):
                break
            acts.append(dict(type="contract", storeId=sid, supplierId=pick, quantityPerTick=int(q),
                             durationTicks=int(dur), offeredPrice=offer))
            balance -= q * offer * dur
            qty -= q
            held[pick] = held.get(pick, 0) + q
            used[pick] = used.get(pick, 0) + q
            self.rr += 1
        return balance


def selfcheck():
    """Tiny smoke test: python -m sim.atlas2.pressure"""
    c = clean_params({"o_move": "nope", "a_cap": 7, "d_share": -1})
    assert c["o_move"] == "fixed" and c["a_cap"] == 1.0 and c["d_share"] == 0.0
    b = PressureBot(params={"a_style": "late"}, playing_ticks=100)
    assert b.timers == (1000,) and b.maxdur == 10
    b.on_response({}, 400, {"error": "Contract duration must not exceed the limit of 7 ticks"})
    assert b.maxdur == 7
    assert b.on_tick({}) == [] and b.on_auction({}) is None
    assert b._level_price(0) >= 1
    return True


if __name__ == "__main__":
    print("selfcheck", selfcheck())
