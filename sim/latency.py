"""Opt-in network delay for the simulated auction.

Nothing imports this module by default and sim/tournament.py is unchanged, so every existing run
keeps its results. A match gets delays only when it is played through `play(..., latency=Latency(...))`
below, or inside `with enabled(model):`.

What a delay does, per seat:
  * a snapshot the server publishes at time p reaches the seat at p + inbound (in order, like one SSE stream);
  * a bid decided at time t lands at t + outbound; a bid that lands at or after the close is lost (409);
  * a bid that landed is visible to the others only in the next publish on the poll grid (250 ms) after it landed;
  * the bid's answer reaches the seat at landing + back.
Local timers (a bot's `timers`) fire on the bot's own clock, without delay, on its latest delivered snapshot.

With every delay at 0 the code path is the original auction, step for step (sim/test_latency.py checks it).

Delays are whole milliseconds, drawn per bid and per snapshot from seeded per-seat streams. The default tables are the
5 Dec trial round trips measured on the venue network (56 bids and 168 state probes during auctions,
seven of our bots at once): see docs/SPEED-BENCHMARK.md.
"""
from collections import Counter
from contextlib import contextmanager
from dataclasses import dataclass, replace
from functools import partial
import heapq
import math
import random

from . import run_match, tournament
from .run_match import price_awards, stable_seed, view

# One-way milliseconds as 21 quantiles (0 %, 5 %, ... 100 %), sampled with linear interpolation.
BID_HALF = (18, 22, 29, 32, 49, 56, 56, 61, 67, 81, 87, 91, 95, 101, 103, 105, 129, 140, 167, 207, 386)   # bid round trip / 2
PROBE_HALF = (27, 36, 40, 42, 43, 45, 47, 49, 51, 53, 54, 55, 55, 58, 59, 62, 72, 82, 101, 144, 202)     # state read round trip / 2
# Extra milliseconds a bid took over the state read of the same round, for the 41 % of bids that took 100 ms more.
BID_EXCESS = (100, 101, 124, 130, 131, 152, 203, 205, 315, 327, 669)
BID_EXCESS_CHANCE = .41


def draw(spec, rng):
    """A delay in ms from a constant, a quantile table or a callable taking the seat's generator."""
    if callable(spec):
        return max(0., float(spec(rng)))
    if isinstance(spec, (int, float)):
        return max(0., float(spec))
    position = rng.random() * (len(spec) - 1)
    low = int(position)
    high = min(low + 1, len(spec) - 1)
    return max(0., spec[low] + (spec[high] - spec[low]) * (position - low))


@dataclass(frozen=True)
class Profile:
    """One seat's network. Each field is a constant, a quantile table or a callable(rng) in ms."""
    inbound: object = 0          # publish -> the seat sees the snapshot
    outbound: object = 0         # bid decided -> bid lands at the server
    back: object = 0             # bid landed -> the seat gets the answer
    spike_chance: float = 0.     # share of bids (only bids) that also take `spike`
    spike: object = 0            # extra outbound ms of such a bid
    scale: float = 1.            # multiplies every delay, to try a slower or faster network

    def scaled(self, factor):
        return replace(self, scale=self.scale * factor)


ZERO = Profile()
# Half the measured bid round trip each way: the plain reading of the trial numbers.
VENUE = Profile(inbound=PROBE_HALF, outbound=BID_HALF, back=PROBE_HALF)
# State reads stay healthy, 41 % of bids take a heavy extra delay on the way in: the pessimistic reading.
VENUE_SPIKY = Profile(inbound=PROBE_HALF, outbound=PROBE_HALF, back=PROBE_HALF,
                      spike_chance=BID_EXCESS_CHANCE, spike=BID_EXCESS)
PROFILES = {"zero": ZERO, "venue": VENUE, "venue_spiky": VENUE_SPIKY}


class Latency:
    """Delay model for one or more matches. `seats` maps a house name ("House 03") to its own Profile;
    `pick(name, bot)` may return a Profile for a seat (or None for the default)."""

    def __init__(self, profile=VENUE, *, seed=0, seats=None, pick=None):
        self.profile = profile
        self.seed = seed
        self.seats = dict(seats or {})
        self.pick = pick
        self.bids = []     # one row per bid sent, in landing order
        self.lots = []     # one row per closed lot
        self.stats = {}    # house name -> Counter(sent, accepted, late, too_low, cooldown, other)

    def begin(self, names, bots, seed):
        self.names = names
        self.match = seed
        self.profiles = []
        self.streams = []
        for name, bot in zip(names, bots):
            chosen = self.seats.get(name) or (self.pick(name, bot) if self.pick else None) or self.profile
            self.profiles.append(chosen)
            # Separate streams: what a seat bids does not shift the delays of its snapshots.
            self.streams.append({kind: random.Random(stable_seed("latency", self.seed, seed, name, kind))
                                 for kind in ("inbound", "outbound", "back")})
            self.stats.setdefault(name, Counter())

    def inbound(self, t):
        p = self.profiles[t]
        return round(p.scale * draw(p.inbound, self.streams[t]["inbound"]))

    def outbound(self, t):
        p, rng = self.profiles[t], self.streams[t]["outbound"]
        delay = draw(p.outbound, rng)
        if p.spike_chance and rng.random() < p.spike_chance:
            delay += draw(p.spike, rng)
        return round(p.scale * delay)

    def back(self, t):
        p = self.profiles[t]
        return round(p.scale * draw(p.back, self.streams[t]["back"]))


LAND, RESULT, DELIVER = 0, 1, 2   # at the same instant: bids land, answers arrive, then snapshots


def auction(e, bots, geometry, seed, history=None, *, shared_snapshots=False, timeline=None, model):
    """sim.tournament.auction with the delays of `model`. Same arguments, same engine calls."""
    cursor = [[0, 0] for _ in bots]
    builtins = [getattr(b, "compact_auction", type(b) in tournament.BUILTIN_TYPES) for b in bots]
    for t, b in enumerate(bots):
        initial = view(e, t, None, cursor)
        initial["map"]["data"] = geometry
        b.reset(initial)
    e.start_auction()
    model.begin(e.names, bots, seed)
    go_iteration = random.Random(stable_seed(seed, "map iteration"))
    rid = 1
    duration = e.cfg["auctionRoundDurationSeconds"] * 1000
    poll, cool = e.cfg["auctionPollIntervalMs"], e.cfg["auctionBidCooldownMs"]
    if min(poll, cool) <= 0:
        raise ValueError("auction clock intervals must be positive")
    limit = e.cfg["auctionMaxStoresPerTeam"]
    timers = {duration - ms for b in bots for ms in getattr(b, "timers", ()) if 0 < ms <= duration}
    offsets = sorted(set(range(0, duration, poll)) | timers | set(range(0, duration, cool)))
    for batch in e.batches():
        start = e.now
        end = start + duration
        rids = range(rid, rid + len(batch))
        rid += len(batch)
        for i, s in zip(rids, batch):
            e.open_round(i, s, end)
            if timeline is not None:
                timeline.append([start, "open", i, s])
        market = [dict(me=dict(teamName=e.names[t], displayName=e.names[t], balance=e.balance[t])) for t in range(len(bots))]
        stores = tournament.freeze([dict(name=s["name"], id=s["id"], owner=e.owner_name(i)) for i, s in enumerate(e.stores)])
        for data in market:
            data["stores"] = stores
        changed = True
        rounds = ()
        seen = [()] * len(bots)        # the snapshot each seat has received
        arrived = [start] * len(bots)  # one stream per seat: snapshots arrive in order
        queue, serial = [], 0

        def later(at, kind, payload):
            nonlocal serial
            serial += 1
            heapq.heappush(queue, (at, kind, serial, payload))

        def answer(t, row):
            callback = getattr(bots[t], "on_bid_result", None)
            if callback:
                callback(row["round"], row["amount"], row["status"])

        def land(t, at, row):
            nonlocal changed
            stats = model.stats[e.names[t]]
            if at >= end:
                status, code = 409, "ROUND_EXPIRED"
            else:
                e.now = at
                status, body = run_match.dispatch(e, t, "POST", "/auction/bid", dict(roundId=row["round"], amount=row["amount"]))
                code = body.get("code") if isinstance(body, dict) else None
            row.update(status=status, code=code, landed=end - at)
            stats["accepted" if status == 200 else "late" if code == "ROUND_EXPIRED" else
                  "too_low" if code == "BID_TOO_LOW" else "cooldown" if status == 429 else "other"] += 1
            model.bids.append(row)
            wait = model.back(t)
            if wait <= 0:
                answer(t, row)
            else:
                later(at + wait, RESULT, (t, row))
            if status == 200:
                if timeline is not None:
                    timeline.append([at, "bid", row["round"], t, row["amount"]])
                changed = True

        def decide(t, at, publish):
            b = bots[t]
            event_only = getattr(b, "event_only", False)
            if (event_only and not publish) or (len(e.owned[t]) >= limit and not event_only) or not seen[t]:
                return
            e.now = at
            shown = seen[t]
            data = market[t]
            data.update(nowMs=at, auctions=shown)
            ordering = shown
            if event_only and len(shown) > 1:
                ordering = go_iteration.sample(shown, len(shown))
            for a in ordering:
                data["auction"] = a
                snapshot = data if builtins[t] else view(e, t, a, cursor, shown, detached=not shared_snapshots)
                amount = b.on_auction(snapshot)
                if amount is None:
                    continue
                model.stats[e.names[t]]["sent"] += 1
                row = dict(match=seed, round=a["roundId"], store=a["storeName"], seat=e.names[t], amount=amount,
                           decided=end - at, seen_high=a["currentHighBid"], seen_leader=a["currentLeader"])
                wait = model.outbound(t)
                if wait <= 0:
                    land(t, at, row)
                else:
                    later(at + wait, LAND, (t, row))
                e.now = at

        def drain(until):
            while queue and queue[0][0] <= until:
                at, kind, _, (t, payload) = heapq.heappop(queue)
                if kind == LAND:
                    land(t, at, payload)
                elif kind == RESULT:
                    answer(t, payload)
                elif at < end:
                    seen[t] = payload
                    decide(t, at, True)

        for offset in offsets:
            at = start + offset
            drain(at)
            e.now = at
            publish = offset % poll == 0 and changed
            if publish:
                rounds = tournament.freeze([e.auction_event(i) for i in rids])
                changed = False
            timer = offset in timers or not (len(batch) == 1 or offset % cool)
            if not publish and not timer:
                continue
            for t in e.order:
                wait = model.inbound(t) if publish else 0
                if publish and wait <= 0 and arrived[t] <= at:
                    seen[t] = rounds
                    decide(t, at, True)
                    continue
                if publish:
                    arrived[t] = max(arrived[t], at + wait)
                    later(arrived[t], DELIVER, (t, rounds))
                if timer:
                    decide(t, at, False)
        drain(math.inf)
        e.now = start + math.ceil(duration / poll) * poll
        if history is not None:
            history.append([dict(round=rid, store=e.rounds[rid][0], bids=list(e.bids[rid]))
                            for rid in rids])
        offers = {i: list(e.bids[i]) for i in rids}
        closed = e.close_batch()
        for event in closed:
            i = event["roundId"]
            store = batch[i - rids[0]]
            winner = e.owner[store]
            model.lots.append(dict(match=seed, round=i, store=event["storeName"], outcome=event["winOutcome"],
                                   winner=e.names[winner] if winner >= 0 else None,
                                   price=next((amount for amount, _, t in reversed(offers[i]) if t == winner), None),
                                   bids=[(amount, end - at, e.names[t]) for amount, at, t in offers[i]]))
            if timeline is not None:
                timeline.append([e.now, "close", i, event["winOutcome"]])
        price_awards(e, bots, batch, cursor)


@contextmanager
def enabled(model):
    """Matches played inside the block use the delayed auction; the original is restored afterwards."""
    original = tournament.auction
    tournament.auction = partial(auction, model=model)
    try:
        yield model
    finally:
        tournament.auction = original


def play(*args, latency=None, **kwargs):
    """sim.tournament.play, with the delays of `latency` when one is given."""
    if latency is None:
        return tournament.play(*args, **kwargs)
    with enabled(latency):
        return tournament.play(*args, **kwargs)
