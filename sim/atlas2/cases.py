"""Cases: a map + hidden settings + a field of 19 rivals + our seat. Generated, never hand-picked.

Every draw comes from `hashlib` (never `hash()` or `random` seeded with strings), so the same
case seed gives the same cases on every machine. A case is a small JSON dict; its id is the
hash of its content.
"""
import hashlib
import json

from ..mapgen import FAMILIES, Settings

KNOWN_SHARE = .75
# Mentors, 4 Dec: "probably around 500 ticks, do not rely on it"; lots "probably 10 s"; exactly 40 outposts.
TICKS = [(500, .5), (300, .125), (400, .125), (600, .125), (700, .125)]
LOT_SECONDS = [(10, .5), (3, .25), (5, .25)]
NO_SHOW = .25  # share of fields with one or two rivals that never connect (never bid)
FIELD_TYPES = [("mixed", .22), ("blind", .14), ("weak", .1), ("mirror", .14), ("hostile", .1), ("pressure", .3)]
BLIND = ["blind_astra", "blind_sol", "blind_opus"]
STRONG = ["ours_v2", "edge_portfolio", "edge_selective_twin_ladder", "rival_best"]
WEAK = ["reference", "late_starter", "monopoly_fixed", "zone_follower", "idle", "random_bot"]
HOSTILE = ["undercutter", "price_dumper", "rating_drain", "rating_raid", "reputation_buyer",
           "drill_hoarder", "cheap_drill_lock", "capacity_buyer", "parallel_fallback",
           "auction_spoiler", "deadline_sniper", "auction_whale", "anti_auction_cap", "anti_second_bait",
           "anti_qualification", "anti_capacity", "anti_queue", "anti_renewal", "anti_dump"]
LEVELS = ("low", "medium", "high", "extreme")
VISIBILITY = ("publicStoreVisibility", "playerStoreRevenueVisibility", "playerStoreRevenueSummaryVisibility",
              "playerSupplierAssociationsVisibility", "exposeQueuedDemand")


class Draw:
    """A stream of uniform numbers from sha256(seed parts, counter)."""

    def __init__(self, *parts):
        self.key = json.dumps(parts, separators=(",", ":"))
        self.n = 0

    def u(self):
        self.n += 1
        digest = hashlib.sha256(f"{self.key}|{self.n}".encode()).digest()
        return int.from_bytes(digest[:8], "big") / 2 ** 64

    def int(self, lo, hi):
        return lo + min(hi - lo, int(self.u() * (hi - lo + 1)))

    def uniform(self, lo, hi):
        return lo + (hi - lo) * self.u()

    def log(self, lo, hi):
        import math
        return math.exp(self.uniform(math.log(lo), math.log(hi)))

    def choice(self, items):
        return items[min(len(items) - 1, int(self.u() * len(items)))]

    def weighted(self, pairs):
        x, acc = self.u(), 0.
        for item, w in pairs:
            acc += w
            if x < acc:
                return item
        return pairs[-1][0]

    def sample(self, items, k):
        pool = list(items)
        out = []
        for _ in range(min(k, len(pool))):
            out.append(pool.pop(min(len(pool) - 1, int(self.u() * len(pool)))))
        return out

    def rotated(self, items, k):
        start = self.int(0, len(items) - 1)
        return [items[(start + i) % len(items)] for i in range(k)]


def stable(*parts):
    return int.from_bytes(hashlib.sha256(json.dumps(parts, separators=(",", ":")).encode()).digest()[:8], "big") >> 1


def case_id(case):
    body = {k: v for k, v in case.items() if k != "id"}
    return "c" + hashlib.sha256(json.dumps(body, sort_keys=True, separators=(",", ":")).encode()).hexdigest()[:10]


def pressure_cell(index):
    """Space-filling walk of the 64 (auction, drills, outposts) level cells: a hashed permutation per lap."""
    lap, pos = divmod(index, 64)
    order = sorted(range(64), key=lambda i: hashlib.sha256(f"cell|{lap}|{i}".encode()).digest())
    cell = order[pos]
    return cell // 16, (cell // 4) % 4, cell % 4


def pressure_params(d, a, dr, o):
    """One PressureBot's parameters for the given channel levels (0 low .. 3 extreme)."""
    p = {"seed": d.int(0, 2 ** 31)}
    # auction: cap as a share of cash, on multiplicative steps
    p["a_want"] = [1, d.choice([1, 2]), 2, 2][a]
    p["a_cap"] = round(d.log(*[(0.005, 0.03), (0.03, 0.1), (0.1, 0.25), (0.25, 0.6)][a]), 4)
    p["a_lots"] = d.choice(["early", "best", "late", "hot", "random"])
    p["a_style"] = "open_high" if a == 3 and d.u() < .6 else d.choice(["open_high", "raise", "late"])
    if d.u() < .3:
        p["a_value_mult"] = round(d.log(0.002, 0.2), 4)
    # drills: share of all drill capacity held
    lo, hi = [(0, 0.02), (0.02, 0.3), (0.3, 1.0), (1.0, 3.0)][dr]
    p["d_share"] = round(d.uniform(lo, hi), 4)
    p["d_which"] = d.choice(["cheap", "spread", "busy"])
    p["d_when"] = d.choice(["tick0", "stagger", "free"])
    p["d_len"] = round(d.uniform(.1, 1.0), 3)
    p["d_premium"] = round([d.uniform(0, .02), d.uniform(0, .05), d.uniform(.02, .2), d.uniform(.1, .5)][dr], 4)
    p["d_cancel"] = d.u() < .5
    # outposts in shared zones: price level between below cost (-0.9) and above monopoly (1.5)
    lo, hi = [(.8, 1.5), (.3, .8), (-.2, .3), (-.9, -.2)][o]
    p["o_level"] = round(d.uniform(lo, hi), 4)
    moves = [["fixed", "follow", "slide"], ["fixed", "follow", "saw", "slide"],
             ["undercut", "follow", "saw", "shock"], ["undercut", "shock", "dump_end", "saw"]][o]
    p["o_move"] = d.choice(moves)
    p["o_stock"] = "full" if o >= 2 or d.u() < .6 else "sparse"
    return p


def rivals(d, field, seat_count, cell=None, composition=None):
    """19 rival entries (policy, params)."""
    n = seat_count - 1
    if field == "blind":
        names = d.rotated(BLIND, n)
    elif field == "weak":
        names = BLIND + d.rotated(WEAK, n - 3)
    elif field == "mirror":
        k = d.int(3, 7)
        names = d.rotated(STRONG, k) + d.rotated(BLIND, n - k)
    elif field == "hostile":
        k = min(n - 3, d.int(5, 12))
        names = d.sample(HOSTILE, k) + d.rotated(BLIND, n - k)
    elif field == "mixed":
        pool = d.rotated(WEAK + HOSTILE[:12], round(n * 8 / 19))
        names = d.rotated(BLIND, n - len(pool) - 2) + d.sample(STRONG + ["reference"], 2) + pool
    else:
        a, dr, o = cell
        out = []
        if composition == "uniform":
            out = [("atlas2_pressure", {"params": pressure_params(d, a, dr, o)}) for _ in range(n)]
        elif composition == "mixed":
            k = d.int(8, 13)
            out = [("atlas2_pressure", {"params": pressure_params(d, a, dr, o)}) for _ in range(k)]
            out += [(x, {}) for x in d.rotated(BLIND + STRONG[:2] + ["reference"], n - k)]
        else:  # concentrated: a few rivals carry each channel's level, the rest stay low
            k = d.int(3, 6)
            out = [("atlas2_pressure", {"params": pressure_params(d, a, dr, o)}) for _ in range(k)]
            out += [("atlas2_pressure", {"params": pressure_params(d, 0, 0, 0)}) for _ in range(n - k)]
        return out
    return [(x, {}) for x in names[:n]]


def map_spec(d, robustness):
    family = d.choice(sorted(FAMILIES))
    base = Settings(**FAMILIES[family])
    params = {}
    if d.u() < .7:  # draw the generator's settings in a wide range around the preset
        params = dict(
            people_per_team=max(1, round(base.people_per_team * d.log(.6, 1.6))),
            outposts_per_zone=round(max(1.2, base.outposts_per_zone * d.log(.6, 1.6)), 3),
            two_zone_share=round(min(1., max(0., base.two_zone_share + d.uniform(-.2, .3))), 3),
            population_spread=round(min(1., max(0., base.population_spread * d.log(.4, 2))), 3),
            supplier_count=max(1, base.supplier_count + d.int(-3, 3)) if base.supplier_count > 1 else 1,
            capacity_multiplier=round(base.capacity_multiplier * d.log(.5, 2), 4),
            base_price=max(3, round(base.base_price * d.log(.6, 1.6))),
            supplier_price_spread=round(min(.95, max(0., base.supplier_price_spread * d.log(.4, 2.5))), 3),
            supplier_capacity_spread=round(min(1., max(0., base.supplier_capacity_spread * d.log(.4, 2.5))), 3),
            shelf_remaining_demand_share=round(min(1., max(0., base.shelf_remaining_demand_share + d.uniform(-.25, .25))), 3),
            shelf_scale=round(base.shelf_scale * d.log(.6, 1.6), 4),
        )
    teams = d.choice([8, 12]) if robustness else 20
    if not robustness:  # Sunday: exactly 40 outposts (one case in eight at 38)
        params["outposts_per_team"] = 38 / 20 if d.u() < 1 / 8 else 40 / 20
    return dict(family=family, seed=d.int(1, 10 ** 6), teams=teams, params=params)


def settings_spec(d, known):
    s = dict(demandPerCustomer=d.choice([1.5, 1.66]), demandElasticityK=3.0, contractCancelPenaltyPercent=20,
             maxContractDurationFraction=d.choice([.1, .5]), startingBalance=100000)
    if not known:
        s.update(demandPerCustomer=round(d.uniform(1.0, 2.5), 3), demandElasticityK=round(d.uniform(2., 4.5), 3),
                 contractCancelPenaltyPercent=d.choice([0, 10, 20, 40, 60]),
                 maxContractDurationFraction=d.choice([.05, .1, .2, .3, .5, 1.0]),
                 startingBalance=d.choice([50000, 100000, 100000, 200000]),
                 ratingDeltaScale=round(d.uniform(.02, .1), 4),
                 fulfillmentRewardScale=round(d.uniform(.01, .04), 4),
                 stockoutPenaltyScale=round(d.uniform(.02, .1), 4),
                 fulfillmentTarget=round(d.uniform(.6, .95), 3))
        if d.u() < .1:  # rivals' prices and stock stay hidden on Sunday; flags on in a small part only
            for flag in VISIBILITY:
                if d.u() < .5:
                    s[flag] = True
    return s


def make_case(case_seed, stream, index, *, field=None, cell=None, known=None, sunday=None):
    """Case number `index` of a stream ('race', 'final', 'lab', ...)."""
    d = Draw("atlas2-case", case_seed, stream, index)
    robustness = (d.u() < .1) if sunday is None else not sunday
    known = (d.u() < KNOWN_SHARE) if known is None else known
    field = field or d.weighted(FIELD_TYPES)
    m = map_spec(d, robustness)
    s = settings_spec(d, known)
    if robustness:
        ticks = d.choice([50, 300, 300, 1800])
        mode = d.choice(["SEQUENTIAL", "ZONE_PARALLEL"])
        s["auctionMaxStoresPerTeam"] = d.choice([1, 2, 3])
    else:
        ticks = d.weighted(TICKS)
        mode = "SEQUENTIAL"
        s["auctionMaxStoresPerTeam"] = 2
    s.update(playingTicks=ticks, auctionStrategy=mode, auctionRoundDurationSeconds=d.weighted(LOT_SECONDS))
    horizon = d.weighted([("announced", .25), ("told500", .35), ("inferred", .4)])
    pin = d.weighted([("seeded", .7), ("first", .15), ("last", .15)])
    composition = None
    if field == "pressure":
        if cell is None:
            cell = pressure_cell(stable(case_seed, stream) % 64 + index)
        composition = d.choice(["uniform", "mixed", "concentrated"])
    field_rivals = rivals(d, field, m["teams"], cell, composition)
    if d.u() < NO_SHOW:
        for i in d.sample(range(len(field_rivals)), d.int(1, 2)):
            field_rivals[i] = ("atlas2_absent", {})
    case = dict(stream=stream, index=index, known=bool(known), slice="robustness" if robustness else "sunday",
                field=field, cell=list(cell) if cell else None, composition=composition, map=m, settings=s,
                horizon=horizon, pin=pin, rivals=field_rivals, seed=stable("atlas2-match", case_seed, stream, index))
    case["id"] = case_id(case)
    return case


def summary(case):
    """The case's settings without the rival list (kept in plan files and full rows)."""
    return {k: v for k, v in case.items() if k != "rivals"}
