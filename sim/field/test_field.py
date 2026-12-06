"""Verify every map against the engine and exercise the paired design."""
from collections import Counter
import hashlib
import unittest

from . import admit, maps, play
from .report import correlation, holdings_fit
from .study import (GAME15, GAME15_PLUS, HARD, HARD_UNSEEN, HARD_WHALE, MIRROR, PRACTICE_FILLERS, Coverage,
                    make_case, practice_pool, practice_replicas, practice_seats, read_plan, seed_for, text_json)
from .. import latency


CHALLENGERS = {"ours_v2": {"fixed": "ours_v2"}, "comparison": {"fixed": "reference"}, "other": {"fixed": "idle"}}


class FieldTests(unittest.TestCase):
    def test_map_types_play_full_matches(self):
        plan = read_plan()
        play.initialize({}, {"ours_v2": CHALLENGERS["ours_v2"]})
        for i, family in enumerate(plan["maps"], 1):
            with self.subTest(family=family):
                case = make_case(plan, "map-check", i, ("weak", family), {}, ())
                case["ticks"] = 300
                case["lot"] = 10
                row, team, error = play.play_match(case, "ours_v2")
                self.assertIsNone(error)
                self.assertIsNone(team)
                self.assertEqual(len(row["seats"]), 20)
                sites = row["sites"]
                self.assertEqual(len(sites), 40)
                self.assertEqual(sorted(s[3] for s in sites), list(range(1, 41)))
                for zone, (population, members) in enumerate(row["zones"], 1):
                    self.assertGreater(population, 0)
                    self.assertEqual(members, sum(zone in s[0] for s in sites))

    def test_case_identity_and_mirror_seats(self):
        plan = read_plan() | {"challengers": CHALLENGERS}
        cell = ("challenger_copies", "default_like")
        a = make_case(plan, "alpha", 1, cell, {}, ())
        self.assertEqual(a, make_case(plan, "alpha", 1, cell, {}, ()))
        self.assertNotEqual(a["id"], make_case(plan, "beta", 1, cell, {}, ())["id"])
        self.assertNotEqual(a["seed"], make_case(plan, "beta", 1, cell, {}, ())["seed"])
        self.assertEqual(a["rivals"].count(MIRROR), 3)
        self.assertEqual(len(a["rivals"]), 19)
        a.update(ticks=300, lot=10)
        play.initialize({}, plan["challengers"])
        left, _, error = play.play_match(a, "ours_v2")
        self.assertIsNone(error)
        right, _, error = play.play_match(a, "comparison")
        self.assertIsNone(error)
        self.assertEqual([s[:7] for s in left["sites"]], [s[:7] for s in right["sites"]])
        self.assertEqual([seat[0] for seat in left["seats"]].count("ours_v2"), 4)
        self.assertEqual([seat[0] for seat in right["seats"]].count("comparison"), 4)
        coverage = Coverage(plan)
        coverage.add(left)
        coverage.add(right)
        coverage.add(right)
        self.assertEqual(coverage.matches["alpha"], 2)
        self.assertEqual(coverage.counts[cell], 0)
        coverage.add(left | {"challenger": "other"})
        self.assertEqual(coverage.counts[cell], 1)
        self.assertFalse(coverage.partial)

    def test_plan_without_latency_keeps_cases_and_rows(self):
        """Golden hash from the case maker before the latency key existed (plan 22 code): unchanged rows."""
        plan = {"version": 7, "seed": "golden", "maps": {"default_like": 1, "trial_forty": 2},
                "mixes": ["distinct", "strongest", "challenger_copies", "half_reference", "one_team_copied", "weak"],
                "ticks": [300, 500], "lot_seconds": [9, 10],
                "challengers": {"a": {"team": "team_a"}, "b": {"fixed": "idle"}}}
        admitted = {f"team_{x}": (b"", f"h{x}") for x in "abcdefg"}
        cells = [(mix, family) for mix in plan["mixes"] for family in plan["maps"]]
        cases = [make_case(plan, "golden", n, cell, admitted, ["team_c", "team_e"]) for n, cell in enumerate(cells, 1)]
        self.assertEqual(hashlib.sha256(text_json(cases).encode()).hexdigest(),
                         "7aeba0ba91f72ff3dc8be327dae87db036dfe2f62a566a83d01aa3e39690b01c")
        play.initialize({}, plan["challengers"])
        self.assertIsNone(play.delay_model(cases[0], "a"))
        delayed = make_case(plan | {"latency": "venue_spiky"}, "golden", 1, cells[0], admitted, ())
        self.assertEqual(delayed.pop("latency"), "venue_spiky")
        self.assertEqual(delayed, make_case(plan, "golden", 1, cells[0], admitted, ()))
        model = play.delay_model(delayed | {"latency": "venue_spiky"}, "a")
        self.assertIs(model.profile, latency.VENUE_SPIKY)
        self.assertEqual(model.seed, play.delay_model(delayed | {"latency": "venue_spiky"}, "b").seed)

    def test_game15_mixes(self):
        """Replica mixes: the recorded seats, registered policies, seeded per seat, and a full 40-outpost match."""
        plan = {"version": 9, "seed": "game15", "maps": {"trial_forty": 1}, "ticks": [500], "lot_seconds": [10],
                "mixes": ["game15_field", "game15_styles", "game15_plus"], "challengers": CHALLENGERS}
        admitted = {f"team_{x}": (b"", f"h{x}") for x in "ab"}
        cases = {mix: make_case(plan, "check", 1, (mix, "trial_forty"), admitted, ()) for mix in plan["mixes"]}
        for mix, case in cases.items():
            with self.subTest(mix=mix):
                self.assertEqual(len(case["rivals"]), 19)
                self.assertTrue(all(label in play.REGISTRY for label in case["rivals"]
                                    if not label.startswith("team_")))
                self.assertEqual(set(case["hashes"]), {r for r in case["rivals"] if r in admitted})
        self.assertEqual(sorted(r for r in cases["game15_field"]["rivals"] if r.startswith("rival_")), sorted(GAME15))
        self.assertTrue(all(r.startswith("rival_") for r in cases["game15_styles"]["rivals"]))
        plus = cases["game15_plus"]["rivals"]
        self.assertEqual([plus.count(label) for label in GAME15_PLUS.values()], [3, 3, 3])
        self.assertFalse(set(GAME15_PLUS) & set(plus))
        self.assertEqual(play.rival("rival_diana1", 5, 2), play.rival("rival_diana1", 5, 2))
        self.assertNotEqual(play.rival("rival_diana1", 5, 2), play.rival("rival_diana1", 5, 3))
        case = cases["game15_plus"] | {"ticks": 300}
        play.initialize({}, {"ours_v2": CHALLENGERS["ours_v2"]})
        row, team, error = play.play_match(case, "ours_v2")
        self.assertIsNone(error)
        self.assertEqual(len(row["sites"]), 40)
        self.assertGreater(sum(seat[3] for seat in row["seats"] if seat[0] in GAME15_PLUS.values()), 0)

    def test_practice_family_and_mix(self):
        """Practice maps keep the recording; the practice_field mix seats the game's line-up (19 seats) and plays."""
        self.assertEqual(set(maps.PRACTICE_GAMES), {"g7", "g12", "g13", "g17", "g20"})
        for game in maps.PRACTICE_GAMES:
            record = maps.practice_record(game)
            self.assertEqual(len(record["stores"]), 40)
            self.assertEqual(sorted(record["auctionOrder"]), sorted(s["name"] for s in record["stores"]))
            self.assertEqual(set(record["recorded"]), set(record["seats"]))
            seats = practice_seats(game)
            self.assertEqual(list(seats), record["seats"])
            self.assertTrue(all(policy in play.REGISTRY for policy in seats.values()))
        for game, pool in practice_pool().items():   # replicas named in the pool exist and take the case seed
            self.assertIn(game, maps.PRACTICE_GAMES)
            for seat, label in pool.items():
                self.assertIn(seat, maps.practice_record(game)["seats"])
                policy, kwargs = play.rival(label, 5, 2)
                play.REGISTRY[policy](**kwargs)
        self.assertEqual({maps.generate("practice", seed)["name"] for seed in range(5)},
                         {f"practice-{game}" for game in maps.PRACTICE_GAMES})
        plan = {"version": 9, "seed": "practice", "maps": {"practice": 1, "trial_forty": 1}, "ticks": [500],
                "lot_seconds": [10], "mixes": ["practice_field"], "challengers": CHALLENGERS}
        admitted = {f"team_{x}": (b"", f"h{x}") for x in "ab"}
        for n in range(1, 6):
            for family in plan["maps"]:
                case = make_case(plan, "check", n, ("practice_field", family), admitted, ())
                self.assertEqual(len(case["rivals"]), 19)
                self.assertEqual(case["hashes"], {})
                self.assertTrue(all(label in play.REGISTRY for label in case["rivals"]))
                if family == "practice":
                    game = maps.practice_game(case["map_seed"])
                    self.assertEqual(case["map_seed"], seed_for(case["seed"], "map"))
                    recorded = Counter(p for p in practice_seats(game).values() if p not in PRACTICE_FILLERS)
                    drawn = Counter(p for p in case["rivals"] if p not in PRACTICE_FILLERS)
                    self.assertLessEqual(drawn, recorded)
                    self.assertGreaterEqual(drawn.total(), recorded.total() - 1)
        case = make_case(plan, "check", 1, ("practice_field", "practice"), admitted, ()) | {"ticks": 300}
        play.initialize({}, {"ours_v2": CHALLENGERS["ours_v2"]})
        row, team, error = play.play_match(case, "ours_v2")
        self.assertIsNone(error)
        self.assertEqual(len(row["seats"]), 20)
        self.assertEqual(len(row["sites"]), 40)

    def test_practice_hard_mix(self):
        """Harder practice variants (half the field, always two unseen snipers and two whales), practice replicas, the
        challenger's copies and the strongest teams; every rival label is registered, takes the seed, and plays."""
        self.assertEqual(len(set(HARD)), len(HARD))
        for label in HARD + practice_replicas():
            policy, kwargs = play.rival(label, 5, 2)
            self.assertIn("seed", kwargs)
            play.REGISTRY[policy](**kwargs)
            self.assertNotEqual(kwargs, play.rival(label, 5, 3)[1])
        plan = {"version": 9, "seed": "hard", "maps": {"practice": 1, "trial_forty": 1}, "ticks": [500],
                "lot_seconds": [10], "mixes": ["practice_hard"], "challengers": CHALLENGERS}
        admitted = {f"team_{x}": (b"", f"h{x}") for x in "abcdefg"}
        for n in range(1, 8):
            for family in plan["maps"]:
                case = make_case(plan, "check", n, ("practice_hard", family), admitted, ["team_c", "team_e"])
                rivals = case["rivals"]
                self.assertEqual(len(rivals), 19)
                self.assertEqual(rivals.count(MIRROR), 2)
                self.assertGreaterEqual(sum(r in HARD for r in rivals), 10)
                self.assertGreaterEqual(sum(r in HARD_UNSEEN for r in rivals), 2)
                self.assertGreaterEqual(rivals.count(HARD_WHALE), 2)
                self.assertEqual(sum(r in HARD or r in practice_replicas() for r in rivals), 14)
                self.assertEqual(sum(r in admitted for r in rivals), 3)
                self.assertEqual(set(case["hashes"]), {r for r in rivals if r in admitted})
                self.assertTrue(all(r in play.REGISTRY for r in rivals if r != MIRROR and r not in admitted))
        case = make_case(plan, "check", 1, ("practice_hard", "practice"), {}, ()) | {"ticks": 300}
        play.initialize({}, {"ours_v2": CHALLENGERS["ours_v2"]})
        row, team, error = play.play_match(case, "ours_v2")
        self.assertIsNone(error)
        self.assertEqual(len(row["seats"]), 20)
        self.assertEqual(len(row["sites"]), 40)
        self.assertEqual([seat[0] for seat in row["seats"]].count("ours_v2"), 3)

    def test_admission_checks_callbacks_and_paths(self):
        self.assertTrue(admit.static_check("import sys\nclass Policy: pass"))
        self.assertFalse(admit.static_check("from .common import order\nclass Policy: pass"))

        class Team:
            def on_auction(self, view):
                raise ValueError("silent in the auction")

            def on_tick(self, view):
                if view:
                    yield {"type": "contract"}
                raise ValueError("silent after a yield")

        admit.begin_match(sample=True)
        bot = admit.guard(Team, "team_check")()
        self.assertIsNone(bot.on_auction({}))
        self.assertEqual(list(bot.on_tick({})), [])
        self.assertEqual(list(bot.on_tick({"tick": 1})), [{"type": "contract"}])
        self.assertEqual(admit.ERRORS["team_check"], 3)
        self.assertGreater(len(admit.SAMPLES), 3)

    def test_site_rank_statistics_handle_ties(self):
        self.assertAlmostEqual(correlation([1, 1, 4], [4, 4, 2]), -1)
        self.assertIsNone(correlation([8, 8, 8], [4, 4, 2]))
        row = {"seats": [["a", 1, 100, 2], ["b", 2, 60, 1], ["c", 3, 10, 0]]}
        holdings, site, trading = holdings_fit(row, [[5, 1, 100], [3, 1, 60], [0, 0, 0]])
        self.assertAlmostEqual(holdings, 1)
        self.assertAlmostEqual(site, 0)
        self.assertAlmostEqual(trading, 0)


if __name__ == "__main__":
    unittest.main()
