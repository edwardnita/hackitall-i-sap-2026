"""Reproduce the paired Sunday edge experiments from the frozen gauntlet cells."""
import argparse
from concurrent.futures import ProcessPoolExecutor
from copy import deepcopy
import json
from pathlib import Path

from .engine import Engine, SKU
from .gauntlet import EXPERIMENTS, arguments
from .policies import EDGE_POLICIES
from .tournament import play


FIELDS = ("mixed", "blind", "mirror")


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
    split, cell, name, args, seat = task
    rows = play(*args, announced=cell["announced"])
    own = next(r for r in rows if r["team"] == f"House {seat:02d}")
    defender = next(r for r in rows if r["team"] == "House 01")
    return dict(split=split, cell=cell["id"], seed=cell["seed"], family=cell["family"],
                map_seed=cell["map_seed"], field=cell["field"], lot=cell["settings"]["auctionRoundDurationSeconds"],
                announced=cell["announced"], policy=name, worth=own["net_worth"],
                stores=own["outposts_won"], spend=own["auction_spend"], sold=own["units_sold"],
                waste=own["units_wasted"], terminal=own["terminal_units"], revenue=own["revenue"],
                best=max(r["net_worth"] for r in rows if r is not own),
                defender=defender["net_worth"], defender_stores=defender["outposts_won"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--split", choices=("train", "holdout"), default="train")
    parser.add_argument("--repeats", type=int, default=1, help="cells per map family and field")
    parser.add_argument("--policies", nargs="+", help="explicit challenger registry names")
    parser.add_argument("--group", choices=("initial", "followup"), help="repeat a single screen")
    parser.add_argument("--rival-seat", action="store_true", help="change House 02 and retain v2 in House 01")
    parser.add_argument("--output", type=Path, required=True)
    opts = parser.parse_args()
    check_mechanics()
    initial = EDGE_POLICIES[:10]
    followup = EDGE_POLICIES[10:EDGE_POLICIES.index("edge_class_position")]
    if opts.policies is None:
        if opts.group == "followup":
            opts.policies = followup
        elif opts.rival_seat and opts.group is None:
            opts.policies = ("ours_v2", *initial, *followup)
        else:
            opts.policies = ("ours_v2", *initial)
    spec = json.loads((EXPERIMENTS / f"gauntlet_{opts.split}.json").read_text())
    tasks = []
    for cell in selected(spec, opts.repeats):
        for name in opts.policies:
            args = arguments(spec, cell, "ours_v2" if opts.rival_seat else name)
            if opts.rival_seat:
                field, *rest = args
                args = ([(seat, name, {}) if seat == 2 else (seat, bot, params)
                         for seat, bot, params in field], *rest)
            tasks.append((opts.split, cell, name, args, 2 if opts.rival_seat else 1))
    opts.output.parent.mkdir(parents=True, exist_ok=True)
    with opts.output.open("x", buffering=1) as output, ProcessPoolExecutor(8) as pool:
        for row in pool.map(run_one, tasks):
            print(json.dumps(row, separators=(",", ":")), file=output)


if __name__ == "__main__":
    main()
