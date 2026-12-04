"""Player-visible interventions on closing prices, supplier allocations and shared shelves."""
from math import ceil
from ..policies.common import Model, order, quote, rounded
from .design import draw, seed, stratum
from ..policies.rival_best import Generalist

LEVELS = ("low","medium","high","extreme")
PROFILES = ("independent","sustained","squeeze","merchant","service","cashflow")
PARAMS = {
    "cash": (.015,1.,False), "multiple": (.001,1.,True), "capacity": (.001,1.,True),
    "premium": (0.,1.5,False), "price": (.01,1.,False), "demand": (.05,12.,True),
    "free_share": (.025,1.,True), "term_share": (.04,1.,True),
}
CATEGORIES = dict(lots=("early","best","late","hot","random"), bid=("high","steps","late"),
                  drills=("cheap","spread","busy"), when=("open","stagger","release"),
                  movement=("fixed","slide","undercut","average","saw","shock","dump"),
                  shelf=("full","intermittent"), cancel=(False,True))


def parameters(key, index, cell, layout, seat, count, refine=None, profile=None, allocation=None):
    a,d,z = cell
    if layout=="uniform":
        seat=0
    salt = (key,index,0 if layout=="uniform" else seat)
    values = {}
    for k,(lo,hi,log) in PARAMS.items():
        level = a if k in ("cash","multiple") else z if k=="price" else d
        if layout=="mixed":
            # Complementary low/high houses with the requested field mean.
            level = max(0,min(3,level+(-1,1,0)[seat%3]))
        if k=="price":
            level = 3-level
        band,steps = level,4
        values[k] = draw((key,k),seed(*salt),lo,hi,steps=steps,band=band,log=log)
    for k,options in CATEGORIES.items():
        values[k] = options[stratum((key,k),index if layout=="uniform" else index+seat,len(options))]
    # A low-price auction can still allocate stores for subsequent high drill/retail pressure.
    values["wanted"] = (0,1,2)[index%3] if a==0 else (1 if a==1 else 2)
    if a==3 and index%3==0:
        values.update(cash=1.,bid="high")
    values["basis"] = ("cash","value")[index%2]
    values["hold"] = 0 if d==0 and index%3==0 else values["capacity"]
    values["focus"] = int(seed(key,index,"focus")%128) if layout=="concentrated" else -1
    values["shock"] = seed(*salt,"shock")%1000
    values["shield"] = z==0 and index%3==1
    values["drain"] = z==3 and index%3==0
    # High spending can coexist with full shelves only if rivals can finance
    # their next deliveries. Stratify capital-efficient fields alongside the
    # independently jittered interventions above.
    # Format-3 plans without an explicit profile use the original five
    # profiles. New cases materialise the choice before publication.
    profile=profile or PROFILES[stratum((key,"funding"),index,5)]
    values["profile"]=profile
    if profile!="independent":
        salt_i=seed(*salt,"funded")
        values.update(wanted=2, basis="cash", lots="early",bid="high",
                      cash=draw((key,"funded cap"),salt_i,0,1,steps=4,band=a),
                      drills="spread",when="open",shelf="full",cancel=True,focus=values["focus"],
                      premium=draw((key,"premium"),salt_i,0,.14),
                      free_share=1,hold=(0,.45,.95,2.5)[d]/max(1,count),demand=12,
                      price=(.92,.74,.53,.27)[z],movement="fixed",
                      shield=z==0,drain=False)
        if profile=="squeeze":
            # A small price ladder funds long reservations while the remaining
            # houses can sell below cost. Extreme drill-only cases front-load cash.
            values["hold"] *= 1.8
            values["price"] = (.85,.72,.56,.42)[z] if seat%4 else values["price"]
            if d==3 and a==0:
                values.update(cash=.001,premium=0)
        if profile=="merchant":
            # A brief synchronized shield makes a high mean quote compatible
            # with a well-funded drill book. Other ticks sell profitable volume.
            values.update(hold=(.08,.38,.80,1.8)[d]/max(1,count),premium=0,
                          price=(.65,.78,.57,.30)[z],shield=False,drills="spread")
        if profile=="service":
            # Between sparse and very crowded drills, hold short affordable
            # lines. Shielding an empty shop and periodic funded markdowns
            # independently vary the rating and price pressure on neighbours.
            lo,hi=((.0001,.02),(.07,.28),(.35,.68),(.75,1.))[a]
            values.update(cash=draw((key,"service wallet"),salt_i,lo,hi),drills="cheap",
                          hold=(0,.35,1.1,2.4)[d]/max(1,count),premium=.015,
                          price=(.56,.76,.53,.28)[z],shield=False,drain=False,
                          protect=d>0, opening_shield=z==0,
                          pulse=(index%3==0 or z==3))
        if profile=="cashflow":
            lo,hi=((.0001,.02),(.08,.27),(.40,.73),(.8,1.))[a]
            values.update(cash=1. if a==3 and (layout=="uniform" or index%2==0) else draw((key,"funded auction"),salt_i,lo,hi),
                          order_scale=(.25,.78,1.,2.)[d],hold=(.18,.55,4.,8.)[d]/max(1,count),
                          pulse_days=(0,1,1,2)[z],cycle=7 if layout=="uniform" else (5,7,9)[index%3],price=(.85,.70,.54,.02)[z],
                          premium=0,term_share=1,drills="cheap",lots="best",bid="late",
                          movement="pulse" if z else "adaptive",opening_shield=True)
        if layout=="mixed":
            values["hold"] *= (.3,1.,1.7)[seat%3]
        if layout=="concentrated":
            values["drills"]="busy"
    if allocation is not None:
        # A low quote need only come from one neighbour. The remainder of
        # the field can finance long-lived bookings through profitable sales.
        a,d,z=allocation
        wallet=((.001,.05),(.06,.17),(.20,.52),(.68,.95))[a]
        book=((.02,.16),(.30,.66),(.80,1.35),(1.6,3.2))[d]
        quote_band=((.91,.99),(.67,.84),(.37,.61),(.04,.29))[z]
        values.update(profile="separate_roles",wanted=2,basis="cash",lots="early",bid="high",
                      cash=draw((key,"auction wallet"),index,*wallet),drills="spread",when="open",
                      shelf="full",cancel=True,premium=0,free_share=1,demand=12,
                      hold=draw((key,"field booking"),index,*book)/max(1,count),shield=False,drain=False,
                      price=draw((key,"retail quote"),index,*quote_band),movement="fixed",
                      funded_price=(.95,.80,.72,.68)[z],retail_role=seat%3 if layout!="uniform" else -1,
                      role_offset=seed(key,index,"shop role")%3)
    if refine:
        axis,parent,steps=refine
        low,high,geometric=PARAMS[axis]
        v=draw((key,axis,"refinement"),seed(*salt),low,high,log=geometric,
               band=parent*2+index%2,steps=steps*2)
        values[axis]=v
        if axis=="capacity":
            values["hold"]=v
        if axis=="term_share":
            values["use_term"]=True
    values["capacity"]=values["hold"]
    return values


class CashflowPressure(Generalist):
    """Use the generalist's demand forecast and cash budget to finance sustained pressure."""

    def __init__(self,params,ticks):
        super().__init__(ticks=ticks,auction="portfolio",rating=True)
        self.pressure=params

    def _auction_bid(self,lot,slack,rounds):
        candidate=super()._auction_bid(lot,slack,rounds)
        if candidate:
            priority,tie,bid=candidate
            wallet=self.settings["startingBalance"] if self.pressure.get("grid_cap") else self.cash
            cap=int(wallet*self.pressure["cash"])
            bid=min(bid,cap)
            if bid>=max(self.settings["minBid"],lot["currentHighBid"]+1):
                return priority,tie,bid

    def _supply_target(self,shop,curve,peak,buffer,tick):
        desired=super()._supply_target(shop,curve,peak,buffer,tick)
        limit=ceil(self.pressure["hold"]*sum(d["capacityPerTick"] for d in self.drills)/max(1,len(self.own)))
        return min(shop["shelfCapacity"],limit,rounded(desired*self.pressure["order_scale"]))

    def _supply_offer(self,drill,free,qty,tick):
        base=super()._supply_offer(drill,free,qty,tick)
        return base+rounded(drill["pricePerUnit"]*self.pressure["premium"])

    def _order_duration(self,tick,remaining,cash,offer,quantity):
        term=super()._order_duration(tick,remaining,cash,offer,quantity)
        return min(term,max(2,rounded(self.limit*self.pressure["term_share"])))

    def _price_override(self,sid,tick,available,curve,actual,target,remaining):
        p=self.pressure
        if (2<=tick<=150 and remaining>41 and (tick-2)%p["cycle"]<p["pulse_days"]
                and self._shared(sid) and available>=max(1,curve[1]*.33)):
            return max(1,rounded(self.reserve_price*p["price"])),target,False
        return actual,target,False


def PressureBot(params,ticks=500,seed=0):
    if params["profile"]=="cashflow":
        return CashflowPressure(params,ticks)
    return DirectPressure(params,ticks,seed)


class DirectPressure(Model):
    timers = (150,)
    compact_trade = compact_auction = True

    def __init__(self,params,ticks=500,seed=0):
        super().__init__(ticks=ticks,seed=seed)
        self.p = params

    def reset(self,v):
        super().reset(v)
        self.quotes = {}
        self.previous = {}
        self.last_load = {}
        self.hot = {}
        self.session = None
        self.top = sorted(self.population)
        self.neighbors = {}

    def on_auction(self,v):
        a = v["auction"]
        high = a["currentHighBid"]
        if high:
            for z in a["zoneNames"]:
                self.hot[z] = max(self.hot.get(z,0),high)
        return super().on_auction(v)

    def raw_cap(self,s,rid):
        p = self.p
        if len(self.mine)>=p["wanted"]:
            return 0
        if p["focus"]>=0 and self.h<.65 and self.top[p["focus"]%len(self.top)] not in self.zones[s]:
            return 0
        if p["lots"]=="late" and self.h<.5:
            return 0
        if p["lots"]=="random" and (seed(self.seed,s)%3)==0:
            return 0
        if p["lots"]=="hot" and self.hot and max((self.hot.get(z,0) for z in self.zones[s]),default=0)<max(self.hot.values())*.4:
            return 0
        if p["lots"]=="best" and self.h<.65 and self.value(s)[0]<self.cash*2:
            return 0
        if p["basis"]=="cash":
            wallet=self.au["startingBalance"] if p.get("grid_cap") else self.cash
            return wallet*p["cash"]
        return self.value(s)[0]*p["multiple"]

    def proposal(self,s,rid,high,cap,ask,remaining,opening):
        mode = self.p["bid"]
        if mode=="steps":
            return min(cap,max(ask,high+max(1,cap//25)))
        if opening and mode=="high" or remaining==150 and mode=="late":
            return cap

    def on_tick(self,v):
        stores = v["market"]["stores"]
        if not stores:
            return
        tick,p = v["tick"],self.p
        live = v["contracts"]["contracts"]
        cash = v["me"]["balance"]
        suppliers = v["suppliers"]
        if self.session is None:
            rows = {r["name"]:r for r in v["stores"]}
            for s in stores:
                nearby = {n for z in self.zones[s["storeName"]] for n in self.members[z]}
                self.neighbors[s["storeId"]] = sorted(rows[n]["id"] for n in nearby if rows[n]["owner"] not in (None,self.name))
            self.session = True
            self.zone_rows={}
        if p["profile"]=="service" and not self.zone_rows and "zone-stats" in v:
            self.zone_rows={z["zoneName"]:z for z in v["zone-stats"]["zones"]}
        load = {d["id"]:d["usedCapacity"] for d in suppliers}
        releases = {k for k,v in load.items() if v<self.last_load.get(k,v)}
        self.last_load = load
        actions = []
        active = {}
        for c in live:
            sid = c["storeId"]
            if c["status"]=="QUEUED" and p["cancel"] and tick>c["endTick"]-c["durationTicks"]:
                actions.append(dict(type="cancel",contractId=c["contractId"]))
            else:
                active[sid] = active.get(sid,0)+c["quantityPerTick"]
        for s in stores:
            sid,stock = s["storeId"],s["usedShelfSpace"]
            # The reference-to-cost interval plus the sub-cost part is scale independent.
            seller=p.get("retail_role",0)
            if seller==-1:
                seller=(sid+p["role_offset"])%3
            price_fraction=p["price"] if seller==0 else p.get("funded_price",p["price"])
            price = self.cost*.05 + (self.R-self.cost*.05)*price_fraction
            funded=p.get("profile","independent")!="independent"
            incoming=sum(c["quantityPerTick"] for c in live if c["storeId"]==sid and c["status"]=="ACTIVE")
            if funded and p["profile"] not in ("service","separate_roles") and p["price"]>=.7 and stock+incoming==0:
                price=1000000
            if p.get("shield") and (not (stock+incoming) or p["shelf"]=="intermittent"):
                price=1000000
            if p["profile"]=="merchant" and (tick%47==0 and p["price"]==.65):
                price=1000000
            if p["profile"]=="service":
                if p["pulse"] and tick%13<3:
                    price=1
                if p["protect"]:
                    # All zone ratings and ownership are public. Keep enough
                    # inventory for the demand this quote creates next tick.
                    demand=0
                    for zone in self.zones[s["storeName"]]:
                        if zone in self.zone_rows:
                            peers=self.zone_rows[zone]["stores"]
                            rating=sum(r["rating"] for r in peers if r["ownerTeam"])
                            demand+=1.8*self.population[zone]*s["rating"]/max(.01,rating)
                        else:
                            demand+=1.8*self.population[zone]/max(1,len(self.members[zone]))
                    available=min(s["shelfCapacity"],stock+incoming)
                    floor=self.R*(1-.95*available/max(1,demand))
                    price=max(price,ceil(floor))
                if p["opening_shield"] and tick<2:
                    price=1000000
            if p["drain"]:
                price = 1
            mode = p["movement"]
            if mode in ("undercut","average"):
                peers = self.neighbors[sid]
                prices = [q["price"] for row in v.get("storeDetails",()) if row["id"] in peers
                          for q in row.get("pricing",()) if q["price"]<self.R]
                if prices:
                    price = min(prices)-1 if mode=="undercut" else sum(prices)/len(prices)
                elif sid in self.previous:
                    # Full shelf with sales isolates the price term when own service is full.
                    prev_rating,prev_stock = self.previous[sid]
                    delta = s["rating"]-prev_rating
                    if stock and prev_stock and .5<s["rating"]<5 and abs(delta-.004)>.00001:
                        denominator = 1-(delta-.004)/.05
                        if denominator>0:
                            price = self.quotes[sid]/denominator - int(mode=="undercut")
            elif mode=="slide":
                price *= 1-.7*min(1,tick/self.T)
            elif mode=="saw":
                price *= .35+(tick%19)/18
            elif mode=="shock" and tick>=self.T*p["shock"]//1000:
                price *= .2
            elif mode=="dump" and tick+25>=self.T:
                price = 1
            price = max(1,min(1000000,rounded(price)))
            if self.quotes.get(sid)!=price:
                actions.append(quote(sid,price))
                self.quotes[sid] = price
            self.previous[sid] = s["rating"],stock
            if (not p["hold"] or (p["when"]=="stagger" and tick%7!=sid%7)
                    or (p["shelf"]=="intermittent" and tick%40>=18)):
                continue
            duration = max(2,min(self.limit,rounded(self.limit*p["term_share"])))
            if funded and not p.get("use_term"):
                # A three-tick line can start on a small post-auction wallet. Later
                # receipts finance capacity for longer, higher-volume contracts.
                duration=max(2,min(self.limit,3+cash//max(1,4*self.cost*sum(self.shelf.values())//self.M),24))
            if p["profile"]=="service":
                duration=min(duration,2 if tick<2 else 8)
            if p["shelf"]=="intermittent":
                duration=max(2,min(duration,19-tick%40))
            demand = sum(self.population[z]/max(1,len(self.members[z])) for z in self.zones[s["storeName"]])*self.demand
            target = min(self.capacity*p["hold"]/len(stores),demand*p["demand"])
            if p["profile"]=="separate_roles" and seller==0 and price<self.cost:
                target=min(target,.15*demand)
            if funded and not cash:
                continue
            need = max(0,ceil(target)-active.get(sid,0))
            if not need:
                continue
            ranked = sorted(suppliers,key=lambda d:(d["pricePerUnit"],d["id"]))
            if p["focus"]>=0:
                start = p["focus"]%len(ranked)
                ranked = ranked[start:]+ranked[:start]
            elif p["drills"]=="busy":
                ranked.sort(key=lambda d:-d["usedCapacity"]/d["capacityPerTick"])
            elif p["drills"]=="spread":
                start = (sid+tick//duration)%len(ranked)
                ranked = ranked[start:]+ranked[:start]
            for drill in ranked:
                spare = drill["capacityPerTick"]-drill["usedCapacity"]
                if p["when"]=="release" and tick and drill["id"] not in releases and spare<drill["capacityPerTick"]:
                    continue
                offer = max(drill["pricePerUnit"],rounded(drill["pricePerUnit"]*(1+p["premium"])))
                q = min(need, cash//(duration*offer), ceil(spare*p["free_share"]))
                if funded and tick and stock<s["shelfCapacity"]//2:
                    # Cover a full-service profitable quote before hoarding the residual.
                    # Never require a new line to fit as a single large reservation.
                    first=max(1,q//3)
                    if q>2 and p["profile"]=="squeeze":
                        actions.append(order(sid,drill["id"],first,duration,offer))
                        cash-=first*duration*offer
                        need-=first
                        q-=first
                if q>0:
                    actions.append(order(sid,drill["id"],q,duration,offer))
                    cash -= q*duration*offer
                    need -= q
                if not need or (p["drills"]!="spread" and p["profile"]!="service"):
                    break
        return actions
