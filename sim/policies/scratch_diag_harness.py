"""Scratch diagnostic harness (rival diagnosis). Not part of any registry.

Usage: python3 -m sim.policies.scratch_diag_harness h2h|abl N OUT.jsonl [variant,...]
Reuses the field study's case builder, map generator, team admission and SiteMeter.
"""
import json
import multiprocessing as mp
import random
import sys
import time
from pathlib import Path

from ..field import admit, play, study
from ..field.study import make_case, read_plan, seed_for
from .. import tournament

CTX = mp.get_context("spawn")
ADMISSION = Path("/tmp/diag/admission.json")  # copy of data/field/admission.json; never write the real one
FOCAL = ["ours_v2", "proven_2", "team_x2", "team_x3"]
PHASES = (("open", 0, 30), ("body", 30, None), ("end", None, None))


def variants():
    """Scratch variants, registered under ours_vNN so the engine gives them the full view."""
    from . import scratch_diag_variants as v
    return v.VARIANTS


def init(sources_digest, plan_challengers, extra_names):
    global SOURCES, PLAN
    sources, _, _ = admit.admit(ADMISSION, lambda t: iter(()))
    SOURCES = sources
    play.initialize(sources, plan_challengers)
    from .. import policies
    for name, cls in variants().items():
        policies.REGISTRY[name] = cls
        tournament.REGISTRY[name] = cls


def resolve(label):
    if label in play.CHALLENGERS:
        return play.CHALLENGERS[label]
    if label.startswith("ours_v9"):
        return label, {}
    return play.rival(label)


def phase_stats(info, rows, names, seat_of):
    """Per seat revenue, net contract cash, unmet demand, rating by phase from the tick history."""
    hist, owners = info["history"], info["owners"]
    T = len(hist)
    cut_end = int(T * 0.9)
    bounds = {"open": (0, 30), "body": (30, cut_end), "end": (cut_end, T)}
    out = {}
    teams = len(names)
    owned = [[s for s, o in enumerate(owners) if o == t] for t in range(teams)]
    prev_bal = [100000 - 0 for _ in range(teams)]
    # per tick per team
    rev = [[0] * teams for _ in range(T)]
    units = [[0] * teams for _ in range(T)]
    unmet = [[0] * teams for _ in range(T)]
    rate = [[0.] * teams for _ in range(T)]
    cash = [[0] * teams for _ in range(T)]
    stock = [[0] * teams for _ in range(T)]
    for i, h in enumerate(hist):
        for t in range(teams):
            rv = u = m = 0
            rs = 0.
            st = 0
            for s in owned[t]:
                rv += h["sold"][s] * h["prices"][s]
                u += h["sold"][s]
                m += max(0, h["demand"][s] - h["sold"][s])
                rs += h["rating"][s]
                st += h["stock"][s]
            rev[i][t], units[i][t], unmet[i][t] = rv, u, m
            rate[i][t] = rs / len(owned[t]) if owned[t] else 0
            stock[i][t] = st
            cash[i][t] = h["balance"][t]
    for t in range(teams):
        seat = seat_of[names[t]]
        d = {}
        first = next((i for i in range(T) if units[i][t] > 0), T)
        d["first_sale_tick"] = first
        d["balance_t30"] = cash[min(29, T - 1)][t]
        for ph, (a, b) in bounds.items():
            r = sum(rev[i][t] for i in range(a, b))
            u = sum(units[i][t] for i in range(a, b))
            m = sum(unmet[i][t] for i in range(a, b))
            bal0 = cash[a - 1][t] if a > 0 else 100000 - rows_by_seat(rows, seat)["auction_spend"]
            spend = r - (cash[b - 1][t] - bal0)  # net contract cash out (refunds count against it)
            rt = [rate[i][t] for i in range(a, b)]
            d[ph] = dict(rev=r, units=u, unmet=m, spend=spend, rating=sum(rt) / len(rt) if rt else 0,
                         price=(r / u) if u else 0)
        out[seat] = d
    return out


def rows_by_seat(rows, seat):
    return next(r for r in rows if r["team"] == f"House {seat:02}")


def run(task):
    kind, case, labels = task
    started = time.monotonic()
    admit.begin_match()
    random.seed(seed_for(case["seed"], "policy module RNG"))
    for team in {l for l in labels if l.startswith("team_")}:
        admit.install(team, SOURCES[team][0])
    game_map, cfg, lobby = play.prepared(case["map"], case["map_seed"], case["ticks"], case["lot"], case["seed"])
    field = [(i, *resolve(l)) for i, l in enumerate(labels, 1)]
    meter = play.SiteMeter(lobby)
    rows, info = tournament.play(field, None, cfg, case["seed"], "seeded", announced=True,
                                 map_data=game_map, meter=meter, trace=True)
    zones, sites = meter.rows(rows)
    names = info["names"]
    seat_of = {n: int(n.split()[1]) for n in names}
    ph = phase_stats(info, rows, names, seat_of)
    seats = []
    by = {}
    for s in sites:
        if s[7]:
            by.setdefault(s[7], []).append(s)
    for r in sorted(rows, key=lambda r: r["team"]):
        seat = seat_of[r["team"]]
        mine = by.get(seat, [])
        seats.append(dict(
            label=labels[seat - 1], nw=r["net_worth"], rank=r["rank"], n=r["outposts_won"], paid=r["auction_spend"],
            contract_spend=r["contract_spend"], refunds=r["contract_refunds"], revenue=r["revenue"],
            units=r["units_sold"], wasted=r["units_wasted"], terminal=r["terminal_units"],
            inv=r["inventory_value"], live_refund=r["live_refund"], rating=r["mean_final_rating"],
            lob=sum(s[4] for s in mine), cap=sum(s[6] for s in mine), shared=sum(s[5] for s in mine),
            tp=sum(s[11] for s in mine), phases=ph[seat]))
    return dict(id=case["id"], mix=case["mix"], map=case["map"], ticks=case["ticks"], seats=seats,
                seconds=round(time.monotonic() - started, 2), tag=kind)


def make_cases(n, mixes=("distinct", "half_reference", "strongest"), tag="diag"):
    plan = read_plan()
    sources, _, _ = admit.admit(ADMISSION, lambda t: iter(()))
    cases = []
    cells = list(plan["maps"])
    rng = random.Random(seed_for("rival-diagnosis", tag))
    strongest = ["team_x3", "team_x2", "team_x4", "team_c11", "team_c10", "team_c08"]
    active = {k: v for k, v in sources.items()}
    for i in range(n):
        mix = mixes[i % len(mixes)]
        fam = cells[rng.randrange(len(cells))]
        c = make_case(plan, tag, i + 1, (mix, fam), active, strongest)
        cases.append(c)
    return cases


def main():
    kind, n, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    plan = read_plan()
    cases = make_cases(n, tag="diag-" + kind if kind == "h2h" else "diag-abl" if kind == "abl" else "diag-copies")
    tasks = []
    if kind == "h2h":
        for c in cases:
            rivals = [r for r in c["rivals"] if r not in FOCAL and r != study.MIRROR]
            filler = [r for r in study.FILLERS if r not in rivals and r != "reference"]
            rivals = (rivals + filler)[:16]
            labels = FOCAL + rivals
            c = dict(c, hashes={l: c["hashes"][l] for l in set(labels) & c["hashes"].keys()})
            tasks.append(("h2h", c, labels))
    elif kind == "copies":
        # Universal-adoption test: all twenty seats run the same bot (seat labels all equal).
        for c in cases:
            for v in sys.argv[4].split(","):
                tasks.append((v, c, [v] * 20))
    else:
        names = sys.argv[4].split(",")
        for c in cases:
            rivals = [("ours_v2" if r == study.MIRROR else r) for r in c["rivals"]]
            for v in ["ours_v2"] + names:
                tasks.append((v, c, [v] + rivals))
    try:  # resume: skip (variant, case) pairs already in the output file
        have = {(json.loads(l)["tag"], json.loads(l)["id"]) for l in open(out)}
    except OSError:
        have = set()
    tasks = [t for t in tasks if (t[0], t[1]["id"]) not in have]
    done = 0
    t0 = time.monotonic()
    with CTX.Pool(2, initializer=init, initargs=(None, plan["challengers"], None)) as pool, open(out, "a") as f:
        for res in pool.imap_unordered(run, tasks):
            f.write(json.dumps(res) + "\n")
            f.flush()
            done += 1
            if done % 10 == 0:
                print(done, len(tasks), round(time.monotonic() - t0), "s", flush=True)


if __name__ == "__main__":
    main()
