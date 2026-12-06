"""Live adapter regressions that run without a server or credentials."""
import asyncio
from collections import Counter, defaultdict
from copy import deepcopy
from http.client import RemoteDisconnected
import json
import re
import os
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import AsyncMock, Mock, patch

from sim.atlas2.genome import GeneBot
from sim.engine import Engine
from sim.run_match import view

from .client import AuthGate, AuthRejected, BidLatency, Client, Clock, Reply, epoch_ms
from .config import load
from .feed import Feed, World, WorldPoll
from .runner import CHECKPOINT_MAX_AGE_MS, AuctionClock, Bot, advertised_contract_limit, round_state
from .state import AlreadyRunning, InstanceLock, Snapshots, Trace, append_journal, atomic_json, decode, encode
from .view import game_signature, project


GENES = json.loads(Path("sim/rounds/astra_inputs.json").read_text())["proven_2"]["genes"]
MAP = {
    "stores": [{"name": "North", "shelfCapacity": 50}, {"name": "South", "shelfCapacity": 60}],
    "zones": [{"name": "Central", "population": 100, "stores": ["North", "South"]}],
    "suppliers": [{"name": "Drill", "pricePerUnit": 20, "capacityPerTick": 500}],
}


def adapter_view(engine, current=None, cursor=(0, 0)):
    state = engine.state(0)
    # Represent the fields as the Spring serializers and REST routes do.
    state["zones"][0]["storeIds"] = [1, 2]
    leaders = [{k: v for k, v in r.items() if v is not None} for r in engine.leaderboard()]
    frame = project(state, {"mapId": 1, "data": None},
                    {s["id"]: engine.detail(i, 0) for i, s in enumerate(engine.stores)},
                    engine.supplier_view(), leaders,
                    {"teamName": "Us", "displayName": "Us", "balance": engine.balance[0]},
                    engine.market(0), engine.contract_event(0, *cursor), engine.now,
                    auction=current, auctions=[current] if current else None)
    return dict(frame)


class ViewTests(unittest.TestCase):
    def test_exact_parity_and_proven_2_decisions(self):
        engine = Engine(MAP, {}, ["Us", "Rival"])
        cursor = [[0, 0], [0, 0]]
        v = view(engine, 0, None, cursor)
        live = adapter_view(engine)
        # The server sends no map data; the live view rebuilds the outposts' zones from storeIds,
        # as the simulations hand policies the map.
        self.assertEqual(live["map"]["data"], {"stores": [
            {"id": 1, "name": "North", "zones": ["Central"]}, {"id": 2, "name": "South", "zones": ["Central"]}]})
        self.assertEqual(dict(v) | {"map": live["map"]}, live)
        sim, bot = GeneBot(GENES), GeneBot(GENES)
        sim.reset(dict(v) | {"map": live["map"]})  # the simulations hand policies the map too
        bot.reset(live)

        engine.start_auction()
        engine.open_round(7, 0, 10000)
        lot = engine.auction_event(7)
        v = view(engine, 0, lot, cursor, [lot])
        live = adapter_view(engine, lot)
        self.assertEqual(dict(v) | {"map": live["map"]}, live)
        amount = sim.on_auction(v)
        self.assertEqual(amount, bot.on_auction(live))
        self.assertIsNotNone(amount)
        status, _ = engine.action(0, "POST", "/auction/bid", {"roundId": 7, "amount": amount})
        sim.on_bid_result(7, amount, status)
        bot.on_bid_result(7, amount, status)
        engine.close_batch()
        engine.start_play()

        for tick in range(5):
            self.assertEqual(engine.tick, tick)
            live = adapter_view(engine, cursor=cursor[0])
            simulated = view(engine, 0, None, cursor)
            self.assertEqual(dict(simulated) | {"map": live["map"]}, live)
            left, right = sim.on_tick(simulated), bot.on_tick(live)
            self.assertEqual(left, right)
            from sim.run_match import apply_actions
            apply_actions(engine, 0, left, sim.on_response)
            bot._receipt = sim._receipt.copy()
            engine.step()

    def test_tick_not_committed_until_private_contract_frame(self):
        report = Mock()
        feed = Feed(SimpleNamespace(), asyncio.Event(), report)
        feed.update("_connect", None, 0)
        feed.update("tick", dict(tick=1, phase="PLAYING", leaderboard=[]), 1000)
        feed.update("market", {"stores": []}, 1001)
        self.assertIsNone(feed.committed)
        feed.update("contracts", {"contracts": [], "expired": [4]}, 1002)
        self.assertEqual(feed.committed.contracts, {"contracts": [], "expired": [4]})
        feed.update("contracts", {"contracts": [], "cancelled": [5]}, 1003)
        report.assert_called_once_with(feed.committed)
        feed.update("_disconnect", None, 1003)
        self.assertIsNone(feed.committed)


class ConfigTests(unittest.TestCase):
    def fixture_config(self, folder):
        fixture = Path(folder) / "challengers.json"
        fixture.write_text(json.dumps({"challengers": {
            "genome_fixture": {"genes": GENES},
            "fixed_fixture": {"fixed": "ours_v2"},
        }}))
        # Independent of which strategy config/bot.toml currently plays.
        original = Path("config/bot.toml").read_text()
        policy = f'[policy]\nclass = "sim.atlas2.genome:GeneBot"\ngenes = "{fixture.as_posix()}#genome_fixture"\n\n'
        return re.sub(r"\[policy\]\n.*?\n\n", lambda _: policy, original, count=1, flags=re.S)

    def test_fixed_challenger_can_be_selected_by_changing_only_the_genes_line(self):
        env = {"GAME_URL": "http://127.0.0.1:8081", "TEAM_API_KEY": "fake-team-key"}
        with tempfile.TemporaryDirectory() as folder, patch("bot.config.environment", return_value=env):
            path = Path(folder) / "bot.toml"
            original = self.fixture_config(folder)
            path.write_text(original)
            config, _ = load(path)
            self.assertIsInstance(config.policy(), GeneBot)
            self.assertFalse(config.safety_net)
            path.write_text(original.replace("#genome_fixture", "#fixed_fixture"))
            replaced, _ = load(path)
            self.assertEqual(type(replaced.policy()).__module__, "sim.policies.versions.ours_v2")

    def test_safety_net_adjusts_second_outpost_genes_without_mutating_the_base(self):
        env = {"GAME_URL": "http://127.0.0.1:8081", "TEAM_API_KEY": "fake-team-key"}
        with tempfile.TemporaryDirectory() as folder, patch("bot.config.environment", return_value=env):
            path = Path(folder) / "bot.toml"
            path.write_text(self.fixture_config(folder))
            config, _ = load(path)
        soft = config.policy(second_outpost=True).g
        self.assertLess(soft["second_quantile"], GENES["second_quantile"])
        self.assertGreater(soft["second_value_fraction"], GENES["second_value_fraction"])
        self.assertEqual(soft["site_quantile"], GENES["site_quantile"])
        self.assertEqual(config.policy().g, GENES)


class RecoveryTests(unittest.IsolatedAsyncioTestCase):
    async def test_uncommitted_rest_tick_does_not_make_a_playing_view(self):
        client, trace = Mock(), Mock()
        feed = Feed(trace, asyncio.Event())
        feed.update("_connect", None, epoch_ms())
        poll = WorldPoll(client, trace, feed, asyncio.Event())
        requests = []

        async def get(path, *_args, **_kwargs):
            requests.append(path)
            return {"phase": "PLAYING", "tick": 1}

        poll.get = get
        await poll.refresh()
        self.assertEqual(requests, ["/game/state"])
        self.assertIsNone(poll.latest)

    async def test_disconnect_keeps_trading_with_rest_inventory_and_403_supplier_links(self):
        engine = Engine(MAP, {"playerSupplierAssociationsVisibility": True}, ["Us", "Rival"])
        engine.start_auction()
        engine.open_round(1, 0, 10000)
        engine.action(0, "POST", "/auction/bid", {"roundId": 1, "amount": 8})
        engine.close_batch()
        engine.start_play()
        engine.step()
        state = engine.state(0)
        replies = {"/game/state": state, "/game/map": {"mapId": state["mapId"], "data": None},
                   "/teams/me": {"teamName": "Us", "displayName": "Us", "balance": engine.balance[0]},
                   "/leaderboard": engine.leaderboard(), "/suppliers": engine.supplier_view()}
        replies.update({f"/stores/{s['id']}": engine.detail(i, 0) for i, s in enumerate(engine.stores)})
        replies["/stores/1"]["inventory"] = [{"productCategory": "SPICE", "qualityTier": "BASIC", "quantity": 3}]

        async def request(method, path, *_args, **_kwargs):
            if method == "PUT":
                return Reply(200)
            if path == "/admin/supplier-links":
                return Reply(403)
            return Reply(200, replies[path])

        with tempfile.TemporaryDirectory() as folder:
            policy = SimpleNamespace(reset=Mock(), on_tick=Mock(return_value=[{"type": "price", "storeId": 1, "price": 7}]))
            config = SimpleNamespace(log_dir=Path(folder), signature="fixture", safety_net=False, games=3,
                                     policy=lambda *_a, **_kw: policy)
            client = SimpleNamespace(clock=Clock(), write_parallelism=6, request=AsyncMock(side_effect=request))
            bot = Bot(config, client, Mock())
            self.addCleanup(bot.journal_pool.shutdown)
            bot.feed.update("_connect", None, epoch_ms())
            bot.feed.update("_disconnect", None, epoch_ms())
            await bot.poll.refresh()
            world = bot.poll.latest
            self.assertTrue(world.rest_only)
            self.assertIsNone(world.links)
            await bot.step(world)
            frame = policy.on_tick.call_args.args[0]
            self.assertEqual(frame["market"]["stores"][0]["usedShelfSpace"], 3)
            client.request.assert_any_await("PUT", "/stores/1/pricing", {"price": 7})

    async def test_reconnect_during_rest_reads_prefers_the_private_tick(self):
        engine = Engine(MAP, {}, ["Us", "Rival"])
        engine.start_auction()
        engine.start_play()
        engine.step()
        state = engine.state(0)
        trace = Mock()
        feed = Feed(trace, asyncio.Event())
        feed.update("_disconnect", None, epoch_ms())
        poll = WorldPoll(Mock(), trace, feed, asyncio.Event())
        replies = {"/game/state": state, "/game/map": {"mapId": state["mapId"], "data": None},
                   "/teams/me": {"teamName": "Us", "displayName": "Us", "balance": engine.balance[0]},
                   "/leaderboard": engine.leaderboard(), "/suppliers": engine.supplier_view()}
        replies.update({f"/stores/{row['id']}": engine.detail(i, 0) for i, row in enumerate(engine.stores)})

        async def get(path, *_args, **_kwargs):
            if path == "/teams/me":
                now = epoch_ms()
                feed.update("_connect", None, now)
                feed.update("tick", dict(tick=state["tick"], phase="PLAYING", leaderboard=engine.leaderboard()), now)
                feed.update("market", engine.market(0), now)
                feed.update("contracts", {"contracts": []}, now)
            return replies[path]

        poll.get = get
        await poll.refresh()
        self.assertIsNone(poll.latest)
        await poll.refresh()
        self.assertFalse(poll.latest.rest_only)
        self.assertIs(poll.latest.snapshot, feed.committed)

    async def test_disconnect_keeps_announced_auction_lot_eligible_for_bid(self):
        engine = Engine(MAP, {}, ["Us", "Rival"])
        engine.start_auction()
        engine.open_round(1, 0, int(epoch_ms() + 500))
        state = engine.state(0)
        details = {s["id"]: engine.detail(i, 0) for i, s in enumerate(engine.stores)}
        world = World(state, {"teamName": "Us", "displayName": "Us", "balance": engine.balance[0]},
                      {"mapId": state["mapId"], "data": None}, details, engine.supplier_view(),
                      engine.leaderboard(), None, game_signature(state), epoch_ms())
        with tempfile.TemporaryDirectory() as folder:
            policy = SimpleNamespace(reset=Mock(), on_auction=Mock(return_value=20))
            config = SimpleNamespace(log_dir=Path(folder), signature="fixture", safety_net=False, games=3,
                                     policy=lambda *_a, **_kw: policy)
            bot = Bot(config, SimpleNamespace(clock=Clock()), Mock())
            self.addCleanup(bot.journal_pool.shutdown)
            bot.bid = AsyncMock()
            bot.feed.update("_connect", None, epoch_ms())
            bot.feed.update("auction", engine.auction_event(1), epoch_ms() - 150)
            bot.feed.update("_disconnect", None, epoch_ms())
            await bot.step(world)
            bot.bid.assert_awaited_once()
            self.assertEqual(bot.bid.await_args.args[0]["roundId"], 1)

    async def test_auction_callbacks_receive_the_same_scheduled_time_as_the_simulator(self):
        engine = Engine(MAP, {"auctionRoundDurationSeconds": 2, "auctionBidCooldownMs": 500}, ["Us", "Rival"])
        engine.start_auction()
        engine.open_round(1, 0, 9000)
        state = engine.state(0)
        details = {s["id"]: engine.detail(i, 0) for i, s in enumerate(engine.stores)}
        world = World(state, {"teamName": "Us", "displayName": "Us", "balance": engine.balance[0]},
                      {"mapId": state["mapId"], "data": None}, details, engine.supplier_view(),
                      engine.leaderboard(), None, game_signature(state), 7000)
        with tempfile.TemporaryDirectory() as folder, patch("bot.runner.BID_MARGIN_MS", 10):
            config = SimpleNamespace(log_dir=Path(folder), signature="fixture")
            clock = SimpleNamespace(now=Mock(), rtt=0, offset=0)
            bot = Bot(config, SimpleNamespace(clock=clock), Mock())
            self.addCleanup(bot.journal_pool.shutdown)
            bot.bid = AsyncMock()
            bot.feed.update("auction", engine.auction_event(1), 0)
            bot.policy = SimpleNamespace(timers=(150,), on_auction=Mock(
                side_effect=lambda frame: 20 if frame["auction"]["endsAtEpochMs"] - frame["nowMs"] <= 150 else None))

            for server_now, simulator_now in ((6990, 7000), (8493, 8500), (8843, 8850)):
                clock.now.return_value = server_now
                bot.local_work.clear()
                frame = bot.frame(world)
                self.assertEqual(frame["nowMs"], server_now)
                await bot.auction(world, frame)
                self.assertEqual(bot.policy.on_auction.call_args.args[0]["nowMs"], simulator_now)

            bot.bid.assert_awaited_once_with(engine.auction_event(1), 20, 500, 10)

    async def test_stale_and_missing_checkpoints_bootstrap_from_live_state(self):
        engine = Engine(MAP, {}, ["Us", "Rival"])
        engine.start_auction()
        engine.open_round(1, 0, 10000)
        engine.action(0, "POST", "/auction/bid", {"roundId": 1, "amount": 8})
        engine.close_batch()
        engine.start_play()
        state = engine.state(0)
        world = World(state, {"teamName": "Us", "displayName": "Us", "balance": engine.balance[0]},
                      {"mapId": 1, "data": None}, {s["id"]: engine.detail(i, 0) for i, s in enumerate(engine.stores)},
                      engine.supplier_view(), engine.leaderboard(), None, game_signature(state), 0)
        with tempfile.TemporaryDirectory() as folder:
            config = SimpleNamespace(log_dir=Path(folder), signature="fixture", safety_net=False, games=3,
                                     policy=lambda *_a, **_kw: GeneBot(GENES))
            client = SimpleNamespace(clock=Clock())
            for saved in ({}, {"identity": world.signature, "savedAtMs": int(epoch_ms()),
                               "state": round_state() | {"phase": "PLAYING", "tick": 15},
                               "policy": encode({"last_tick": 15})}):
                bot = Bot(config, client, Mock())
                bot.checkpoint_now = Mock()
                bot.saved = saved
                bot.start_game(world)
                self.assertTrue(bot.policy_ready)
                self.assertEqual(bot.state["tick"], -1)
                self.assertTrue(bot.policy.on_tick(bot.frame(world)))

            saved_state = round_state() | {"phase": "PLAYING", "tick": 0, "bid_after": 123.5}
            del saved_state["contract_limit"]  # Checkpoint written before the adapter learned caps.
            bot.saved = {"identity": world.signature, "savedAtMs": int(epoch_ms()), "state": saved_state,
                         "policy": encode({"last_tick": 0, "sample": "checkpoint"})}
            bot.start_game(world)
            self.assertEqual(bot.state["bid_after"], 123.5)
            self.assertEqual(bot.policy.sample, "checkpoint")
            self.assertIsNone(bot.state["contract_limit"])

            bot.saved = {"identity": world.signature, "savedAtMs": int(epoch_ms()),
                         "state": saved_state | {"contract_limit": 6}, "policy": encode({})}
            bot.start_game(world)
            self.assertEqual(bot.state["contract_limit"], 6)
            bot.start_game(World(state, world.profile, world.geometry, world.details,
                                 world.suppliers, world.leaderboard, None, "next game", 0))
            self.assertIsNone(bot.state["contract_limit"])

    async def test_saved_game_count_requires_age_and_matching_active_identity(self):
        state = Engine(MAP, {}, ["Us", "Rival"]).state(0)
        signature = game_signature(state)
        world = World(state, {}, {}, {}, [], [], None, signature, 0)
        with tempfile.TemporaryDirectory() as folder:
            config = SimpleNamespace(log_dir=Path(folder), signature="fixture", safety_net=False, games=3,
                                     policy=lambda *_a, **_kw: GeneBot(GENES))
            fresh = dict(config=config.signature, version=1, identity=signature, games=2,
                         savedAtMs=int(epoch_ms()), state=round_state(), policy=encode({}))
            cases = (
                ({"savedAtMs": fresh["savedAtMs"] - CHECKPOINT_MAX_AGE_MS - 1}, 0),
                ({"identity": "practice-game"}, 0),
                ({"games": 3}, 0),
                ({"state": round_state() | {"phase": "PLAYING", "tick": 12}}, 0),
                ({}, 2),
            )
            for changes, games in cases:
                with self.subTest(changes=changes):
                    atomic_json(config.log_dir / "live-state.json", fresh | changes)
                    bot = Bot(config, SimpleNamespace(clock=Clock()), Mock())
                    self.addCleanup(bot.journal_pool.shutdown)
                    self.assertEqual(bot.games, 0)
                    bot.frame = Mock(return_value={"phase": "LOBBY"})
                    bot.observe = Mock()
                    bot.policy_ready = False
                    config.policy = Mock(return_value=Mock())
                    bot.start_game(world)
                    self.assertTrue(bot.policy_ready)
                    self.assertEqual(bot.games, games)

    async def test_bid_journal_prevents_replaying_unanswered_bid_after_crash(self):
        with tempfile.TemporaryDirectory() as folder:
            config = SimpleNamespace(log_dir=Path(folder), signature="fixture", safety_net=False, games=3,
                                     policy=Mock(return_value=Mock()))
            engine = Engine(MAP, {}, ["Us", "Rival"])
            engine.start_auction()
            state = engine.state(0)
            identity = game_signature(state)
            snapshot = dict(config=config.signature, version=1, identity=identity, games=1,
                            savedAtMs=int(epoch_ms()), journalSeq=1, policy=encode({}),
                            state=round_state() | {"phase": "AUCTION"})
            atomic_json(config.log_dir / "live-state.json", snapshot)
            append_journal(config.log_dir / "mutation-journal.jsonl",
                           dict(kind="bid", status="pending", config=config.signature, seq=2, identity=identity,
                                at=int(epoch_ms()), until=int(epoch_ms() + 5000), roundId=12, amount=40))
            bot = Bot(config, SimpleNamespace(clock=Clock(), request=AsyncMock()), Mock())
            self.addCleanup(bot.journal_pool.shutdown)
            world = World(state, {}, {}, {}, [], [], None, identity, 0)
            bot.start_game(world)
            await bot.bid({"roundId": 12, "endsAtEpochMs": epoch_ms() + 5000}, 40, 100, 8)
            bot.client.request.assert_not_awaited()
            bot.policy.on_bid_result.assert_called_once_with(12, 40, 0)

    async def test_fragmented_parallel_open_extends_policy_cache_without_forgetting_exposure(self):
        engine = Engine(MAP, {}, ["Us", "Rival"])
        cursor = [[0, 0], [0, 0]]
        policy = GeneBot(GENES)
        policy.reset(view(engine, 0, None, cursor))
        engine.start_auction()
        engine.open_round(1, 0, 10000)
        engine.open_round(2, 1, 10000)
        a, b = [engine.auction_event(i) for i in (1, 2)]
        one = view(engine, 0, a, cursor, [a])
        policy.on_auction(one)
        exposure = policy.exposure.copy()
        bot = Bot.__new__(Bot)
        bot.policy, bot.trace = policy, Mock()
        both = view(engine, 0, a, cursor, [a, b])
        bot.extend_auction_cache(both, [a, b])
        self.assertEqual(set(policy.lot_values), {1, 2})
        self.assertEqual(policy.exposure, exposure)


class TimingTests(unittest.TestCase):
    def test_close_spike_responds_once_and_decays_on_next_deadline(self):
        latency = BidLatency()
        latency.probes.extend([50.] * 200)
        latency.open_lot(4000, 480, 500)
        latency.pending_read = (1., 400.)
        latency.observe_pending(1.02)
        self.assertEqual(latency.spike_lead, 0)
        latency.observe_pending(1.25)
        risky = latency.guarded_lead(65, 4000)
        self.assertGreater(risky, 400)
        self.assertIsNone(latency.pending_read)
        latency.open_lot(4000, 480, 500)
        self.assertEqual(latency.guarded_lead(65, 4000), risky)
        latency.open_lot(8000, 480, 500)
        self.assertLess(latency.guarded_lead(65, 4000), risky)
        self.assertEqual(BidLatency().spike_lead, 0)

    def test_close_spike_adapts_to_the_current_server(self):
        for typical, expected in [(40, True), (220, False)]:
            latency = BidLatency()
            latency.probes.extend([typical] * 200)
            latency.open_lot(4000, 480, 500)
            latency.observe_close(1800, 800)
            self.assertEqual(latency.spike_lead, 0)
            latency.observe_close(400, 180)
            self.assertEqual(latency.spike_lead > 0, expected)
            latency.observe_close(400, 4000, missed=True)
            self.assertEqual(latency.guarded_lead(260, 1000), 500)

    def test_bid_percentiles_cold_start_and_timeout(self):
        latency = BidLatency()
        latency.probes.extend(range(1, 100))
        self.assertEqual(latency.freeze(480)["targetLeadMs"], 480)
        latency.probes.extend(range(100, 201))
        timing = latency.freeze(480)
        self.assertEqual(timing["probe"], dict(count=200, provisional=False, p50Ms=100, p90Ms=180, p99Ms=198))
        self.assertEqual(timing["targetLeadMs"], 213)
        latency.bids.extend([30, 250])
        self.assertEqual(latency.freeze(480)["targetLeadMs"], 265)
        latency.timeout_floor = 850
        self.assertEqual(latency.freeze(480)["targetLeadMs"], 865)
        self.assertEqual(latency.freeze(480)["targetLeadMs"], 265)
        self.assertEqual(timing["targetLeadMs"], 213)
        latency.probes.extend([1] * 200)
        self.assertEqual(latency.freeze(480)["probe"]["p99Ms"], 1)

    def test_projected_arrival_selects_simulator_offsets_once(self):
        clock = AuctionClock()
        lots = [{"roundId": 3, "endsAtEpochMs": 9000, "currentHighBid": 10, "currentLeader": "Another"}]
        args = (100, 2000, 500, (150,), False)
        self.assertEqual(clock.due(lots, 6900, *args), 7000)
        self.assertEqual(clock.due(lots, 8404, *args), 8500)
        self.assertIsNone(clock.due(lots, 8749, *args))
        self.assertEqual(clock.due(lots, 8754, *args), 8850)
        self.assertIsNone(clock.due(lots, 8755, 85, *args[1:]))  # A lower lead cannot re-arm a timer.
        self.assertIsNone(clock.due(lots, 8756, *args))
        self.assertIsNone(clock.due(lots, 8900, *args))

    def test_published_changes_use_the_current_server_time(self):
        for event_only in (True, False):
            with self.subTest(event_only=event_only):
                clock = AuctionClock()
                lot = {"roundId": 3, "endsAtEpochMs": 9000, "currentHighBid": 10, "currentLeader": "Another"}
                args = (100, 2000, 500, (150,), event_only)
                self.assertEqual(clock.due([lot], 7007, *args), 7007 if event_only else 7000)
                self.assertEqual(clock.due([lot | {"currentHighBid": 15}], 7212, *args), 7212)
                if event_only:
                    self.assertIsNone(clock.due([lot | {"currentHighBid": 15}], 8754, *args))

    def test_cooldown_retry_uses_the_millisecond_body(self):
        self.assertEqual(Reply(429, {"retryAfterMs": 42}, {"retry-after": "1"}).retry_ms(500), 42)
        self.assertEqual(Reply(429, {}, {"retry-after": "2"}).retry_ms(500), 2000)

    def test_rolling_median_resists_one_slow_round_trip(self):
        clock = Clock()
        for delay in (20, 7, 19, 800, 22):
            clock.observe(1000, 1000 + delay, delay, {}, {"serverTimeMs": round(1030 + delay / 2)})
        self.assertEqual(clock.rtt, 20)
        self.assertGreaterEqual(clock.offset, 30)
        self.assertLessEqual(clock.offset, 35)

    def test_date_bound_includes_asymmetric_travel_and_uses_earliest_safe_bid_time(self):
        clock = Clock()
        clock.observe(870, 980, 110, {"date": "Thu, 01 Jan 1970 00:00:01 GMT"}, {})
        self.assertEqual(clock.bounds, (20, 1130))
        clock.observe(1915, 1940, 25, {"date": "Thu, 01 Jan 1970 00:00:01 GMT"}, {})
        self.assertEqual(clock.offset, 85)


class StreamTests(unittest.TestCase):
    def test_stream_500_retries_within_three_seconds_without_accept_header(self):
        config = SimpleNamespace(url="http://127.0.0.1", key="fake-team-key", timeout=.2)
        client = Client(config, Mock())
        response = Mock(status=500)
        response.getheaders.return_value = []
        response.read.return_value = b""
        connection = Mock()
        connection.getresponse.return_value = response
        client.connection = Mock(return_value=connection)
        with patch.object(client.stop_stream, "wait", side_effect=lambda _: client.stop_stream.set()) as wait:
            client.stream(Mock())
        wait.assert_called_once_with(2.5)
        connection.request.assert_called_once_with("GET", "/stream", headers={"X-Api-Key": "fake-team-key"})

    def test_clean_eof_reconnects_without_waiting(self):
        client = Client(SimpleNamespace(url="http://127.0.0.1", key="fake-team-key", timeout=.2), Mock())
        response = Mock(status=200)
        response.getheaders.return_value = []
        connection = Mock()
        connection.getresponse.return_value = response
        client.connection = Mock(return_value=connection)
        client.read_stream = Mock()
        client.read_stream.side_effect = lambda *_: client.stop_stream.set() if client.read_stream.call_count == 2 else None
        with patch.object(client.stop_stream, "wait") as wait:
            client.stream(Mock())
        self.assertEqual(connection.request.call_count, 2)
        wait.assert_not_called()

    def test_reconnects_stay_within_twelve_per_minute(self):
        client = Client(SimpleNamespace(url="http://127.0.0.1", key="fake-team-key", timeout=.2), Mock())
        response = Mock(status=500)
        response.getheaders.return_value = []
        response.read.return_value = b""
        now, connection, calls = [0.0], Mock(), []

        def connect(_):
            calls.append(now[0])
            if len(calls) == 14:
                client.stop_stream.set()
            return connection

        connection.getresponse.return_value = response
        client.connection = connect
        with patch("bot.client.time.monotonic", side_effect=lambda: now[0]), \
                patch.object(client.stop_stream, "wait", side_effect=lambda delay: now.__setitem__(0, now[0] + delay)):
            client.stream(Mock())
        self.assertEqual(calls[:12], [2.5 * i for i in range(12)])
        self.assertGreaterEqual(calls[12], 60)

    def test_auth_attempts_share_their_cooldown_and_stop_on_fifth_failure(self):
        auth = AuthGate(Mock())
        now = [0.0]
        with patch("bot.client.time.monotonic", side_effect=lambda: now[0]):
            batch = auth.begin()
            for i in range(5):
                trial = auth.begin()
                self.assertIsNotNone(trial)
                if i:
                    self.assertIsNone(auth.begin(optional=True))
                    self.assertIsNone(auth.begin())
                status, headers = (401, {}) if i < 4 else (429, {"x-limit-budget": "failed_authentication"})
                auth.complete(trial, "/game/state", status, headers)
                auth.complete(batch, "/stream", 401, {})
                self.assertEqual(auth.failures, i + 1)
                self.assertIsNone(auth.begin())
                if i < 4:
                    self.assertEqual(auth.delay(), 20)
                    now[0] += 20
            with self.assertRaises(AuthRejected):
                auth.delay()

    def test_ordinary_403_resets_auth_streak_and_optional_link_401_does_not_count(self):
        client = Client(SimpleNamespace(url="http://127.0.0.1", key="fake-team-key", timeout=.2), Mock())
        auth = client.auth
        response = Mock(status=401)
        response.getheaders.return_value = []
        response.read1.return_value = b""
        client.connection = Mock()
        client.connection.return_value.getresponse.return_value = response
        reply, _ = client.exchange("GET", "/admin/supplier-links", None)
        self.assertEqual(reply.status, 401)
        self.assertEqual(auth.failures, 0)
        with patch("bot.client.time.monotonic", side_effect=[0, 20]):
            auth.complete(auth.begin(), "/stream", 401, {})
            auth.complete(auth.begin(), "/auction/bid", 403, {})
        self.assertEqual(auth.failures, 0)
        self.assertEqual(client.check_auth(), 0)


class BidTransportTests(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.client = Client(SimpleNamespace(url="http://127.0.0.1", key="fake-team-key", timeout=.2), Mock())
        self.addCleanup(self.client.close)

    def test_bid_reconnects_once_on_stale_keepalive(self):
        for error in (RemoteDisconnected(), ConnectionResetError()):
            with self.subTest(error=type(error).__name__):
                stale, fresh = Mock(), Mock()
                stale.getresponse.side_effect = error
                response = fresh.getresponse.return_value
                response.status = 200
                response.getheaders.return_value = []
                response.read1.return_value = b""
                self.client.local.conn = stale
                self.client.connection = Mock(return_value=fresh)
                reply, _ = self.client.exchange("POST", "/auction/bid", {"roundId": 4, "amount": 20})
                self.assertEqual(reply.status, 200)
                self.assertTrue(reply.sent)
                self.client.connection.assert_called_once()
                stale.close.assert_called_once()
                self.assertEqual(stale.request.call_args, fresh.request.call_args)

    def test_failed_connection_differs_from_request_with_lost_reply(self):
        self.client.connection = Mock(side_effect=ConnectionRefusedError())
        reply, _ = self.client.exchange("POST", "/auction/bid", {})
        self.assertIsNone(reply.status)
        self.assertFalse(reply.sent)
        fresh = Mock()
        fresh.getresponse.side_effect = TimeoutError()
        self.client.connection = Mock(return_value=fresh)
        reply, _ = self.client.exchange("POST", "/auction/bid", {})
        self.assertIsNone(reply.status)
        self.assertTrue(reply.sent)
        self.assertIsNotNone(reply.timeout_ms)
        self.client.connection.assert_called_once()

    def test_rejected_resend_preserves_ambiguity_of_the_first_attempt(self):
        stale, fresh = Mock(), Mock()
        stale.getresponse.side_effect = RemoteDisconnected()
        response = fresh.getresponse.return_value
        response.status = 400
        response.getheaders.return_value = []
        response.read1.side_effect = [b'{"code":"BID_TOO_LOW"}', b""]
        self.client.local.conn = stale
        self.client.connection = Mock(return_value=fresh)
        reply, _ = self.client.exchange("POST", "/auction/bid", {"roundId": 4, "amount": 20})
        self.assertIsNone(reply.status)
        self.assertTrue(reply.sent)
        self.assertEqual(reply.body["code"], "BID_TOO_LOW")

    async def test_probe_respects_rate_limit_and_phase_transition_in_flight(self):
        bot = Bot.__new__(Bot)
        bot.bid_latency = BidLatency()
        bot.probes_closed = False
        state = {"phase": "LOBBY", "gameName": "Final"}
        bot.state = state.copy()
        bot.poll = SimpleNamespace(latest=SimpleNamespace(state=state), paused_until=0)
        bot.feed = SimpleNamespace(lots={}, tick=None)
        bot.trace = Mock()
        request = AsyncMock(return_value=Reply(429, headers={"retry-after": "2"}))
        bot.client = SimpleNamespace(check_auth=lambda: 0, request=request)
        await bot.probe_lobby()
        self.assertGreater(bot.poll.paused_until, epoch_ms() + 1900)
        await bot.probe_lobby()
        request.assert_awaited_once_with("GET", "/game/state", bid_lane=True)
        bot.poll.paused_until = 0

        async def open_lot(*args, **kwargs):
            bot.feed.lots[1] = {"roundId": 1}
            return Reply(200, state, rtt_ms=63)

        request.side_effect = open_lot
        await bot.probe_lobby()
        await bot.probe_lobby()
        self.assertTrue(bot.probes_closed)
        self.assertEqual(request.await_count, 2)
        self.assertEqual(len(bot.bid_latency.bids), 0)

    def test_worker_deadline_prevents_a_late_scheduled_send(self):
        conn = Mock()
        self.client.local.conn = conn
        with patch("bot.client.time.monotonic", side_effect=[1, 1, 1, 2, 2]), patch("bot.client.time.sleep") as wait:
            reply, _ = self.client.exchange("POST", "/auction/bid", {}, deadline=1.5, send_at=1.2)
        wait.assert_called_once()
        self.assertIsNone(reply.sent_at_ms)
        conn.request.assert_not_called()

    async def test_bid_uses_its_prewarmed_connection_with_all_read_slots_busy(self):
        client = self.client
        client.read_slots = asyncio.Semaphore(0)
        connection = Mock()
        response = connection.getresponse.return_value
        response.status = 200
        response.getheaders.return_value = []
        response.read1.return_value = b""
        client.connection = Mock(return_value=connection)
        await client.request("GET", "/game/state", bid_lane=True)
        reply = await client.request("POST", "/auction/bid", {"roundId": 4, "amount": 20})
        self.assertEqual(reply.status, 200)
        client.connection.assert_called_once()
        self.assertEqual([call.args[:2] for call in connection.request.call_args_list],
                         [("GET", "/game/state"), ("POST", "/auction/bid")])

    async def test_never_sent_bid_releases_exposure_and_attempt_can_be_reconsidered(self):
        bot = Bot.__new__(Bot)
        bot.lot_timing = {}
        bot.state = round_state()
        bot.policy = SimpleNamespace(on_bid_result=Mock())
        bot.trace = Mock()
        bot.client = SimpleNamespace(clock=Clock(), request=AsyncMock(return_value=Reply(None)))
        bot.journal_mutation = AsyncMock()
        bot.journal_work = []
        lot = {"roundId": 4, "endsAtEpochMs": epoch_ms() + 1000}
        await bot.bid(lot, 20, 200, 8)
        self.assertNotIn("4", bot.state["bids"])
        self.assertEqual(bot.state["bid_after"], 0)
        bot.policy.on_bid_result.assert_called_once_with(4, 20, 0)
        bot.client.request.return_value = Reply(None, sent=True)
        await bot.bid(lot, 20, 200, 8)
        self.assertIsNone(bot.state["bids"]["4"]["status"])
        self.assertEqual(bot.policy.on_bid_result.call_count, 1)

class StateTests(unittest.TestCase):
    def test_checkpoint_round_trips_policy_collection_types(self):
        initial = dict(numeric={42: (3, 5)}, counts=Counter({"a": 2}),
                       work=defaultdict(list, {13: [{3, 4}]}), before=float("-inf"))
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "state.json"
            atomic_json(path, encode(initial))
            restored = decode(json.loads(path.read_text()))
        self.assertEqual(restored, initial)
        self.assertIsInstance(restored["counts"], Counter)
        self.assertEqual(restored["work"][99], [])

    def test_instance_lock_releases_on_exit(self):
        with tempfile.TemporaryDirectory() as folder:
            with patch("bot.state.gettempdir", return_value=folder):
                with InstanceLock("test-team"):
                    with self.assertRaises(AlreadyRunning):
                        InstanceLock("test-team")
                with InstanceLock("test-team"):
                    pass

    def test_logging_flushes_rotates_and_redacts(self):
        with tempfile.TemporaryDirectory() as folder:
            trace = Trace(Path(folder), 1024, ("secret-team", "secret-admin"))
            for _ in range(8):
                trace.log("response", body={"note": "secret-team" + "." * 200, "X-Admin-Secret": "secret-admin"})
            trace.close()
            logs = list(Path(folder).glob("*.jsonl"))
            self.assertGreater(len(logs), 1)
            for log in logs:
                self.assertNotIn("secret-team", log.read_text())
                self.assertNotIn("secret-admin", log.read_text())

    def test_locked_checkpoint_retries_and_persistent_failure_is_logged(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "state.json"
            original = os.replace
            with patch("bot.state.os.replace", side_effect=[PermissionError(), PermissionError(), None]) as replace:
                atomic_json(path, {})
                self.assertEqual(replace.call_count, 3)
            trace = Mock()
            trace.redact.side_effect = lambda value: value
            writer = Snapshots(path, Path(folder) / "memory.json", trace)
            with patch("bot.state.os.replace", side_effect=PermissionError("locked")) as replace:
                writer.submit({"tick": 2}, {}, None)
                writer.close()
            self.assertEqual(replace.call_count, 5)
            trace.error.assert_called_once()
            with patch("bot.state.os.replace", wraps=original):
                atomic_json(path, {"tick": 3})
            self.assertEqual(json.loads(path.read_text()), {"tick": 3})


class ActionTests(unittest.IsolatedAsyncioTestCase):
    def bot(self, request):
        result = Bot.__new__(Bot)
        result.state = round_state()
        result.policy = SimpleNamespace(on_response=lambda *args: result.receipts.append(args))
        result.receipts = []
        result.trace = SimpleNamespace(error=lambda *_: None, log=lambda *_a, **_kw: None)
        result.client = SimpleNamespace(request=request, write_parallelism=6)
        result.saved_states = []
        result.checkpoint_now = lambda: result.saved_states.append(deepcopy(result.state))
        result.journal_mutation = AsyncMock()
        result.is_current = lambda *_: True
        return result

    def test_advertised_contract_limits_follow_the_kit_formula(self):
        for state, expected in (
            ({}, None),
            ({"maxContractDurationFraction": .1}, None),
            ({"playingTicks": 60}, 60),
            ({"playingTicks": 73, "maxContractDurationFraction": .1}, 7),
            ({"playingTicks": 3, "maxContractDurationFraction": .1}, 1),
            ({"playingTicks": 60, "maxContractDurationFraction": 2}, 60),
            ({"playingTicks": 60, "maxContractDurationTicks": 9}, 9),
        ):
            with self.subTest(state=state):
                self.assertEqual(advertised_contract_limit(state), expected)

    async def test_contract_rejection_clamps_later_orders_and_receipts(self):
        rejected = {"error": "Contract duration must not exceed the limit of 6 ticks"}
        request = AsyncMock(side_effect=[Reply(400, rejected), Reply(200), Reply(200)])
        bot = self.bot(request)
        order = {"storeId": 1, "supplierId": 2, "offeredPrice": 20, "quantityPerTick": 3, "durationTicks": 12}
        action = {"type": "contract", **order}
        self.assertEqual(await bot.send_action(action, observe=True), 400)
        self.assertEqual(bot.state["contract_limit"], 6)
        bot.learn_contract_limit(60)  # A length-only announcement cannot erase the learned cap.
        await bot.send_action(action, observe=True)
        await bot.send_action({"method": "POST", "path": "/contracts", "body": order}, observe=True)

        sent = order | {"durationTicks": 6}
        self.assertEqual([call.args for call in request.await_args_list],
                         [("POST", "/contracts", order), ("POST", "/contracts", sent), ("POST", "/contracts", sent)])
        self.assertEqual(bot.state["rest_orders"], [{"tick": -1, **sent}] * 2)
        self.assertEqual(bot.receipts[:2], [(action, 400, rejected), (action | {"durationTicks": 6}, 200, None)])
        self.assertEqual(action["durationTicks"], 12)

    async def test_learns_plain_text_cap_without_a_policy_response_hook(self):
        message = "Contract duration must not exceed the limit of 17 ticks"
        request = AsyncMock(side_effect=[Reply(400, message), Reply(400, message), Reply(200)])
        bot = self.bot(request)
        bot.policy = SimpleNamespace()
        order = {"type": "contract", "durationTicks": 25}
        await bot.send_action({"type": "price", "storeId": 1, "price": 7}, observe=True)
        self.assertIsNone(bot.state["contract_limit"])
        await bot.send_action(order, observe=True)
        self.assertEqual(bot.state["inbox"]["contractError"], {"error": message})
        await bot.send_action(order | {"durationTicks": 4}, observe=True)
        self.assertEqual(request.await_args.args[2]["durationTicks"], 4)

    async def test_generator_gets_real_status_and_response_callback(self):
        async def request(*_):
            return Reply(400, {"error": "test rejected"})

        bot = self.bot(request)
        action = {"type": "price", "storeId": 1, "price": 7}
        statuses = []

        def plan():
            statuses.append((yield action))

        await bot.actions(plan(), "tick", 3)
        self.assertEqual(statuses, [400])
        self.assertEqual(bot.receipts, [(action, 400, {"error": "test rejected"})])
        bot.journal_mutation.assert_awaited_once_with("tick", tick=3)
        self.assertEqual(len(bot.saved_states), 1)

    async def test_in_flight_mutation_is_never_replayed_after_restart(self):
        sent = []

        async def request(method, path, body):
            sent.append((method, path, body))
            return Reply(200)

        bot = self.bot(request)
        bot.state["plan"] = {"kind": "tick", "tick": 3, "next": 1,
                             "actions": [{"type": "cancel", "contractId": 7},
                                         {"type": "cancel", "contractId": 8}]}
        await bot.resume_plan()
        self.assertEqual(sent, [("DELETE", "/contracts/8", None)])
        self.assertIsNone(bot.state["plan"])

    async def test_independent_actions_share_a_window_and_same_supplier_stays_ordered(self):
        entered = []
        release = asyncio.Event()

        async def request(method, path, body):
            entered.append((path, body))
            if len(entered) == 2:
                release.set()
            await asyncio.wait_for(release.wait(), .5)
            return Reply(200)

        bot = self.bot(request)
        first = {"type": "contract", "supplierId": 2, "storeId": 1, "quantityPerTick": 3}
        second = first | {"quantityPerTick": 1}
        price = {"type": "price", "storeId": 1, "price": 7}
        await bot.actions([first, second, price], "tick", 3)
        self.assertEqual([path for path, _ in entered], ["/contracts", "/stores/1/pricing", "/contracts"])
        self.assertEqual([body["quantityPerTick"] for path, body in entered if path == "/contracts"], [3, 1])
        bot.journal_mutation.assert_awaited_once()
        self.assertEqual(len(bot.saved_states), 1)
