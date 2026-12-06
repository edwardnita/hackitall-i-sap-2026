"""Harder variants of the decoded 6 Dec practice families, for the `practice_hard` field mix.

Rival teams have probably kept stronger versions of the bots they showed. Each class here is the replica of one
family (docs/RIVALS-PRACTICE.md, "Winners" and "Field") with its parameters drawn once per match and seat, biased
stronger, so our bot is tested against a spread of better versions rather than tuned to one recording:

- bid caps and fixed bids x 1.0-1.4 (`k`), never above 95% of the cash, used only when the lot is contested:
  a fixed bid that already tops the standing bid by 10% stays as recorded (the auction is pay-your-bid, so paying
  more for a lot the bot already wins only costs it);
- snipes 0.05-0.4 s before close (0.05-0.24 s, after the last snapshot, for the unseen snipers);
- ladders and escalators stop at the lot's value (a price per expected customer, capped by cash), not a fixed
  number, and escalators finish with one unseen bid;
- each replica keeps its own selling. Selling closer to the optimum with a clearing price and 50-tick renewals
  (`BetterSelling`, `OptimumRamp`) lost in the practice replays (pi -13% with the auction nearly unchanged), so it
  is only kept where a replay showed a gain;
- a cheap second outpost: a small late bid on a decent single-zone lot.

Each family has a thin registered wrapper `sim/policies/rival_h_<family>.py`. The draws come from the `seed`
the field passes per case and seat, and the seat name, so a case replays exactly.
"""
from math import ceil
import random

from .g15_common import half_up
from .p_common_field import POLL, FieldBot
from .p_common_winners import Andrei, AndreiLate, Diana, Ioan
from .rival_p_alpha import Policy as Alpha
from .rival_p_echipa import Policy as Echipa
from .rival_p_erikobot import Policy as Erikobot
from .rival_p_gamma import Policy as Gamma
from .rival_p_lambda import Policy as Lambda
from .rival_p_moto import Policy as Moto
from .rival_p_nutmeg import Policy as Nutmeg
from .rival_p_octabot import Policy as Octabot
from .rival_p_omega import Policy as Omega
from .rival_p_phi import Policy as Phi
from .rival_p_pi import Policy as Pi
from .rival_p_sniper import Policy as Sniper
from .rival_p_stefan import Policy as Stefan
from .rival_p_alphaz import Policy as AlphaZ
from .rival_p_wildcard import Policy as Wildcard

MAX_SHARE = .90          # no bid above this share of the cash
RESERVE = .08            # a raise never leaves less than this share of the start cash (stock costs money)
SCALE = (1.0, 1.4)       # bid caps and fixed bids
SNIPE = (50, 400)        # ms before close
UNSEEN = (50, 240)       # after the last published snapshot (250 ms)
VALUE = (300, 380)       # what a lot is worth per expected customer, for ladders and escalators


class Hard:
    """Draws this seat's parameters (`draw`) from the match seed and the seat name before the base reset."""
    snipe_range = SNIPE

    def reset(self, v):
        name = (v.get("me") or {}).get("teamName")
        r = random.Random(f"hard/{getattr(self, 'seed', None)}/{name}/{type(self).__module__}")
        self.k = r.uniform(*SCALE)
        self.snipe = int(r.uniform(*self.snipe_range)) // 10 * 10
        self.per_customer_value = r.uniform(*VALUE)
        start = (v.get("auctionSettings") or {}).get("startingBalance") or (v.get("me") or {}).get("balance")
        self.reserve = RESERVE * (start or 100000)
        self.draw(r)
        super().reset(v)

    def draw(self, r):
        pass

    def scaled(self, amount, cash):
        """`amount` x k, the extra never above 90% of the cash nor into the reserve (the recorded amount stays)."""
        return int(max(min(amount, cash), min(amount * self.k, MAX_SHARE * cash, cash - self.reserve)))

    def firm(self, plain, high, cash):
        """The recorded bid, raised only on a contested lot: when it does not top the standing bid by 10%, bid
        10% over the standing bid, up to k x the recorded bid. Never into the reserve, so a raise on the first lot
        cannot leave the second outpost's recorded bid eating the stock money."""
        plain = min(plain, cash - self.reserve)
        if plain <= high:
            return None
        if plain > 1.1 * high:
            return int(plain)
        amount = int(min(self.scaled(plain, cash), max(plain, 1.1 * high + 100)))
        return amount if amount > high else None

    def worth(self, cust, cash, share=.9):
        """The lot's value: a price per expected customer, never above `share` of the cash."""
        return max(0, min(min(MAX_SHARE, share) * cash, cash - self.reserve, self.per_customer_value * cust))


class FieldHard(Hard):
    """Auction helpers for the FieldBot families; selling stays the replica's own."""

    def draw(self, r):
        self.second_share = r.uniform(.03, .075)

    def cheap_second(self, progress, cust, high, cash):
        """Second outpost: one small bid on a decent single-zone lot from mid-auction."""
        if progress < self.second_after or cust < 100:
            return None
        amount = min(.5 * cash, self.second_share * 100000)
        return int(amount) if amount > high else None

    second_after, second_share = .5, .05


class BetterSelling:
    """FieldBot selling closer to the optimum: the recorded price path in the first half, then `lift` of the gap to
    the optimum closed by the end, never above it; the clearing price over that floor, 50-tick contracts renewed
    one tick before the end. Put before the FieldHard class in the bases."""
    flat = False
    cancel_before_end = True
    dmax = 50

    def draw(self, r):
        super().draw(r)
        self.lift = r.uniform(.3, .8)
        self.lift_from = r.uniform(.4, .6)
        self.buffer = r.uniform(.4, .8)

    def share(self, x):
        s = super().share(x)
        top = self.top / self.R
        if x > self.lift_from and s < top:
            s += self.lift * (top - s) * min(1., (x - self.lift_from) / max(.05, .9 - self.lift_from))
        return min(s, top) if x > .1 else s


# ---------------------------------------------------------------- winners (Diana, Ioan, Andrei)
class HardDiana(Hard, Diana):
    """Diana: the big-lot moment of one of the recorded Dianas (early, mid or late), her own bid times; on a
    contested big lot the budget goes up to k x (90% of the start cash at most). Diana's own selling."""

    def draw(self, r):
        self.big_from = r.choice((0., .45, .8))

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        if not self.at_my_time(rid, remaining):
            return None
        mine = self.my_stores(self.view)
        if (self.big(self.view["auction"]["storeName"]) and not any(self.big(s) for s in mine)
                and progress >= self.big_from):
            share = self.rng.uniform(*(self.early_budget if progress < .55 else self.late_budget))
            spent = self.start_balance - cash
            plain = share * self.start_balance - spent
            if plain > 1.1 * high:
                return plain
            top = max(plain, min(min(MAX_SHARE, share * self.k) * self.start_balance - spent, cash - self.reserve))
            amount = min(top, max(plain, 1.1 * high + 100))
            return amount if amount > high else None
        self.fired.discard((rid, "bid"))     # the recorded rule for everything else, at the same moment
        return super().bid(rid, remaining, progress, owned, cash, high, cust, multi)


class HardIoan(Hard, Ioan):
    """Ioan 1: bids from early in the auction, 45-60% of cash on big lots (x k when contested), at a snipe time."""
    low_share = .70
    ramp_start = .30
    prefer_room = True

    def draw(self, r):
        self.start_from = r.uniform(0, .2)
        self.timers = (self.snipe,)

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        if progress < self.start_from or not self.at_my_time(rid, remaining):
            return None
        name = self.view["auction"]["storeName"]
        late = progress > .9 and owned < 2
        if self.big(name):
            plain = self.rng.uniform(.45, .60) * cash
        elif cust >= 90 and (owned or progress > .6):
            plain = self.rng.uniform(.05, .17) * cash * (2 if late else 1)
        else:
            return None
        return self.firm(plain, high, cash)


class OptimumRamp:
    """Andrei selling: R/2 until `hold` of the game, then a straight climb to the optimum (R + cheapest) / 2."""

    def on_tick(self, v):
        prices = [p["pricePerUnit"] for p in v.get("suppliers") or ()]
        if prices:
            self.cheap = min(prices)
        return (yield from super().on_tick(v))

    def base_price(self):
        base = max(1, half_up(.5 * self.reservation))
        top = half_up((self.reservation + getattr(self, "cheap", 18)) / 2)
        frac = self.tick / max(1, self.ticks)
        if frac <= self.hold or top <= base:
            return base
        return min(top, base + int((top - base) * (frac - self.hold) / max(.05, self.reach - self.hold)))


class HardAndrei(Hard, Andrei):
    """Andrei escalator: caps x k, stopping at the lot's value. The escalator only rises when outbid."""

    def draw(self, r):
        pass

    def bid(self, a, memo, high, balance, owned, left_ms):
        if "cap" not in memo:
            super().bid(a, memo, 0, balance, owned, left_ms)     # draws the recorded cap and opening step
            multi = len(a.get("zoneNames") or ()) > 1 or len(self.zones_of.get(a.get("storeName"), ())) > 1
            cap = self.scaled(memo["cap"], balance)
            if multi:   # a good two-zone lot is worth up to k x the recorded cap, a poor one keeps it
                cap = min(cap, max(memo["cap"], self.worth(self.customers(a.get("storeName")), balance)))
            memo["cap"] = int(cap)
        return super().bid(a, memo, high, balance, owned, left_ms)


class HardAndreiLate(Hard, AndreiLate):
    """Andrei 5%: one late fixed bid of cash minus a reserve (x k when contested) at a snipe time."""

    def draw(self, r):
        self.timers = (self.snipe,)

    def bid(self, a, memo, high, balance, owned, left_ms):
        if "done" in memo or not 0 < left_ms <= self.snipe:
            return None
        amount = super().bid(a, memo, high, balance, owned, 340)
        return self.firm(amount, high, balance) if amount else None


# ---------------------------------------------------------------- fixed one-shot (π, γ, φ)
class HardPi(FieldHard, Pi):
    """70,000 (x k when contested) on any lot of 165+ customers that is contested or among the best, at a snipe
    time; second outpost 21,000."""

    def draw(self, r):
        super().draw(r)
        self.timers = (self.snipe,)

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        if not self.at(rid, remaining, self.snipe):
            return None
        if not owned:
            wanted = cust >= 165 and (high >= 40000 or progress >= .8 or cust >= .85 * self.best_cust)
            return self.firm(70000, high, cash) if wanted else None
        return self.firm(21000, high, cash) if progress >= .6 and cust >= 140 else None


class HardGamma(FieldHard, Gamma):
    """35,750 x k from 20-42% of the lots on lots of at least half the best lot's customers; second 25,700 x k."""

    def draw(self, r):
        super().draw(r)
        self.timers = (self.snipe,)
        self.start = r.uniform(.2, .42)

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        if not self.at(rid, remaining, self.snipe) or cust < .5 * self.best_cust:
            return None
        if progress < (self.start if not owned else .65):
            return None
        return self.firm(35750 if not owned else 25700, high, cash)


class HardPhi(FieldHard, Phi):
    """76,000 x k on two-zone lots at a snipe time; then a cheap second outpost."""

    def draw(self, r):
        super().draw(r)
        self.timers = (self.snipe,)
        self.dmin = 6

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        if not self.at(rid, remaining, self.snipe):
            return None
        if not owned:
            return self.firm(76000, high, cash) if multi and progress > 0 else None
        return self.cheap_second(progress, cust, high, cash)


# ---------------------------------------------------------------- ladder (ω) and whale (α)
class HardOmega(FieldHard, Omega):
    """LADDER65 that stops at the lot's value instead of 65,000, with no late price jump."""

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        if not owned and (multi or (progress >= .8 and cust >= 165)):
            return self.ladder(rid, remaining, high, self.worth(cust, cash, .85), opening=self.opening)
        if not owned or progress < .5:
            return None
        return self.ladder(rid, remaining, high, min(.5 * cash, self.worth(cust, cash)), mult=(1.5, 1.7),
                           opening=self.opening)


class HardWhale(FieldHard, Alpha):
    """α: the recorded prime lots and second outpost; the ladder answers rival bids up to 85% x k of cash (at most
    95%), and one last unseen top-up when a rival leads."""
    snipe_range = UNSEEN

    def draw(self, r):
        super().draw(r)
        self.first_cap = min(MAX_SHARE, Alpha.first_cap * self.k)
        self.timers = POLL + (self.snipe,)

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        if remaining == self.snipe:
            if not self.once(rid, "snipe") or not high:
                return None
            if not owned and cust >= self.prime * self.best_cust:
                cap = self.first_cap * cash
            elif owned and progress >= self.second_from and cust >= self.second_min_cust:
                cap = self.second_cap * cash
            else:
                return None
            return int(min(cap, high * 1.1 + 100)) if high < cap else None
        return super().bid(rid, remaining, progress, owned, cash, high, cust, multi)


# ---------------------------------------------------------------- escalator (Nutmeg, Clove, Anise)
class HardNutmeg(FieldHard, Nutmeg):
    """Escalator up to the lot's value (not half its cash) until 2.5 s, then one unseen bid of 1.1-1.3 x the
    standing bid; Anise's fixed 75,422 x k when that is higher."""
    snipe_range = UNSEEN

    def draw(self, r):
        super().draw(r)
        self.timers = POLL + (self.snipe,)
        self.anise = r.random() < .5

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        if not owned:
            if not multi or cust < 200:
                return None
            cap = self.worth(cust, cash, .5 * self.k)
        else:
            if progress < .45 or cust < 110:
                return None
            cap = min(.8 * cash, self.worth(cust, cash))
        if remaining == self.snipe:
            if not self.once(rid, "snipe"):
                return None
            amount = high * self.rng.uniform(1.1, 1.3) + 100
            if self.anise and not owned:
                amount = max(amount, 75422 * self.k)
            amount = int(min(MAX_SHARE * cash if self.anise and not owned else cap, amount))
            return amount if amount > high else None
        mult = (1.27, 1.36) if high < 11000 else (1.22, 1.30)
        return self.ladder(rid, remaining, high, cap, mult, opening=50, stop=2500)


# ---------------------------------------------------------------- per-customer quote (Sumac, αZ, Byte)
class HardQuote(FieldHard, AlphaZ):
    """αZ: one bid of 285-315 x k per expected customer on two-zone lots of 200+ customers at a snipe time, at most
    82% x k of cash; a cheap second outpost."""

    def draw(self, r):
        super().draw(r)
        self.timers = (self.snipe,)
        self.min_cust = r.choice((200, 220, 240))

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        if remaining != self.snipe or not self.once(rid, "one"):
            return None
        if not owned:
            if not multi or cust < self.min_cust:
                return None
            return self.firm(min(self.first_cap * cash, cust * self.rng.uniform(*self.first_value)), high, cash)
        return self.cheap_second(progress, cust, high, cash)


# ---------------------------------------------------------------- small sniper (λ)
class HardLambda(FieldHard, Lambda):
    """λ: raises up to 180 x k per customer and half x k of its cash."""

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        if remaining not in self.timers or not self.once(rid, remaining):
            return None
        if remaining == 970:
            return high + 1 if high < 110 else None
        cap = min(min(.7, .5 * self.k) * cash, 180 * self.k * cust)
        amount = ceil(high * self.rng.uniform(1.1, 1.4)) + 1
        return min(amount, int(cap)) if high and high < cap else None


# ---------------------------------------------------------------- unseen snipers (Stefan, Erikobot, Octabot)
class HardStefan(FieldHard, Stefan):
    """Stefan: 74-82% x k of cash after the last snapshot, on the better two-zone lots and more often."""
    snipe_range = UNSEEN

    def draw(self, r):
        super().draw(r)
        self.timers = (self.snipe,)
        self.pick = r.uniform(.5, .9)

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        if not self.at(rid, remaining, self.snipe):
            return None
        if not owned:
            if not (multi and cust >= min(250, .8 * self.best_cust) and self.rng.random() < self.pick):
                return None
            return self.firm(cash * self.rng.uniform(.74, .82), high, cash)
        if not (cust >= 115 and progress >= .15 and self.rng.random() < .25):
            return None
        amount = cash * self.rng.uniform(.60, .78)
        return int(amount) if amount > high else None


class HardErikobot(FieldHard, Erikobot):
    """Erikobot: tops a standing bid below 55% x k (75% x k late) of its cash after the last snapshot."""
    snipe_range = UNSEEN

    def draw(self, r):
        super().draw(r)
        self.timers = (750, self.snipe)

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        if remaining not in self.timers or not self.once(rid, remaining):
            return None
        late = not owned and progress >= .7
        if cust < (120 if late else 170 if not owned else 150):
            return None
        if remaining == 750:
            return 2 if not high else None
        k = self.k
        cap, limit = ((min(MAX_SHARE, .75 * k) * cash, min(.9, (.75 if late else .55) * k) * cash) if not owned
                      else (.25 * cash, .25 * cash))
        amount = max(high + 100, high * self.rng.uniform(1.03, 1.3))
        return int(min(cap, amount)) if high and high < limit else None


class HardOctabot(FieldHard, Octabot):
    """Octabot: from 20-45% of the lots, the unseen snipe at 45-48% x k of cash; a cheap second outpost."""
    snipe_range = UNSEEN

    def draw(self, r):
        super().draw(r)
        self.timers = (720, 210, self.snipe)
        self.start = r.uniform(.2, .45)

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        if remaining not in self.timers or not self.once(rid, remaining):
            return None
        if owned:
            return self.cheap_second(progress, cust, high, cash) if remaining == self.snipe else None
        if not multi:
            if remaining == 210 and progress < .25 and high < 1500:
                return high + self.rng.randint(500, 1000)
            return None
        if progress < self.start:
            return None
        if remaining == 720:
            amount = cash * self.rng.uniform(.18, .46)
        elif remaining == self.snipe:
            return self.firm(cash * self.rng.uniform(*Octabot.snipe), high, cash)
        else:
            return None
        return int(amount) if amount > high else None


# ---------------------------------------------------------------- mixed (Sniper, Echipa 13, Wildcard, Moto)
class HardSniper(FieldHard, Sniper):
    """Sniper: caps x k, the final top-up at a snipe time instead of 0.4 s."""

    def draw(self, r):
        super().draw(r)
        self.timers = POLL + (self.snipe,)

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        if not owned and progress >= .85 and not multi:
            if cust < 110:
                return None
            opening, cap = .10 * cash, .50 * cash
        elif not owned:
            if not (multi and cust >= 200):
                return None
            opening, cap = .32 * cash, min(MAX_SHARE, .57 * self.k) * cash
        else:
            if multi or cust < 110:
                return None
            opening, cap = .05 * cash, .30 * cash
        if remaining == self.snipe:
            if self.once(rid, "snipe") and high < cap:
                return int(min(cap, high * self.rng.uniform(1.15, 1.5)))
            return None
        return self.ladder(rid, remaining, high, cap, (1.1, 1.2), int(opening), stop=8800)


class HardEchipa(FieldHard, Echipa):
    """Echipa 13: ladder and snipe caps x k, the snipe at a snipe time."""

    def draw(self, r):
        super().draw(r)
        self.timers = POLL + (self.snipe,)
        self.big_cap = min(.9, Echipa.big_cap * self.k)
        self.snipe_cap = min(MAX_SHARE, Echipa.snipe_cap * self.k)

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        if remaining == self.snipe:
            if not owned and multi and high < self.snipe_cap * cash and self.once(rid, "snipe"):
                return int(min(self.snipe_cap * cash, high * 1.26))
            return None
        if remaining == 460:
            return None
        return super().bid(rid, remaining, progress, owned, cash, high, cust, multi)


class HardWildcard(FieldHard, Wildcard):
    """Wildcard: 36-89% x k of cash at a snipe time, on more of the good lots; a cheap second outpost."""

    def draw(self, r):
        super().draw(r)
        self.timers = (self.snipe,)
        self.pick = r.uniform(.35, .6)

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        if remaining != self.snipe or progress < .1 or cust < 110 or not self.once(rid, "one"):
            return None
        if owned:
            return self.cheap_second(progress, cust, high, cash)
        if self.rng.random() > self.pick:
            return None
        return self.firm(cash * self.rng.uniform(.36, .89), high, cash)


class HardMoto(FieldHard, Moto):
    """Moto1: +800 over the standing bid at 2.5 s up to 51% x k of cash, then the same once more unseen."""
    snipe_range = UNSEEN

    def draw(self, r):
        super().draw(r)
        self.timers = (2500, self.snipe)

    def bid(self, rid, remaining, progress, owned, cash, high, cust, multi):
        if remaining not in self.timers or not self.once(rid, remaining) or not (multi or cust >= 140):
            return None
        if owned:
            return self.cheap_second(progress, cust, high, cash) if remaining == self.snipe else None
        cap = min(MAX_SHARE, (.51 if multi else .38) * self.k) * cash
        amount = high + 800 if remaining == 2500 else high * self.rng.uniform(1.1, 1.3) + 800
        return int(amount) if amount <= cap else None
