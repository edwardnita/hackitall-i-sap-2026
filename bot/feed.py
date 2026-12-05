"""Assemble committed tick batches and read the parts that only REST exposes."""
import asyncio
from collections import Counter, deque
from dataclasses import dataclass
from statistics import median

from .client import epoch_ms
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
        self.last_contracts = {"contracts": []}

    async def consume(self):
        while True:
            event, data, received = await self.queue.get()
            try:
                self.update(event, data, received)
            except (TypeError, KeyError, ValueError, AttributeError) as exc:
                self.trace.error(f"SSE {event}", exc)
            self.wake.set()

    def update(self, event, data, received):
        if event in ("_connect", "_disconnect", "_overflow"):
            self.live = event == "_connect"
            self.changed.set()
            self.generation += 1
            self.lots.clear()
            self.latest_open = 0
            self.tick = self.committed = None
        elif event == "tick":
            number, phase = data["tick"], data["phase"]
            if type(number) is not int or number < 0 or phase not in PHASES or not isinstance(data["leaderboard"], list):
                raise ValueError("invalid tick payload")
            if self.tick and phase in ("PLAYING", "FINISHED") and self.tick.phase == "PLAYING" and number > self.tick.number:
                self.intervals.append((received - self.tick.received) / (number - self.tick.number))
            self.tick = Tick(number, phase, data["leaderboard"], received)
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
            self.last_contracts = frame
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

    async def get(self, path, shape, *, retry=False):
        reply = await self.client.request("GET", path, retry=retry)
        if reply.status == 429:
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
        current = self.feed.committed
        confirmed = (self.feed.live and current and current.number == tick and current.phase == phase)
        if phase == "PLAYING" and tick > 0 and not confirmed:
            return  # The REST tick may be ahead of the transaction's commit.
        signature = game_signature(state)
        scope = (signature, self.feed.generation)
        if self.profile is None or (phase == "LOBBY" and self.profile_scope != scope):
            self.profile = await self.get("/teams/me", dict, retry=True)
            self.profile_scope = scope

        map_key = state["mapId"], tuple(sorted(s["id"] for s in state["stores"]))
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
                       (phase == "PLAYING" and s["pricing"] is not None and s["owner"] != owned_by)]
        previous = self.latest
        reuse = (previous is not None and previous.signature == signature
                 and previous.state["phase"] == phase and previous.state["tick"] == tick
                 and (phase != "AUCTION" or previous.state["stores"] == state["stores"]))
        paths = {f"/stores/{sid}": dict for sid in need_detail}
        if not reuse:
            paths["/suppliers"] = list
            if state["supplierAssociationsVisible"]:
                paths["/admin/supplier-links"] = list
        use_stream_scores = confirmed and phase in ("PLAYING", "FINISHED")
        if phase == "PLAYING" and tick and current is not prior_tick:
            # The first state could have reached the server before commit.
            # Re-read it alongside the other REST endpoints after the SSE batch.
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
                if path.startswith("/stores/") and int(path.rsplit("/", 1)[1]) in self.details:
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
        if confirmed and phase == "PLAYING":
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
                    raise ValueError("supplier links and private contracts span a tick boundary")
        self.latest = World(state, self.profile, self.geometry, self.details.copy(), suppliers,
                            leaderboard, links, signature, sampled)

    async def run(self):
        while True:
            self.feed.changed.clear()
            try:
                await self.refresh()
                self.wake.set()
            except (TypeError, KeyError, ValueError, AttributeError) as exc:
                self.trace.error("REST frame", exc)
            phase = self.latest.state["phase"] if self.latest else "LOBBY"
            cadence = self.client.config.poll_interval if phase in ("AUCTION", "PLAYING") else .35
            if phase == "PLAYING" and (tick_ms := self.feed.tick_ms or self.tick_prior_ms):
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
