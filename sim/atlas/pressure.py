"""Player-visible interventions on closing prices, supplier allocations and shared shelves."""
from math import ceil
from ..policies.common import Model, order, quote, rounded
from .design import draw, seed, stratum

LEVELS = ("low","medium","high","extreme")
PARAMS = {
    "cash": (.015,1.,False), "multiple": (.001,1.,True), "capacity": (.001,1.,True),
    "premium": (0.,1.5,False), "price": (.01,1.,False), "demand": (.05,12.,True),
    "free_share": (.025,1.,True), "term_share": (.04,1.,True),
}
CATEGORIES = dict(lots=("early","best","late","hot","random"), bid=("high","steps","late"),
                  drills=("cheap","spread","busy"), when=("open","stagger","release"),
                  movement=("fixed","slide","undercut","average","saw","shock","dump"),
                  shelf=("full","intermittent"), cancel=(False,True))


def parameters(key, index, cell, layout, seat, count, refine=None):
    a,d,z = cell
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
        if refine and k==refine[0]:
            parent,depth = refine[1],refine[2] if len(refine)>2 else 4
            if level==4*parent//depth:
                band,steps = parent*2+index%2,2*depth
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
        return self.cash*p["cash"] if p["basis"]=="cash" else self.value(s)[0]*p["multiple"]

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
            if p.get("shield") and (stock==0 or p["shelf"]=="intermittent"):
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
            if p["shelf"]=="intermittent":
                duration=max(2,min(duration,19-tick%40))
            demand = sum(self.population[z]/max(1,len(self.members[z])) for z in self.zones[s["storeName"]])*self.demand
            target = min(self.capacity*p["hold"]/len(stores),demand*p["demand"])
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
                if q>0:
                    actions.append(order(sid,drill["id"],q,duration,offer))
                    cash -= q*duration*offer
                    need -= q
                if not need or p["drills"]!="spread":
                    break
        return actions
