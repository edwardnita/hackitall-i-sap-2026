"""Live policy lifecycle, auction scheduling and write-ahead recovery."""
import asyncio
from collections import defaultdict, deque
from collections.abc import Mapping
from concurrent.futures import ThreadPoolExecutor
from copy import deepcopy
from dataclasses import dataclass, replace
import math
import re
from statistics import median
import sys
import time

from sim.run_match import policy_action

from .client import AuthRejected, BidLatency, epoch_ms
from .feed import Feed, WorldPoll
from .state import Snapshots, append_journal, decode, read_journal, read_json
from .view import LiveView, project


PHASE_ORDER = ("LOBBY", "AUCTION", "PLAYING", "FINISHED")
CHECKPOINT_MAX_AGE_MS = 2 * 60 * 60 * 1000
BID_MARGIN_MS = 48 if sys.platform == "win32" else 8
CONTRACT_LIMIT_ERROR = re.compile(r"Contract duration must not exceed the limit of ([1-9][0-9]{0,9}) ticks\b")


def advertised_contract_limit(state):
    limit = state.get("maxContractDurationTicks")
    if type(limit) is int and limit > 0:
        return limit
    ticks = state.get("playingTicks")
    if type(ticks) is not int or ticks < 1:
        return None
    fraction = state.get("maxContractDurationFraction")
    if type(fraction) in (int, float) and math.isfinite(fraction):
        return max(1, math.floor(ticks * min(1, max(0, fraction))))
    return ticks  # Even without the fraction, the full game length is an upper bound.


@dataclass
class AuctionClock:
    batch: tuple = ()
    published: tuple = ()
    slot: float | None = None
    retry_at: float = 0

    def due(self, lots, server_now, lead, duration, cooldown, timers, event_only):
        batch = tuple((lot["roundId"], lot["endsAtEpochMs"]) for lot in lots)
        published = tuple((lot["currentHighBid"], lot["currentLeader"]) for lot in lots)
        deadline = min(end for _, end in batch)
        arrival = server_now + lead
        start = deadline - duration
        if arrival >= deadline or cooldown <= 0 or duration <= 0:
            return None
        new_batch = batch != self.batch
        if new_batch:
            self.slot = None
        scheduled = None
        if not event_only and arrival >= start:
            slot = start + math.floor((arrival - start) / cooldown) * cooldown
            slot = max([slot, *(deadline - ms for ms in timers
                                if 0 < ms <= duration and deadline - ms <= arrival)])
            if self.slot is None or slot > self.slot:
                scheduled = self.slot = slot
        retry = self.retry_at and epoch_ms() >= self.retry_at
        if new_batch or published != self.published or scheduled is not None or (not event_only and retry):
            self.batch, self.published = batch, published
            if retry:
                self.retry_at = 0
            # Use the simulator's exact offset after projected arrival crosses it.
            # Polling jitter must not skip policies' inclusive timer boundaries.
            return scheduled if scheduled is not None else server_now
        return None


def round_state():
    return dict(phase="LOBBY", tick=-1, awarded=[], lots={}, clearing={}, bids={},
                bid_after=0, write_after=0, plan=None, inbox={}, marked=None, rest_orders=[], rest_contracts=[],
                contract_limit=None)


class Bot:
    def __init__(self, config, client, trace):
        self.config, self.client, self.trace = config, client, trace
        self.wake = asyncio.Event()
        self.feed = Feed(trace, self.wake, self.report_committed)
        self.poll = WorldPoll(client, trace, self.feed, self.wake)
        self.checkpoint = config.log_dir / "live-state.json"
        self.memory_file = config.log_dir / "round-memory.json"
        self.journal = config.log_dir / "mutation-journal.jsonl"
        memory = read_json(self.memory_file, {}, trace)
        self.memory = memory if isinstance(memory, dict) else {}
        for key in ("rttMs", "tickIntervalMs", "auctionRoundMs"):
            value = self.memory.get(key)
            if type(value) not in (int, float) or not math.isfinite(value) or value < 0:
                self.memory.pop(key, None)
        prices = self.memory.get("outpostClearingPrices")
        if not isinstance(prices, list) or not all(type(p) is int and p >= 0 for p in prices):
            self.memory["outpostClearingPrices"] = []
        self.client.clock.prior_rtt = self.memory.get("rttMs", 0)
        self.poll.tick_prior_ms = self.memory.get("tickIntervalMs")
        self.saved = read_json(self.checkpoint, {}, trace)
        if not isinstance(self.saved, dict) or self.saved.get("config") != config.signature or self.saved.get("version") != 1:
            self.saved = {}
        if not self.checkpoint_fresh(self.saved):
            self.saved = {}
        self.recovery = [entry for entry in read_journal(self.journal, trace)
                         if isinstance(entry, dict) and entry.get("config") == config.signature
                         and type(entry.get("seq")) is int and type(entry.get("at")) is int
                         and 0 <= epoch_ms() - entry["at"] <= CHECKPOINT_MAX_AGE_MS]
        self.journal_seq = max((entry["seq"] for entry in self.recovery), default=0)
        if type(seq := self.saved.get("journalSeq")) is int:
            self.journal_seq = max(seq, self.journal_seq)
        self.journal_pool = ThreadPoolExecutor(1, thread_name_prefix="spice-journal")
        self.local_work = deque(maxlen=32)
        self.journal_work = deque(maxlen=32)
        self.snapshot_work = deque(maxlen=32)
        self.checkpoint_pending = False
        self.pending_memory = None
        self.games = 0
        self.identity = None
        self.policy = None
        self.policy_ready = False
        self.state = round_state()
        self.auction_clock = AuctionClock()
        self.reported = None
        self.observed_static = None
        self.closed_seen = set()
        self.started_from_lobby = False
        self.orphan_reported = False
        self.finish_wait_started = None
        self.last_lot_poll = None
        self.bid_latency = None
        self.lot_timing = {}
        self.probes_closed = False
        self.last_active_world = None

    def callback(self, name, *args):
        method = getattr(self.policy, name, None)
        if method is None:
            return None
        try:
            return method(*args)
        except (Exception, SystemExit) as exc:
            self.trace.error(f"policy {name}", f"{type(exc).__name__} {exc}")
            return None

    @staticmethod
    def checkpoint_fresh(saved):
        stamp = saved.get("savedAtMs")
        return type(stamp) is int and 0 <= epoch_ms() - stamp <= CHECKPOINT_MAX_AGE_MS

    def checkpoint_now(self):
        self.checkpoint_pending = True

    def submit_checkpoint(self):
        if not self.checkpoint_pending:
            return
        started = time.perf_counter()
        self.checkpoint_pending = False
        try:
            policy = deepcopy(vars(self.policy)) if self.policy is not None else None
        except Exception as exc:
            self.trace.error("policy checkpoint", exc)
            policy = None
        data = dict(version=1, config=self.config.signature, identity=self.identity, savedAtMs=int(epoch_ms()),
                    state=deepcopy(self.state), games=self.games, journalSeq=self.journal_seq)
        self.snapshots.submit(data, policy, self.pending_memory)
        self.snapshot_work.append((time.perf_counter() - started) * 1000)

    async def journal_mutation(self, kind, **fields):
        self.journal_seq += 1
        entry = dict(seq=self.journal_seq, config=self.config.signature, identity=self.identity,
                     at=int(epoch_ms()), kind=kind, status="pending", **fields)
        await asyncio.get_running_loop().run_in_executor(self.journal_pool, append_journal, self.journal, entry)

    def recover_mutations(self, initial, phase, resumed):
        sequence = initial.get("journalSeq") if resumed else None
        sequence = sequence if type(sequence) is int else 0
        for entry in self.recovery:
            if entry["seq"] <= sequence or entry.get("identity") != self.identity:
                continue
            if (phase == "AUCTION" and entry.get("kind") == "bid" and type(entry.get("until")) is int
                    and entry["until"] > self.client.clock.now() and type(entry.get("roundId")) is int
                    and type(entry.get("amount")) is int):
                self.state["bids"][str(entry["roundId"])] = {"amount": entry["amount"], "status": None}
            elif resumed and phase == "PLAYING" and entry.get("kind") == "tick" and type(entry.get("tick")) is int:
                self.state["tick"] = max(self.state["tick"], entry["tick"])
                self.state["plan"] = None
        self.recovery.clear()

    def observe(self, frame, callback=None):
        self.trace.log("view", callback=callback, body=frame.trace_payload())
        self.status(frame)

    def status(self, frame):
        marker = self.identity, PHASE_ORDER.index(frame["phase"]), frame["tick"]
        if self.reported is None or marker[0] != self.reported[0] or marker[1:] > self.reported[1:]:
            self.reported = marker
            self.trace.status(frame)

    def report_committed(self, tick):
        if self.identity is None or tick.phase not in ("PLAYING", "FINISHED") or not tick.number:
            return
        name = self.poll.profile["teamName"]
        me = next((row for row in tick.leaderboard if row["teamName"] == name), None)
        if me is not None:
            self.status(dict(phase=tick.phase, tick=tick.number, me=me, market=tick.market))

    def start_game(self, world):
        state = world.state
        initial = self.saved if self.checkpoint_fresh(self.saved) else {}
        self.identity = world.signature
        self.reported = None
        self.observed_static = None
        self.auction_clock = AuctionClock()
        self.state = round_state()
        prior = initial.get("state")
        if isinstance(prior, dict):
            prior = {"rest_contracts": [], "contract_limit": None} | prior
            if type(prior["contract_limit"]) is not int or prior["contract_limit"] < 1:
                prior["contract_limit"] = None
        can_resume = (initial.get("identity") == self.identity and isinstance(prior, dict)
                      and self.state.keys() <= prior.keys()
                      and all(isinstance(prior[k], type(self.state[k])) for k in self.state
                              if self.state[k] is not None and k not in ("bid_after", "write_after"))
                      and all(type(prior[k]) in (int, float) and math.isfinite(prior[k])
                              for k in ("bid_after", "write_after"))
                      and prior["phase"] in ("LOBBY", "AUCTION", "PLAYING")
                      and (prior["plan"] is None or isinstance(prior["plan"], dict))
                      and not (state["phase"] == "LOBBY" and prior["phase"] != "LOBBY")
                      and not (state["phase"] == "AUCTION" and prior["phase"] == "PLAYING")
                      and not (state["phase"] == "PLAYING" and state["tick"] < prior["tick"]))
        self.started_from_lobby = state["phase"] == "LOBBY"
        self.orphan_reported = False
        self.finish_wait_started = None
        prices = self.memory.get("outpostClearingPrices", [])
        self.poll.cold_auction = bool(prices and median(prices) > state["auctionSettings"]["minBid"])
        self.closed_seen.clear()
        if not can_resume:
            self.feed.intervals.clear()
        self.last_lot_poll = None

        announced = state.get("playingTicks")
        if type(announced) is not int or announced < 1:
            announced = None
        second = self.config.safety_net and self.memory.get("softSecondOutpost") is True
        self.policy = self.config.policy(announced, second_outpost=second)
        self.bid_latency = BidLatency() if hasattr(self.policy, "fallback_bid_lead_ms") else None
        self.poll.auction_latency = self.bid_latency
        self.lot_timing.clear()
        self.probes_closed = state["phase"] != "LOBBY"
        self.policy_ready = False
        if can_resume:
            self.state = prior
            try:
                restored = decode(initial["policy"])
                if not isinstance(restored, dict):
                    raise ValueError("policy state unavailable")
                vars(self.policy).update(restored)
                self.policy_ready = True
                games = initial.get("games")
                if type(games) is int and 0 <= games < self.config.games:
                    self.games = games
                self.recover_mutations(initial, state["phase"], resumed=True)
                self.saved = {}
                self.trace.log("restored", phase=prior["phase"], tick=prior["tick"], plan=prior["plan"])
                return
            except (TypeError, KeyError, ValueError, IndexError, AttributeError) as exc:
                self.trace.error("restore policy", exc)
                self.state = round_state()

        frame = self.frame(world)
        if frame["phase"] != "LOBBY":
            data = dict(frame)
            data.update(phase="LOBBY", tick=0, lobbyTeams=[
                dict(name=name, displayName=display, connected=False)
                for name, display in data["teamDisplayNames"].items()
            ])
            data.pop("zone-stats", None)
            data["me"] = data["me"] | {"balance": 0}
            data["contracts"] = {"contracts": []}
            data["market"] = {"stores": []}
            frame = LiveView(data, data)
        self.observe(frame, "reset")
        try:
            self.policy.reset(frame)
        except (Exception, SystemExit) as exc:
            self.trace.error("policy reset", f"{type(exc).__name__} {exc}")
            return
        self.policy_ready = True
        self.saved = {}
        self.recover_mutations(initial, state["phase"], resumed=False)
        if state["phase"] == "AUCTION" and isinstance(getattr(self.policy, "auctioned", None), set):
            self.policy.auctioned.update(s["name"] for s in state["stores"] if s["owner"])
        self.checkpoint_now()

    def frame(self, world, tick_frame=None, *, phase=None, lot=None, lots=None, leaderboard=None, now=None, live_bid_due=None):
        state = world.state if phase is None else world.state | {"phase": phase}
        if leaderboard is None:
            leaderboard = tick_frame.leaderboard if tick_frame else world.leaderboard
        profile = world.profile
        score = next((r for r in leaderboard if r["teamName"] == profile["teamName"]), None)
        me = dict(profile, balance=score["balance"] if score else profile["balance"])
        me["displayName"] = state["teamDisplayNames"].get(me["teamName"], me["displayName"])
        if state["phase"] == "LOBBY":
            me["balance"] = 0
        frame = project(state, world.geometry, world.details, world.suppliers, leaderboard, me,
                        tick_frame.market if tick_frame else {"stores": []},
                        tick_frame.contracts if tick_frame else {"contracts": []},
                        self.client.clock.now() if now is None else now, stats=tick_frame.zones if tick_frame else None,
                        links=world.links, auction=lot, auctions=lots, live_bid_due=live_bid_due)
        if self.state["inbox"]:
            data = dict(frame) | self.state["inbox"]
            frame = LiveView(data, data)
        return frame

    def settled(self, lots):
        changed = False
        for lot in self.feed.closed:
            rid = str(lot["roundId"])
            if rid in self.closed_seen or rid not in self.state["lots"]:
                continue
            self.closed_seen.add(rid)
            if lot["winOutcome"] == "HIGH_BIDDER":
                self.state["clearing"][rid] = lot["currentHighBid"]
            changed = True
        for lot in lots:
            rid = str(lot["roundId"])
            if rid not in self.state["lots"]:
                self.state["lots"][rid] = lot["endsAtEpochMs"]
                changed = True
        if changed:
            self.checkpoint_now()

    async def award(self, world, frame):
        owned = {s["storeId"] for s in frame["market"]["stores"]}
        new = owned - set(self.state["awarded"])
        if not new:
            return
        self.state["awarded"] = sorted(owned)
        if getattr(self.policy, "shield_at_award", False):
            award_frame = self.frame(world, phase="AUCTION")
            self.observe(award_frame, "on_award")
            try:
                await self.actions(self.callback("on_award", award_frame), "award", frame["tick"], observe=False)
            except (AuthRejected, OSError):
                raise
            except (Exception, SystemExit) as exc:
                self.trace.error("award actions", f"{type(exc).__name__} {exc}")
        self.checkpoint_now()

    def lot_duration(self, settings, lots):
        seconds = settings.get("roundDurationSeconds")
        if isinstance(seconds, (int, float)) and seconds > 0:
            return seconds * 1000
        previous = self.memory.get("auctionRoundMs")
        if previous:
            return previous
        observed = min(lot["endsAtEpochMs"] - self.feed.opened[lot["roundId"]] for lot in lots)
        return observed - self.client.clock.offset + self.client.clock.rtt / 2

    def extend_auction_cache(self, frame, lots):
        # Ours keys its lot-value cache by the deadline and first round ID.
        # A late OPEN with the same key needs the same batch calculation, with
        # any bids already sent left in the existing exposure accounting.
        policy = self.policy
        first = lots[0]
        if (getattr(policy, "batch", None) != (first["endsAtEpochMs"], first["roundId"])
                or not isinstance(getattr(policy, "lot_values", None), dict)):
            return
        added = [lot for lot in lots if lot["roundId"] not in policy.lot_values]
        if not added:
            return
        for lot in added:
            policy.members[lot["storeName"]] = tuple(lot["zoneNames"])
            policy.auctioned.add(lot["storeName"])
        self.trace.log("auction_snapshot_extended", roundIds=[lot["roundId"] for lot in added])
        self.callback("_auction_batch", frame, lots)

    async def auction(self, world, frame):
        now = self.client.clock.now()
        lots = sorted((lot for lot in self.feed.lots.values() if lot["endsAtEpochMs"] > now),
                      key=lambda lot: lot["roundId"])
        self.settled(lots)
        first = lots[0] if lots else None
        if self.bid_latency is not None:
            self.probes_closed = True
            for lot in lots:
                rid = lot["roundId"]
                if rid not in self.lot_timing:
                    timing = self.bid_latency.open_lot(lot["endsAtEpochMs"], self.policy.fallback_bid_lead_ms(),
                                                       frame["auctionSettings"]["bidCooldownMs"])
                    timing["effectiveLeadMs"] = max(timing["targetLeadMs"], self.client.clock.rtt / 2 + BID_MARGIN_MS + 8)
                    self.lot_timing[rid] = timing
                    self.trace.log("bid_latency", roundId=rid, **timing)
        if first and first["roundId"] != self.last_lot_poll:
            prices = self.memory.get("outpostClearingPrices", [])
            self.trace.log("auction_calibration", roundId=first["roundId"],
                           rttMs=self.client.clock.rtt, offsetMs=self.client.clock.offset,
                           previousTickMs=self.memory.get("tickIntervalMs"),
                           priorClearingPrice=median(prices) if prices else None)
            if self.last_lot_poll is not None:
                self.poll.cold_auction = False
            self.last_lot_poll = first["roundId"]
        if not lots or self.state["plan"] is not None:
            return
        # Parallel OPENs carry the same deadline, but arrive as separate SSE
        # records. Collect the burst before giving the policy the batch.
        quiet_ms = max(25, min(125, self.client.clock.rtt / 3))
        if epoch_ms() - self.feed.latest_open < quiet_ms:
            return
        settings = frame["auctionSettings"]
        if len(frame["market"]["stores"]) >= settings["maxStoresPerTeam"]:
            return
        cooldown = settings["bidCooldownMs"]
        duration = self.lot_duration(settings, lots)
        if world.sampled + self.client.clock.offset + 10 < min(lot["endsAtEpochMs"] - duration for lot in lots):
            return  # REST still describes the previous lot's owners and cash.
        wire_lead = self.client.clock.rtt / 2 + BID_MARGIN_MS
        work = sum(max(samples, default=0) for samples in
                   (self.local_work, self.journal_work, self.snapshot_work))
        if self.bid_latency is None:
            decision_time = self.auction_clock.due(lots, now, wire_lead + work, duration, cooldown,
                                                   getattr(self.policy, "timers", ()),
                                                   getattr(self.policy, "event_only", False))
            if decision_time is None:
                return
        else:
            decision_time = now
        for lot in lots:
            timing = self.lot_timing.get(lot["roundId"])
            due = None
            if timing is not None:
                # The last-safe-send guard takes priority on a very fast link.
                self.bid_latency.observe_pending(time.monotonic())
                target = self.bid_latency.guarded_lead(timing["effectiveLeadMs"], duration)
                if target > timing["effectiveLeadMs"]:
                    self.trace.log("close_spike_lead", roundId=lot["roundId"], previousMs=timing["effectiveLeadMs"],
                                   effectiveLeadMs=target, thresholdMs=self.bid_latency.threshold_ms)
                    timing["effectiveLeadMs"] = target
                due = self.client.clock.now() >= lot["endsAtEpochMs"] - target - work - BID_MARGIN_MS - 8
                if not due and timing.get("prepared"):
                    continue
            work_started = time.perf_counter()
            view = self.frame(world, lot=lot, lots=lots, now=decision_time, live_bid_due=due)
            if epoch_ms() < self.state["bid_after"]:
                self.observe(view)
                self.auction_clock.retry_at = self.state["bid_after"]
                continue
            if lot is first:
                self.extend_auction_cache(view, lots)
            self.observe(view, "on_auction")
            amount = self.callback("on_auction", view)
            if timing is not None:
                timing["prepared"] = True
            self.local_work.append((time.perf_counter() - work_started) * 1000)
            if amount is None:
                continue
            if type(amount) is not int or amount < 1:
                self.trace.error("on_auction", "bid must be a positive integer")
                continue
            await self.bid(lot, amount, cooldown, wire_lead)

    async def bid(self, lot, amount, cooldown, lead):
        rid = lot["roundId"]
        previous = self.state["bids"].get(str(rid), {})
        timing = self.lot_timing.get(rid)
        target = timing["effectiveLeadMs"] if timing else None
        if self.client.clock.now() + lead >= lot["endsAtEpochMs"]:
            if timing:
                self.trace.log("bid_dispatch", roundId=rid, targetLeadMs=target, actualLeadMs=None,
                               status=None, missedDeadline=True, reason="last_safe_send")
            self.callback("on_bid_result", rid, amount, 0)
            return
        if previous.get("amount") == amount and previous.get("status") in (None, 200):
            self.callback("on_bid_result", rid, amount, 0)
            return
        started = time.perf_counter()
        try:
            await self.journal_mutation("bid", roundId=rid, amount=amount, until=lot["endsAtEpochMs"])
        except OSError as exc:
            self.trace.error("bid journal", exc)
        finally:
            self.journal_work.append((time.perf_counter() - started) * 1000)
        offset = self.client.clock.offset
        self.state["bids"][str(rid)] = {"amount": amount, "status": None}
        self.state["bid_after"] = epoch_ms() + cooldown
        close_at = time.monotonic() + (lot["endsAtEpochMs"] - epoch_ms() - offset) / 1000
        deadline = close_at - lead / 1000
        dispatch = {"send_at": close_at - target / 1000} if timing else {}
        reply = await self.client.request("POST", "/auction/bid", {"roundId": rid, "amount": amount},
                                          deadline=deadline, **dispatch)
        if timing:
            if reply.rtt_ms is not None:
                self.bid_latency.bids.append(reply.rtt_ms)
            if reply.timeout_ms is not None:
                self.bid_latency.timeout_floor = max(self.bid_latency.timeout_floor, reply.timeout_ms)
            if reply.sent_at_ms is not None:
                self.state["bid_after"] = max(self.state["bid_after"], reply.sent_at_ms + cooldown)
            actual = None if reply.sent_at_ms is None else lot["endsAtEpochMs"] - reply.sent_at_ms - offset
            late = isinstance(reply.body, dict) and reply.body.get("code") in ("ROUND_EXPIRED", "ROUND_CLOSED", "NO_OPEN_ROUND")
            elapsed = reply.timeout_ms if reply.timeout_ms is not None else reply.rtt_ms
            if actual is not None and elapsed is not None:
                self.bid_latency.observe_close(actual, elapsed, missed=late or reply.timeout_ms is not None)
            self.trace.log("bid_dispatch", roundId=rid, targetLeadMs=timing["targetLeadMs"],
                           effectiveLeadMs=target, actualLeadMs=actual, estimatedOffsetMs=offset,
                           offsetBoundsMs=[x if math.isfinite(x) else None for x in self.client.clock.bounds],
                           status=reply.status, accepted=reply.status == 200, rttMs=reply.rtt_ms,
                           timeoutMs=reply.timeout_ms, missedDeadline=bool(late or (not reply.sent and time.monotonic() >= deadline)),
                           serverError=reply.body.get("error") if isinstance(reply.body, dict) else None)
        if reply.status is None and not reply.sent:
            if previous:
                self.state["bids"][str(rid)] = previous
            else:
                self.state["bids"].pop(str(rid))
            self.state["bid_after"] = 0
            self.callback("on_bid_result", rid, amount, 0)
        else:
            self.state["bids"][str(rid)]["status"] = reply.status
        if reply.status == 429:
            one_way = self.client.clock.rtt / 2
            self.state["bid_after"] = epoch_ms() + max(0, reply.retry_ms(cooldown) - one_way)
            self.auction_clock.retry_at = self.state["bid_after"]
        if reply.status is not None:
            self.callback("on_bid_result", rid, amount, reply.status)
        if reply.status != 200:
            self.trace.error("bid", f"HTTP {reply.status} {reply.body or ''}")
        self.checkpoint_now()

    def is_current(self, kind, tick):
        world = self.poll.latest
        if not world or world.signature != self.identity:
            return False
        phase = world.state["phase"]
        if kind == "award":
            return phase in ("AUCTION", "PLAYING")
        return (phase == "PLAYING" and world.state["tick"] == tick
                and (not self.feed.tick or self.feed.tick.phase != "PLAYING"
                     or self.feed.tick.number <= tick))

    def learn_contract_limit(self, limit):
        known = self.state["contract_limit"]
        if limit is not None and (known is None or limit < known):
            self.state["contract_limit"] = limit
            self.checkpoint_now()

    async def send_action(self, action, observe):
        if action.get("type") == "cancel" and action["contractId"] < 0:
            return 0  # REST-only order estimates have no server contract ID.
        method, path, body = policy_action(action)
        signing = method == "POST" and path == "/contracts"
        if signing and isinstance(body, Mapping):
            limit, duration = self.state["contract_limit"], body.get("durationTicks")
            if limit is not None and type(duration) is int and duration > limit:
                body = body | {"durationTicks": limit}
                action = action | (dict(body=body) if "method" in action else dict(durationTicks=limit))
        reply = await self.client.request(method, path, body)
        status, response = reply.status, reply.body
        duration_rejected = False
        if signing and status == 400:
            message = response.get("error") if isinstance(response, Mapping) else response
            if isinstance(message, str) and (match := CONTRACT_LIMIT_ERROR.search(message)):
                self.learn_contract_limit(int(match[1]))
                duration_rejected = True
                if isinstance(response, str):
                    response = {"error": message}
        if signing and (status == 200 or status is None and reply.sent):
            self.state["rest_orders"].append({"tick": self.state["tick"], **body})
        if status is not None and observe:
            if callable(getattr(self.policy, "on_response", None)):
                self.callback("on_response", action, status, response)
            elif duration_rejected:
                self.state["inbox"]["contractError"] = response
        if status == 429:
            self.state["write_after"] = max(self.state["write_after"], epoch_ms() + reply.retry_ms(1000))
        if status != 200:
            self.trace.error("action", f"{method} {path} HTTP {status} {reply.body or ''}")
        return status

    async def actions(self, actions, kind, tick, *, observe=True):
        if hasattr(actions, "send"):
            status = None
            try:
                action = next(actions)
                journaled = False
                while self.is_current(kind, tick) and epoch_ms() >= self.state["write_after"]:
                    # A generator's call stack cannot be checkpointed. Record the
                    # issued action and never restart a half-driven generator.
                    self.state["plan"] = dict(kind=kind, tick=tick, actions=[action], next=1)
                    if not journaled:
                        await self.journal_mutation(kind, tick=tick)
                        journaled = True
                    status = await self.send_action(action, observe)
                    if status is None:
                        break
                    action = actions.send(status)
            except StopIteration:
                pass
            finally:
                actions.close()
                self.state["plan"] = None
                self.checkpoint_now()
            return
        if actions is not None:
            self.state["plan"] = dict(kind=kind, tick=tick, actions=list(actions), next=0)
        await self.resume_plan(observe=observe)

    async def resume_plan(self, *, observe=True):
        plan = self.state["plan"]
        if plan is None:
            return
        kind, tick = plan["kind"], plan["tick"]
        if epoch_ms() < self.state["write_after"] and self.is_current(kind, tick):
            return
        lanes = defaultdict(deque)
        cancellations = defaultdict(deque)
        for action in plan["actions"][plan["next"]:]:
            try:
                method, path, body = policy_action(action)
                if method == "DELETE":
                    cancellations[path].append(action)
                elif method == "POST" and path == "/contracts":
                    lanes[method, path, body["supplierId"]].append(action)
                elif method == "PUT":
                    sku = body or {}
                    lanes[method, path, sku.get("productCategory"), sku.get("qualityTier")].append(action)
                else:
                    lanes[method, path].append(action)
            except (TypeError, KeyError, ValueError, AttributeError) as exc:
                self.trace.error("invalid action", exc)
        journaled = False
        # Cancellations can free funds and contract slots for the rest of the
        # plan. Preserve same-supplier submission and same-SKU price order.
        for group in (cancellations, lanes):
            while group and self.is_current(kind, tick) and epoch_ms() >= self.state["write_after"]:
                if not journaled:
                    await self.journal_mutation(kind, tick=tick)
                    journaled = True
                    if not self.is_current(kind, tick):
                        break
                window = []
                for key in list(group)[:self.client.write_parallelism]:
                    window.append(group[key].popleft())
                    if not group[key]:
                        del group[key]
                plan["next"] += len(window)
                replies = await asyncio.gather(*(self.send_action(action, observe and kind != "award")
                                                 for action in window), return_exceptions=True)
                for reply in replies:
                    if isinstance(reply, AuthRejected):
                        raise reply
                    if isinstance(reply, Exception):
                        self.trace.error("action", reply)
                if any(reply is None for reply in replies):
                    # The next frame reconciles ambiguous writes. The other
                    # actions already dispatched in this window can finish.
                    break
            if group:
                break
        if plan["next"] < len(plan["actions"]):
            self.trace.log("plan_interrupted", plan=plan)
        self.state["plan"] = None
        self.checkpoint_now()

    async def trade(self, world):
        tick = world.state["tick"]
        snapshot = world.snapshot if tick else None
        if world.rest_only and snapshot:
            # Retain short-lived reservations for recent submissions. The kit
            # provides neither the ID nor activation state in the POST reply.
            orders = [row for row in self.state["rest_orders"] if row["tick"] + row["durationTicks"] > tick]
            self.state["rest_orders"] = orders
            names = {row["id"]: row["name"] for row in world.suppliers}
            estimates = [dict(contractId=-i, supplierId=row["supplierId"], storeId=row["storeId"],
                              supplierName=names.get(row["supplierId"], ""), quantityPerTick=row["quantityPerTick"],
                              offeredPrice=row["offeredPrice"], durationTicks=row["tick"] + row["durationTicks"] - tick,
                              startTick=None, endTick=row["tick"] + row["durationTicks"], status="QUEUED")
                         for i, row in enumerate(orders, 1)]
            cached = self.poll.last_private
            known = (snapshot.contracts["contracts"] if cached and cached[0] == world.signature
                     else [row for row in self.state["rest_contracts"] if row["endTick"] > tick])
            snapshot = replace(snapshot, contracts={"contracts": known + estimates})
        elif tick:
            self.state["rest_orders"] = [row for row in self.state["rest_orders"] if row["tick"] >= tick]
            self.state["rest_contracts"] = snapshot.contracts["contracts"]
        frame = self.frame(world, snapshot)
        await self.award(world, frame)
        await self.resume_plan()
        if tick <= self.state["tick"]:
            return
        self.state["tick"] = tick
        act = tick or getattr(self.policy, "tick_zero", False)
        self.observe(frame, "on_tick" if act else None)
        actions = self.callback("on_tick", frame) if act else None
        self.state["inbox"] = {}
        # Commit the policy's new tick and proposed actions together.
        try:
            await self.actions(actions, "tick", tick)
        except (AuthRejected, OSError):
            raise
        except (Exception, SystemExit) as exc:
            self.trace.error("policy actions", f"{type(exc).__name__} {exc}")
        self.checkpoint_now()

    def finish(self, frame):
        if self.state["marked"] == "FINISHED":
            return
        self.observe(frame)
        self.settled([])
        self.state["marked"] = "FINISHED"
        self.state["phase"] = "FINISHED"
        self.feed.final = None
        me = frame["me"]["teamName"]
        score = next((r for r in frame["leaderboard"] if r["teamName"] == me), None)
        count = len(frame["market"]["stores"])
        self.memory = dict(rttMs=self.client.clock.rtt, tickIntervalMs=self.feed.tick_ms,
                           roundLengthTicks=frame["tick"],
                           auctionRoundMs=self.state.get("auction_ms"),
                           outpostClearingPrices=list(self.state["clearing"].values()))
        if self.config.safety_net:
            self.memory["softSecondOutpost"] = count < 2
        self.pending_memory = self.memory
        self.poll.tick_prior_ms = self.memory["tickIntervalMs"]
        self.games += 1
        self.trace.log("finished", game=self.games, score=score, outposts=count, measurements=self.memory,
                       lobbySeen=self.started_from_lobby)
        self.checkpoint_now()

    async def step(self, world):
        state = world.state
        phase = state["phase"]
        if phase == "LOBBY" and any(row["owner"] for row in state["stores"]):
            if not self.orphan_reported:
                self.trace.error("lobby", "server reports a lobby with existing outposts; waiting for a published game")
                self.orphan_reported = True
            return
        if not state["gameName"] and phase == "LOBBY":
            return
        if self.identity is None and phase == "FINISHED":
            # The kit drops gameName on finish. Only count finals for games we
            # have identified while active in this process.
            return
        if (phase in ("LOBBY", "AUCTION") and self.state["phase"] == "PLAYING"
                and self.last_active_world and self.feed.final):
            # A new lobby can be published between REST polls. Preserve the final
            # score already delivered by the stream before resetting policy state.
            final = self.feed.final
            prior = self.last_active_world
            archived = replace(prior, state=prior.state | {"phase": "FINISHED", "tick": final.number, "gameName": None})
            snapshots = final.market is not None and final.contracts is not None
            self.finish(self.frame(archived, final if snapshots else None,
                                   leaderboard=final.leaderboard))
        if phase != "FINISHED" and (
                self.identity is None or self.identity != world.signature or not self.policy_ready
                or (phase == "LOBBY" and self.state["phase"] != "LOBBY")
                or (phase == "AUCTION" and self.state["phase"] in ("PLAYING", "FINISHED"))
                or (phase == "PLAYING" and state["tick"] < self.state["tick"])):
            self.start_game(world)
            if not self.policy_ready:
                return
        self.state["phase"] = phase
        if phase != "FINISHED":
            self.learn_contract_limit(advertised_contract_limit(state))
        if phase == "PLAYING":
            self.last_active_world = world
            await self.trade(world)
        else:
            current = self.feed.committed
            final = (current if phase == "FINISHED" and current and current.phase == phase
                     and current.number == state["tick"] else None)
            if phase == "FINISHED" and state["tick"] and final is None:
                if self.finish_wait_started is None:
                    self.finish_wait_started = epoch_ms()
                if epoch_ms() - self.finish_wait_started < self.config.timeout * 1000:
                    return  # A cancel or a broken stream can leave just the REST final.
            frame = self.frame(world, final)
            if phase == "FINISHED":
                self.finish(frame)
            elif phase == "AUCTION":
                lots = list(self.feed.lots.values())
                if (duration := frame["auctionSettings"].get("roundDurationSeconds")):
                    self.state["auction_ms"] = duration * 1000
                elif lots:
                    self.state["auction_ms"] = self.lot_duration(frame["auctionSettings"], lots)
                self.observe_once(frame)
                await self.resume_plan(observe=False)
                await self.award(world, frame)
                await self.auction(world, frame)
            else:
                self.observe_once(frame)

    def observe_once(self, frame):
        marker = self.identity, frame["phase"], frame["tick"]
        if marker != self.observed_static:
            self.observed_static = marker
            self.observe(frame)

    async def run(self):
        while self.poll.profile is None:
            try:
                self.poll.profile = await self.poll.get("/teams/me", dict, retry=True)
            except AuthRejected:
                raise
            except Exception as exc:
                self.trace.error("initial connection", exc)
                await asyncio.sleep(.8)
        self.client.start_stream(self.feed.queue)
        self.snapshots = Snapshots(self.checkpoint, self.memory_file, self.trace)
        tasks = [asyncio.create_task(self.feed.consume()), asyncio.create_task(self.poll.run()),
                 asyncio.create_task(self.warm_bid_connection())]
        try:
            while self.games < self.config.games:
                auth_pause = self.client.check_auth()
                for task in tasks:
                    if task.done():
                        task.result()
                self.wake.clear()
                if not auth_pause and self.poll.latest is not None:
                    try:
                        await self.step(self.poll.latest)
                    except AuthRejected:
                        raise
                    except (Exception, SystemExit) as exc:
                        self.trace.error("live frame", f"{type(exc).__name__} {exc}")
                    try:
                        self.submit_checkpoint()
                    except Exception as exc:
                        self.trace.error("checkpoint snapshot", exc)
                try:
                    auction = not auth_pause and self.state["phase"] == "AUCTION"
                    await asyncio.wait_for(self.wake.wait(), .008 if auction else .1)
                except TimeoutError:
                    pass
        finally:
            self.client.stop_stream.set()
            for task in tasks:
                task.cancel()
            await asyncio.gather(*tasks, return_exceptions=True)
            self.journal_pool.shutdown(cancel_futures=True)
            self.snapshots.close()

    async def warm_bid_connection(self):
        if not hasattr(getattr(self.config, "factory", None), "fallback_bid_lead_ms"):
            while True:
                if self.state["phase"] == "LOBBY" and (not self.poll.latest or self.poll.latest.state["phase"] == "LOBBY"):
                    await self.client.request("GET", "/game/state", bid_lane=True)
                await asyncio.sleep(4)

        while True:
            interval = await self.probe_lobby()
            await asyncio.sleep(interval)

    async def probe_lobby(self):
        latency = self.bid_latency
        world = self.poll.latest
        if latency is None or world is None:
            return .2
        if self.feed.lots or (self.feed.tick and self.feed.tick.phase == "AUCTION"):
            self.probes_closed = True
        if (self.probes_closed or not world.state.get("gameName")
                or world.state["phase"] != "LOBBY" or self.state["phase"] != "LOBBY"
                or epoch_ms() < self.poll.paused_until or self.client.check_auth()):
            return .2
        reply = await self.client.request("GET", "/game/state", bid_lane=True)
        if latency is not self.bid_latency:
            return .2
        if reply.status == 200 and isinstance(reply.body, dict):
            if reply.body.get("phase") != "LOBBY":
                self.probes_closed = True
            elif reply.rtt_ms is not None and reply.body.get("gameName") == world.state["gameName"]:
                latency.probes.append(reply.rtt_ms)
                if len(latency.probes) in (1, 50, 100, 200):
                    self.trace.log("lobby_latency", **latency.summary(latency.probes))
        if reply.timeout_ms is not None:
            latency.timeout_floor = max(latency.timeout_floor, reply.timeout_ms)
            self.trace.log("probe_timeout", elapsedMs=reply.timeout_ms)
        if reply.status == 429:
            self.poll.paused_until = max(self.poll.paused_until, epoch_ms() + reply.retry_ms(1000))
        return 4 if len(latency.probes) == 200 else .2
