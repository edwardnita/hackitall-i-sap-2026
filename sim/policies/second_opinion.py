"""Second-opinion bot, derived from the engine formulas and the field data only.

Idea: customers are split by rating share, so rating share is the asset. Every tick the bot
1. reads every rival's selling price out of the public rating steps (the engine's price term),
2. picks each own price by a one-step lookahead: profit now + the value of the rating shares
   that price leaves behind (own rating up, rivals' ratings down through the zone average),
3. keeps demand at or below stock (100% fulfilment) and buys supply two ticks ahead.
The auction values a site by the customers it can reach, not by its equal share, and bids
late with a ceiling from a small dynamic program over the lots still to come.
Standard library only; no state survives a match.
"""
from math import ceil, floor

from .common import order, quote

LO, HI = 0.5, 5.0
FULL = 0.004          # rating step of a store that sells everything asked (reward 0.02 x 0.2)
OUT = -0.04           # rating step of a store with demand and no sales
SCALE = 0.05
PER_CUSTOMER = 1.5

# Clearing prices seen in the recorded field auctions (median, 75th percentile) by lots left
# (this one included) and by the lot's rank among the sites still unsold (top 10%, 10-30%,
# 30-60%, rest). Only a prior: it is rescaled inside a match by the prices actually paid.
PRICES = (
    (30, (49661, 35193, 22660, 19395), (55798, 51249, 33563, 30938)),
    (20, (30355, 25060, 12001, 12000), (48015, 35413, 18812, 15813)),
    (10, (18449, 15942, 7302, 10560), (31200, 26422, 13245, 12000)),
    (5, (12000, 10560, 1907, 2652), (19337, 17994, 10560, 10560)),
    (2, (5702, 3128, 1155, 200), (10974, 12000, 5490, 1864)),
    (0, (200, 200, 100, 100), (4582, 4582, 1985, 1985)),
)
WEIGHTS = (0.1, 0.2, 0.3, 0.4)

DEFAULTS = dict(
    kappa=0.5,          # share of the remaining round a rating step is assumed to last
    psi=2.0,            # extra weight on profit while the contract book is still short
    burn_ticks=25,      # a below-cost price must be payable for this many ticks
    cushion=4000,       # cash never planned into below-cost selling
    dmin=4,             # shortest contract while cash is tight
    cash_share=0.7,     # share of free cash one order may take
    buffer=0.06,        # spare stock as a share of the planned flow
    lam=0.5,            # auction: weight of the dominant-share case in a site's value
    reserve=30000,      # auction: cash that still compounds in the first ticks, per two outposts
    early=2.5,          # auction: extra worth of each credit inside that reserve
    keep=7000,          # auction: cash never bid away, per outpost held after the purchase
    pw=0.7,             # auction: chance of winning a later lot at its expected price
    rush=3,             # auction: bid the full ceiling once lots left < rush x free slots
    alpha=1.15,         # auction: bid this multiple of the expected price (never above the ceiling)
    pq=1.0,             # auction: 0 = median prices, 1 = 75th percentile
    snipe_ms=150,
    floor_mult=1.05,    # lowest price as a multiple of unit cost
    trim=0,             # 1 = sell the last delivery of every contract back (refund loophole)
    blitz=0,            # 1 = allow below-cost prices when cash can carry them for burn_ticks
    war=1.0,            # multiplier on rivals' rating steps in the lookahead
)


def jr(x):
    n = floor(x)
    return n + (x - n >= 0.5)


def clamp(x):
    return LO if x < LO else HI if x > HI else x


class Policy:
    tick_zero = True
    shield_at_award = True
    timers = (150,)

    def __init__(self, ticks=500, **params):
        self.T = ticks
        self.announced = ticks
        self.P = dict(DEFAULTS)
        self.P.update(params)
        self.timers = (int(self.P["snipe_ms"]),)

    # ------------------------------------------------------------------ lobby
    def reset(self, v):
        self.name = v["me"]["teamName"]
        self.au = v["auctionSettings"]
        self.teams = len(v["teamDisplayNames"])
        sup = v["suppliers"]
        self.R = 3.0 * sum(p["pricePerUnit"] for p in sup) / max(1, len(sup))
        self.cmin = min((p["pricePerUnit"] for p in sup), default=20)
        self.pop = {z["name"]: z["population"] for z in v["zones"]}
        self.zone_id = {z["id"]: z["name"] for z in v["zones"]}
        self.sid = {s["name"]: s["id"] for s in v["stores"]}
        self.sname = {s["id"]: s["name"] for s in v["stores"]}
        self.shelf = {s["id"]: s["shelfCapacity"] for s in v["storeDetails"]}
        self.zones_of = {i: [] for i in self.sname}       # store id -> zone names
        self.members = {z: [] for z in self.pop}          # zone name -> store ids (all outposts)
        data = (v.get("map") or {}).get("data")
        if data:
            for s in data["stores"]:
                i = self.sid.get(s["name"])
                if i is not None:
                    for z in s["zones"]:
                        self.link(i, z if isinstance(z, str) else z["name"])
        for z in v["zones"]:
            for i in z.get("storeIds") or ():
                self.link(i, z["name"])
        self.limit = max(1, floor(self.T * 0.1))
        capacity = sum(p["capacityPerTick"] for p in sup)
        self.scarcity = capacity / max(1.0, sum(self.pop.values()) * PER_CUSTOMER * 0.36)
        self.owner = {}
        self.cash = {}
        self.sold_lots = {}        # store id -> price paid
        self.seen_lots = {}        # round id -> (store id, last high bid, last leader)
        self.done_lots = set()
        self.ratio = []            # paid / expected, per closed lot
        self.ceil_cache = {}
        self.last_bid = -10 ** 9
        self.start_cash = self.au.get("startingBalance", 100000)
        self.trading = None
        self.prev = None
        self.pest = {}
        self.sell = {}
        self.lastd = {}
        self.price = {}
        self.plan_flow = {}
        self.expected = {}
        self.all_names = list(v["teamDisplayNames"])
        self.known_owner = {}

    def link(self, i, z):
        if z in self.members and i in self.zones_of:
            if z not in self.zones_of[i]:
                self.zones_of[i].append(z)
            if i not in self.members[z]:
                self.members[z].append(i)

    # ---------------------------------------------------------------- economics
    def harvest(self, customers, shelf, cost):
        """Best profit per tick from this many customers: closed form with the shelf cap."""
        b = PER_CUSTOMER * customers
        if b <= 0:
            return 0.0
        r = self.R
        q = b * (r - cost) / (2 * r)
        if q <= shelf:
            return b * (r - cost) ** 2 / (4 * r)
        return max(0.0, shelf * (r * (1 - shelf / b) - cost))

    def site_customers(self, i, mine, dominant):
        total = 0.0
        for z in self.zones_of[i]:
            n = len(self.members[z])
            own = sum(1 for j in self.members[z] if j in mine or j == i)
            if dominant:
                share = HI / (HI * own + LO * max(0, n - own))
            else:
                share = 1.0 / max(1, n)
            total += self.pop[z] * share
        return total

    def site_value(self, i, mine=()):
        """Expected profit of the round from site i, given the sites already held."""
        lam, c = self.P["lam"], self.cmin * 1.04
        def worth(k, group):
            eq = self.harvest(self.site_customers(k, group, False), self.shelf[k], c)
            dom = self.harvest(self.site_customers(k, group, True), self.shelf[k], c)
            return (1 - lam) * eq + lam * dom
        value = worth(i, mine)
        for o in mine:
            if set(self.zones_of[o]) & set(self.zones_of[i]):
                value += worth(o, [i]) - worth(o, [])
        return max(0.0, value) * max(1, self.T - 2)

    def equal_customers(self, i):
        return sum(self.pop[z] / max(1, len(self.members[z])) for z in self.zones_of[i])

    # ------------------------------------------------------------------ auction
    def track(self, v):
        for s in v["stores"]:
            if s["owner"]:
                self.owner[s["id"]] = s["owner"]
        board = {row["teamName"]: row["balance"] for row in v.get("leaderboard") or ()}
        live = bool(board) and any(b != self.start_cash for b in board.values())
        for a in v.get("auctions") or ([v["auction"]] if v.get("auction") else []):
            i = self.sid.get(a["storeName"])
            if i is None:
                continue
            for z in a.get("zoneNames") or ():
                self.link(i, z)
            self.seen_lots[a["roundId"]] = (i, a["currentHighBid"], a["currentLeader"])
        open_ids = {a["roundId"] for a in v.get("auctions") or ()}
        for rid, (i, high, leader) in self.seen_lots.items():
            if rid in open_ids or rid in self.done_lots:
                continue
            self.done_lots.add(rid)
            expected = self.expected.pop(rid, None)
            who = self.owner.get(i)
            if not who:
                continue
            before = self.cash.get(who, self.start_cash)
            paid = before - board[who] if live and who in board and before > board[who] else max(high, 1)
            self.cash[who] = before - paid
            if expected:
                self.ratio.append(min(3.0, max(0.2, paid / expected)))
        if live:
            self.cash.update(board)

    def scale(self):
        if not self.ratio:
            return 1.0
        recent = sorted(self.ratio[-8:])
        mid = recent[len(recent) // 2]
        w = min(1.0, len(recent) / 5.0)
        return 1.0 + w * (mid - 1.0)

    def rivals_cash(self):
        held = {}
        for i, who in self.owner.items():
            held[who] = held.get(who, 0) + 1
        out = []
        for name in self.all_names:
            if name != self.name and held.get(name, 0) < self.au["maxStoresPerTeam"]:
                out.append(self.cash.get(name, self.start_cash))
        return sorted(out, reverse=True)

    def table(self, lots_left, bucket, quantile, top_cash, scale):
        for bound, med, hi in PRICES:
            if lots_left > bound:
                base = med[bucket] + quantile * (hi[bucket] - med[bucket])
                return max(self.au["minBid"], min(top_cash + 1, base * scale))
        return self.au["minBid"]

    def ceiling(self, cur, budget, slots, mine, unsold):
        """Highest price at which buying this lot still beats waiting, by a small dynamic program."""
        rest = [i for i in unsold if i != cur]
        rivals = self.rivals_cash()
        top = rivals[0] if rivals else 0
        scale, pq = self.scale(), self.P["pq"]
        reserve, keep, pw = self.P["reserve"], self.P["keep"], self.P["pw"]
        step = max(1000, self.start_cash // 25)
        levels = int(budget // step) + 1

        def leftover(cash, held):
            # Cash left when the auction ends: face value, and the first credits are worth much
            # more because they buy the first contracts.
            need = reserve * max(1, held) / 2
            return cash + self.P["early"] * min(cash, need)

        def interp(row, cash):
            x = max(0.0, cash) / step
            k = min(len(row) - 2, int(x)) if len(row) > 1 else 0
            if len(row) == 1:
                return row[0]
            f = x - k
            return row[k] + (row[k + 1] - row[k]) * f

        held0 = len(mine)
        # value buckets among the rest, by the equal-share rank rivals bid on
        ranked = sorted(rest, key=self.equal_customers, reverse=True)
        buckets = [[], [], [], []]
        for pos, i in enumerate(ranked):
            f = pos / max(1, len(ranked) - 1)
            b = 0 if f <= 0.1 else 1 if f <= 0.3 else 2 if f <= 0.6 else 3
            buckets[b].append(self.site_value(i, mine))
        reps = [(sum(b) / len(b), len(b) / len(ranked)) if b else (0.0, 0.0) for b in buckets]
        # w[k][b]: expected total with k free slots and budget level b, no lots left
        w = [[leftover(b * step, held0 + slots - k) for b in range(levels + 1)] for k in range(slots + 1)]
        for m in range(1, len(rest) + 1):
            stage = [self.table(m, bucket, pq, top, scale) if rivals else self.au["minBid"] for bucket in range(4)]
            nxt = [w[0]]
            for k in range(1, slots + 1):
                row = []
                for b in range(levels + 1):
                    cash = b * step
                    stay = w[k][b]
                    total = 0.0
                    for bucket, (value, weight) in enumerate(reps):
                        if not weight:
                            continue
                        price = stage[bucket]
                        if price <= cash - keep * (held0 + slots - k + 1):
                            buy = value + interp(w[k - 1], cash - price)
                            total += weight * (pw * (buy if buy > stay else stay) + (1 - pw) * stay)
                        else:
                            total += weight * stay
                    row.append(total)
                nxt.append(row)
            w = nxt
        wait = interp(w[slots], budget)
        value = self.site_value(cur, mine)
        best = 0
        lo, hi = 0, int(budget - keep * (held0 + 1))
        while lo <= hi:                                   # largest price that still beats waiting
            mid = (lo + hi) // 2
            if value + interp(w[slots - 1], budget - mid) >= wait:
                best, lo = mid, mid + 1
            else:
                hi = mid - 1
        return best

    def on_auction(self, v):
        a = v.get("auction")
        if not a:
            return None
        self.track(v)
        rid = a["roundId"]
        cur = self.sid.get(a["storeName"])
        if cur is None or a["currentLeader"] == self.name:
            return None
        mine = [i for i, who in self.owner.items() if who == self.name]
        slots = self.au["maxStoresPerTeam"] - len(mine)
        if slots <= 0:
            return None
        unsold = [i for i in self.sname if i not in self.owner]
        lots_left = len(unsold)
        ranked = sorted(unsold, key=self.equal_customers, reverse=True)
        f = ranked.index(cur) / max(1, len(ranked) - 1) if cur in ranked else 1.0
        bucket = 0 if f <= 0.1 else 1 if f <= 0.3 else 2 if f <= 0.6 else 3
        rivals = self.rivals_cash()
        top = rivals[0] if rivals else 0
        if rid not in self.expected:
            self.expected[rid] = self.table(lots_left, bucket, 0.0, self.start_cash, 1.0)
        now = v["nowMs"]
        left = a["endsAtEpochMs"] - now
        if left > self.timers[0] or now - self.last_bid < self.au["bidCooldownMs"]:
            return None
        balance = v["me"]["balance"]
        key = (rid, len(mine))
        if key not in self.ceil_cache:
            self.ceil_cache[key] = self.ceiling(cur, balance, slots, mine, unsold)
        cap = min(self.ceil_cache[key], balance, self.au["maxBid"])
        ask = max(self.au["minBid"], a["currentHighBid"] + 1)
        if cap < ask:
            return None
        if rivals:
            want = self.P["alpha"] * self.table(lots_left, bucket, 1.0, top, self.scale())
            want = max(want, a["currentHighBid"] * 1.12 + 300)
        else:
            want = ask
        if lots_left - 1 < self.P["rush"] * slots:
            want = cap                                    # few chances left: an empty slot costs far more
        self.last_bid = now
        return int(max(ask, min(cap, want)))

    def on_award(self, v):
        shield = int(ceil(self.R)) + 1
        out = []
        for s in v["market"]["stores"]:
            if s["storeId"] not in self.price:
                self.price[s["storeId"]] = shield
                out.append(quote(s["storeId"], shield))
        return out

    # ------------------------------------------------------------------ trading
    def on_response(self, action, status, body):
        if status == 400 and body and action.get("type") == "contract":
            text = str(body.get("error", ""))
            if "duration must not exceed" in text:
                digits = [int(w) for w in text.replace(".", " ").split() if w.isdigit()]
                if digits:
                    self.limit = max(1, digits[-1])

    def setup(self, v):
        stats = v.get("zone-stats")
        if stats:
            for z in stats["zones"]:
                for s in z["stores"]:
                    self.link(s["storeId"], z["zoneName"])
        self.owner = {s["id"]: s["owner"] for s in v["stores"] if s["owner"]}
        self.trading = {z: [i for i in ms if i in self.owner] for z, ms in self.members.items()}
        self.tz = {i: [z for z in self.zones_of[i] if i in self.trading[z]] for i in self.owner}
        self.mine = sorted(i for i, who in self.owner.items() if who == self.name)
        prior = (self.R + self.cmin) / 2
        for i in self.owner:
            self.pest.setdefault(i, prior)
            self.sell.setdefault(i, False)
            self.lastd.setdefault(i, 0.0)
        self.full_map = bool(stats)

    def bases(self, rating):
        """Largest demand (price 0) of every trading store in every zone, as the engine rounds it."""
        out = {}
        for z, ms in self.trading.items():
            total = 0.0
            for j in ms:
                total += rating[j]
            pop = self.pop[z]
            for j in ms:
                customers = jr(pop * rating[j] / total) if total > 0 else pop // len(ms)
                out[j, z] = jr(customers * PER_CUSTOMER)
        return out

    def observe(self, rating):
        """Recover rivals' prices of the last tick from the rating steps everyone can see."""
        prev = self.prev
        r0, base, myq = prev["rating"], prev["base"], prev["myq"]
        r, mine = self.R, set(self.mine)
        info = {}
        for j in self.owner:
            if j in mine:
                continue
            d = rating[j] - r0[j]
            if rating[j] <= LO + 1e-12 or rating[j] >= HI - 1e-12:
                continue                                    # clipped step: keep the last estimate
            if abs(d) < 1e-12:
                self.sell[j], self.lastd[j] = False, 0.0
            elif abs(d - OUT) < 1e-9:
                self.sell[j], self.lastd[j] = False, OUT
            else:
                self.sell[j], self.lastd[j] = True, d
                info[j] = (d - FULL) / SCALE
        pest, sell = self.pest, self.sell
        for _ in range(6):
            qty, tot, val, cnt = {}, {}, {}, {}
            for z, ms in self.trading.items():
                q_sum = v_sum = 0.0
                n = 0
                for j in ms:
                    if j in mine:
                        q = myq.get((j, z), 0)
                        p = prev["price"][j]
                    elif sell[j]:
                        p = pest[j]
                        q = jr(base[j, z] * max(0.0, 1 - p / r))
                    else:
                        continue
                    if q > 0:
                        qty[j, z] = q
                        q_sum += q
                        v_sum += q * p
                        n += 1
                tot[z], val[z], cnt[z] = q_sum, v_sum, n
            moved = 0.0
            for j, target in info.items():
                sold = 0
                for z in self.tz[j]:
                    sold += qty.get((j, z), 0)
                if sold <= 0:
                    pest[j] = max(1.0, pest[j] - 2.0)       # priced out in the model, yet it sells
                    moved += 2.0
                    continue
                wsum = inv = 0.0
                for z in self.tz[j]:
                    q = qty.get((j, z), 0)
                    if q and cnt[z] >= 2 and val[z] > 0:
                        w = q / sold
                        wsum += w
                        inv += w * tot[z] / val[z]
                if inv <= 0:
                    continue
                new = (wsum - target) / inv
                new = 1.0 if new < 1.0 else r - 0.5 if new > r - 0.5 else new
                moved += abs(new - pest[j])
                pest[j] += 0.7 * (new - pest[j])
            if moved < 0.05:
                break

    def unit_cost(self, v):
        """Cheapest list price that still has room, and the overhead of one lost delivery."""
        free = [(p["pricePerUnit"], p["capacityPerTick"] - p["usedCapacity"]) for p in v["suppliers"]]
        free.sort()
        for price, room in free:
            if room >= 20:
                return price
        return free[-1][0] if free else self.cmin

    def evaluate(self, s, rating, base, avail, inflow2, cost, weight, rho, others, fixed, lowest, free):
        """Best price of own store s. `others`: per zone (units, value, sellers) of every other
        store; `fixed`: rivals' steps from zones s is not in; `free`: ignore the stock limit."""
        r = self.R
        zones = self.tz[s]
        shelf = self.shelf[s]
        best, best_p, best_d = None, None, 0
        war = self.P["war"]
        top = int(ceil(r)) - 1
        own = self.mine
        for p in range(max(1, lowest), top + 1):
            frac = 1 - p / r
            if frac <= 0:
                break
            dz = [jr(base[s, z] * frac) for z in zones]
            demand = sum(dz)
            if demand <= 0:
                continue
            sold = demand if free else min(avail, demand)
            if sold <= 0:
                continue
            ratio = sold / demand
            diff = ratio - 0.8
            step = diff * (0.02 if diff >= 0 else 0.05)
            new = dict()
            rival_step = {}
            for k, z in enumerate(zones):
                q = dz[k] * ratio
                o_units, o_value, o_n = others[z]
                if q <= 0 or o_n < 1 or o_units <= 0:
                    continue
                avg = (o_value + q * p) / (o_units + q)
                step += (q / sold) * (avg - p) / avg * SCALE
                for j, qj, sold_j, pj in fixed[z]:
                    rival_step[j] = rival_step.get(j, 0.0) + (qj / sold_j) * (avg - pj) / avg * SCALE
            new[s] = clamp(rating[s] + step)
            for z in zones:
                for j, qj, sold_j, pj in fixed[z]:
                    if j not in new:
                        base_step = self.const[j]
                        new[j] = clamp(rating[j] + war * (base_step + rival_step.get(j, 0.0)))
            value = 0.0
            for o in own:
                customers = 0.0
                for z in self.tz[o]:
                    total = 0.0
                    for j in self.trading[z]:
                        total += new.get(j, rating[j])
                    customers += self.pop[z] * new.get(o, rating[o]) / total
                value += self.harvest(customers, self.shelf[o], cost)
            after = (avail - sold) if not free else 0
            waste = 0 if free else max(0, inflow2 - (shelf - after))
            score = weight * (p - cost) * sold - cost * waste + rho * value
            if best is None or score > best:
                best, best_p, best_d = score, p, demand
        return best_p, best_d

    def on_tick(self, v):
        if v["phase"] != "PLAYING":
            return None
        stores = v["market"]["stores"]
        if not stores:
            return None
        t = v["tick"]
        if self.trading is None or (not self.full_map and v.get("zone-stats")):
            self.setup(v)
        if t >= self.T:
            self.T = t + max(2, self.limit)                          # the round runs past its length
        rating = {s["id"]: s["rating"] for s in v["stores"] if s["id"] in self.owner}
        stock = {s["storeId"]: s["usedShelfSpace"] for s in stores}
        if self.prev is not None and self.prev["tick"] == t - 1:
            myq = {}
            for s in self.mine:
                sold = self.prev["avail"][s] - stock.get(s, 0)
                dz = self.prev["dz"].get(s) or {}
                demand = sum(dz.values())
                for z, d in dz.items():
                    myq[s, z] = d * sold / demand if demand > 0 and sold > 0 else 0
            self.prev["myq"] = myq
            self.observe(rating)
        base = self.bases(rating)
        r = self.R
        cash = v["me"]["balance"]
        contracts = v["contracts"]["contracts"]
        inflow1 = dict.fromkeys(self.mine, 0)      # delivered in the tick about to run
        inflow2 = dict.fromkeys(self.mine, 0)      # delivered in the tick after it
        book = 0.0
        remaining = self.T - t - 1
        dmax = max(0, min(self.limit, self.T - t))
        # A contract refunds 80% of (deliveries left + 1). With one delivery left that is 1.6
        # deliveries of cash for one delivery of goods, so the last delivery is always sold back
        # and replaced one tick earlier by the next contract.
        trim = bool(self.P["trim"]) and self.scarcity >= 1.6 and dmax >= 4
        horizon = t + 3 if trim else t + 2
        last = {s: [] for s in self.mine}
        for c in contracts:
            s = c["storeId"]
            if s not in inflow1:
                continue
            if c["status"] == "ACTIVE":
                inflow1[s] += c["quantityPerTick"]
                if trim and c["endTick"] == t + 1:
                    last[s].append(c)
            if c["endTick"] >= horizon:
                inflow2[s] += c["quantityPerTick"]
                book += c["quantityPerTick"] * c["offeredPrice"] * (c["endTick"] - t - 1)
        actions = []
        for s, rows in last.items():
            units = sum(c["quantityPerTick"] for c in rows)
            if units and stock.get(s, 0) + inflow1[s] - units >= 0.97 * self.plan_flow.get(s, 0):
                inflow1[s] -= units
                for c in rows:
                    actions.append(dict(type="cancel", contractId=c["contractId"]))
                    value = 2 * c["quantityPerTick"] * c["offeredPrice"]
                    cash += value - value * 20 // 100
        list_cost = self.unit_cost(v)
        # model of every other store this tick: units and price per zone
        qty, sold_all = {}, {}
        for j in self.owner:
            if j in self.mine:
                continue
            total = 0
            if self.sell[j]:
                frac = max(0.0, 1 - self.pest[j] / r)
                for z in self.tz[j]:
                    q = jr(base[j, z] * frac)
                    if q > 0:
                        qty[j, z] = q
                        total += q
            sold_all[j] = total
        plan = {}
        avail = {}
        flow_value = 0.0
        for s in self.mine:
            avail[s] = stock.get(s, 0) + min(inflow1[s], self.shelf[s] - stock.get(s, 0))
        # how short the contract book is: profit counts more until supply is prepaid for long
        need_book = sum(self.plan_flow.get(s, 0) for s in self.mine) * list_cost * min(self.limit, max(1, remaining))
        short = max(0.0, 1 - 2 * (cash + book) / need_book) if need_book > 0 else 1.0
        weight = 1 + self.P["psi"] * short
        rho = self.P["kappa"] * max(0, remaining)
        typical = max(self.P["dmin"], min(dmax, 12 if short > 0.3 else self.limit)) if dmax >= 2 else 2
        # one paid tick of every contract brings nothing; when buying is over, a unit is worth
        # what the final score pays for it
        cost = list_cost * typical / max(1, typical - 1) if dmax >= 3 else float(self.cmin)
        my_now = {}           # this tick's own decisions, for the sister store
        for s in sorted(self.mine, key=lambda i: -sum(base[i, z] for z in self.tz[i])):
            others, fixed = {}, {}
            self.const = {}
            for z in self.tz[s]:
                units = value = 0.0
                n = 0
                rows = []
                for j in self.trading[z]:
                    if j == s:
                        continue
                    if j in my_now:
                        q, p = my_now[j]["q"].get(z, 0), my_now[j]["p"]
                        total = my_now[j]["sold"]
                    elif j in self.mine:
                        q = total = 0
                        p = 0
                    else:
                        q, p, total = qty.get((j, z), 0), self.pest[j], sold_all[j]
                    if q > 0:
                        units += q
                        value += q * p
                        n += 1
                        rows.append((j, q, total, p))
                    elif j not in self.mine:
                        rows.append((j, 0, 1, self.pest[j]))
                others[z], fixed[z] = (units, value, n), rows
            mine_zones = set(self.tz[s])
            for z in self.tz[s]:
                for j, q, total, p in fixed[z]:
                    if j in self.const:
                        continue
                    if j in self.mine:
                        self.const[j] = FULL
                        continue
                    if not self.sell[j]:
                        self.const[j] = self.lastd[j]
                        continue
                    step = FULL
                    for z2 in self.tz[j]:
                        if z2 in mine_zones:
                            continue
                        q2 = qty.get((j, z2), 0)
                        if not q2:
                            continue
                        units = value = 0.0
                        n = 0
                        for k in self.trading[z2]:
                            if k in self.mine:
                                continue
                            qk = qty.get((k, z2), 0)
                            if qk:
                                units += qk
                                value += qk * self.pest[k]
                                n += 1
                        if n >= 2 and value > 0:
                            avg = value / units
                            step += (q2 / total) * (avg - p) / avg * SCALE
                    self.const[j] = step
            # rows of non-selling rivals carry no units: drop them from the zone-average loop
            fixed_units = {z: [row for row in rows if row[1] > 0 and row[0] not in self.mine] for z, rows in fixed.items()}
            idle = {z: [row for row in rows if row[1] <= 0] for z, rows in fixed.items()}
            self.idle = idle
            # lowest price the cash can carry
            lowest = max(1, int(ceil(cost * self.P["floor_mult"])))
            if self.P["blitz"]:
                spare = max(0.0, cash - self.P["cushion"] - need_book) / max(1, self.P["burn_ticks"]) / max(1, len(self.mine))
                guess = max(1.0, sum(base[s, z] for z in self.tz[s]) * 0.6)
                lowest = min(lowest, max(1, int(ceil(cost - spare / guess))))
            if dmax < 2 and avail[s] <= 0:
                continue
            want_p, want_d = self.evaluate(s, rating, base, 0, 0, cost, weight, rho, others,
                                           self.with_idle(fixed_units, idle), lowest, True)
            now_p, now_d = (None, 0)
            if avail[s] > 0:
                now_p, now_d = self.evaluate(s, rating, base, avail[s], inflow2[s], cost, weight, rho, others,
                                             self.with_idle(fixed_units, idle), lowest, False)
            shield = int(ceil(r)) + 1
            p = now_p if now_p is not None else shield
            if self.price.get(s) != p:
                self.price[s] = p
                actions.append(quote(s, p))
            frac = max(0.0, 1 - p / r)
            dz = {z: jr(base[s, z] * frac) for z in self.tz[s]}
            demand = sum(dz.values())
            sold = min(avail[s], demand)
            my_now[s] = dict(p=p, sold=sold, q={z: (d * sold / demand if demand else 0) for z, d in dz.items()})
            plan[s] = dict(dz=dz, sold=sold, want=want_d or 0, after=avail[s] - sold)
            self.plan_flow[s] = want_d or 0
        # supply for the tick after next
        actions += self.supply(v, t, cash, plan, inflow2, contracts, dmax)
        if self.P.get("debug") is not None:
            self.P["debug"].append((t, dict(self.pest), dict(self.sell), dict(self.price), weight, cost,
                                    dict(cash=cash, book=round(book), need=round(need_book), rho=rho, plan={s: (plan[s]["want"], plan[s]["sold"], plan[s]["after"], inflow1[s], inflow2[s]) for s in plan},
                                         orders=[(a["quantityPerTick"], a["durationTicks"], a["offeredPrice"]) if a["type"] == "contract" else a["type"] for a in actions if a["type"] != "price"])))
        self.prev = dict(tick=t, rating=rating, base=base, price=dict(self.price),
                         avail=avail, dz={s: plan[s]["dz"] for s in plan}, myq={})
        return actions

    def with_idle(self, units, idle):
        return {z: units[z] + idle[z] for z in units}

    def supply(self, v, t, cash, plan, inflow2, contracts, dmax):
        """Orders for the tick after next: one common length sized on the whole gap and the cash."""
        out = []
        suppliers = sorted(v["suppliers"], key=lambda p: (p["pricePerUnit"], p["id"]))
        room = {p["id"]: p["capacityPerTick"] - p["usedCapacity"] for p in suppliers}
        # A waiting contract keeps its full refund but loses a delivery every tick. Short ones are
        # cheap to take back; long ones wait a little, because cancelling costs 20% of everything.
        for c in contracts:
            if c["status"] != "QUEUED":
                continue
            d, q, s = c["durationTicks"], c["quantityPerTick"], c["storeId"]
            age = t - (c["endTick"] - d)
            counted = s in inflow2 and c["endTick"] >= t + 2
            fits = room.get(c["supplierId"], 0) >= q
            if age >= max(2, int(0.25 * d)) or c["endTick"] - t <= 2 or (age >= 1 and not fits and d <= 6):
                out.append(dict(type="cancel", contractId=c["contractId"]))
                cash += int(0.8 * q * c["offeredPrice"] * d)
                if counted:
                    inflow2[s] -= q
            elif fits:
                room[c["supplierId"]] -= q
            elif counted and age >= 1:
                inflow2[s] -= q                           # do not count on it yet
        if dmax < 3:
            return out
        gaps = []
        for s, row in plan.items():
            flow = row["want"]
            if flow <= 0:
                continue
            spare = max(2, int(self.P["buffer"] * flow))
            gap = flow + spare - row["after"] - inflow2[s]
            gap = min(gap, self.shelf[s] - row["after"] - inflow2[s])
            if gap >= max(2, int(0.04 * flow)):
                gaps.append((s, int(gap)))
            elif row["after"] + inflow2[s] > self.shelf[s]:
                over = row["after"] + inflow2[s] - self.shelf[s]
                live = sorted((c for c in contracts if c["storeId"] == s and c["status"] == "ACTIVE"),
                              key=lambda c: (c["endTick"], c["quantityPerTick"]))
                for c in live:
                    if over <= 0:
                        break
                    out.append(dict(type="cancel", contractId=c["contractId"]))
                    over -= c["quantityPerTick"]
        if not gaps:
            return out
        dmin = min(self.P["dmin"], dmax)
        scarce = self.scarcity < 1.6
        chunk = 60 if scarce else 10 ** 9
        if t == 0 and len(suppliers) >= 3:
            # every team orders now and the cheapest supplier is the crowded one
            suppliers = suppliers[1:] + suppliers[:1]
        picks = []
        for s, gap in gaps:
            left = gap
            for p in suppliers:
                if left <= 0:
                    break
                space = room[p["id"]]
                take = min(left, space)
                if t == 0:
                    take = min(take, (gap + 1) // 2)       # two suppliers, so one full queue is not fatal
                if take < min(left, 5):
                    continue
                thin = space < 3 * take
                offer = p["pricePerUnit"] + (2 if scarce and (thin or t == 0) else 1 if (thin or t == 0) else 0)
                room[p["id"]] -= take
                left -= take
                while take > 0:
                    part = take if take <= chunk * 1.5 else chunk
                    picks.append((s, p["id"], part, offer))
                    take -= part
        if not picks:
            return out
        tick_cost = sum(q * offer for _, _, q, offer in picks)
        budget = cash * self.P["cash_share"]
        d = min(dmax, int(budget // tick_cost))
        if t == 0:
            d = min(d, max(dmin, 6))
        cut = 1.0
        if d < dmin:
            d = dmin
            cut = budget / (tick_cost * d)
        if d < 3:
            return out
        for s, pid, q, offer in picks:
            q = int(q * cut)
            if q > 0:
                out.append(order(s, pid, q, d, offer))
        return out
