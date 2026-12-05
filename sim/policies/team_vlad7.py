"""Team vlad7 (patient picker): holds out for the best outposts, for 20 teams, 40 outposts, ~500 ticks.

Auction: passes every lot below the best still to come until late (the tail always sells, often cheap),
keeps cash for a second top lot, one sealed last-instant bid that moves earlier after a late reply.
Trading: profit-maximising prices, short contracts while cash is tight, overflow-safe orders, watchdog."""
import math

from .common import order, quote, rounded


# Survives from one game to the next while the bot process keeps running (the live runner creates a
# fresh Policy per game in the same process). Nothing is read or written outside memory.
MEMORY = {}


def high_ok(a, amount):
    return amount > a["currentHighBid"] and amount >= 1


class Policy:
    tick_zero = True
    shield_at_award = True
    timers = (4000, 2400, 1300, 1000, 750, 550, 400, 300, 160)

    def __init__(self, ticks=500):
        self.T = ticks
        # trained knobs
        self.reserve_one = 7421      # cash kept back per outpost for the first contracts
        self.share_first = 0.631       # share of spendable cash the first outpost may take
        self.late_ms = 2600           # do not bid before this many ms are left (unless forced)
        self.premium0 = 0.0           # offer above list price for queue priority
        self.target_dur = 43          # contract length: (d-1)/d deliveries vs capital tied up
        self.rating_w = 1.0          # weight on rating money value in the price search
        self.carry_frac = 0.9
        self.final_jump = 0.6         # share of the gap to the ceiling bid in the last timer
        self.q_lo, self.q_hi = 0.5, 2.865
        self.skip_q = 1.0             # pass lots worth less than this fraction of the reference lot
        self.skip_frac = 0.449          # skip threshold fades linearly once fewer than this share of lots remain
        self.ref_k = 2.125              # reference = the (ref_k * need)-th best lot still to come
        self.snipe = True             # bid only once, in the last timer, at the full ceiling
        self.n_sup = 6                # suppliers an order may be split across
        self.open_min = 6             # cash-short: shorten contracts down to this many ticks (0 = off)
        self.sell_bonus = 0.0         # extra value per unit sold in the price search (volume push)
        self.sell_fade = 0            # bonus fades to zero over this many ticks (0 = constant)
        self.bait_frac = 0.0          # early bid on passed lots, as a share of a first-lot ceiling
        self.bait_q = 0.8             # only bait lots at least this good relative to the reference
        self.bait_ms = 4500           # bait only while more than this many ms remain
        self._bonus = 0.0
        self.snipe_ms = 160           # send the sealed bid this long before the deadline...
        self.snipe_step = 200         # ...and move earlier by this much after each late (expired) bid
        self._sent = {}
        self.learn = True             # carry the learned bid-latency margin to the next game
        self.rating_h = 80            # ticks over which a rating gain is assumed to pay

    # ------------------------------------------------------------------ lobby
    def reset(self, v):
        self.me = v["me"]["teamName"]
        self.au = v["auctionSettings"]
        self.slots = self.au.get("maxStoresPerTeam", 2)
        self.pop = {z["name"]: z["population"] for z in v["zones"]}
        self.zid_name = {z["id"]: z["name"] for z in v["zones"]}
        self.sid = {s["name"]: s["id"] for s in v["storeDetails"]}
        self.sname = {s["id"]: s["name"] for s in v["storeDetails"]}
        self.cap = {s["id"]: s["shelfCapacity"] for s in v["storeDetails"]}
        self.zones_of = {}          # store id -> tuple of zone names
        data = (v.get("map") or {}).get("data")
        if data:
            for s in data.get("stores", []):
                if s["name"] in self.sid:
                    self.zones_of[self.sid[s["name"]]] = tuple(s.get("zones") or ())
        self.teams = max(2, len(v.get("teamDisplayNames") or v.get("lobbyTeams") or []) or 20)
        sups = v["suppliers"]
        self.wholesale = sum(p["pricePerUnit"] for p in sups) / max(1, len(sups))
        self.min_list = min((p["pricePerUnit"] for p in sups), default=18)
        self.R = 3.0 * self.wholesale
        self.limit = max(1, min(self.T, math.floor(self.T * 0.1)))
        self.seen_lots = set()
        self.won = 0
        self.prem = {}
        self.priced = {}
        self.prev = {}              # store id -> (rating, inv, active_q, price, pools)
        self.avg = {}               # store id -> inferred units-weighted local average price
        self.learned = False
        if self.learn and MEMORY.get("snipe_ms"):
            self.snipe_ms = max(self.snipe_ms, int(MEMORY["snipe_ms"]))

    # ------------------------------------------------------------------ auction helpers
    def members(self, zone):
        out = [sid for sid, zs in self.zones_of.items() if zone in zs]
        return out

    def lot_value(self, zones, shelf):
        """Expected per-tick profit of an outpost serving `zones` with this shelf."""
        if not zones:
            return 1.0
        own_p = min(1.0, self.teams * self.slots / max(1, len(self.cap)))
        pool = 0.0
        for z in zones:
            known = len(self.members(z))
            n_other = (known - 1) if known > 1 else 3  # unknown map: typical 4 outposts per zone
            pool += self.pop.get(z, 300) / (1 + own_p * n_other) * 1.5
        c = self.min_list * 1.12 + self.premium0
        p = (self.R + c) / 2
        units = min(shelf, pool * max(0.0, 1 - p / self.R))
        return max(1.0, (p - c) * units)

    def on_auction(self, v):
        a = v["auction"]
        if a is None:
            return None
        rid = a["roundId"]
        sid = self.sid.get(a["storeName"])
        if sid is not None and a.get("zoneNames"):
            self.zones_of.setdefault(sid, tuple(a["zoneNames"]))
        self.seen_lots.add(a["storeName"])
        owned = sum(1 for s in v["stores"] if s["owner"] == self.me)
        need = self.slots - owned
        if need <= 0 or a["currentLeader"] == self.me:
            return None
        bal = v["me"]["balance"]
        spendable = bal - self.reserve_one * need
        if spendable <= 0:
            return None
        # relative quality of this lot vs the typical lot still to come
        val = self.lot_value(tuple(a.get("zoneNames") or ()), a["shelfCapacity"])
        left = [s for s in v["stores"] if s["owner"] is None and s["name"] not in self.seen_lots]
        typical = [self.lot_value(self.zones_of.get(s["id"], ()), self.cap[s["id"]]) for s in left]
        typical.sort(reverse=True)
        ref = typical[min(len(typical) - 1, int(need * self.ref_k))] if typical else val
        raw_q = val / max(1.0, ref)
        quality = max(self.q_lo, min(self.q_hi, raw_q))
        share = self.share_first if need > 1 else 1.0
        ceiling = spendable * share * quality
        # running out of lots: be willing to pay everything spendable
        rivals_hungry = self.teams * self.slots - sum(1 for s in v["stores"] if s["owner"])
        scarce = len(left) <= need + 1 or len(left) < rivals_hungry * 0.35
        if scarce:
            ceiling = max(ceiling, spendable * (0.95 if need == 1 else 0.6))
        else:
            fade = min(1.0, len(left) / max(1.0, self.skip_frac * len(self.cap))) if self.skip_frac else 1.0
            if raw_q < self.skip_q * fade:
                # bait: an early, modest bid makes rivals pay more for a lot we can live with
                left_ms = a["endsAtEpochMs"] - v["nowMs"]
                bait = int(self.bait_frac * spendable * self.share_first)
                if self.bait_frac and raw_q >= self.bait_q and left_ms > self.bait_ms and high_ok(a, bait):
                    return bait
                return None
        ceiling = int(min(ceiling, spendable, self.au.get("maxBid", 10**6)))
        high = a["currentHighBid"]
        if ceiling <= high:
            return None
        left_ms = a["endsAtEpochMs"] - v["nowMs"]
        if self.snipe:
            if left_ms > self.snipe_ms + 50:
                return None
            self._sent[rid] = left_ms
            return int(ceiling)   # rivals cannot answer: one sealed-style bid at our full value
        if left_ms > self.late_ms and high > 0:
            return None
        inc = max(37, int(high * 0.06))
        if left_ms < 400:
            inc = max(inc, int((ceiling - high) * self.final_jump))   # last word: jump towards the ceiling
        bid = min(ceiling, max(high + inc, self.au.get("minBid", 1), int(ceiling * 0.25)))
        return int(bid) if bid > high else None

    def remember(self):
        """Keep the bid-latency margin for the next game (called once, at the first trading tick)."""
        if self.learn and not self.learned:
            self.learned = True
            MEMORY["snipe_ms"] = max(MEMORY.get("snipe_ms", 0), self.snipe_ms)

    def on_bid_result(self, rid, amount, status):
        # a 409 on a sealed bid means it reached the server after the deadline (latency or clock skew)
        if status == 409 and rid in self._sent:
            self.snipe_ms = min(2400, max(self.snipe_ms, self._sent.pop(rid)) + self.snipe_step)

    def on_award(self, v):
        # no stock yet: price at the reservation price so nobody is "willing" -> no stockout penalty
        return [quote(s["id"], int(math.ceil(self.R)) + 1) for s in v["stores"] if s["owner"] == self.me]

    # ------------------------------------------------------------------ trading helpers
    def pools(self, v, sid, zs_stats):
        """[(pool)] per zone the outpost serves, from current ratings."""
        out = []
        if zs_stats:
            for z in zs_stats:
                ids = [s["storeId"] for s in z["stores"]]
                if sid not in ids:
                    continue
                owned = [s for s in z["stores"] if s["ownerTeam"]]
                tot = sum(s["rating"] for s in owned)
                mine = next(s["rating"] for s in z["stores"] if s["storeId"] == sid)
                cust = rounded(z["population"] * mine / tot) if tot > 0 else z["population"] // max(1, len(owned))
                out.append(rounded(cust * 1.5))
            if out:
                return out
        ratings = {s["id"]: s["rating"] for s in v["stores"]}
        owners = {s["id"]: s["owner"] for s in v["stores"]}
        for zn in self.zones_of.get(sid, ()):
            mem = [m for m in self.members(zn) if owners.get(m)] or [sid]
            if sid not in mem:
                mem.append(sid)
            tot = sum(ratings.get(m, 3.0) for m in mem)
            cust = rounded(self.pop.get(zn, 300) * ratings.get(sid, 3.0) / tot)
            out.append(rounded(cust * 1.5))
        return out or [150]

    def competitive(self, sid, v):
        owners = {s["id"]: s["owner"] for s in v["stores"]}
        return any(m != sid and owners.get(m) for zn in self.zones_of.get(sid, ()) for m in self.members(zn))

    def willing(self, pools, p):
        f = max(0.0, 1 - p / self.R)
        return [min(b, int(b * f + 0.5)) for b in pools]

    def best_price(self, pools, stock, carry, rating_val, share, avg=None):
        top = int(math.ceil(self.R)) + 1
        best, best_v = top, -1e18
        for p in range(max(1, int(self.min_list)), top + 1):
            dem = self.willing(pools, p)
            w = sum(dem)
            sold = min(stock, w)
            v = p * sold + carry * (stock - sold) + self._bonus * sold
            if rating_val and w:
                f = sold / w
                fd = (f - 0.8) * (0.02 if f >= 0.8 else 0.05)
                pd = 0.05 * (avg - p) / avg if (avg and sold) else 0.0
                v += (fd + pd) * rating_val
            if v > best_v:
                best, best_v = p, v
        return best

    def pipeline(self, live, sid, t, H, sups):
        out = [0.0] * H
        for c in live:
            if c["storeId"] != sid:
                continue
            if c["status"] == "ACTIVE":
                first, w = 1, 1.0
            else:
                s = sups.get(c["supplierId"])
                room = s["capacityPerTick"] - s["usedCapacity"] if s else 0
                first, w = 2, (1.0 if room >= c["quantityPerTick"] else 0.4)
            for k in range(first, min(H, c["endTick"] - t) + 1):
                out[k - 1] += c["quantityPerTick"] * w
        return out

    @staticmethod
    def sim_stock(cap, inv, deliv, dem):
        stock, sold, ovf = float(inv), 0.0, 0.0
        for d, w in zip(deliv, dem):
            space = cap - stock
            if d > space:
                ovf += d - max(0.0, space)
                stock = float(cap)
            else:
                stock += d
            s = min(stock, w)
            stock -= s
            sold += s
        return sold, stock, ovf

    def plan_qty(self, cap, inv, base, base_full, demand, price, offer, dur, remaining, end_value):
        H = len(base)
        useful = min(dur, remaining)
        dem_low = [d * 0.9 for d in demand]
        avg = sum(demand) / max(1, H)

        def value(q):
            deliv = [base[k] + (q if 2 <= k + 1 <= useful else 0) for k in range(H)]
            sold, end, _ = self.sim_stock(cap, inv, deliv, demand)
            if q:
                full = [base_full[k] + (q if 2 <= k + 1 <= useful else 0) for k in range(H)]
                if self.sim_stock(cap, inv, full, dem_low)[2] > 0.02 * q * max(1, useful - 1):
                    return -1e18
            keep = min(end, 2 * avg)
            tail = max(0, dur - remaining) * q * offer * 0.8
            return sold * price + keep * end_value + (end - keep) * end_value * 0.3 - q * dur * offer + tail

        best_q, best_v = 0, value(0)
        for f in (0.03, 0.06, 0.1, 0.15, 0.2, 0.3, 0.4, 0.55, 0.75, 1.0):
            q = int(cap * f)
            val = value(q)
            if val > best_v:
                best_q, best_v = q, val
        step = max(1, int(cap * 0.03))
        for q in range(max(0, best_q - 3 * step), min(cap, best_q + 3 * step) + 1, max(1, step // 3)):
            val = value(q)
            if val > best_v:
                best_q, best_v = q, val
        return best_q

    # ------------------------------------------------------------------ trading
    def on_tick(self, v):
        if v["phase"] != "PLAYING":
            return []
        self.remember()
        t = v["tick"]
        remaining = self.T - t
        self._bonus = self.sell_bonus * (max(0.0, 1 - t / self.sell_fade) if self.sell_fade else 1.0)
        acts = []
        bal = v["me"]["balance"] - 300
        sups = {p["id"]: p for p in v["suppliers"]}
        cons = v["contracts"]["contracts"]
        live = []
        # queue watchdog + premium learning
        for c in cons:
            if c["status"] == "QUEUED":
                age = t - (c["endTick"] - c["durationTicks"])
                s = sups.get(c["supplierId"])
                room = s["capacityPerTick"] - s["usedCapacity"] if s else 0
                if age >= 1:
                    self.prem[c["supplierId"]] = min(15.0, self.prem.get(c["supplierId"], 0.0) + 1.0)
                    if room < c["quantityPerTick"] or c["endTick"] - t <= 2:
                        acts.append(dict(type="cancel", contractId=c["contractId"]))
                        continue
            live.append(c)
        for k in list(self.prem):
            self.prem[k] *= 0.93
        zs = (v.get("zone-stats") or {}).get("zones")
        if zs:
            for z in zs:
                for s in z["stores"]:
                    zs_names = self.zones_of.setdefault(s["storeId"], ())
                    if z["zoneName"] not in zs_names:
                        self.zones_of[s["storeId"]] = zs_names + (z["zoneName"],)
        ratings = {s["id"]: s["rating"] for s in v["stores"]}
        dur = max(2, min(self.limit, self.target_dur, remaining))
        mstores = v["market"]["stores"]
        for si, m in enumerate(mstores):
            stores_left = len(mstores) - si
            sid = m["storeId"]
            cap = m["shelfCapacity"]
            inv = sum(i["quantity"] for i in m.get("inventory") or [])
            active_q = sum(c["quantityPerTick"] for c in live if c["storeId"] == sid and c["status"] == "ACTIVE")
            stock = inv + min(active_q, max(0, cap - inv))
            pools = self.pools(v, sid, zs)
            total_pool = sum(pools)
            r_now = ratings.get(sid, 3.0)
            pr = self.prev.get(sid)
            if pr:
                r0, inv0, aq0, p0, pools0 = pr
                sold = inv0 + min(aq0, max(0, cap - inv0)) - inv
                w0 = sum(self.willing(pools0, p0)) if p0 else 0
                if sold > 0 and w0 > 0 and p0 and 0.5 < r_now < 5.0 and len(pools0) and self.competitive(sid, v):
                    f = sold / w0
                    fd = (f - 0.8) * (0.02 if f >= 0.8 else 0.05)
                    x = (r_now - r0 - fd) / 0.05
                    if x < 0.9:
                        est = max(1.0, min(self.R * 1.2, p0 / (1 - x)))
                        old = self.avg.get(sid)
                        self.avg[sid] = est if old is None else 0.6 * old + 0.4 * est
            # cheapest supplier with room, including learned premium
            ranked = sorted(sups.values(), key=lambda p: (p["pricePerUnit"] + self.prem.get(p["id"], 0.0), p["id"]))
            offer0 = ranked[0]["pricePerUnit"] + self.premium0 + self.prem.get(ranked[0]["id"], 0.0)
            ucost = offer0 * dur / max(1, dur - 1)
            if remaining <= 1:
                carry = float(self.min_list)
            else:
                blend = min(1.0, (remaining - 1) / 6.0)
                carry = self.min_list + max(0.0, ucost * self.carry_frac - self.min_list) * blend
            ref = (self.R + ucost) / 2
            margin = max(0.0, ref - ucost) * min(cap, sum(self.willing(pools, ref)))
            r = ratings.get(sid, 3.0)
            share_proxy = min(0.9, r / (r + 3.0 * 2))
            rating_val = self.rating_w * margin * (1 - share_proxy) / max(0.5, r) * min(self.rating_h, remaining)
            avg = self.avg.get(sid)
            price = self.best_price(pools, stock, carry, rating_val, share_proxy, avg)
            plan_price = max(self.best_price(pools, 10**7, ucost, rating_val, share_proxy, avg), int(ucost) + 1)
            self.prev[sid] = (r_now, inv, active_q, price, pools)
            if self.priced.get(sid) != price:
                acts.append(quote(sid, int(price)))
                self.priced[sid] = price
            if remaining < 3:
                continue
            dur_s = dur
            if self.open_min:
                rate = float(sum(self.willing(pools, plan_price)))
                if rate > 0:
                    dcash = int((bal / stores_left) // max(1.0, rate * offer0))
                    dur_s = max(min(self.open_min, dur), min(dur, dcash))
            H = min(remaining, dur_s + 1)
            demand = [float(sum(self.willing(pools, plan_price)))] * H
            base = self.pipeline(live, sid, t, H, sups)
            full = [x for x in base]
            for c in live:
                if c["storeId"] == sid and c["status"] == "QUEUED":
                    for k in range(2, min(H, c["endTick"] - t) + 1):
                        full[k - 1] += c["quantityPerTick"] * 0.6
            end_value = float(self.min_list) if remaining <= H else ucost * self.carry_frac
            q = self.plan_qty(cap, inv, base, full, demand, plan_price, offer0, dur_s, remaining, end_value)
            if q <= 0 or total_pool <= 0:
                continue
            left = q
            for p in ranked[:self.n_sup]:
                room = p["capacityPerTick"] - p["usedCapacity"]
                take = min(left, max(0, room), p["capacityPerTick"])
                if take <= 0:
                    continue
                offer = int(math.ceil(p["pricePerUnit"] + self.premium0 + self.prem.get(p["id"], 0.0)))
                cost = take * offer * dur_s
                if cost > bal:
                    take = int(bal // max(1, offer * dur_s))
                    cost = take * offer * dur_s
                if take <= 0:
                    break
                acts.append(order(sid, p["id"], int(take), int(dur_s), offer))
                bal -= cost
                left -= take
                if left <= 0:
                    break
        return acts

    def on_response(self, action, status, body):
        if status == 400 and action.get("type") == "contract" and "duration" in str(body).lower():
            self.limit = max(2, min(self.limit, action["durationTicks"] - 1))
