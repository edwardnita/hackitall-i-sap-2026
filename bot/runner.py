"""Live policy lifecycle, auction scheduling and write-ahead recovery."""
import asyncio
from collections.abc import Mapping
from dataclasses import dataclass, replace
import math
from statistics import median

from sim.run_match import View, policy_action

from .client import AuthRejected, epoch_ms
from .feed import Feed, WorldPoll
from .state import atomic_json, decode, encode, read_json
from .view import project


PHASE_ORDER = ("LOBBY", "AUCTION", "PLAYING", "FINISHED")


@dataclass
class AuctionClock:
    batch: tuple = ()
    published: tuple = ()
    slots: tuple = ()
    retry_at: float = 0

    def due(self, lots, server_now, lead, duration, cooldown, timers, event_only):
        batch = tuple((lot["roundId"], lot["endsAtEpochMs"]) for lot in lots)
        published = tuple((lot["currentHighBid"], lot["currentLeader"]) for lot in lots)
        deadline = min(end for _, end in batch)
        arrival = server_now + lead
        start = deadline - duration
        if arrival >= deadline or cooldown <= 0 or duration <= 0:
            return False
        slots = (max(0, math.floor((arrival - start) / cooldown)),
                 *(arrival >= deadline - ms for ms in timers if 0 < ms <= duration))
        retry = self.retry_at and epoch_ms() >= self.retry_at
        changed = batch != self.batch or published != self.published
        due = changed or (not event_only and (slots != self.slots or retry))
        if due:
            self.batch, self.published, self.slots = batch, published, slots
            if retry:
                self.retry_at = 0
        return due


def round_state():
    return dict(phase="LOBBY", tick=-1, awarded=[], lots={}, clearing={}, bids={},
                bid_after=0, write_after=0, plan=None, inbox={}, marked=None)


class Bot:
    def __init__(self, config, client, trace):
        self.config, self.client, self.trace = config, client, trace
        self.wake = asyncio.Event()
        self.feed = Feed(trace, self.wake, self.report_committed)
        self.poll = WorldPoll(client, trace, self.feed, self.wake)
        self.checkpoint = config.log_dir / "live-state.json"
        self.memory_file = config.log_dir / "round-memory.json"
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
        games = self.saved.get("games", 0)
        self.games = games if type(games) is int and games >= 0 else 0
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

    def checkpoint_now(self):
        try:
            policy = encode(vars(self.policy)) if self.policy is not None else None
        except (TypeError, ValueError) as exc:
            self.trace.error("policy checkpoint", exc)
            policy = None
        data = dict(version=1, config=self.config.signature, identity=self.identity,
                    state=self.state, games=self.games, policy=policy)
        atomic_json(self.checkpoint, self.trace.redact(data))

    def observe(self, frame, callback=None):
        data = dict(frame)
        self.trace.log("view", callback=callback, body=data)
        self.status(data)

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
        initial = self.saved
        self.identity = world.signature
        self.reported = None
        self.observed_static = None
        self.auction_clock = AuctionClock()
        self.state = round_state()
        prior = initial.get("state")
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
        self.policy_ready = False
        if can_resume:
            self.state = prior
            try:
                restored = decode(initial["policy"])
                if not isinstance(restored, dict):
                    raise ValueError("policy state unavailable")
                vars(self.policy).update(restored)
                self.policy_ready = True
                self.saved = {}
                self.trace.log("restored", phase=prior["phase"], tick=prior["tick"], plan=prior["plan"])
                return
            except (TypeError, KeyError, ValueError, IndexError, AttributeError) as exc:
                self.trace.error("restore policy", exc)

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
            frame = View(data, data)
        self.observe(frame, "reset")
        try:
            self.policy.reset(frame)
        except (Exception, SystemExit) as exc:
            self.trace.error("policy reset", f"{type(exc).__name__} {exc}")
            return
        self.policy_ready = True
        self.saved = {}
        if state["phase"] == "AUCTION" and isinstance(getattr(self.policy, "auctioned", None), set):
            self.policy.auctioned.update(s["name"] for s in state["stores"] if s["owner"])
        self.checkpoint_now()

    def frame(self, world, tick_frame=None, *, phase=None, lot=None, lots=None, leaderboard=None):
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
                        self.client.clock.now(), stats=tick_frame.zones if tick_frame else None,
                        links=world.links, auction=lot, auctions=lots)
        if self.state["inbox"]:
            data = dict(frame) | self.state["inbox"]
            frame = View(data, data)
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
        if not self.feed.live:
            return
        now = self.client.clock.now()
        lots = sorted((lot for lot in self.feed.lots.values() if lot["endsAtEpochMs"] > now),
                      key=lambda lot: lot["roundId"])
        self.settled(lots)
        first = lots[0] if lots else None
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
        lead = self.client.clock.rtt / 2 + 8
        if not self.auction_clock.due(lots, now, lead, duration, cooldown,
                                      getattr(self.policy, "timers", ()), getattr(self.policy, "event_only", False)):
            return
        for lot in lots:
            view = self.frame(world, lot=lot, lots=lots)
            if epoch_ms() < self.state["bid_after"]:
                self.observe(view)
                self.auction_clock.retry_at = self.state["bid_after"]
                continue
            if lot is first:
                self.extend_auction_cache(view, lots)
            self.observe(view, "on_auction")
            amount = self.callback("on_auction", view)
            if amount is None:
                continue
            if type(amount) is not int or amount < 1:
                self.trace.error("on_auction", "bid must be a positive integer")
                continue
            await self.bid(lot, amount, cooldown, lead)

    async def bid(self, lot, amount, cooldown, lead):
        rid = lot["roundId"]
        previous = self.state["bids"].get(str(rid), {})
        if self.client.clock.now() + lead >= lot["endsAtEpochMs"]:
            return
        if previous.get("amount") == amount and previous.get("status") in (None, 200):
            return
        self.state["bids"][str(rid)] = {"amount": amount, "status": None}
        self.state["bid_after"] = epoch_ms() + cooldown
        self.checkpoint_now()
        reply = await self.client.request("POST", "/auction/bid", {"roundId": rid, "amount": amount})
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
        if not self.feed.live or not world:
            return False
        phase = world.state["phase"]
        if kind == "award":
            return phase in ("AUCTION", "PLAYING")
        return (phase == "PLAYING" and world.state["tick"] == tick
                and (not self.feed.tick or self.feed.tick.phase != "PLAYING"
                     or self.feed.tick.number <= tick))

    async def send_action(self, action, observe):
        method, path, body = policy_action(action)
        reply = await self.client.request(method, path, body)
        status = reply.status
        if status is not None and observe:
            if callable(getattr(self.policy, "on_response", None)):
                self.callback("on_response", action, status, reply.body)
            elif (status == 400 and isinstance(reply.body, Mapping)
                  and "duration must not exceed" in reply.body.get("error", "")):
                self.state["inbox"]["contractError"] = reply.body
        if status == 429:
            self.state["write_after"] = epoch_ms() + reply.retry_ms(1000)
        if status != 200:
            self.trace.error("action", f"{method} {path} HTTP {status} {reply.body or ''}")
        return status

    async def actions(self, actions, kind, tick, *, observe=True):
        if hasattr(actions, "send"):
            status = None
            try:
                action = next(actions)
                while self.is_current(kind, tick) and epoch_ms() >= self.state["write_after"]:
                    # A generator's call stack cannot be checkpointed. Record the
                    # issued action and never restart a half-driven generator.
                    self.state["plan"] = dict(kind=kind, tick=tick, actions=[action], next=1)
                    self.checkpoint_now()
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
            self.checkpoint_now()
        await self.resume_plan(observe=observe)

    async def resume_plan(self, *, observe=True):
        plan = self.state["plan"]
        if plan is None:
            return
        kind, tick = plan["kind"], plan["tick"]
        while plan["next"] < len(plan["actions"]) and self.is_current(kind, tick):
            if epoch_ms() < self.state["write_after"]:
                return
            action = plan["actions"][plan["next"]]
            plan["next"] += 1
            self.checkpoint_now()
            try:
                status = await self.send_action(action, observe and kind != "award")
            except (TypeError, KeyError, ValueError, AttributeError) as exc:
                self.trace.error("invalid action", exc)
            else:
                if status is None:
                    # The next committed contracts frame resolves the unknown
                    # outcome. Never send the ambiguous mutation a second time.
                    break
        if plan["next"] < len(plan["actions"]):
            self.trace.log("plan_interrupted", plan=plan)
        self.state["plan"] = None
        self.checkpoint_now()

    async def trade(self, world):
        tick = world.state["tick"]
        current = self.feed.committed
        if not self.feed.live:
            return
        if tick and (current is None or current.number != tick or current.phase != "PLAYING"):
            return  # REST can see the tick counter before shopping commits.
        frame = self.frame(world, current if tick else None)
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
        atomic_json(self.memory_file, self.memory)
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
            prior = self.saved.get("state")
            if (self.saved.get("identity") and isinstance(prior, dict)
                    and prior.get("phase") == "PLAYING" and 0 <= prior.get("tick", -1) <= state["tick"]):
                self.identity, self.state = self.saved["identity"], prior
                self.saved = {}
            else:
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
            except ValueError as exc:
                self.trace.error("initial connection", exc)
                await asyncio.sleep(.8)
        self.client.start_stream(self.feed.queue)
        tasks = [asyncio.create_task(self.feed.consume()), asyncio.create_task(self.poll.run())]
        try:
            while self.games < self.config.games:
                self.client.check_auth()
                for task in tasks:
                    if task.done():
                        task.result()
                self.wake.clear()
                if self.poll.latest is not None:
                    try:
                        await self.step(self.poll.latest)
                    except (TypeError, KeyError, ValueError, AttributeError, IndexError, SystemExit) as exc:
                        self.trace.error("live frame", f"{type(exc).__name__} {exc}")
                try:
                    auction = self.state["phase"] == "AUCTION"
                    await asyncio.wait_for(self.wake.wait(), .008 if auction else .1)
                except TimeoutError:
                    pass
        finally:
            self.client.stop_stream.set()
            for task in tasks:
                task.cancel()
            await asyncio.gather(*tasks, return_exceptions=True)
