"""Finite conditional treatments. All inputs are snapshots available at decision time."""
from collections import Counter
from statistics import median

AUCTION_AXES = ("sites","first_cap","second_cap","lots","bid","capped_leader","parallel","second_cutoff")
TRADE_AXES = ("prepay","term","offer","route","reserve","cover","lines","blocked","miss","price","rating","tail","movement")
CONDITIONS = {
    # Comparison is always >=. Complementary rules swap the two actions.
    "outposts_per_team":(1.,4.), "lots_per_seeker":(0.,6.), "closing_cash_share":(0.,1.),
    "capacity_per_customer":(.1,10.), "free_capacity_share":(0.,1.), "neighbors":(0.,40.),
    "neighbor_quote_over_reference":(0.,2.), "neighbor_rating_over_ours":(.05,15.),
    "elapsed_share":(0.,2.),
}
AUCTION_INPUTS=("outposts_per_team","capacity_per_customer","lots_per_seeker","closing_cash_share")
TRADE_INPUTS=("outposts_per_team","capacity_per_customer","closing_cash_share","free_capacity_share",
              "neighbors","neighbor_quote_over_reference","neighbor_rating_over_ours","elapsed_share")

def valid_rule(rule,options):
    if not isinstance(rule,dict) or set(rule)!={"key","option","when","threshold"}:
        return False
    k,obs=rule["key"],rule["when"]
    if k not in (*AUCTION_AXES,*TRADE_AXES) or rule["option"] not in options[k]:
        return False
    if obs not in (AUCTION_INPUTS if k in AUCTION_AXES else TRADE_INPUTS):
        return False
    lo,hi=CONDITIONS[obs]
    return type(rule["threshold"]) in (int,float) and lo<=rule["threshold"]<=hi

class Readings:
    def __init__(self,v,custom):
        self.name=v["me"]["teamName"]
        self.initial=v["auctionSettings"]["startingBalance"]
        self.teams=len(v["teamDisplayNames"])
        self.members=custom.members
        self.names=custom.names
        self.n=len(self.names)
        self.population=sum(z["population"] for z in v["zones"])
        self.capacity=sum(d["capacityPerTick"] for d in v["suppliers"])
        self.opened=set()
        self.batch=None
        self.value=dict(outposts_per_team=self.n/self.teams,capacity_per_customer=self.capacity/max(1,self.population))
        self.own=[]
        self.near=None

    def auction(self,v):
        rounds=v.get("auctions") or [v["auction"]]
        ids=tuple(a["roundId"] for a in rounds)
        if self.batch==ids:
            return self.value
        self.batch=ids
        owned=Counter(s["owner"] for s in v["stores"] if s["owner"])
        self.value["lots_per_seeker"]=(self.n-len(self.opened))/max(1,self.teams-len(owned))
        self.opened.update(ids)
        spent=sum(self.initial-r["balance"] for r in v["leaderboard"])
        self.value["closing_cash_share"]=spent/max(1,sum(owned.values())*self.initial)
        return self.value

    def trading(self,v,custom):
        stores=v["market"]["stores"]
        if self.near is None:
            rows=v["stores"]
            self.own=[s["storeId"] for s in stores]
            zones={z for s in stores for z in self.members.get(s["storeName"],())}
            self.near={s["id"] for s in rows if s["owner"] not in (None,self.name)
                       and zones.intersection(self.members.get(s["name"],()))}
            self.value["neighbors"]=len(self.near)
            # At tick zero no one has retail revenue. Earlier players might have
            # prepaid already, so retain the last observed auction-only cash drop.
        self.value["free_capacity_share"]=sum(d["capacityPerTick"]-d["usedCapacity"] for d in v["suppliers"])/max(1,self.capacity)
        self.value["elapsed_share"]=v["tick"]/max(1,custom.horizon)
        self.value.pop("neighbor_quote_over_reference",None)
        self.value.pop("neighbor_rating_over_ours",None)
        if self.near and self.own:
            rows={s["id"]:s for s in v["stores"]}
            self.value["neighbor_rating_over_ours"]=sum(rows[i]["rating"] for i in self.near)*len(self.own)/(
                len(self.near)*sum(rows[i]["rating"] for i in self.own))
            quotes=[p["price"] for i in self.near for p in (rows[i].get("pricing") or ())]
            if quotes:
                self.value["neighbor_quote_over_reference"]=min(2,min(quotes)/max(1,custom.reservation))
            else:
                # A previous own trading observation can identify a weighted average,
                # never the exact hidden cheapest quote.
                inferred=[custom.effective[i] for i in self.own if getattr(custom,"effective",{}).get(i)]
                if inferred:
                    self.value["neighbor_quote_over_reference"]=min(2,min(inferred)/max(1,custom.reservation))
        return self.value

def nominated_rules(rows,finalists,options,center,budget=24):
    """Use paired screen contrasts to nominate observable thresholds for new full matches.

    End-of-round measurements can nominate an experiment. Only Readings decides
    whether the treatment actually fires in either phase of that experiment.
    """
    from collections import defaultdict
    from statistics import mean
    from .design import digest
    from .cases import cached_map
    from .design import wire
    controls={}
    singles=defaultdict(dict)
    observations={}
    for r in rows:
        c=r["case"]
        if r["auction"] or r["extra"] or c["mark"]!="known":
            continue
        if r["cid"] not in observations:
            m=r["m"]
            gm=cached_map(c["family"],c["map_seed"],c["teams"],wire(c["params"]))[0]
            pop=sum(z["population"] for z in gm["zones"])
            observations[r["cid"]]=dict(outposts_per_team=len(gm["stores"])/c["teams"],capacity_per_customer=m[12]/pop,
                free_capacity_share=m[3]/1000,closing_cash_share=m[0]/c["settings"]["startingBalance"],
                neighbors=m[4],neighbor_rating_over_ours=max(0,m[7])/1000,neighbor_quote_over_reference=min(2,max(0,m[5])/1000))
        g=r["spec"].get("genes")
        if g is None or r["spec"].get("fine") or r["spec"].get("rules"):
            continue
        if not g:
            controls[r["cid"]]=r["ratio"] if r["scores"][0]>=0 else -1
        elif len(g)==1:
            (k,v),=g.items()
            singles[k,v][r["cid"]]=r["ratio"] if r["scores"][0]>=0 else -1
    cutoffs={"lots_per_seeker":1.25,"elapsed_share":.75}
    if observations:
        for key in next(iter(observations.values())):
            lo,hi=CONDITIONS[key]
            cutoffs[key]=max(lo,min(hi,round(median(r[key] for r in observations.values()),3)))
    else:
        cutoffs.update(outposts_per_team=1.9,capacity_per_customer=1.5,free_capacity_share=.5,closing_cash_share=.15,
                       neighbors=3,neighbor_rating_over_ours=1,neighbor_quote_over_reference=.7)
    candidates=[]
    for base in finalists:
        for key in (*AUCTION_AXES,*TRADE_AXES):
            if key in AUCTION_AXES and base["genes"].get("auction_model","ours")!="ours":
                continue
            for alt in options[key]:
                if alt==base["genes"].get(key,center[key]):
                    continue
                contrast=singles[key,alt]
                shared=controls.keys()&contrast.keys()
                for obs in (AUCTION_INPUTS if key in AUCTION_AXES else TRADE_INPUTS):
                    threshold=cutoffs[obs]
                    high=[contrast[c]-controls[c] for c in sorted(shared) if observations[c].get(obs,-1)>=threshold]
                    low=[contrast[c]-controls[c] for c in sorted(shared) if observations[c].get(obs,-1)<threshold]
                    score=(mean(high)-max(0,mean(low))) if high and low else 0
                    rule=dict(key=key,option=alt,when=obs,threshold=threshold)
                    candidates.append((score,digest(base,rule),base,rule))
    # Independent switches and readings share the budget. A single strongly
    # supported cutoff cannot consume all evaluation maps.
    candidates.sort(key=lambda t:(-t[0],t[1]))
    selected=[]
    used=set()
    for _,_,base,rule in candidates:
        cell=(digest(base),rule["key"],rule["when"])
        if cell in used:
            continue
        used.add(cell)
        selected.append([base,rule])
        if len(selected)>=budget:
            break
    return selected
