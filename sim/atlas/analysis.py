"""Paired scoring, classification, uncertainty and held-out auction-state valuation."""
from collections import defaultdict
from functools import lru_cache
import math
from statistics import mean, stdev
from .design import digest, seed
from .genome import ANCHORS,CENTER,OPTIONS,anchor
from .match import decode_scores

def sid(spec):
    return spec.get("fixed") or "g"+digest(spec)[:12]

def behavior_labels(rows):
    """Fixed anchors remain benchmarks but cannot supply evidence against their own copies."""
    specs={r["s"]:r["spec"] for r in rows}
    aliases={sid({"genes":anchor(name)}):name for name in ANCHORS}
    aliases["ours_v2"]="ours"  # the pinned and production policy source match in this release
    return {s:aliases.get(s,s) for s in specs}

@lru_cache(maxsize=16384)
def score_vector(packed):
    return decode_scores(packed)

def worth(v):
    return v if v>=0 else -v-1

def ratio(scores):
    best = max(map(worth,scores[1:]))
    return min(2,worth(scores[0])/best) if best else (2 if worth(scores[0]) else 1)

def interval(samples):
    if len(samples)<3:
        return float("inf")
    return max(.015,1.96*stdev(samples)/math.sqrt(len(samples)))

def series_field(c):
    # The same economic rival occupies a seat across a three-map competition.
    field=c.get("field")
    if field in ("population","invasion"):
        return field,tuple(sid(s) for s in c["rivals"])
    if field=="pressure":
        # Scripts are randomly sampled inside a cell. These competitions
        # describe a pressure regime rather than a fixed rival roster.
        return field,tuple(c["cell"]),c["layout"],c.get("profile"),tuple(c.get("allocation",())),c.get("absent",0)
    return field,c.get("roster_seed"),c.get("absent",0)


def series(samples, *, normalized=False):
    """Stable anonymous seat across three distinct maps. Never mix team counts."""
    by_size = defaultdict(dict)
    for r in samples:
        by_size[len(r["scores"]),series_field(r["case"])].setdefault(r["case"]["map_seed"],r)
    ranks = []
    for group in by_size.values():
        rows = sorted(group.values(),key=lambda r:seed("competition",r["case"]["map_seed"]))
        if len(rows)<3:
            continue
        # Cyclic triples over a seeded ordering. The overlapping draws are dependent.
        # With exactly three maps every rotation is the same competition.
        for i in range(1 if len(rows)==3 else len(rows)):
            triple = [rows[(i+j)%len(rows)]["scores"] for j in range(3)]
            result = [(any(v<0 for v in seat),-sum(map(worth,seat))) for seat in zip(*triple)]
            beaten_by=sum(s<result[0] for s in result[1:])
            ranks.append(beaten_by/max(1,len(result)-1) if normalized else 1+beaten_by)
    return ranks

def metrics(rows):
    if rows and "cid" in rows[0]:
        rows=list({r["cid"]:r for r in rows}.values())
    ratios = sorted(r["ratio"] for r in rows)
    ranks = series(rows)
    return dict(n=len(rows),dnq=sum(r["scores"][0]<0 for r in rows),mean=mean(ratios),
                p10=ratios[int(.1*(len(ratios)-1))],triples=len(ranks),
                rank=mean(ranks) if ranks else None,top3=mean(v<=3 for v in ranks) if ranks else None,
                top7=mean(v<=7 for v in ranks) if ranks else None)

def region(r):
    m = r["m"]
    # Fixed physical bins, per-mille of starting capital / capacity / reservation price.
    a = sum(m[0]*1000>=n*r["case"]["settings"]["startingBalance"] for n in (30,150,400))
    d = sum(m[3]<n for n in (850,550,200))
    z = 0 if m[4]==0 or m[5]<0 else sum(m[5]<n for n in (900,650,350))
    return a,d,z

def comparison_background(c):
    field=c["field"]
    if field=="pressure":
        return field,c["mark"],tuple(c["cell"])
    if field in ("population","invasion"):
        return field,c["mark"],tuple(sid(s) for s in c["rivals"])
    return field,c["mark"]

def rank_candidates(rows, names=None):
    """Prefer paired field evidence. Keep unpaired candidates available for racing."""
    from .cases import field_label,stress_field
    groups = defaultdict(lambda:defaultdict(dict))
    excluded = set()
    labels=behavior_labels(rows)
    support=ordinary_support(rows)
    controls={r["cid"]:region(r) for r in rows if r["case"]["field"]=="pressure" and r["spec"]=={"genes":{}}}
    for r in rows:
        k = r["s"]
        if names is not None and k not in names:
            continue
        if r["scores"][0]<0 or worth(r["scores"][0])==0:
            excluded.add(k)
        c=r["case"]
        if c["mark"]!="known" or stress_field(c):
            continue
        field=field_label(c)
        if field=="pressure":
            cell=controls.get(r["cid"],region(r))
            if (support and cell not in support) or (not support and 3 in cell):
                continue
            field="pressure "+str(cell)
        groups[field][k][r["cid"]] = r["ratio"]
    by = defaultdict(list)
    observations=defaultdict(list)
    for field,items in groups.items():
        best = {}
        exposed=defaultdict(set)
        for k,data in items.items():
            for case,value in data.items():
                best[case] = max(best.get(case,0),value)
                exposed[case].add(labels[k])
        for k,data in items.items():
            observations[k].append(mean(data.values()))
            shared=[c for c in data if len(exposed[c])>1]
            if shared:
                by[k].append((field,mean(best[c]-data[c] for c in shared),mean(data[c] for c in shared)))
    def priority(k):
        comparisons=by[k]
        return (k in excluded,not comparisons,-len(comparisons),max((t[1] for t in comparisons),default=math.inf),
                -mean([t[2] for t in comparisons] or observations[k]),k)
    return sorted(observations,key=priority),by,excluded


def surviving(rows):
    """Compare single-gene treatments on the same case. Missing evidence retains an option."""
    from .cases import FAMILIES
    singles = defaultdict(lambda:defaultdict(dict))
    for r in rows:
        s = r["spec"]
        if "fixed" in s or s.get("fine") or r["case"]["mark"]!="known":
            continue
        g = s.get("genes",{})
        if len(g)>1:
            continue
        cell = (r["case"]["field"],r["case"]["family"])
        effect = r["ratio"] if r["scores"][0]>=0 else -1
        if g:
            (key,val), = g.items()
            singles[key,val][cell][r["cid"]] = effect
        else:
            singles["center",""][cell][r["cid"]] = effect
    result = {}
    center = singles["center",""]
    represented=({"mixed","blind","weak","pressure"}<={field for field,_ in center}
                 and (set(FAMILIES)|{"sampled"})<={family for _,family in center})
    for key,options in OPTIONS.items():
        result[key] = []
        for val in options:
            data = center if val==CENTER[key] else singles[key,val]
            if val!=CENTER[key] and represented and all(
                (lambda diffs: bool(diffs) and mean(diffs)<-interval(diffs))(
                    [group[c]-baseline for c,baseline in controls.items() if c in group])
                for cell,controls in center.items() for group in [data.get(cell,{})]):
                continue
            result[key].append(val)
    return result


@lru_cache(maxsize=16384)
def wholesale_reference(family,map_seed,teams,params):
    from .cases import cached_map
    suppliers=cached_map(family,map_seed,teams,params)[0]["suppliers"]
    # Only public list prices and the prior elasticity enter the valuation.
    return 3*mean(d["pricePerUnit"] for d in suppliers)


VALUE_TERMS=("intercept","sites","customers/500","shelf/1000","capacity/10000","cash/100000",
             "neighbours/10","customers × cash","cheapest drill share","cheapest price/25",
             "potential margin","margin × startup funding","margin × shelf cover","margin × cheap capacity",
             "margin / (1 + neighbours)","mean close / starting cash","cannot fund two units")

def features(m,c):
    from .design import wire
    ref=wholesale_reference(c["family"],c["map_seed"],c["teams"],wire(c["params"]))
    demand=1.5*m[10]
    cost=m[19]
    wallet=c["settings"]["startingBalance"]-m[8]
    # At midpoint price, optimal gross profit per customer is proportional to
    # (R-cost)^2 / (4R). Both 500 and 1.5 are priors, never the hidden setting.
    margin=500*demand*max(0,ref-cost)**2/(4*ref)/1e6
    funding=wallet/max(1,wallet+3*demand*cost)
    return [1.,m[9],m[10]/500,m[11]/1000,m[12]/10000,(c["settings"]["startingBalance"]-m[8])/100000,
            m[4]/10,m[10]/500*(c["settings"]["startingBalance"]-m[8])/100000,
            m[18]/max(1,m[12]),cost/25,margin,margin*funding,
            margin*min(1,m[11]/max(1,demand)),margin*min(1,m[18]/max(1,demand)),
            margin/(1+m[4]),m[0]/c["settings"]["startingBalance"],int(wallet<=2*cost)]

def fit_value(rows):
    rows=list({(r["s"],r["cid"]):r for r in rows}.values())
    train,test = [],[]
    for r in rows:
        c = r["case"]
        sample = features(r["m"],c),worth(r["scores"][0])/1e6
        (test if c["map_seed"]%5==0 else train).append(sample)
    n = len(VALUE_TERMS)
    if len(train)<n or not test:
        return None
    normal = [[sum(x[i]*x[j] for x,_ in train)+(.1 if i==j else 0) for j in range(n)]
              +[sum(x[i]*y for x,y in train)] for i in range(n)]
    for i in range(n):
        pivot = max(range(i,n),key=lambda j:abs(normal[j][i]))
        if not math.isfinite(normal[pivot][i]) or abs(normal[pivot][i])<1e-12:
            return None
        normal[i],normal[pivot] = normal[pivot],normal[i]
        normal[i] = [v/normal[i][i] for v in normal[i]]
        for j in range(n):
            if j!=i:
                normal[j] = [a-normal[j][i]*b for a,b in zip(normal[j],normal[i])]
    beta = [r[-1] for r in normal]
    errors = [sum(a*b for a,b in zip(beta,x))-y for x,y in test]
    avg = mean(y for _,y in test)
    total = sum((y-avg)**2 for _,y in test)
    return dict(beta=beta,train=len(train),test=len(test),mae=mean(map(abs,errors))*1e6,
                train_maps=len({r["case"]["map_seed"] for r in rows if r["case"]["map_seed"]%5}),
                test_maps=len({r["case"]["map_seed"] for r in rows if r["case"]["map_seed"]%5==0}),
                r2=1-sum(e*e for e in errors)/total if total else None)

def predict(model,m,c):
    if not model:
        return None
    return sum(a*b for a,b in zip(model["beta"],features(m,c)))*1e6

def conditional_trials(rows):
    observed={(r["cid"],r["s"]):r for r in rows if r["stage"]==5 and not r["extra"]}
    samples=defaultdict(list)
    varied=defaultdict(list)
    for (cid,key),r in observed.items():
        spec=r["spec"]
        if not spec.get("rules"):
            continue
        rule=spec["rules"][0]
        base={k:v for k,v in spec.items() if k!="rules"}
        alternate=base|{"genes":base["genes"]|{rule["key"]:rule["option"]}}
        alternate["genes"]={k:v for k,v in alternate["genes"].items() if v!=CENTER[k]}
        controls=[observed.get((cid,sid(s))) for s in (base,alternate)]
        if not all(controls):
            continue
        if r["case"]["settings"]["publicStoreVisibility"]:
            continue
        def quality(v):
            return v["ratio"] if v["scores"][0]>=0 else -1
        collection=samples if r["case"]["mark"]=="known" else varied
        collection[key].append((r,*(quality(r)-quality(b) for b in controls)))
    result=[]
    for k,records in sorted(samples.items()):
        r=records[0][0]
        left=[x[1] for x in records]
        right=[x[2] for x in records]
        stress=varied[k]
        safe=bool(stress) and all(rec["scores"][0]>0 for rec,_,_ in stress)
        for side in (1,2):
            losses=[-rec[side] for rec in stress]
            if losses and mean(losses)-interval(losses)>.5:
                safe=False
        result.append((k,r["spec"]["rules"][0],len(left),mean(left),mean(right),
                       mean(left)>interval(left) and mean(right)>interval(right) and safe,len(stress)))
    return result


def auction_disqualifications(rows):
    return {r["s"] for r in rows if r["auction"] and r["m"][9]==0
            and not r["case"]["settings"]["publicStoreVisibility"]}

def choose(rows, auction_failures=()):
    from .cases import stress_field,field_label
    rows=[r for r in rows if not r["case"]["settings"]["publicStoreVisibility"]]
    labels=behavior_labels(rows)
    failures=set(auction_failures)|{r["s"] for r in rows if r["scores"][0]<0 or worth(r["scores"][0])==0}
    support=ordinary_support(rows)
    eligible=[r for r in rows if r["stage"]==4] or rows
    groups=defaultdict(lambda:defaultdict(dict))
    guard_groups=defaultdict(lambda:defaultdict(dict))
    control_regions={r["cid"]:region(r) for r in rows if r["spec"]=={"genes":{}} and r["case"]["field"]=="pressure"}
    for r in eligible:
        c=r["case"]
        if stress_field(c):
            continue
        if c["field"]=="pressure":
            # Conditioning each challenger on its OWN purchases selects on
            # the outcome. Anchor a comparison to the centre on the same case.
            cell=control_regions.get(r["cid"])
            if cell not in support:
                continue
            field="pressure "+str(cell)
        else:
            field=field_label(c)
        target=groups if c["mark"]=="known" else guard_groups
        target[field][r["s"]][r["cid"]]=r["ratio"]
    by=defaultdict(list)
    for cohort,is_guard in ((groups,False),(guard_groups,True)):
        for field,items in cohort.items():
            for s,data in items.items():
                regret=0
                paired=False
                for other,control in items.items():
                    if labels[other]==labels[s]:
                        continue
                    shared=data.keys() & control.keys()
                    if not shared:
                        continue
                    paired=True
                    diff=[control[k]-data[k] for k in shared]
                    regret=max(regret,mean(diff))
                    # An alternate's clear half-point advantage across at least
                    # three varied maps constitutes a measured guard collapse.
                    if is_guard and mean(diff)-interval(diff)>.5:
                        failures.add(s)
                if paired and not is_guard:
                    by[s].append((field,regret,mean(data.values())))
    # Admit comparable field support before applying the contest ordering.
    clean=[s for s in by if s not in failures]
    coverage=max((len(by[s]) for s in clean),default=0)
    order=sorted(by,key=lambda s:(s in failures,len(by[s])<coverage,max(v[1] for v in by[s]),-mean(v[2] for v in by[s]),s))
    marks=defaultdict(set)
    maps=defaultdict(set)
    for r in rows:
        marks[r["s"]].add(r["case"]["mark"])
        if r["case"]["mark"]=="known":
            maps[r["s"]].add(r["case"]["map_seed"])
    best=next((s for s in order if s in clean and len(maps[s])>=3 and len(marks[s])==2
               and len(by[s])==coverage),None)
    return best,order,by,failures

def ordinary_support(rows):
    from .cases import stress_field
    return {region(r) for r in rows if r["case"]["field"]!="pressure" and r["case"]["mark"]=="known"
            and r["spec"] in ({"genes":{}},{"fixed":"ours"}) and not stress_field(r["case"])}

def contest_regret(rows, failures):
    """Compare three-map ranks only for a pair that faced identical cases."""
    groups=defaultdict(lambda:defaultdict(dict))
    guard_seen={r["s"] for r in rows if r["case"]["mark"]=="varied"
                and not r["case"]["settings"]["publicStoreVisibility"]}
    population=[r for r in rows if r["stage"]==4]
    labels=behavior_labels(population)
    from .cases import stress_field,field_label
    support=ordinary_support(population)
    controls={r["cid"]:region(r) for r in population if r["spec"]=={"genes":{}}}
    for r in population:
        c=r["case"]
        if c["mark"]!="known" or stress_field(c):
            continue
        if c["field"]=="pressure":
            cell=controls.get(r["cid"])
            if cell not in support:
                continue
            field="pressure "+str(cell)
        else:
            field=field_label(c)
        groups[field][r["s"]][r["cid"]]=r
    outcomes=defaultdict(dict)
    for field,items in groups.items():
        names=sorted(items)
        for i,k in enumerate(names):
            left=items[k]
            for other in names[i+1:]:
                if labels[k]==labels[other]:
                    continue
                right=items[other]
                shared=sorted(left.keys() & right.keys())
                if len(shared)<3:
                    continue
                a=series([left[c] for c in shared],normalized=True)
                b=series([right[c] for c in shared],normalized=True)
                if not a:
                    continue
                difference=mean(a)-mean(b)
                for strategy,delta,values in ((k,difference,a),(other,-difference,b)):
                    record=outcomes[strategy].setdefault(field,[0,0,[]])
                    record[0]=max(record[0],delta)
                    record[1]=max(record[1],len(values))
                    record[2].append(mean(values))
    candidates=[k for k,fields in outcomes.items() if k not in failures and k in guard_seen
                and {"mixed","blind","weak"}<=fields.keys()]
    if not candidates:
        return None,outcomes
    max_fields=max(len(outcomes[k]) for k in candidates)
    comparable=[k for k in candidates if len(outcomes[k])==max_fields]
    return min(comparable,key=lambda k:(max(x[0] for x in outcomes[k].values()),
                                        mean(mean(x[2]) for x in outcomes[k].values()),k)),outcomes


