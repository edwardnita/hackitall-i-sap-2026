"""Generate the atlas tables directly from published plans and compact result shards."""
from collections import Counter, defaultdict
from itertools import product
from math import log, sqrt
from statistics import mean
from .analysis import (fit_value, guard, interval, metrics, predict, rank_candidates,
                       region, sid, stratum_key, surviving, worth)
from .cases import FLAGS,HIDDEN,MAP_AXES,ROOT,FIXED,cached_map
from .design import wire
from .genome import BLOCKS,OPTIONS,RANGES,CENTER
from .match import METRICS
from .pressure import PARAMS,CATEGORIES,parameters
from .storage import Pool,folders

def table(lines,heading,cols,data):
    lines.extend(["","## "+heading,"","| "+" | ".join(cols)+" |","|"+"---|"*len(cols)])
    n=0
    for row in data:
        lines.append("| "+" | ".join(str(x).replace("|","&#124;") for x in row)+" |")
        n+=1
    if not n:
        lines.append("| No observations "+"| — "*(len(cols)-1)+"|")

def tally(values):
    return ", ".join(f"{k} × {v}" for k,v in sorted(values.items(),key=lambda x:str(x[0])))

def decimal(val,d=3):
    return "—" if val is None else f"{val:.{d}f}"

def pct(val):
    return "—" if val is None else f"{val:.1%}"

def bins(values,lo,hi,steps,logarithmic=False):
    counts=[0]*steps
    for v,n in values.items():
        pos=(log(max(v,lo)/lo)/log(hi/lo) if logarithmic else (v-lo)/(hi-lo)) if hi!=lo else 0
        counts[max(0,min(steps-1,int(steps*pos)))]+=n
    return " / ".join(map(str,counts))

def case_coverage(rows):
    counts=Counter(r["cid"] for r in rows)
    # Weight by matches, including only samples with that setting varied where indicated.
    cases={r["cid"]:r["case"] for r in rows}
    def values(fn,pred=lambda c:True):
        v=Counter()
        for k,c in cases.items():
            if pred(c):
                v[fn(c)]+=counts[k]
        return v
    for k in ("family","shape","teams","mark","field","seat","layout"):
        v=values(lambda c:c[k],lambda c:k!="layout" or c["field"]=="pressure")
        yield k,", ".join(map(str,sorted(v,key=str))),len(v),tally(v)
    for k in ("playingTicks","auctionStrategy","auctionRoundDurationSeconds",*FLAGS):
        v=values(lambda c:c["settings"][k])
        yield k,", ".join(map(str,sorted(v,key=str))),len(v),tally(v)
    for k,(lo,hi) in HIDDEN.items():
        v=values(lambda c:c["settings"][k],lambda c:c["mark"]=="varied")
        normals=values(lambda c:c["settings"][k],lambda c:c["mark"]=="known")
        yield k+" (known)",", ".join(map(str,sorted(normals))),len(normals),tally(normals)
        yield k+" (varied)",f"{lo}–{hi}",4,bins(v,lo,hi,4)
    for k,(lo,hi) in MAP_AXES.items():
        v=values(lambda c:c["params"][k],lambda c:k in c["params"])
        yield "map "+k,f"{lo}–{hi}",4,bins(v,lo,hi,4)
    for k in ("allow_monopoly","allow_duopoly","allow_complete_shelf"):
        v=values(lambda c:c["params"][k],lambda c:k in c["params"])
        yield "map "+k,"false, true",2,tally(v)
    # Match counts by band for numeric pressure parameters. Mixed fields can visit several
    # bins in one match, which counts once per visited bin.
    p_bins=defaultdict(Counter)
    levels=defaultdict(set)
    for cid,c in cases.items():
        if c["field"]!="pressure":
            continue
        visited=defaultdict(set)
        for seat in range(c["teams"]-1):
            p=parameters(c.get("pressure_seed",c["seed"]),c["index"],c["cell"],c["layout"],seat,c["teams"]-1,c.get("refine"))
            if "auction_grid" in c:
                p["cash"]=c["auction_grid"]/100
                p["basis"]="cash"
            for k,(lo,hi,lg) in PARAMS.items():
                v=p[k]
                t=log(max(lo,v)/lo)/log(hi/lo) if lg else (v-lo)/(hi-lo)
                visited[k].add(min(3,max(0,int(4*t))))
            for k in (*CATEGORIES,"basis","wanted"):
                visited[k].add(str(p[k]))
        if c.get("refine"):
            levels[c["refine"][0]].add(str(c["refine"][1]))
        for k,tags in visited.items():
            for tag in tags:
                p_bins[k][tag]+=counts[cid]
    for k,(lo,hi,lg) in PARAMS.items():
        yield "pressure "+k,f"{lo}–{hi} "+("geometric" if lg else "linear"),"4"+(" + halves of "+",".join(sorted(levels[k])) if levels[k] else ""),"/".join(str(p_bins[k][n]) for n in range(4))
    for k,options in dict(CATEGORIES,basis=("cash","value"),wanted=(0,1,2)).items():
        yield "pressure "+k,", ".join(map(str,options)),len(options),tally(p_bins[k])

def intervention_rules(rows):
    """Compare two policies on the same case, differing in exactly one switch."""
    groups=defaultdict(dict)
    for r in rows:
        if r["stage"]==5 and not r["extra"]:
            groups[r["cid"]][r["s"]]=r
    diffs=defaultdict(list)
    for g in groups.values():
        members=sorted(g.values(),key=lambda r:r["s"])
        for i,a in enumerate(members):
            for b in members[i+1:]:
                ga=CENTER|a["spec"].get("genes",{})
                gb=CENTER|b["spec"].get("genes",{})
                keys=[k for k in ga if ga[k]!=gb[k]]
                if len(keys)!=1 or a["spec"].get("fine")!=b["spec"].get("fine"):
                    continue
                k=keys[0]
                x,y=sorted((ga[k],gb[k]))
                change=(b["ratio"]-a["ratio"])*(1 if ga[k]==x else -1)
                c=a["case"]
                m=cached_map(c["family"],c["map_seed"],c["teams"],wire(c["params"]))[0]
                outlets=len(m["stores"])/c["teams"]
                capacity=sum(s["capacityPerTick"] for s in m["suppliers"])
                pop=sum(z["population"] for z in m["zones"])
                cells=[f"outposts/team {'≥' if outlets>=2 else '<'} 2",
                       f"list capacity/population {'≥' if capacity>=pop else '<'} 1",
                       "public rival prices "+("visible" if c["settings"]["publicStoreVisibility"] else "hidden")]
                if k not in BLOCKS["auction"]:
                    # Auction outcomes are settled before either trading treatment.
                    cells.append("mean closing price "+("≥" if a["m"][0]*10>=c["settings"]["startingBalance"] else "<")+" 10% of starting cash")
                    cells.append("rival stores sharing zones "+("≥" if a["m"][4]>=3 else "<")+" 3")
                for condition in cells:
                    diffs[k,x,y,condition].append(change)
    rules=[]
    for (k,x,y,condition),vals in sorted(diffs.items()):
        avg=mean(vals)
        if abs(avg)>interval(vals):
            rules.append([condition,k,y if avg>0 else x,len(vals),decimal(abs(avg)),decimal(interval(vals))])
    return rules

def population(rows):
    """Share regression for each focal policy on observed mixes (ridge on the simplex).
    Invasion estimates supply the prior. Report support with every estimate.
    """
    values=defaultdict(list)
    mixes=defaultdict(list)
    for r in rows:
        c=r["case"]
        if c["field"]=="invasion":
            values[r["s"],sid(c["rivals"][0])].append(r["ratio"])
        if c["field"]=="population":
            mixes[r["s"]].append((Counter(sid(s) for s in c["rivals"]),r["ratio"]))
    names=sorted({x for x,_ in values}|set(mixes))
    matrix={}
    for x in names:
        data={y:mean(values[x,y]) for y in names if values.get((x,y))}
        if not data:
            continue
        baseline=mean(data.values())
        w={y:data.get(y,baseline) for y in names}
        # Coordinate descent minimises squared mix error plus shrinkage to the pair table.
        obs=[({k:n/sum(c.values()) for k,n in c.items()},v) for c,v in mixes[x]]
        for _ in range(10):
            for y in names:
                residual=sum(cs.get(y,0)*(v-sum(w.get(z,baseline)*f for z,f in cs.items() if z!=y)) for cs,v in obs)
                w[y]=(data.get(y,baseline)+residual)/(1+sum(cs.get(y,0)**2 for cs,_ in obs))
        matrix[x]=w
    complete=sorted(k for k in matrix if all(values.get((k,y)) for y in matrix))
    if not complete:
        return values,mixes,[],0
    shares={x:1/len(complete) for x in complete}
    for _ in range(200):
        fitness={x:sum(shares[y]*matrix[x][y] for y in shares) for x in shares}
        step={x:shares[x]*(.1+fitness[x]) for x in shares}
        total=sum(step.values())
        shares={x:v/total for x,v in step.items()}
    return values,mixes,sorted(shares.items(),key=lambda a:-a[1]),len(complete)

def choose(rows):
    failures={r["s"] for r in rows if r["scores"][0]<0 or worth(r["scores"][0])==0}
    support={region(r) for r in rows if r["case"]["field"]!="pressure" and r["case"]["mark"]=="known"}
    eligible=[r for r in rows if r["stage"]==4 and not r["extra"]] or rows
    groups=defaultdict(lambda:defaultdict(dict))
    guard_groups=defaultdict(lambda:defaultdict(dict))
    for r in eligible:
        c=r["case"]
        if c["field"]=="pressure" and region(r) not in support:
            continue
        target=groups if c["mark"]=="known" else guard_groups
        target[stratum_key(r)][r["s"]][r["cid"]]=r["ratio"]
    by=defaultdict(list)
    for cohort,is_guard in ((groups,False),(guard_groups,True)):
        for field,items in cohort.items():
            for s,data in items.items():
                regret=0
                paired=False
                for other,control in items.items():
                    if other==s:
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
    best=next((s for s in order if s in clean),None)
    return best,order,by,failures

def write_report(dirs,in_dir,destination=None):
    pool=Pool()
    sources=folders(dirs,in_dir)
    pool.discover(sources)
    pool.scan(sources,seconds=float("inf"))
    all_rows=pool.resolved()
    rows=[r for r in all_rows if not r["auction"]]
    auction=[r for r in all_rows if r["auction"]]
    chosen,ranking,regrets,failures=choose(rows)
    machines=Counter(r["machine"] for r in all_rows)
    dup=sum(len(v)-1 for v in pool.rows.values())
    lines=["# Strategy atlas tables","",f"{len(rows):,} full matches and {len(auction):,} auction-only matches. "
           f"{sum(r['extra'] for r in all_rows):,} extras. {dup:,} duplicate submissions. "
           f"{len(pool.conflicts)} disagreements. Quarantined machines: {', '.join(sorted(pool.bad)) or 'none'}.",
           "",f"Provisional known-case choice: **{chosen or 'no eligible strategy'}**. "
           "Coverage, paired regret and competition sample sizes below determine how much weight to give it."]
    table(lines,"Pooled contributions",("Machine","Distinct units credited"),sorted(machines.items()))
    if pool.conflicts:
        table(lines,"Conflicting submissions",("Plan","Unit","Machines"),
              [(p,u,", ".join(sorted(pool.rows[p,u]))) for p,u in sorted(pool.conflicts,key=str)])
    for_stage=defaultdict(list)
    for p in pool.plans.values():
        if p["stage"]:
            for_stage[p["stage"]].append(p)
    table(lines,"Stage completion",("Stage","Plans","Units completed","Planned","Share with ≥1 match"),
          [(s,len(ps),sum(len(pool.done(p)) for p in ps),sum(len(p["units"]) for p in ps),
            pct(sum(len(pool.done(p)) for p in ps)/sum(len(p["units"]) for p in ps)))
           for s,ps in sorted(for_stage.items())])
    specs={r["s"]:r["spec"] for r in all_rows}
    opts=surviving(rows)
    table(lines,"Surviving screen options",("Block","Switch","Options retained"),
          [(b,k,", ".join(opts[k])) for b,keys in BLOCKS.items() for k in keys])
    table(lines,"Case and pressure coverage",("Dimension","Range or categories","Steps","Matches per step"),
          case_coverage(all_rows))
    lines+=["","Numeric case bins run from low to high. Mixed fields can count in several parameter bins. "
            "Map presets contribute their family counts. Event ordering inside each game is sampled."]
    counter=Counter(tuple(r["case"]["cell"]) for r in rows if r["case"]["field"]=="pressure")
    table(lines,"Requested pressure combinations",("Auction","Drills","Retail","Full matches"),
          [(a,d,z,counter[a,d,z]) for a,d,z in product(range(4),repeat=3)])
    group=defaultdict(list)
    for r in rows:
        for axis in ("field","family","shape"):
            group[r["case"]["mark"],axis,r["case"][axis],r["s"]].append(r)
    for mark in ("known","varied"):
        data=[]
        buckets=defaultdict(list)
        for (m,axis,value,s),records in group.items():
            if m==mark:
                buckets[axis,value].append((s,metrics(records)))
        for (axis,value),strategies in sorted(buckets.items()):
            for s,x in sorted(strategies,key=lambda a:(a[1]["dnq"]>0,-a[1]["mean"],a[0]))[:10]:
                data.append((axis,value,s,x["n"],pct(x["dnq"]/x["n"]),x["triples"],decimal(x["rank"],2),
                             pct(x["top3"]),pct(x["top7"]),decimal(x["mean"]),decimal(x["p10"])))
        table(lines,mark.capitalize()+" settings",("Split","Value","Strategy","Rounds","DNQ","Triples","Rank","Top 3","Top 7","Mean / best","P10 / best"),data)
    lines+=["","Three-round competitions sum net worth by anonymous seat and classify any missed outpost below every clean team. "
            "Overlapping triples use distinct maps of the same team count. A dash means fewer than three maps. Ratios are capped at two."]
    table(lines,"Worst-field regret",("Strategy","Known field types","Worst paired regret","Mean field ratio","Any DNQ or ruin"),
          [(s,len(regrets[s]),decimal(max(v[1] for v in regrets[s])),decimal(mean(v[2] for v in regrets[s])),s in failures)
           for s in ranking])
    regions=defaultdict(lambda:defaultdict(list))
    for r in rows:
        if r["case"]["field"]=="pressure":
            regions[region(r)][r["s"]].append(r)
    data=[]
    for cell,items in sorted(regions.items()):
        means={s:mean(r["ratio"] for r in rs) for s,rs in items.items()}
        best=max(means,key=means.get)
        data.append((cell,sum(map(len,items.values())),best,decimal(means[best]),decimal(means.get(chosen)),
                     decimal(max(0,1-means[best]))))
    table(lines,"Measured pressure map",("Auction, drills, retail","Rounds","Best observed","Mean / best rival","Choice / rival","Best shortfall"),data)
    lines+=["","Auction bins use closing prices at 3%, 15% and 40% of starting cash. Drill bins use remaining list-price capacity at 85%, 55% and 20%. "
            "Retail bins use the cheapest neighbouring quote at 90%, 65% and 35% of reservation. Empty neighbourhoods occupy the lowest retail bin."]
    values,mixes,shares,n=population([r for r in rows if r["case"]["mark"]=="known"])
    table(lines,"Invasion table",("Invader","Resident","Known rounds","Mean / best"),[(x,y,len(v),decimal(mean(v))) for (x,y),v in sorted(values.items()) if v])
    table(lines,"Population response",("Strategy","Measured mixtures"),[(s,len(v)) for s,v in sorted(mixes.items())])
    lines+=["",f"Replicator shares on the complete measured submatrix ({n} strategies): "+
            (", ".join(f"{k} {v:.1%}" for k,v in shares if v>.001) or "insufficient pair coverage") + "."]
    model=fit_value(rows)
    lines+=["","## Auction value model",""]
    if model:
        lines+=[f"Ridge fit on {model['train']} rounds. Held-out map seeds: {model['test']} rounds, mean absolute error "
                f"{model['mae']:,.0f} credits, R² {decimal(model['r2'])}.",
                "", "Weights in millions of credits for intercept, sites, customers/500, shelf/1000, capacity/10000, cash/100000, "
                "neighbours/10 and customers × cash: "+", ".join(decimal(v) for v in model["beta"])+"."]
    else:
        lines+=["Insufficient independent training and evaluation maps."]
    candidates=defaultdict(list)
    for r in auction:
        if model:
            candidates[r["cid"]].append((predict(model,r["m"],r["case"]),r))
    table(lines,"Auction cap trials",("Strategy","First cap/cash","Second cap/cash","Value cutoff","Deadline guard (ms)","Paired predicted hindsight loss"),
          [(s,sp["fine"].get("first_cap"),sp["fine"].get("second_cap"),sp["fine"].get("site_quantile"),sp["fine"].get("bid_guard_ms"),
            round(mean(losses))) for s,sp,losses in auction_losses(candidates,specs)])
    cap_samples=defaultdict(list)
    for r in auction:
        if len(r["m"])==len(METRICS)+7:
            left,seekers,prior,cash,people,bid,owned=r["m"][-7:]
            # The best setting for the same field predicts the ex post opportunity cost.
            contenders=candidates.get(r["cid"],[])
            if not contenders:
                continue
            best=max(v for v,_ in contenders)
            value=predict(model,r["m"],r["case"])
            key=(left,seekers,prior,cash,people,owned)
            f=r["spec"].get("fine",{})
            axis="first_cap" if not owned else "second_cap"
            if axis in f:
                cap=min(cash,round(f[axis]*r["case"]["settings"]["startingBalance"]))
                cap_samples[key].append((best-value,cap,bid))
    table(lines,"Bid rule on sampled open lots",("Lots left","Storeless teams","Mean paid so far","Cash","Immediate customer estimate",
          "Sites owned","Sampled cap with smallest predicted regret","Accepted bid","Predicted credit loss"),
          [(*key,best[1],best[2],round(best[0])) for key,v in sorted(cap_samples.items())
           if len({x[1] for x in v})>1 for best in [min(v)]])
    lines+=["","Cap is the configured cash ceiling before slot, affordability and qualification adjustments. "
            "Hindsight compares the sampled settings against the same rivals on the same map. It uses out-of-sample-checked predictions."]
    table(lines,"Map and hidden-setting sensitivity",("Dimension","Range","Comparable strategies","Common known or varied cases","Leading strategy","Leader ratio"),
          sensitivity(rows))
    table(lines,"Calibrating the pressure fields",("Resident strategy","Uniform-resident matches","Measured cells","Reached by pressure fields"),
          calibration(rows))
    table(lines,"Observable switch rules",("Condition","Switch","Option","Pairs","Mean ratio gain","95% half-width"),intervention_rules(rows))
    table(lines,"Strategy lookup",("ID","Fixed policy or non-default genes"),[(s,wire(specs[s])) for s in sorted(specs)])
    path=destination or ROOT/"docs/reviews/atlas-tables.md"
    path.write_text("\n".join(lines)+"\n",encoding="utf-8")
    print(f"{len(rows)} full matches, {len(auction)} auctions, {path}")
    return lines

def auction_losses(cases,specs):
    loss=defaultdict(list)
    for values in cases.values():
        if len({r["s"] for _,r in values})<2:
            continue
        best=max(v for v,r in values)
        for v,r in values:
            loss[r["s"]].append(best-v)
    return [(s,specs[s],v) for s,v in sorted(loss.items(),key=lambda a:mean(a[1])) if "fine" in specs[s]]


def sensitivity(rows):
    groups=defaultdict(lambda:defaultdict(dict))
    for r in rows:
        c=r["case"]
        if r["stage"] not in (3,4,5):
            continue
        if c["mark"]=="varied":
            for k,(lo,hi) in HIDDEN.items():
                cut=(lo+hi)/2
                tag=("<" if c["settings"][k]<cut else "≥")+decimal(cut,2)
                groups[k,tag][r["s"]][r["cid"]]=r["ratio"]
            for k in FLAGS:
                groups[k,c["settings"][k]][r["s"]][r["cid"]]=r["ratio"]
        if c["mark"]=="known" and c["family"]=="sampled":
            for k,(lo,hi) in MAP_AXES.items():
                if k not in c["params"]:
                    continue
                cut=(lo+hi)/2
                tag=("<" if c["params"][k]<cut else "≥")+decimal(cut,2)
                groups["map "+k,tag][r["s"]][r["cid"]]=r["ratio"]
    for (name,tag),g in sorted(groups.items(),key=lambda x:str(x[0])):
        by_case=defaultdict(dict)
        for s,values in g.items():
            for cid,v in values.items():
                by_case[cid][s]=v
        # Compare equally exposed competitors in the largest common cohort.
        cohorts=defaultdict(list)
        for vals in by_case.values():
            if len(vals)>=2:
                cohorts[tuple(sorted(vals))].append(vals)
        if cohorts:
            contestants,data=max(cohorts.items(),key=lambda a:(len(a[1]),len(a[0])))
            scores={s:mean(v[s] for v in data) for s in contestants}
            best=max(scores,key=scores.get)
            yield name,tag,len(contestants),len(data),best,decimal(scores[best])
        else:
            yield name,tag,0,0,"—","—"

def calibration(rows):
    cells={region(r) for r in rows if r["case"]["field"]=="pressure"}
    residents=defaultdict(list)
    for r in rows:
        c=r["case"]
        if c["field"]=="invasion" and len(c["rivals"])==1:
            residents[sid(c["rivals"][0])].append(region(r))
    for s in sorted(set(FIXED)|set(residents)):
        tested=residents.get(s,[])
        reached=sum(c in cells for c in tested)
        yield s,len(tested),", ".join(map(str,sorted(set(tested)))) or "—",f"{reached}/{len(tested)}"
