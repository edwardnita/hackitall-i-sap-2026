"""Player-visible interventions on closing prices, supplier allocations and shared shelves."""
from math import ceil
from ..policies.common import Model, order, quote, rounded
from .design import draw, seed, stratum

LEVELS = ("low","medium","high","extreme")
PROFILES = ("independent","sustained","squeeze","merchant")
PARAMS = {
    "cash": (.015,1.,False), "multiple": (.001,1.,True), "capacity": (.001,1.,True),
    "premium": (0.,1.5,False), "price": (.01,1.,False), "demand": (.05,12.,True),
    "free_share": (.025,1.,True), "term_share": (.04,1.,True),
}
CATEGORIES = dict(lots=("early","best","late","hot","random"), bid=("high","steps","late"),
                  drills=("cheap","spread","busy"), when=("open","stagger","release"),
                  movement=("fixed","slide","undercut","average","saw","shock","dump"),
                  shelf=("full","intermittent"), cancel=(False,True))


def parameters(key, index, cell, layout, seat, count, refine=None, profile=None):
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
    profile=profile or PROFILES[stratum((key,"funding"),index,len(PROFILES))]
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
        if layout=="mixed":
            values["hold"] *= (.3,1.,1.7)[seat%3]
        if layout=="concentrated":
            values["drills"]="busy"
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


class PressureBot(Model):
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
            price = self.cost*.05 + (self.R-self.cost*.05)*p["price"]
            funded=p.get("profile","independent")!="independent"
            incoming=sum(c["quantityPerTick"] for c in live if c["storeId"]==sid and c["status"]=="ACTIVE")
            if funded and p["price"]>=.7 and stock+incoming==0:
                price=1000000
            if p.get("shield") and (not (stock+incoming) or p["shelf"]=="intermittent"):
                price=1000000
            if p["profile"]=="merchant" and (tick%47==0 and p["price"]==.65):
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
            if p["shelf"]=="intermittent":
                duration=max(2,min(duration,19-tick%40))
            demand = sum(self.population[z]/max(1,len(self.members[z])) for z in self.zones[s["storeName"]])*self.demand
            target = min(self.capacity*p["hold"]/len(stores),demand*p["demand"])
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
                if not need or p["drills"]!="spread":
                    break
        return actions
