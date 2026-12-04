"""Reproduce the paired Sunday edge experiments from the frozen gauntlet cells."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from copy import deepcopy
import json
import os
from pathlib import Path
from tempfile import NamedTemporaryFile

from .engine import Engine, SKU
from .gauntlet import EXPERIMENTS, arguments
from .policies import FOLLOWUP_EDGES, INITIAL_EDGES
from .run_match import competition_standings
from .tournament import play


FIELDS = ("mixed", "blind", "mirror")
VISIBILITY = {
    "kit": {},
    "total": {"playerStoreRevenueVisibility": True},
    "window": {"playerStoreRevenueSummaryVisibility": True},
    "totals_and_prices": {"publicStoreVisibility": True, "playerStoreRevenueVisibility": True},
}


def two_lot_timing():
    """Conditional next-lot race, replaying archived RTT samples as delay scenarios."""
    samples = []
    for path in sorted((EXPERIMENTS.parents[1] / "data/probe-logs").glob("*.jsonl")):
        with path.open() as records:
            for r in map(json.loads, records):
                if r.get("kind") == "action" and r.get("path") == "/auction/bid" and r.get("status") == 200:
                    if "ms" in r:
                        samples.append(r["ms"])
    game_map = dict(stores=[dict(name=n, shelfCapacity=100) for n in "AB"],
                    zones=[dict(name="shared", population=100, stores=["A", "B"])],
                    suppliers=[dict(name="drill", capacityPerTick=40, pricePerUnit=10)])
    result = []
    for length in (3000, 4000, 5000):
        for extra in (0, 75, 110):
            wins = [0, 0]
            for i, counter in enumerate((True, False)):
                for rtt in samples:
                    # Ignore database residence. Round the proxy outbound delay to ms.
                    delay = round(rtt / 2) + extra
                    e = Engine(game_map, dict(auctionRoundDurationSeconds=length//1000),
                               ["Us", "Incumbent", "Finisher", "Next"])
                    e.start_auction()
                    e.open_round(1, 0, length)
                    def bid(t, lot, amount, arrival):
                        return e.action(t, "POST", "/auction/bid", dict(roundId=lot, amount=amount), arrival)[0]
                    assert bid(1, 1, 59, length - 1500) == 200
                    stamp = length - 150 + delay
                    if counter:
                        assert bid(0, 1, 75, stamp) == 200
                    assert bid(2, 1, 100, length - 1) == 200
                    e.close_round(1)
                    e.open_round(2, 1, length * 2)
                    arrival = length + 120 + delay
                    if counter:
                        arrival = max(arrival, stamp + 500)
                    # Rival wins an exact arrival tie in this scenario.
                    for at, t in sorted(((arrival, 0), (length + 250, 3)), key=lambda a: (a[0], -a[1])):
                        bid(t, 2, 30_000, at)
                    e.close_round(2)
                    wins[i] += e.owner[1] == 0
            result.append(dict(lot_ms=length, additional_one_way_ms=extra, samples=len(samples),
                               counter_wins=wins[0], skip_wins=wins[1]))
    return result


def check_mechanics():
    # Expectations evaluated from the Java tick sequence and integer formulas.
    # Third storefront remains vacant. Both supplier prices count towards R = 60.
    game_map = dict(stores=[dict(name=n, shelfCapacity=10) for n in "ABC"],
                    zones=[dict(name="Z", population=101, stores=list("ABC"))],
                    suppliers=[dict(name="cheap", capacityPerTick=10, pricePerUnit=10),
                               dict(name="roomy", capacityPerTick=25, pricePerUnit=30)])
    e = Engine(game_map, dict(playingTicks=50), ["One", "Two"])
    e.start_auction()
    for i in range(3):
        e.open_round(i + 1, i, 3000 * (i + 1))
        if i < 2:
            assert e.action(i, "POST", "/auction/bid", dict(roundId=i+1, amount=1), 3000*i)[0] == 200
        outcome = e.close_round(i + 1)["winOutcome"]
        assert outcome == ("HIGH_BIDDER" if i < 2 else "NO_BIDS")
    e.start_play()
    assert e.reservation == 60 and e.owner == [0, 1, -1]
    def sign(t, supplier, q, offer, duration):
        return e.action(t, "POST", "/contracts", dict(storeId=t+1, supplierId=supplier,
                        quantityPerTick=q, offeredPrice=offer, durationTicks=duration))[0]
    def quote(t, price):
        assert e.action(t, "PUT", f"/stores/{t+1}/pricing", SKU | dict(price=price))[0] == 200
    quote(0, 60)
    quote(1, 30)
    assert sign(0, 1, 10, 11, 5) == sign(1, 1, 5, 10, 3) == 200
    e.step()
    assert e.used == [10, 0] and e.stock == [0, 0, 0] and e.live[2].status == "QUEUED"
    assert e.demand == [0, 39, 0] and e.rating == [3., 2.96, 3.]
    cash = e.balance[1]
    assert e.action(1, "DELETE", "/contracts/2")[0] == 200 and e.balance[1] == cash + 120
    assert sign(1, 2, 1, 30, 4) == 200 and e.balance[1] == cash
    e.step()
    assert e.stock[0] == 10 and e.delivered[0] == 10
    quote(0, 30)
    e.step()
    assert e.delivered[:2] == [0, 1] and e.sold[:2] == [10, 1]
    e.step()
    assert e.delivered[:2] == [10, 1]
    e.step()
    assert e.delivered[:2] == [10, 1] and e.used == [0, 0]
    assert e.revenue == [900, 90]

    # Equal endTick on a confirmed cheaper line preserves every shopping tick.
    e = Engine(game_map, dict(playingTicks=50, maxContractDurationFraction=.5), ["One"])
    e.start_auction()
    e.open_round(1, 0, 3000)
    assert e.action(0, "POST", "/auction/bid", dict(roundId=1, amount=1), 0)[0] == 200
    e.close_round(1)
    e.start_play()
    quote(0, 30)
    assert sign(0, 2, 2, 40, 10) == 200
    e.step()
    e.step()
    control = deepcopy(e)
    assert sign(0, 1, 2, 11, 8) == 200
    e.step()
    control.step()
    assert e.live[2].status == "ACTIVE" and e.live[1].refund(3, 20) == 512
    assert e.action(0, "DELETE", "/contracts/1")[0] == 200
    for _ in range(7):
        e.step()
        control.step()
        assert e.delivered == control.delivered and e.sold == control.sold
    assert e.revenue == control.revenue == [540] and e.balance[0] - control.balance[0] == 336

    # Treat times below as arrival/acceptance times, with no lock delay.
    e = Engine(game_map, {}, ["One", "Two"])
    e.start_auction()
    e.open_round(1, 0, 3000)
    def bid(team, lot, amount, arrival):
        return e.action(team, "POST", "/auction/bid", dict(roundId=lot, amount=amount), arrival)
    assert bid(0, 1, 100, 2650)[0] == 200
    assert bid(1, 1, 101, 2999)[0] == 200
    e.close_round(1)
    e.open_round(2, 1, 6000)
    status, error = bid(1, 2, 1, 3000)
    assert status == 429 and error["retryAfterMs"] == 499
    assert bid(1, 2, 1, 3499)[0] == 200
    assert bid(0, 2, 2, 6000)[1]["code"] == "ROUND_EXPIRED"

    # Interchange the two identical-zone, equal-shelf sites and compare by house.
    by_house = []
    for sites in ((0, 1), (1, 0)):
        e = Engine(game_map, dict(playingTicks=50), ["One", "Two"])
        e.start_auction()
        for team, site in enumerate(sites):
            e.open_round(team + 1, site, 3000 * (team + 1))
            assert bid(team, team + 1, 1, 3000 * team)[0] == 200
            e.close_round(team + 1)
        e.start_play()
        for team, site in enumerate(sites):
            assert e.action(team, "PUT", f"/stores/{site+1}/pricing", SKU | dict(price=(29, 37)[team]))[0] == 200
            order = dict(storeId=site+1, supplierId=1, quantityPerTick=(7, 3)[team],
                         offeredPrice=(11, 10)[team], durationTicks=5)
            assert e.action(team, "POST", "/contracts", order)[0] == 200
        for _ in range(5):
            e.step()
        assert e.revenue == [812, 444]
        by_house.append((e.balance.copy(), [e.rating[s] for s in sites]))
    assert by_house[0] == by_house[1]

    # Insured block wins before a larger rival, and an inexpensive tail can
    # still fit. No priority/quantity ratio is used by Java's queue comparator.
    e = Engine(game_map, dict(playingTicks=50), ["One", "Two"])
    e.start_auction()
    for t in range(2):
        e.open_round(t+1, t, 3000*(t+1))
        assert bid(t, t+1, 1, 3000*t)[0] == 200
        e.close_round(t+1)
    e.start_play()
    assert sign(1, 1, 9, 11, 5) == sign(0, 1, 3, 13, 5) == sign(0, 1, 7, 10, 5) == 200
    e.step()
    assert [c.status for c in e.live.values()] == ["QUEUED", "ACTIVE", "ACTIVE"]

    # An empty shop at the rating floor can post radically different prices
    # for the next shop without changing its own cash or reputation.
    for posted, expected_demand in ((1, 149), (60, 0)):
        e = Engine(game_map, dict(playingTicks=50, initialRating=.5), ["One"])
        e.start_auction()
        e.open_round(1, 0, 3000)
        assert bid(0, 1, 1, 0)[0] == 200
        e.close_round(1)
        e.start_play()
        quote(0, posted)
        e.step()
        assert (e.demand[0], e.sold[0], e.rating[0], e.balance[0]) == (expected_demand, 0, .5, 99_999)

    # One paid sale on tick 2. Compare the other participant's state with the
    # projection in GameController and the two five-tick StoreFinancials windows.
    totals = dict(tick=2, totalRevenue=20)
    window = dict(tick=2, windowTicks=5, recentRevenue=20, previousRevenue=0)
    expected = {"kit": (None, None), "total": (None, totals), "window": (None, window),
                "totals_and_prices": ([SKU | {"price": 20}], totals)}
    for visibility, (prices, financials) in expected.items():
        e = Engine(game_map, dict(playingTicks=50) | VISIBILITY[visibility], ["Seller", "Observer"])
        e.start_auction()
        e.open_round(1, 0, 3000)
        assert bid(0, 1, 1, 0)[0] == 200
        e.close_round(1)
        e.start_play()
        quote(0, 20)
        assert sign(0, 1, 1, 10, 5) == 200
        e.step()
        e.step()
        row = e.state(1)["stores"][0]
        assert (row["pricing"], row["financials"]) == (prices, financials)

    matches = []
    for score, status in ((10_000_000, None), (100_000, "DNQ"), (9_900_000, None)):
        matches.append({"standings": [
            dict(teamName="Clean", teamId=1, finalScore=2_000_000, classificationStatus=None),
            dict(teamName="Blemish", teamId=2, finalScore=score, classificationStatus=status),
        ]})
    ranking = competition_standings(matches)
    assert [(r["teamName"], r["overallScore"]) for r in ranking] == [("Clean", 6_000_000), ("Blemish", 20_000_000)]


def selected(spec, repeats):
    candidates = [c for c in spec["cells"] if c.get("slice") == "sunday" and c["ticks"] == 500
                  and c["mode"] == "SEQUENTIAL" and c["field"] in FIELDS]
    families = sorted({c["family"] for c in candidates})
    for family_idx, family in enumerate(families):
        for field_idx, field in enumerate(FIELDS):
            pool = [c for c in candidates if c["family"] == family and c["field"] == field]
            for repetition in range(repeats):
                duration = 3 + (family_idx + field_idx + repetition) % 3
                chosen = min(pool, key=lambda c: (c["settings"]["auctionRoundDurationSeconds"] != duration, c["id"]))
                pool.remove(chosen)
                yield chosen


def run_one(task):
    split, cell, name, args, seat, copies, visibility = task
    rows = play(*args, announced=cell["announced"])
    own = next(r for r in rows if r["team"] == f"House {seat:02d}")
    defender = next(r for r in rows if r["team"] == "House 01")
    specialists = {f"House {i:02d}" for i in range(seat, seat + copies)}
    return dict(split=split, cell=cell["id"], seed=cell["seed"], family=cell["family"],
                map_seed=cell["map_seed"], field=cell["field"], lot=cell["settings"]["auctionRoundDurationSeconds"],
                announced=cell["announced"], policy=name, worth=own["net_worth"],
                stores=own["outposts_won"], spend=own["auction_spend"], sold=own["units_sold"],
                waste=own["units_wasted"], terminal=own["terminal_units"], revenue=own["revenue"],
                best=max(r["net_worth"] for r in rows if r is not own),
                defender=defender["net_worth"], defender_stores=defender["outposts_won"], defender_policy=defender["policy"],
                copies=copies, visibility=visibility, params=own["params_id"],
                specialists_total=sum(r["net_worth"] for r in rows if r["team"] in specialists))


def write_results(path, worker, tasks):
    """Publish a complete run atomically, preserving a previous run at the same path."""
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        raise FileExistsError(path)
    with NamedTemporaryFile("w", dir=path.parent, prefix=path.name + ".", suffix=".partial",
                            buffering=1, delete=False) as out:
        partial = Path(out.name)
        try:
            with ProcessPoolExecutor(8) as pool:
                for row in pool.map(worker, tasks):
                    print(json.dumps(row, separators=(",", ":")), file=out)
            out.flush()
            os.link(partial, path)
        finally:
            partial.unlink(missing_ok=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--split", choices=("train", "holdout"), default="train")
    parser.add_argument("--repeats", type=int, default=1, help="cells per map family and field")
    parser.add_argument("--policies", nargs="+", help="explicit challenger registry names")
    parser.add_argument("--group", choices=("initial", "followup"), help="repeat a single screen")
    parser.add_argument("--rival-seat", action="store_true", help="change rival seats and keep House 01 fixed")
    parser.add_argument("--defender", default="ours_v2", help="House 01 policy in rival-seat experiments")
    parser.add_argument("--copies", choices=(1, 3), type=int, default=1)
    parser.add_argument("--visibility", choices=VISIBILITY, default="kit")
    parser.add_argument("--series-mode", choices=("normal", "already_dnq", "catch_up", "protect"), default="normal",
                        help="assumed prior standing for the class-position switch")
    parser.add_argument("--output", type=Path, required=True)
    opts = parser.parse_args()
    if opts.copies > 1 and not opts.rival_seat:
        parser.error("--copies 3 requires --rival-seat")
    check_mechanics()
    if opts.policies is None:
        if opts.group == "followup":
            opts.policies = FOLLOWUP_EDGES
        elif opts.rival_seat and opts.group is None:
            opts.policies = ("ours_v2", *INITIAL_EDGES, *FOLLOWUP_EDGES)
        else:
            opts.policies = ("ours_v2", *INITIAL_EDGES)
    spec = json.loads((EXPERIMENTS / f"gauntlet_{opts.split}.json").read_text())
    tasks = []
    for cell in selected(spec, opts.repeats):
        for name in opts.policies:
            args = arguments(spec, cell, opts.defender if opts.rival_seat else name)
            if opts.visibility != "kit":
                field, filename, settings, *rest = args
                args = (field, filename, settings | VISIBILITY[opts.visibility], *rest)
            if opts.rival_seat:
                field, *rest = args
                args = ([(seat, name, {}) if 2 <= seat < 2 + opts.copies else (seat, bot, params)
                         for seat, bot, params in field], *rest)
            if name == "edge_class_position" and opts.series_mode != "normal":
                field, *rest = args
                args = ([(seat, bot, params | {"series_mode": opts.series_mode}) if bot == name else (seat, bot, params)
                         for seat, bot, params in field], *rest)
            tasks.append((opts.split, cell, name, args, 2 if opts.rival_seat else 1, opts.copies, opts.visibility))
    write_results(opts.output, run_one, tasks)


if __name__ == "__main__":
    main()
