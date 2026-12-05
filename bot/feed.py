"""Assemble committed tick batches and read the parts that only REST exposes."""
import asyncio
from collections import Counter, deque
from dataclasses import dataclass
from statistics import median
import time

from .client import AuthRejected, epoch_ms
from .view import AUCTION, CONTRACT, PHASES, game_signature, select


@dataclass
class Tick:
    number: int
    phase: str
    leaderboard: list
    received: float
    market: dict | None = None
    contracts: dict | None = None
    zones: dict | None = None


class Feed:
    def __init__(self, trace, wake, on_committed=None):
        self.trace, self.wake = trace, wake
        self.on_committed = on_committed
        self.queue = asyncio.Queue(512)
        self.changed = asyncio.Event()
        self.live = False
        self.generation = 0
        self.lots = {}
        self.closed = deque(maxlen=256)
        self.opened = {}
        self.latest_open = 0
        self.tick = self.committed = self.final = None
        self.intervals = deque(maxlen=15)
        self.connected_at = 0

    async def consume(self):
        while True:
            event, data, received = await self.queue.get()
            try:
                self.update(event, data, received)
            except AuthRejected:
                raise
            except Exception as exc:
                self.trace.error(f"SSE {event}", exc)
            self.wake.set()

    def update(self, event, data, received):
        if event in ("_connect", "_disconnect", "_overflow"):
            self.live = event == "_connect"
            if self.live:
                self.connected_at = received
            self.changed.set()
            self.generation += 1
            self.tick = self.committed = None
        elif event == "tick":
            number, phase = data["tick"], data["phase"]
            if type(number) is not int or number < 0 or phase not in PHASES or not isinstance(data["leaderboard"], list):
                raise ValueError("invalid tick payload")
            if self.tick and phase in ("PLAYING", "FINISHED") and self.tick.phase == "PLAYING" and number > self.tick.number:
                self.intervals.append((received - self.tick.received) / (number - self.tick.number))
            self.tick = Tick(number, phase, data["leaderboard"], received)
            if phase != "AUCTION":
                self.lots.clear()
                self.latest_open = 0
            if phase == "FINISHED":
                self.final = self.tick
        elif event == "auction":
            lot = select(data, AUCTION)
            rid = lot["roundId"]
            if type(rid) is not int or type(lot["endsAtEpochMs"]) is not int or type(lot["currentHighBid"]) is not int:
                raise ValueError("invalid auction payload")
            if lot["status"] == "OPEN":
                if rid not in self.lots:
                    self.latest_open = received
                    self.changed.set()
                self.lots[rid] = lot
                self.opened.setdefault(rid, received)
            elif lot["status"] == "CLOSED":
                self.lots.pop(rid, None)
                self.closed.append(lot)
                self.changed.set()
        elif event == "zone-stats" and self.tick:
            if not isinstance(data["zones"], list):
                raise ValueError("invalid zone stats")
            self.tick.zones = data
        elif event == "market" and self.tick:
            if not isinstance(data["stores"], list):
                raise ValueError("invalid market payload")
            self.tick.market = data
        elif event == "contracts":
            frame = {"contracts": [select(row, CONTRACT) for row in data["contracts"]]}
            for key in ("expired", "cancelled"):
                if data.get(key):
                    frame[key] = data[key]
            if self.tick and self.tick.market is not None:
                new_tick = self.committed is not self.tick
                self.tick.contracts = frame
                self.committed = self.tick
                if new_tick:
                    self.changed.set()
                    if self.on_committed:
                        self.on_committed(self.tick)

    @property
    def tick_ms(self):
        return median(self.intervals) if self.intervals else None


@dataclass
class World:
    state: dict
    profile: dict
    geometry: dict
    details: dict
    suppliers: list
    leaderboard: list
    links: list | None
    signature: str
    sampled: float
    snapshot: Tick | None = None
    rest_only: bool = False


class WorldPoll:
    def __init__(self, client, trace, feed, wake):
        self.client, self.trace, self.feed, self.wake = client, trace, feed, wake
        self.latest = None
        self.profile = None
        self.profile_scope = None
        self.details = {}
        self.geometry = None
        self.map_key = None
        self.paused_until = 0
        self.tick_prior_ms = None
        self.cold_auction = False
        self.auction_latency = None
        self.last_private = None
        self.started = epoch_ms()

    def waiting_for_stream(self, now):
        if not self.feed.live:
            return self.feed.generation == 0 and now - self.started < 350
        current = self.feed.tick
        received = max(self.feed.connected_at, current.received if current else 0)
        tick_ms = self.feed.tick_ms or self.tick_prior_ms or 700
        return now - received < max(350, tick_ms * 1.5)

    async def get(self, path, shape, *, retry=False):
        latency = self.auction_latency if path == "/game/state" else None
        lead = latency.close_ms - self.client.clock.now() if latency and latency.close_ms is not None else 0
        if not latency or not 0 < lead <= latency.window_ms:
            reply = await self.client.request("GET", path, retry=retry)
        else:
            started = time.monotonic()
            latency.pending_read = (started, lead)
            try:
                reply = await self.client.request("GET", path, retry=retry)
                if reply.status == 200 or reply.timeout_ms is not None:
                    latency.observe_close(lead, (time.monotonic() - started) * 1000)
            finally:
                latency.pending_read = None
        if reply.status == 429 and path != "/admin/supplier-links":
            self.paused_until = max(self.paused_until, epoch_ms() + reply.retry_ms(1000))
        if reply.status != 200 or not isinstance(reply.body, shape):
            raise ValueError(f"{path} expected {shape.__name__}, HTTP {reply.status}")
        if path == "/teams/me" and (not isinstance(reply.body.get("teamName"), str)
                                     or not isinstance(reply.body.get("displayName"), str)
                                     or type(reply.body.get("balance")) is not int):
            raise ValueError("/teams/me returned an invalid player profile")
        return reply.body

    async def refresh(self):
        sampled = epoch_ms()
        prior_tick = self.feed.committed
        state = await self.get("/game/state", dict)
        phase, tick = state["phase"], state["tick"]
        if phase not in PHASES or type(tick) is not int or tick < 0:
            raise ValueError("invalid REST phase or tick")
        if phase in ("LOBBY", "AUCTION"):
            self.last_private = None
        current = self.feed.committed
        confirmed = (self.feed.live and current and current.number == tick and current.phase == phase)
        playing = phase == "PLAYING"
        fallback = playing and not confirmed
        if fallback and self.waiting_for_stream(sampled):
            return  # Give an opening stream or in-flight private frame time to arrive.
        signature = game_signature(state)
        scope = (signature, self.feed.generation)
        previous = self.latest
        same_tick = (previous is not None and previous.signature == signature
                     and previous.state["phase"] == phase and previous.state["tick"] == tick)
        if fallback and same_tick and previous.rest_only:
            return
        if fallback or self.profile is None or (phase == "LOBBY" and self.profile_scope != scope):
            # The kit serializes /teams/me with tick mutations. After this
            # barrier the sampled tick has committed, even without SSE.
            self.profile = await self.get("/teams/me", dict, retry=True)
            self.profile_scope = scope

        map_key = signature
        if map_key != self.map_key:
            self.details.clear()
            self.geometry = await self.get("/game/map", dict, retry=True)
            if self.geometry["mapId"] != state["mapId"]:
                raise ValueError("map changed during refresh")
            self.map_key = map_key

        # Known shelf capacities are static. Only public inventories require
        # detail refreshes, since the owner's inventory arrives on the stream.
        owned_by = self.profile["teamName"]
        need_detail = [s["id"] for s in state["stores"]
                       if s["id"] not in self.details or
                       (playing and ((fallback and s["owner"] == owned_by)
                                     or (s["pricing"] is not None and (fallback or s["owner"] != owned_by))))]
        reuse = (same_tick and previous.rest_only == fallback
                 and (phase != "AUCTION" or previous.state["stores"] == state["stores"]))
        paths = {f"/stores/{sid}": dict for sid in need_detail}
        if not reuse:
            paths["/suppliers"] = list
            if state["supplierAssociationsVisible"]:
                paths["/admin/supplier-links"] = list
        use_stream_scores = confirmed and phase in ("PLAYING", "FINISHED")
        if fallback or (playing and tick and current is not prior_tick):
            # The first state could have reached the server before commit.
            # Re-read it with the other endpoints after the SSE or REST barrier.
            paths["/game/state"] = dict
        if not use_stream_scores and not reuse:
            paths["/leaderboard"] = list
        responses = await asyncio.gather(*(self.get(path, shape) for path, shape in paths.items()),
                                         return_exceptions=True)
        data = dict(zip(paths, responses))
        for sid in need_detail:
            result = data[f"/stores/{sid}"]
            if not isinstance(result, BaseException):
                if result["id"] != sid or type(result["shelfCapacity"]) is not int:
                    raise ValueError(f"invalid shelf data for store {sid}")
                self.details[sid] = result
        for path, result in data.items():
            if isinstance(result, BaseException):
                if isinstance(result, AuthRejected):
                    raise result
                if path == "/admin/supplier-links":
                    self.trace.error("optional supplier links", result)
                    data[path] = None
                elif path.startswith("/stores/") and int(path.rsplit("/", 1)[1]) in self.details:
                    self.trace.error("public store inventory", result)
                else:
                    raise result
        if "/game/state" in data:
            state = data["/game/state"]
            if state["phase"] != phase or state["tick"] != tick or game_signature(state) != signature:
                return
        leaderboard = (current.leaderboard if use_stream_scores else
                       previous.leaderboard if reuse else data["/leaderboard"])
        suppliers = previous.suppliers if reuse else data["/suppliers"]
        links = previous.links if reuse else data.get("/admin/supplier-links")
        if confirmed and playing:
            if current is not self.feed.committed:
                return
            active = [line for line in current.contracts["contracts"] if line["status"] == "ACTIVE"]
            reserved = Counter()
            for line in active:
                reserved[line["supplierId"]] += line["quantityPerTick"]
            if any(row["usedCapacity"] < reserved[row["id"]] for row in suppliers):
                raise ValueError("supplier and private contract snapshots span a tick boundary")
            if links is not None:
                own_links = {(row["supplierId"], row["storeId"]) for row in links if row["teamName"] == owned_by}
                if own_links != {(line["supplierId"], line["storeId"]) for line in active}:
                    links = None
            self.last_private = signature, current
        if fallback:
            if self.waiting_for_stream(epoch_ms()):
                return  # The private snapshot arrived or resumed during the REST reads.
            private = self.last_private[1] if self.last_private and self.last_private[0] == signature else None
            known = [row for row in private.contracts["contracts"] if row["endTick"] > tick] if private else []
            if not previous or not previous.rest_only:
                self.trace.log("rest_fallback", tick=tick)
            current = Tick(tick, phase, leaderboard, sampled, market={"stores": []},
                           contracts={"contracts": known})
        elif previous and previous.rest_only:
            self.trace.log("stream_recovered", tick=tick)
        self.latest = World(state, self.profile, self.geometry, self.details.copy(), suppliers,
                            leaderboard, links, signature, sampled, current if confirmed or fallback else None,
                            fallback)

    async def run(self):
        while True:
            self.feed.changed.clear()
            try:
                await self.refresh()
                self.wake.set()
            except AuthRejected:
                raise
            except Exception as exc:
                self.trace.error("REST frame", exc)
            phase = self.latest.state["phase"] if self.latest else "LOBBY"
            cadence = self.client.config.poll_interval if phase in ("AUCTION", "PLAYING") else .35
            if phase == "LOBBY":
                lower, upper = self.client.clock.bounds
                if upper - lower > 100:
                    cadence = .12
            elif phase == "PLAYING" and (tick_ms := self.feed.tick_ms or self.tick_prior_ms):
                cadence = min(cadence, max(.05, tick_ms / 4000))
            elif phase == "AUCTION" and self.cold_auction:
                cadence = max(.05, cadence / 2)
            backoff = (self.paused_until - epoch_ms()) / 1000
            if backoff > cadence:
                await asyncio.sleep(backoff)
            else:
                try:
                    await asyncio.wait_for(self.feed.changed.wait(), cadence)
                except TimeoutError:
                    pass
