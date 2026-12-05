"""Plan 6 auction-end switching study. Run with nice -n 10 python3 -B.

The paired field rows estimate whole-policy substitution. Optional in-process
replays hold the Proven 2 auction fixed and switch only the focal bot's trading.
"""

import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass
from hashlib import sha256
import json
from pathlib import Path
from random import Random
from statistics import median
from subprocess import check_output
import sys
from time import monotonic

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from sim.engine import DEFAULTS
from sim.field import maps
from sim.field.study import CASE_COLUMNS, DATA, INCOMING, SITE_COLUMNS, match_rows, seed_for

PROVEN = "proven_2"
FABLE = "fable_frozen"
PLAN_6_COMMIT = "cbc36fb54d23644537e92607a5fa38d32ccba962"
MIN_LEAF = 100
DEPTHS = (1, 2, 3)
FIRST, WORTH = 0, 3
METRICS = ("first", "top3", "top7", "net_worth", "no_outpost", "rank")
OBJECTIVES = (FIRST, WORTH)
SPECS = [(objective, depth) for objective in OBJECTIVES for depth in DEPTHS]
BLOCKS_PER_MACHINE = 32


def mean(values):
    return sum(values) / len(values) if values else 0.0


def difference(a, b):
    return tuple(x - y for x, y in zip(a, b, strict=True))


def outcome(seat):
    _, rank, net, owned, _ = seat
    return (int(rank == 1), int(rank <= 3), int(rank <= 7), net, int(owned == 0), rank)


def auction_columns(row, columns):
    return tuple((site[columns["lot"]], site[columns["buyer_seat"]], site[columns["price"]])
                 for site in row["sites"])


def features(zones, sites, suppliers, own_seat, tick_interval_ms):
    """Use (population, member count) zones, and (zone ids, shelf, lot, buyer, paid) sites.

    IDs are only used to join records and count lots per anonymous buyer. An
    unsold lot has buyer zero. These inputs also describe a live auction log.
    """
    populations = [population for population, _ in zones]
    memberships = [members for _, members in zones]
    shelves = [shelf for _, shelf, _, _, _ in sites]
    zoned = [tuple(zones[z - 1] for z in ids) for ids, *_ in sites]
    shares = [sum(pop / members for pop, members in links) for links in zoned]
    capacities = [supplier["capacityPerTick"] for supplier in suppliers]
    supplier_prices = [supplier["pricePerUnit"] for supplier in suppliers]
    sold = sorted((lot, buyer, price) for _, _, lot, buyer, price in sites if buyer)
    paid = [price for _, _, price in sold]
    buyers = Counter(buyer for _, buyer, _ in sold)
    buyer_spend = Counter()
    for _, buyer, price in sold:
        buyer_spend[buyer] += price
    owned = [i for i, site in enumerate(sites) if site[3] == own_seat]
    owned_zones = Counter(z for i in owned for z in sites[i][0])
    awarded = Counter(z for ids, _, _, buyer, _ in sites if buyer for z in ids)
    own_potential = sum(zones[z - 1][0] * n / awarded[z] for z, n in owned_zones.items())
    total_pop = sum(populations)
    total_spend = sum(paid)
    quarter = max(1, len(sites) // 4)
    low_price = min(supplier_prices)
    all_mine = [shelves[i] for i in owned]
    data = {
        "lot_count": sum(lot > 0 for _, _, lot, _, _ in sites),
        "tick_interval_ms": tick_interval_ms,
        "zone_count": len(zones),
        "total_population": total_pop,
        "largest_zone_share": max(populations) / total_pop,
        "median_zone_population": median(populations),
        "largest_zone_site_count": max(memberships),
        "mean_zone_site_count": mean(memberships),
        "solo_zone_fraction": mean([members == 1 for members in memberships]),
        "mean_zones_per_site": mean([len(links) for links in zoned]),
        "max_zones_per_site": max(map(len, zoned)),
        "min_shelf": min(shelves),
        "median_shelf": median(shelves),
        "max_shelf": max(shelves),
        "total_shelf": sum(shelves),
        "max_shelf_over_median": max(shelves) / max(1, median(shelves)),
        "max_shared_population": max(shares),
        "max_shared_population_over_median": max(shares) / max(1, median(shares)),
        "supplier_count": len(suppliers),
        "supplier_capacity_per_person": sum(capacities) / total_pop,
        "cheapest_supplier_price": low_price,
        "mean_supplier_price": mean(supplier_prices),
        "supplier_price_range": max(supplier_prices) - low_price,
        "cheap_capacity_share": sum(c for p, c in zip(supplier_prices, capacities, strict=True)
                                    if p <= 1.15 * low_price) / sum(capacities),
        "sold_count": len(paid),
        "buyer_count": len(buyers),
        "single_lot_buyers": sum(count == 1 for count in buyers.values()),
        "two_lot_buyers": sum(count >= 2 for count in buyers.values()),
        "total_paid": total_spend,
        "median_paid": median(paid) if paid else 0,
        "max_paid": max(paid, default=0),
        "max_buyer_spend": max(buyer_spend.values(), default=0),
        "single_credit_lots": paid.count(1),
        "lots_paid_over_10000": sum(price > 10000 for price in paid),
        "lots_paid_over_50000": sum(price > 50000 for price in paid),
        "mean_paid_first_quarter": mean([price for lot, _, price in sold if lot <= quarter]),
        "mean_paid_last_quarter": mean([price for lot, _, price in sold if lot > len(sites) - quarter]),
        "own_lots": len(owned),
        "own_spend": buyer_spend[own_seat],
        "own_last_lot": max((sites[i][2] for i in owned), default=0),
        "own_total_shelf": sum(all_mine),
        "own_max_shelf": max(all_mine, default=0),
        "own_zones": len(owned_zones),
        "own_shared_population": own_potential,
        "own_shared_population_share": own_potential / total_pop,
    }
    return {name: round(value, 6) for name, value in data.items()}


@dataclass
class Case:
    meta: dict
    auction: tuple
    seats: list
    x: dict
    proven: tuple
    fable: tuple
    gain: tuple

    @property
    def machine(self):
        return self.meta["machine"]

    @property
    def block(self):
        return self.meta["map_seed"] % BLOCKS_PER_MACHINE


def cases_from_field(plan):
    status = json.loads((DATA / "status.json").read_text())
    columns = {name: i for i, name in enumerate(status.get("site_columns", SITE_COLUMNS))}
    pending = {}
    cases = []
    seeds = set()
    for row in match_rows(DATA, INCOMING, plan):
        prior = pending.pop(row["id"], None)
        if prior is None:
            pending[row["id"]] = row
            continue
        proven, fable = (prior, row) if prior["challenger"] == PROVEN else (row, prior)
        meta = {key: proven[key] for key in CASE_COLUMNS}
        assert all(fable[key] == value for key, value in meta.items()), row["id"]
        assert proven["map_seed"] not in seeds, row["id"]
        seeds.add(proven["map_seed"])
        # Map family and seed are lookup keys for old rows without a supplier
        # snapshot. The extractor sees only public quantities from the map.
        raw_map = maps.generate(proven["map"], proven["map_seed"])
        zones = proven["zones"]
        assert zones == fable["zones"] == [[z["population"], len(z["stores"])] for z in raw_map["zones"]]
        by_name = defaultdict(list)
        for i, zone in enumerate(raw_map["zones"], 1):
            for name in zone["stores"]:
                by_name[name].append(i)
        auction = auction_columns(proven, columns)
        sites = []
        for raw, p, f, settled in zip(raw_map["stores"], proven["sites"], fable["sites"], auction, strict=True):
            ids, shelf = p[columns["zones"]], p[columns["shelf"]]
            assert ids == f[columns["zones"]] == by_name[raw["name"]] and shelf == f[columns["shelf"]] == raw["shelfCapacity"]
            sites.append((ids, shelf, *settled))
        p, f = outcome(proven["seats"][0]), outcome(fable["seats"][0])
        assert proven["seats"][0][3] == sum(buyer == 1 for _, buyer, _ in auction)
        assert proven["seats"][0][4] == sum(price for _, buyer, price in auction if buyer == 1)
        x = features(zones, sites, raw_map["suppliers"], 1, DEFAULTS["tickIntervalMs"])
        cases.append(Case(meta, auction, proven["seats"], x, p, f, difference(f, p)))
    print(f"{len(cases)} complete pairs, {len(pending)} unpaired cases", flush=True)
    return cases, columns


@dataclass
class Tree:
    n: int
    fable: bool
    feature: str = ""
    threshold: float = 0
    low: "Tree | None" = None
    high: "Tree | None" = None

    def choose(self, x, depth):
        if not depth or self.low is None:
            return self.fable
        branch = self.low if x[self.feature] <= self.threshold else self.high
        return branch.choose(x, depth - 1)

    def lines(self, depth, indent=""):
        if not depth or self.low is None:
            mode = "Fable" if self.fable else "Proven 2"
            return [f"{indent}return {mode!r}  # n={self.n}"]
        return [f"{indent}if {self.feature} <= {self.threshold!r}:",
                *self.low.lines(depth - 1, indent + "    "), f"{indent}else:",
                *self.high.lines(depth - 1, indent + "    ")]


def fit(cases, objective, depth=3):
    """Greedy tree maximizing paired policy gain, with the other metric breaking ties."""
    secondary = WORTH if objective == FIRST else FIRST
    totals = (sum(c.gain[objective] for c in cases), sum(c.gain[secondary] for c in cases))
    best = max((0, 0), totals)
    node = Tree(len(cases), totals > (0, 0))
    if not depth or len(cases) < 2 * MIN_LEAF:
        return node
    split = None
    for feature in cases[0].x:
        ordered = sorted(cases, key=lambda case: case.x[feature])
        left_primary = left_secondary = 0
        for i, (a, b) in enumerate(zip(ordered, ordered[1:]), 1):
            left_primary += a.gain[objective]
            left_secondary += a.gain[secondary]
            if i < MIN_LEAF or len(cases) - i < MIN_LEAF or a.x[feature] == b.x[feature]:
                continue
            lo = max((0, 0), (left_primary, left_secondary))
            hi = max((0, 0), (totals[0] - left_primary, totals[1] - left_secondary))
            score = lo[0] + hi[0], lo[1] + hi[1]
            if score > best:
                best = score
                split = feature, (a.x[feature] + b.x[feature]) / 2, ordered, i
    if split is not None:
        node.feature, node.threshold, ordered, i = split
        node.low = fit(ordered[:i], objective, depth - 1)
        node.high = fit(ordered[i:], objective, depth - 1)
    return node


def by_machine(cases):
    groups = defaultdict(list)
    for case in cases:
        groups[case.machine].append(case)
    return dict(sorted(groups.items()))


def machine_folds(groups):
    for machine, test in groups.items():
        yield machine, [c for m, group in groups.items() if m != machine for c in group], test


def trees_for(cases):
    return {objective: fit(cases, objective) for objective in OBJECTIVES}


def choose_spec(predictions):
    def score(spec):
        picked = [case.gain for case, switch in predictions[spec] if switch]
        return sum(g[FIRST] for g in picked), sum(g[WORTH] for g in picked), -spec[1]
    return max(SPECS, key=score)


def cross_validate(cases):
    groups = by_machine(cases)
    if len(groups) < 3:
        raise ValueError("Nested machine holdout needs at least three machines")
    comparisons = defaultdict(list)
    selected = []
    for machine, train, test in machine_folds(groups):
        inner = defaultdict(list)
        for _, inner_train, validation in machine_folds(by_machine(train)):
            trees = trees_for(inner_train)
            for objective, depth in SPECS:
                inner[objective, depth].extend((c, trees[objective].choose(c.x, depth)) for c in validation)
        spec = choose_spec(inner)
        trees = trees_for(train)
        for objective, depth in SPECS:
            test_predictions = [(c, trees[objective].choose(c.x, depth)) for c in test]
            comparisons[objective, depth].extend(test_predictions)
            if (objective, depth) == spec:
                selected.extend(test_predictions)
        print(f"Held out {machine}, n={len(test)}, inner choice={spec}", flush=True)
        print("\n".join(trees[spec[0]].lines(spec[1])), flush=True)
    return selected, comparisons


def intervals(observations, draws):
    """Paired seed-block bootstrap, stratified by held-out machine."""
    blocks = defaultdict(lambda: defaultdict(list))
    for case, gain in observations:
        blocks[case.machine][case.block].append(gain)
    groups = [[(len(gains), tuple(map(sum, zip(*gains)))) for _, gains in sorted(machine.items())]
              for _, machine in sorted(blocks.items())]
    rng = Random(20261205)
    estimates = []
    for _ in range(draws):
        drawn = [block for group in groups for block in rng.choices(group, k=len(group))]
        n = sum(count for count, _ in drawn)
        estimates.append(tuple(sum(values) / n for values in zip(*(gain for _, gain in drawn))))
    return [(sorted(values)[int(.025 * draws)], sorted(values)[int(.975 * draws) - 1])
            for values in zip(*estimates)]


def summary(rows):
    return dict(zip(METRICS, map(mean, zip(*rows)), strict=True))


def report_switch(name, predictions, draws):
    outcomes = [case.fable if switch else case.proven for case, switch in predictions]
    gains = [(case, difference(result, case.proven))
             for (case, _), result in zip(predictions, outcomes, strict=True)]
    print(name, json.dumps(dict(switches=sum(switch for _, switch in predictions),
                                observed=summary(outcomes), delta=summary([gain for _, gain in gains]),
                                ci=dict(zip(METRICS, intervals(gains, draws), strict=True)))), flush=True)
    return gains


def replay_sources():
    from sim.field import admit

    sources = {}
    for name, file in admit.team_files().items():
        original = file.read_bytes()
        lf = original.replace(b"\r\n", b"\n")
        for blob in (original, lf, lf.replace(b"\n", b"\r\n")):
            digest = sha256(blob).hexdigest()
            sources[name, digest] = blob, digest
    return sources


def replay_trading(selected, plan, columns, count, draws, minutes):
    from sim.field import play
    from sim.policies import fable_frozen, hybrid_pricing

    def replay_policy(trader, horizon_arg):
        class SwitchBot(play.GeneBot):
            def reset(self, view):
                super().reset(view)
                self.trader = None
                if self.name == "House 01":
                    self.trader = trader(**{horizon_arg: self.announced})
                    self.trader.reset(view)

            def on_tick(self, view):
                if self.trader is None:
                    return super().on_tick(view)
                return self.trader.on_tick(view)

            def on_response(self, action, status, body):
                if self.trader is None:
                    return super().on_response(action, status, body)
                return self.trader.on_response(action, status, body)

        return SwitchBot

    policies = {"fable_trading": replay_policy(fable_frozen.Policy, "ticks"),
                "hybrid_pricing": replay_policy(hybrid_pricing.Policy, "playing_ticks")}
    print("Trading source SHA-256", {module.__name__: sha256(Path(module.__file__).read_bytes()).hexdigest()
                                     for module in (fable_frozen, hybrid_pricing)}, flush=True)
    sources = replay_sources()
    active = [case for case, switch in selected if switch and case.x["own_lots"]]
    eligible = [case for case in active if all(pair in sources for pair in case.meta["hashes"].items())]
    sample = sorted(eligible, key=lambda c: seed_for("switch-study: replay sample", c.meta["id"]))[:count]
    print(f"Replay population: {len(active)} switched cases with an outpost, {len(eligible)} with exact sources; "
          f"sample {len(sample)} across {dict(Counter(c.machine for c in sample))}", flush=True)
    if not sample:
        return
    gains = defaultdict(list)
    spot_checks = Counter()
    started = monotonic()
    for i, case in enumerate(sample, 1):
        if i > 1 and minutes is not None and monotonic() - started >= 60 * minutes:
            print(f"Replay time budget reached after {i - 1} complete cases", flush=True)
            sample = sample[:i - 1]
            break
        hashes = case.meta["hashes"]
        play.initialize({name: sources[name, digest] for name, digest in hashes.items()}, plan["challengers"])
        if spot_checks[case.machine] < 2:
            baseline, bot, error = play.play_match(case.meta, PROVEN)
            if error or baseline["seats"] != case.seats or auction_columns(baseline, columns) != case.auction:
                raise RuntimeError(f"Proven 2 replay mismatch in {case.meta['id']}: {bot}, {error}")
            spot_checks[case.machine] += 1
        for mode, policy in policies.items():
            play.REGISTRY["field_switch_study"] = policy
            play.CHALLENGERS[PROVEN] = "field_switch_study", {"genes": plan["challengers"][PROVEN]["genes"]}
            row, bot, error = play.play_match(case.meta, PROVEN)
            if error or auction_columns(row, columns) != case.auction:
                raise RuntimeError(f"{mode} auction replay mismatch in {case.meta['id']}: {bot}, {error}")
            gains[mode].append((case, difference(outcome(row["seats"][0]), case.proven)))
        if i % 5 == 0 or i == len(sample):
            print(f"Replayed {i}/{len(sample)} paired trading switches in {monotonic() - started:.0f}s", flush=True)
    print(f"Exact Proven 2 standings and auction spot checks: {dict(spot_checks)}", flush=True)
    # Unswitched and outpost-less Proven 2 cases have exactly zero trading gain.
    # If old source revisions are missing, estimate only on the reproducible slice.
    unavailable = {case.meta["id"] for case in active} - {case.meta["id"] for case in eligible}
    baseline = [case.proven for case, _ in selected if case.meta["id"] not in unavailable]
    base_rates = summary(baseline)
    scale = len(eligible) / len(baseline)
    for name, observations in gains.items():
        delta = summary([tuple(scale * value for value in gain) for _, gain in observations])
        ci = {key: [scale * lo, scale * hi] for key, (lo, hi) in
              zip(METRICS, intervals(observations, draws), strict=True)}
        projected = {key: base_rates[key] + delta[key] for key in METRICS}
        print(name, json.dumps(dict(replays=len(observations), population=len(baseline),
                                    projected=projected, delta=delta, ci=ci)), flush=True)
    report_switch("Whole-policy comparator on replay sample", [(case, True) for case in sample], draws)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plan", type=Path, help="plan 6 JSON override for shallow checkouts")
    parser.add_argument("--replays", type=int, default=0, help="number of switched cases to replay in both modes")
    parser.add_argument("--replay-minutes", type=float, help="stop after a complete pair when this time budget elapses")
    parser.add_argument("--draws", type=int, default=2000, help="number of paired bootstrap draws")
    args = parser.parse_args()
    if args.replays < 0 or args.draws < 40:
        parser.error("--replays must be nonnegative and --draws at least 40")
    if args.replay_minutes is not None and args.replay_minutes <= 0:
        parser.error("--replay-minutes must be positive")
    plan = json.loads((args.plan or ROOT / "sim/field/plan.json").read_text())
    if args.plan is None and plan["version"] != 6:
        plan = json.loads(check_output(["git", "show", f"{PLAN_6_COMMIT}:sim/field/plan.json"], cwd=ROOT))
    if plan["version"] != 6 or set(plan["challengers"]) != {PROVEN, FABLE}:
        parser.error("sim/field/plan.json must contain the paired plan 6 challengers")
    cases, columns = cases_from_field(plan)
    selected, comparisons = cross_validate(cases)
    print("Always Proven 2", summary([c.proven for c in cases]), flush=True)
    report_switch("Always Fable", [(case, True) for case in cases], args.draws)
    for spec in SPECS:
        report_switch(f"{METRICS[spec[0]]} depth {spec[1]}", comparisons[spec], args.draws)
    gains = report_switch("Nested-selected switch", selected, args.draws)
    for machine, group in by_machine(cases).items():
        print(machine, len(group), summary([gain for case, gain in gains if case.machine == machine]), flush=True)
    for mix in sorted(plan["mixes"]):
        print(mix, summary([gain for case, gain in gains if case.meta["mix"] == mix]), flush=True)
    spec = choose_spec(comparisons)
    print(f"All-data fit {spec}", *fit(cases, spec[0]).lines(spec[1]), sep="\n", flush=True)
    if args.replays:
        replay_trading(selected, plan, columns, args.replays, args.draws, args.replay_minutes)


if __name__ == "__main__":
    main()
