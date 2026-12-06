"""Shared parts of the replicas of the 6 Dec practice winners (Diana, Andrei, Ioan seats); see the
"Winners" section of docs/RIVALS-PRACTICE.md for the evidence.

Two selling styles are reused from the game-15 replicas:
- `Ramp` (Diana, Ioan): the game-15 Diana `Tracker` (clearing price over a floor, contracts sized to demand,
  cancel one tick before the end) with the floor re-measured on the four Sunday maps: about 0.67 x the
  one-store profit optimum (R + cheapest) / 2 (27 on R = 62, cheapest 18) for the first ~36% of the game,
  then a straight climb to that optimum (40) at 98% of the game. No jump when the rating reaches 5.
- `Revenue` (Andrei): the game-15 Andrei selling (g15_common.Replica): half the reservation price, +1 at 22%,
  42% and 62% of the game, then +1 every ~4.5% of the game from 70% on (32 -> 42 on game 13).

Every rule is scaled to the map (reservation price R = 3 x mean list price, cheapest list price, start cash,
lot count, game length).
"""
from math import floor

from .g15_common import half_up
from .rival_andrei1 import Policy as Escalator
from .rival_andrei2 import Policy as LateFixed
from .rival_diana1 import Tracker


class Ramp(Tracker):
    low_share = .67          # floor as a share of the one-store optimum
    top_share = 1.           # end price as a share of the one-store optimum (Ioan 2: flat, low = top)
    ramp_start = .36         # share of the game spent at the floor
    ramp_end = .98           # the floor reaches the optimum here
    prefer_room = False      # Ioan 1: the supplier with most free room, whatever its list price
    timers = (1100, 800, 500, 250)
    start_balance = 100000

    def reset(self, v):
        super().reset(v)
        a = v.get("auctionSettings") or {}
        self.start_balance = a.get("startingBalance") or v["me"]["balance"] or 100000
        self.top = half_up(self.top_share * (self.R + self.cheapest) / 2)
        self.low = half_up(self.low_share * (self.R + self.cheapest) / 2)
        self.lot_timer = {}

    def floor_price(self, tick, rating):
        start, end = self.ramp_start * self.T, self.ramp_end * self.T
        if tick <= start or self.top <= self.low:
            return self.low
        return min(self.top, self.low + int((tick - start) * (self.top - self.low) / max(1., end - start)))

    def supplier_for(self, qty, used, tick):
        if not self.prefer_room:
            return super().supplier_for(qty, used, tick)
        best, room = None, 0
        for p in self.suppliers:
            free = p["capacityPerTick"] - (p.get("usedCapacity") or 0) - used.get(p["id"], 0)
            if self.avoid.get(p["id"], -1) < tick and free > room:
                best, room = p, free
        return best, min(room, qty)

    # ---- auction helpers -------------------------------------------------------------------
    def store_customers(self, name):
        zones = self.zones_of.get(name, ())
        return sum(self.pop.get(z, 600) / max(1, len(self.members.get(z, ())) or 4) for z in zones)

    def big(self, name):
        return len(self.zones_of.get(name, ())) > 1 and self.store_customers(name) >= self.big_min

    def my_stores(self, v):
        return [s["name"] for s in v["stores"] if s.get("owner") == self.name]

    def on_auction(self, v):
        self.view = v
        return super().on_auction(v)

    def at_my_time(self, rid, remaining):
        """One bid per lot, at a moment drawn once per lot from `timers`."""
        if rid not in self.lot_timer:
            self.lot_timer[rid] = self.rng.choice(self.timers)
        return remaining == self.lot_timer[rid] and self.once(rid, "bid")


class Diana(Ramp):
    """Auction (games 13, 17, 20): one bid per lot, 0.15-1.3 s before the close, never a raise.
    Wants one big two-zone lot and one single-zone lot. On a big lot (two zones, 220+ customers) from
    `big_from` of the auction on, it bids its whole budget minus what it already spent: the budget is
    85-93.5% of the start cash before mid-auction, 74-84% after. Before that, on single lots of 85+
    customers it bids small: 400-950 in the first fifth of the auction, 3-14% of the start cash after.
    With the big lot won, singles get the rest of the budget (3-7.5% of the start cash)."""
    big_min = 220
    big_from = 0.
    early_budget = (.85, .935)
    late_budget = (.74, .84)
    old_single_snipe = False   # game 12 Diana 1 and 3: nothing before 55% of the lots, then half the cash or
                               # 1.38 x the high on a single lot, then a cheap second single

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        if not self.at_my_time(rid, remaining):
            return None
        name = self.view["auction"]["storeName"]
        mine = self.my_stores(self.view)
        spent = self.start_balance - cash
        have_big = any(self.big(s) for s in mine)
        start = self.start_balance
        if self.old_single_snipe:
            if not mine and progress >= .55 and not multi and cust >= 85:
                return min(.8 * cash, max(self.rng.uniform(.49, .50) * start, 1.38 * high))
            if mine and not multi and cust >= 85:
                return min(cash * .5, self.rng.uniform(.015, .075) * start)
            return None
        if self.big(name) and not have_big and progress >= self.big_from:
            span = self.early_budget if progress < .55 else self.late_budget
            amount = self.rng.uniform(*span) * start - spent
            return amount if amount > high else None
        if multi or cust < 85 or (mine and not have_big):
            return None
        if have_big:
            amount = min(.9 * cash, self.rng.uniform(.03, .075) * start)
        elif progress < .2:
            amount = self.rng.uniform(400, 950) * start / 100000
        else:
            amount = self.rng.uniform(.03, .14) * start
        return amount if amount > high else None


class Ioan(Ramp):
    """Auction (games 7, 12): nothing before `start_from` of the auction, then one bid per lot 0.25-0.42 s
    before the close: 45-60% of its cash on two-zone lots of 200+ customers, 5-17% on single lots of 90+."""
    timers = (420, 400, 340, 250)
    big_min = 200
    start_from = .2

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        if progress < self.start_from or not self.at_my_time(rid, remaining):
            return None
        name = self.view["auction"]["storeName"]
        late = progress > .9 and owned < 2
        if self.big(name):
            amount = self.rng.uniform(.45, .60) * cash
        elif cust >= 90 and (owned or progress > .6):
            amount = self.rng.uniform(.05, .17) * cash * (2 if late else 1)
        else:
            return None
        return amount if amount > high else None


class ShelfCap:
    """Andrei contracts: never order more than the shelf can hold."""
    shelf = {}

    def wanted(self, tick, memo, demand, next_supply, next_stock, cover):
        # Recorded Andrei shelves rarely held more than a tick or two of sales; the game-15 rule (a quarter of the
        # excess a tick) over-filled the shelf on the game-12 map with 50-tick contracts, so excess is cut at once.
        # Stock and the next tick's arrivals must fit on the shelf (deliveries beyond it are lost).
        shelf = self.shelf.get(memo["id"], 10 ** 9)
        target = max(0., min(self.buffer * demand, shelf - demand * (1 + self.margin) - 1))
        gap = target - next_stock
        return demand * (1 + self.margin) - next_supply + (gap / 4 if gap > 0 else gap)

    def on_tick(self, v):
        self.shelf = {r["storeId"]: r.get("shelfCapacity") or 10 ** 9
                      for r in ((v.get("market") or {}).get("stores") or ())}
        return (yield from super().on_tick(v))


class Andrei(ShelfCap, Escalator):
    """Andrei escalator (game 12 seats 70/30/20%, game 13): opens with 1-5% of its value within 0.2 s of a lot
    opening, then answers every rival bid on the next snapshot with 1.3-1.67 x the high (1.5 exactly for the
    first raise on two-zone lots, + one opening step on single lots) until a private cap: 72-90% of cash on
    7 lots in 10, 30-45% on the others; on single lots 6-35%. Every lot, from the first."""
    tip = 0
    tight_tip = 1
    buffer = 1.0
    two_cap = ((.72, .90), (.30, .45), .7)
    one_cap = (.06, .35)

    def bid(self, a, memo, high, balance, owned, left_ms):
        multi = len(a.get("zoneNames") or ()) > 1 or len(self.zones_of.get(a.get("storeName"), ())) > 1
        if "cap" not in memo:
            if multi:
                hi, lo, p = self.two_cap
                share = self.rng.uniform(*(hi if self.rng.random() < p else lo))
            else:
                share = self.rng.uniform(*self.one_cap)
            memo["cap"] = int(share * balance)
            memo["step"] = max(1, int(self.rng.uniform(.01, .05) * memo["cap"]))
            memo["raises"] = 0
        cap = memo["cap"]
        if not high:
            return memo["step"]
        if memo["raises"] == 0 and multi:
            amount = half_up(1.5 * high)
        elif multi:
            amount = half_up(high * self.rng.uniform(1.3, 1.67))
        else:
            amount = max(high + memo["step"], half_up(high * 1.07))
        memo["raises"] += 1
        amount = min(amount, cap)
        return amount if amount > high else None

    def base_price(self):
        base = max(1, half_up(.5 * self.reservation))
        frac = self.tick / max(1, self.ticks)
        steps = sum(frac >= x for x in (.22, .42, .62))
        if frac >= .7:
            steps += 1 + int((frac - .7) / .045)
        return base + steps

    def quote_for(self, tick, clearing, memo):
        self.tick = tick
        if tick < 2:
            return half_up(1.147 * self.reservation)
        return self.base_price()


class AndreiLate(ShelfCap, LateFixed):
    """Andrei 5% (game 12): no bid before 0.34 s from a lot's close; the first outpost is a fixed bid of cash minus
    a 37.5% reserve (62,513) on any two-zone lot whose high is still below it, the second a fixed bid of cash minus
    an 8.3% reserve (29,232) on a single lot of a median or better customer base. Sells like the escalator seats."""
    timers = (340,)
    first_reserve, second_reserve = .37487, .08255

    def bid(self, a, memo, high, balance, owned, left_ms):
        if "done" in memo or not 0 < left_ms <= 340:
            return None
        memo["done"] = True
        two_zone = len(a.get("zoneNames") or ()) >= 2
        if not owned:
            amount = int(balance - self.first_reserve * self.start_balance) if two_zone else None
        elif not two_zone and self.customers(a.get("storeName")) >= self.median_share():
            amount = int(balance - self.second_reserve * self.start_balance)
        else:
            amount = None
        return amount if amount and amount > high else None

    base_price = Andrei.base_price
    quote_for = Andrei.quote_for
