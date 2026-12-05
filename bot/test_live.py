"""Live adapter regressions that run without a server or credentials."""
import asyncio
from collections import Counter, defaultdict
from copy import deepcopy
import json
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

from sim.atlas2.genome import GeneBot
from sim.engine import Engine
from sim.run_match import view

from .client import Client, Clock, Reply
from .config import load
from .feed import Feed, World, WorldPoll
from .runner import AuctionClock, Bot, round_state
from .state import AlreadyRunning, InstanceLock, Trace, atomic_json, decode, encode
from .view import game_signature, project


GENES = json.loads(Path("sim/field/plan.json").read_text())["challengers"]["proven_2"]["genes"]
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
        self.assertEqual(dict(v), live)
        sim, bot = GeneBot(GENES), GeneBot(GENES)
        sim.reset(v)
        bot.reset(live)

        engine.start_auction()
        engine.open_round(7, 0, 10000)
        lot = engine.auction_event(7)
        v = view(engine, 0, lot, cursor, [lot])
        live = adapter_view(engine, lot)
        self.assertEqual(dict(v), live)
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
            self.assertEqual(dict(simulated), live)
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
    def test_fixed_challenger_can_be_selected_by_changing_only_the_genes_line(self):
        env = {"GAME_URL": "http://127.0.0.1:8081", "TEAM_API_KEY": "fake-team-key"}
        original = Path("config/bot.toml").read_text()
        with tempfile.TemporaryDirectory() as folder, patch("bot.config.environment", return_value=env):
            path = Path(folder) / "bot.toml"
            path.write_text(original)
            config, _ = load(path)
            self.assertIsInstance(config.policy(), GeneBot)
            self.assertFalse(config.safety_net)
            path.write_text(original.replace("#proven_2", "#ours_v2"))
            replaced, _ = load(path)
            self.assertEqual(type(replaced.policy()).__module__, "sim.policies.versions.ours_v2")

    def test_safety_net_adjusts_second_outpost_genes_without_mutating_the_base(self):
        env = {"GAME_URL": "http://127.0.0.1:8081", "TEAM_API_KEY": "fake-team-key"}
        with patch("bot.config.environment", return_value=env):
            config, _ = load(Path("config/bot.toml"))
        soft = config.policy(second_outpost=True).g
        self.assertLess(soft["second_quantile"], GENES["second_quantile"])
        self.assertGreater(soft["second_value_fraction"], GENES["second_value_fraction"])
        self.assertEqual(soft["site_quantile"], GENES["site_quantile"])
        self.assertEqual(config.policy().g, GENES)


class RecoveryTests(unittest.IsolatedAsyncioTestCase):
    async def test_uncommitted_rest_tick_does_not_make_a_playing_view(self):
        client, trace = Mock(), Mock()
        feed = Feed(trace, asyncio.Event())
        feed.update("_connect", None, 1000)
        poll = WorldPoll(client, trace, feed, asyncio.Event())
        requests = []

        async def get(path, *_args, **_kwargs):
            requests.append(path)
            return {"phase": "PLAYING", "tick": 1}

        poll.get = get
        await poll.refresh()
        self.assertEqual(requests, ["/game/state"])
        self.assertIsNone(poll.latest)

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
            config = SimpleNamespace(log_dir=Path(folder), signature="fixture", safety_net=False,
                                     policy=lambda *_a, **_kw: GeneBot(GENES))
            client = SimpleNamespace(clock=Clock())
            for saved in ({}, {"identity": world.signature,
                               "state": round_state() | {"phase": "PLAYING", "tick": 15},
                               "policy": encode({"last_tick": 15})}):
                bot = Bot(config, client, Mock())
                bot.checkpoint_now = Mock()
                bot.saved = saved
                bot.start_game(world)
                self.assertTrue(bot.policy_ready)
                self.assertEqual(bot.state["tick"], -1)
                self.assertTrue(bot.policy.on_tick(bot.frame(world)))

            bot.saved = {"identity": world.signature,
                         "state": round_state() | {"phase": "PLAYING", "tick": 0, "bid_after": 123.5},
                         "policy": encode({"last_tick": 0, "sample": "checkpoint"})}
            bot.start_game(world)
            self.assertEqual(bot.state["bid_after"], 123.5)
            self.assertEqual(bot.policy.sample, "checkpoint")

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
    def test_latency_corrects_timer_and_only_fires_once(self):
        clock = AuctionClock()
        lots = [{"roundId": 3, "endsAtEpochMs": 9000, "currentHighBid": 10, "currentLeader": "Another"}]
        args = (100, 2000, 500, (150,), False)
        self.assertTrue(clock.due(lots, 6900, *args))
        self.assertTrue(clock.due(lots, 8400, *args))
        self.assertFalse(clock.due(lots, 8749, *args))
        self.assertTrue(clock.due(lots, 8750, *args))
        self.assertFalse(clock.due(lots, 8751, *args))
        self.assertFalse(clock.due(lots, 8900, *args))

    def test_cooldown_retry_uses_the_millisecond_body(self):
        self.assertEqual(Reply(429, {"retryAfterMs": 42}, {"retry-after": "1"}).retry_ms(500), 42)
        self.assertEqual(Reply(429, {}, {"retry-after": "2"}).retry_ms(500), 2000)

    def test_rolling_median_resists_one_slow_round_trip(self):
        clock = Clock()
        for delay in (20, 7, 19, 800, 22):
            clock.observe(1000, 1000 + delay, delay, {}, {"serverTimeMs": round(1030 + delay / 2)})
        self.assertEqual(clock.rtt, 20)
        self.assertAlmostEqual(clock.offset, 30, delta=1)


class StreamTests(unittest.TestCase):
    def test_stream_500_waits_a_minute_without_accept_header(self):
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
        wait.assert_called_once_with(60)
        connection.request.assert_called_once_with("GET", "/stream", headers={"X-Api-Key": "fake-team-key"})

    def test_auth_failure_exhausts_no_retries(self):
        async def run():
            config = SimpleNamespace(url="http://127.0.0.1", key="fake-team-key", timeout=.2)
            client = Client(config, Mock())

            def reject(method, path, body):
                client.auth(401, path, {})
                return Reply(401), None

            from .client import AuthRejected
            client.exchange = Mock(side_effect=reject)
            with self.assertRaises(AuthRejected):
                await client.request("GET", "/game/state", retry=True)
            client.exchange.assert_called_once()

        asyncio.run(run())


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
            self.addCleanup(lambda: trace.file and trace.file.close())
            for _ in range(8):
                trace.log("response", body={"note": "secret-team" + "." * 200, "X-Admin-Secret": "secret-admin"})
            logs = list(Path(folder).glob("*.jsonl"))
            self.assertGreater(len(logs), 1)
            for log in logs:
                self.assertNotIn("secret-team", log.read_text())
                self.assertNotIn("secret-admin", log.read_text())
            trace.file.close()


class ActionTests(unittest.IsolatedAsyncioTestCase):
    def bot(self, request):
        result = Bot.__new__(Bot)
        result.state = round_state()
        result.policy = SimpleNamespace(on_response=lambda *args: result.receipts.append(args))
        result.receipts = []
        result.trace = SimpleNamespace(error=lambda *_: None, log=lambda *_a, **_kw: None)
        result.client = SimpleNamespace(request=request)
        result.saved_states = []
        result.checkpoint_now = lambda: result.saved_states.append(deepcopy(result.state))
        result.is_current = lambda *_: True
        return result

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
        self.assertEqual(bot.saved_states[0]["plan"]["next"], 1)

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
