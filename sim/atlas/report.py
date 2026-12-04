"""Generate the atlas tables directly from published plans and compact result shards."""
from collections import Counter, defaultdict
from itertools import product
from math import log, sqrt
from statistics import mean
from .analysis import (VALUE_TERMS, auction_disqualifications, choose, comparison_background, contest_regret,
                       conditional_trials, fit_value, interval, metrics, predict, region, sid, surviving)
from .cases import FLAGS,HIDDEN,KNOWN_SETTINGS,MAP_AXES,ROOT,FIXED,FAMILIES,cached_map,case,field_for_case,field_label,hackathon_mix
from .design import wire
from .genome import BLOCKS,OPTIONS,RANGES,CENTER,numeric_decisions
from .match import METRICS
from .pressure import PARAMS,CATEGORIES,PROFILES,parameters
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
    categories=dict(family=(*sorted(FAMILIES),"sampled"), shape=("sunday","robustness"),teams=(8,12,20),
                    absent=(0,1,2), mark=("known","varied"),seat=("first","seeded","last"),
                    field=("mixed","blind","weak","hostile","invasion","population","pressure"),
                    layout=("uniform","mixed","concentrated"))
    settings=dict(playingTicks=(50,300,400,500,600,700,1800),auctionStrategy=("SEQUENTIAL","ZONE_PARALLEL"),
                  auctionRoundDurationSeconds=(3,5,10),**{k:(False,True) for k in FLAGS})
    for k,options in (categories|settings).items():
        v=values(lambda c:c["settings"][k] if k in settings else c[k],
                 lambda c:k!="layout" or c["field"]=="pressure")
        yield k,", ".join(map(str,options)),len(options)," / ".join(str(v[n]) for n in options)
    sunday=values(lambda c:round(c["teams"]*c["params"]["outposts_per_team"]),lambda c:c["shape"]=="sunday")
    yield "Sunday outposts","38, 40",2,f"{sunday[38]} / {sunday[40]}"
    for k,(lo,hi) in HIDDEN.items():
        v=values(lambda c:c["settings"][k],lambda c:c["mark"]=="varied")
        normals=values(lambda c:c["settings"][k],lambda c:c["mark"]=="known")
        allowed=KNOWN_SETTINGS[k]
        yield k+" (known)",", ".join(map(str,allowed)),len(allowed)," / ".join(str(normals[v]) for v in allowed)
        yield k+" (varied)",f"{lo}–{hi}",4,bins(v,lo,hi,4)
    for k,(lo,hi) in MAP_AXES.items():
        v=values(lambda c:c["params"][k],lambda c:k in c["params"])
        yield "map "+k,f"{lo}–{hi}",4,bins(v,lo,hi,4)
    for k in ("allow_monopoly","allow_duopoly","allow_complete_shelf"):
        v=values(lambda c:c["params"][k],lambda c:k in c["params"])
        yield "map "+k,"false, true",2,f"{v[False]} / {v[True]}"
    # Match counts by band for numeric pressure parameters. Mixed fields can visit several
    # bins in one match, which counts once per visited bin.
    p_bins=defaultdict(Counter)
    levels=defaultdict(set)
    for cid,c in cases.items():
        if c["field"]!="pressure":
            continue
        visited=defaultdict(set)
        for seat in range(c["teams"]-1):
            p=parameters(c.get("pressure_seed",c["seed"]),c["index"],c["cell"],c["layout"],seat,c["teams"]-1,c.get("refine"),c.get("profile"),c.get("allocation"))
            if "auction_grid" in c:
                p["cash"]=c["auction_grid"]/100
                p["basis"]="cash"
            for k,(lo,hi,lg) in PARAMS.items():
                v=p[k]
                t=log(max(lo,v)/lo)/log(hi/lo) if lg else (v-lo)/(hi-lo)
                visited[k].add(min(3,max(0,int(4*t))))
            for k in (*CATEGORIES,"basis","wanted","profile"):
                visited[k].add(str(p[k]))
        if c.get("refine"):
            levels[c["refine"][0]].add(str(c["refine"][1]))
        for k,tags in visited.items():
            for tag in tags:
                p_bins[k][tag]+=counts[cid]
    for k,(lo,hi,lg) in PARAMS.items():
        yield "pressure "+k,f"{lo}–{hi} "+("geometric" if lg else "linear"),"4"+(" + halves of "+",".join(sorted(levels[k])) if levels[k] else ""),"/".join(str(p_bins[k][n]) for n in range(4))
    for k,options in dict(CATEGORIES|{"movement":(*CATEGORIES["movement"],"pulse","adaptive")},basis=("cash","value"),wanted=(0,1,2),profile=(*PROFILES,"separate_roles")).items():
        yield "pressure "+k,", ".join(map(str,options)),len(options)," / ".join(str(p_bins[k][str(x)]) for x in options)

def gene_coverage(rows):
    from ..run_match import stable_seed
    values=defaultdict(Counter)
    halves=Counter()
    for r in rows:
        c=r["case"]
        if c.get("refine") and c["field"]=="pressure":
            key,j,n=c["refine"]
            halves["rival "+key,j*2+c["index"]%2,2*n]+=1
        spec=r["spec"]
        if "genes" not in spec:
            continue
        genes=spec["genes"]
        fine=spec.get("fine",{})
        nums=numeric_decisions(genes,fine,stable_seed("private decisions",c["seed"],1))
        for k,v in nums.items():
            if k=="premium" and genes.get("offer")!="premium":
                continue
            if k in ("price_premium","undercut") and genes.get("price")!=("premium" if k=="price_premium" else k):
                continue
            values[k][v]+=1
        for key,pair in fine.items():
            if key.startswith("band_"):
                halves["our "+key[5:],*pair]+=1
    for k,(lo,hi) in RANGES.items():
        n=4 if k in ("premium","undercut","price_premium") else 3
        yield "our "+k,f"{lo}–{hi}",n,bins(values[k],lo,hi,n,k in ("volume","cover","reserve"))
    for (name,j,n),count in sorted(halves.items()):
        source,key=name.split()
        lo,hi=(RANGES[key] if source=="our" else PARAMS[key][:2])
        geometric=key in ("volume","cover","reserve") if source=="our" else PARAMS[key][2]
        def edge(i):
            return lo*(hi/lo)**(i/n) if geometric else lo+(hi-lo)*i/n
        yield name+" refined",f"{edge(j):.6g}–{edge(j+1):.6g}",f"{j+1} of {n}",count


def intervention_rules(rows):
    """Compare two policies on the same case, differing in exactly one switch."""
    groups=defaultdict(dict)
    for r in rows:
        if r["stage"]==5 and not r["extra"] and not r["spec"].get("rules") and r["case"]["mark"]=="known":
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
    for r in {(r["s"],r["cid"]):r for r in rows}.values():
        c=r["case"]
        if c["field"]=="invasion":
            values[r["s"],sid(c["rivals"][0])].append(r["ratio"])
        if c["field"]=="population":
            counts=Counter(sid(s) for s in c["rivals"])
            shares={k:n/sum(counts.values()) for k,n in counts.items()}
            mixes[r["s"]].append((shares,r["ratio"],c["map_seed"]%5==0))
    focal=sorted({x for x,_ in values}|set(mixes))
    names=sorted(set(focal)|{y for _,y in values}|{y for rows in mixes.values() for cs,_,_ in rows for y in cs})
    matrix={}
    errors={}
    for x in focal:
        data={y:mean(values[x,y]) for y in names if values.get((x,y))}
        train=[(cs,v) for cs,v,test in mixes[x] if not test]
        if not data and not train:
            continue
        baseline=mean(data.values()) if data else mean(v for _,v in train)
        w={y:data.get(y,baseline) for y in names}
        for _ in range(10):
            for y in names:
                residual=sum(cs.get(y,0)*(v-sum(w.get(z,baseline)*f for z,f in cs.items() if z!=y)) for cs,v in train)
                w[y]=max(0,min(2,(data.get(y,baseline)+residual)/(1+sum(cs.get(y,0)**2 for cs,_ in train))))
        matrix[x]=w
        errors[x]=[abs(v-sum(w.get(z,baseline)*f for z,f in cs.items())) for cs,v,test in mixes[x] if test]
    # Supplementary benches with missing pairs must not hide a measured
    # subgame. Greedy clique expansion reports a lower bound on its size.
    candidates={x for x in matrix if values.get((x,x))}
    neighbors={x:{y for y in candidates-{x} if values.get((x,y)) and values.get((y,x))} for x in candidates}
    complete=[]
    for first in sorted(candidates):
        group=[first]
        possible=neighbors[first].copy()
        while possible:
            y=min(possible,key=lambda key:(-len(possible & neighbors[key]),key))
            group.append(y)
            possible.intersection_update(neighbors[y])
        if len(group)>len(complete):
            complete=sorted(group)
    if not complete:
        return values,mixes,[],0,matrix,errors
    shares={x:1/len(complete) for x in complete}
    for _ in range(200):
        fitness={x:sum(shares[y]*matrix[x][y] for y in shares) for x in shares}
        step={x:shares[x]*(.1+fitness[x]) for x in shares}
        total=sum(step.values())
        shares={x:v/total for x,v in step.items()}
    return values,mixes,sorted(shares.items(),key=lambda a:-a[1]),len(complete),matrix,errors

def write_report(dirs,in_dir,destination=None):
    pool=Pool()
    sources=folders(dirs,in_dir)
    pool.discover(sources)
    pool.scan(sources,seconds=float("inf"))
    all_rows=pool.resolved()
    rows=[r for r in all_rows if not r["auction"]]
    auction=[r for r in all_rows if r["auction"]]
    auction_failures=auction_disqualifications(auction)
    ratio_leader,ranking,regrets,failures=choose(rows,auction_failures)
    chosen,contests=contest_regret(rows,failures)
    rules=conditional_trials(rows)
    if chosen:
        strategies={r["s"]:r["spec"] for r in rows}
        verified=[(min(a,b),k) for k,rule,n,a,b,promote,stress in rules if promote and k not in failures
                  and sid({axis:v for axis,v in strategies[k].items() if axis!="rules"})==chosen]
        if verified:
            chosen=max(verified)[1]
    machines=Counter(r["machine"] for r in all_rows)
    dup=sum(len(v)-1 for v in pool.rows.values())
    selection=(f"The three-round comparison selects **{chosen}**." if chosen else
               "The three-round comparison needs more shared competitions before it can select a strategy.")
    ratio_summary=(f"The paired ratio leader is **{ratio_leader}**." if ratio_leader else
                   "The paired ratio comparison also needs more evidence.")
    lines=["# Strategy atlas tables","",f"{len(rows):,} full matches and {len(auction):,} auction-only matches. "
           f"{sum(r['extra'] for r in all_rows):,} extras. {dup:,} duplicate submissions. "
           f"{len(pool.conflicts)} disagreements. {len(pool.bad)} quarantined machines.",
           "",selection+" "+ratio_summary+" Coverage, paired regret and competition sample sizes below determine how much weight to give it."]
    if pool.bad:
        lines+=["","The quarantined machine names are "+", ".join(sorted(pool.bad))+"."]
    lines.extend(["",f"The shared request bucket refused {sum(r['m'][17] for r in all_rows):,} focal-team operations across these units."])
    lines.extend(["",f"Auction-only trials observed {len(auction_failures):,} distinct settings that missed qualification with public store visibility off. These settings are excluded from the choice."])
    if chosen:
        selected=next(r["spec"] for r in rows if r["s"]==chosen)
        if selected=={"genes":{}}:
            lines+=["","The selected centre genome uses the original ours auction and trading models with their default decisions."]
        else:
            lines+=["","The selected configuration is `"+wire(selected)+"`."]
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
    replication=[]
    for stage,plans in sorted(for_stage.items()):
        cells=defaultdict(set)
        for p in plans:
            ids=[sid(s) for s in p["specs"]]
            backgrounds=[comparison_background(c) for c in p["cases"]]
            done=pool.done(p)
            for u,(si,ci,auction_only) in enumerate(p["units"]):
                maps=cells[ids[si],backgrounds[ci],auction_only]
                if u in done and len(maps)<3:
                    maps.add(p["cases"][ci]["map_seed"])
        hit=sum(bool(maps) for maps in cells.values())
        replicated=sum(len(maps)>=3 for maps in cells.values())
        replication.append(("ABCDE"[stage-1],len(cells),hit,pct(hit/len(cells)),replicated,pct(replicated/len(cells))))
    table(lines,"Replication of planned comparisons",("Stage","Planned comparisons","One map","Share","Three distinct maps","Share"),
          replication)
    lines+=["","A comparison is a strategy, background, settings mark and match mode. Pressure backgrounds distinguish target cells. Population backgrounds distinguish resident compositions."]
    specs={r["s"]:r["spec"] for r in all_rows}
    opts=surviving(rows)
    table(lines,"Surviving screen options",("Block","Switch","Options retained"),
          [(b,k,", ".join(opts[k])) for b,keys in BLOCKS.items() for k in keys])
    gene_units=Counter(r["s"] for r in rows if "genes" in r["spec"])
    counts=defaultdict(Counter)
    for s,n in gene_units.items():
        for k,v in (CENTER|specs[s]["genes"]).items():
            counts[k][v]+=n
    table(lines,"Configured options in full matches",("Switch","Options in order","Matches per option"),
          [(k,", ".join(options)," / ".join(str(counts[k][v]) for v in options)) for k,options in OPTIONS.items()])
    from .plans import screens
    from math import prod
    taxa=[]
    for p in sorted(for_stage.get(1,[]),key=lambda p:p["ext"])[:1]:
        expected=len(screens(p["key"]))
        encountered={r["s"] for r in rows if r["stage"]==1}
        taxa.append(("A","single and within-block pair genomes",len(encountered),expected))
    for p in sorted(for_stage.get(2,[]),key=lambda p:p["ext"])[:1]:
        for block,axes in BLOCKS.items():
            total=prod(len(p["context"]["options"].get(k,OPTIONS[k])) for k in axes)
            base=p["context"]["base"]["genes"]
            seen={tuple(r["spec"]["genes"].get(k,CENTER[k]) for k in axes) for r in rows
                  if r["kind"]=="factorial" and "genes" in r["spec"] and
                  all(r["spec"]["genes"].get(k,CENTER[k])==base.get(k,CENTER[k]) for k in OPTIONS if k not in axes)}
            taxa.append(("B",block+" factorial",len(seen),total))
    for p in sorted(for_stage.get(3,[]),key=lambda p:p["ext"])[:1]:
        taxa.append(("C","crossed settings",len({r["s"] for r in rows if r["stage"]==3}),prod(map(len,p["context"]["blocks"].values()))))
    for p in sorted(for_stage.get(4,[]),key=lambda p:p["ext"])[:1]:
        n=len(set(FIXED)|{sid(s) for s in p["context"]["finalists"]})
        pairs={(r["s"],sid(r["case"]["rivals"][0])) for r in rows if r["case"]["field"]=="invasion"}
        taxa.append(("D","ordered pairs incl. fixed controls",len(pairs),n*n))
    table(lines,"Design breadth",("Stage","Design","Distinct observed","Full design size"),taxa)
    table(lines,"Case and pressure coverage",("Dimension","Range or categories","Steps","Matches per step"),
          case_coverage(all_rows))
    table(lines,"Genome ranges and refined intervals",("Dimension","Range","Steps","Matches per step"),gene_coverage(all_rows))
    lines+=["","Numeric case bins run from low to high. Mixed fields can count in several parameter bins. "
            "Map presets contribute their family counts. Event ordering inside each game is sampled."]
    counter=Counter(tuple(r["case"]["cell"]) for r in rows if r["case"]["field"]=="pressure")
    table(lines,"Requested pressure combinations",("Auction","Drills","Retail","Full matches"),
          [(a,d,z,counter[a,d,z]) for a,d,z in product(range(4),repeat=3)])
    targets=defaultdict(list)
    for r in rows:
        if "target_cell" in r["case"] and r["spec"]=={"genes":{}}:
            targets[tuple(r["case"]["target_cell"])].append(region(r))
    table(lines,"Extensions targeting sparse measured cells",("Desired auction, drills, retail","Centre trials","Reached as requested","Observed cells"),
          [(target,len(reached),reached.count(target),tally(Counter(reached))) for target,reached in sorted(targets.items())])
    group=defaultdict(list)
    for r in rows:
        for axis in ("field","family","shape"):
            value=field_label(r["case"]) if axis=="field" else r["case"][axis]
            group[r["case"]["mark"],axis,value,r["s"]].append(r)
    for mark in ("known","varied"):
        data=[]
        buckets=defaultdict(list)
        for (m,axis,value,s),records in group.items():
            if m==mark:
                buckets[axis,value].append((s,metrics(records)))
        for (axis,value),strategies in sorted(buckets.items()):
            for s,x in sorted(strategies,key=lambda a:(a[1]["dnq"]>0,-a[1]["mean"],a[0])):
                data.append((axis,value,s,x["n"],pct(x["dnq"]/x["n"]),x["triples"],decimal(x["rank"],2),
                             pct(x["top3"]),pct(x["top7"]),decimal(x["mean"]),decimal(x["p10"])))
        table(lines,mark.capitalize()+" settings",("Split","Value","Strategy","Rounds","DNQ","Triples","Rank","Top 3","Top 7","Mean / best","P10 / best"),data)
    lines+=["","Three-round competitions sum net worth by anonymous seat and classify any missed outpost below every clean team. "
            "Triples keep team count and rival roster fixed. Pressure triples share a target cell and layout. Overlapping triples are dependent. A dash means fewer than three comparable maps. Ratios are capped at two."]
    table(lines,"Worst-field regret",("Strategy","Known field types","Worst paired regret","Mean field ratio","Any DNQ or ruin"),
          [(s,len(regrets[s]),decimal(max(v[1] for v in regrets[s])),decimal(mean(v[2] for v in regrets[s])),s in failures)
           for s in ranking])
    table(lines,"Three-round worst-field regret",("Strategy","Known field","Largest paired rank loss / (teams − 1)","Largest paired triple count","DNQ, ruin or varied collapse"),
          [(k,field,decimal(x[0]),x[1],k in failures) for k,fields in sorted(contests.items()) for field,x in sorted(fields.items())])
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
    control_cells={r["cid"]:region(r) for r in rows if r["case"]["field"]=="pressure" and r["spec"]=={"genes":{}}}
    paired_pressure=defaultdict(lambda:defaultdict(dict))
    for r in rows:
        if r["case"]["mark"]=="known" and r["cid"] in control_cells:
            paired_pressure[control_cells[r["cid"]]][r["s"]][r["cid"]]=r["ratio"]
    comparisons=[]
    for cell,items in sorted(paired_pressure.items()):
        cohort=common_cohort(items)
        if not cohort:
            continue
        scores,matched=cohort
        best=max(scores,key=scores.get)
        comparisons.append((cell,matched,len(scores),best,decimal(scores[best]),decimal(scores.get(chosen)),
                            decimal(max(0,1-scores[best]))))
    table(lines,"Common-case pressure comparison",("Centre-measured region","Shared cases","Compared strategies","Best on shared cases",
           "Best / rival","Choice / rival","Best shortfall"),comparisons)
    lines+=["","The first map groups each player by what it experienced. Buying different sites can change that region. "
            "The common-case map assigns a region using the centre on the same case and compares a shared cohort of challengers."]
    lines+=["","Auction bins use closing prices at 3%, 15% and 40% of starting cash. Drill bins use remaining list-price capacity at 85%, 55% and 20%. "
            "Retail bins use the cheapest neighbouring quote at 90%, 65% and 35% of reservation. Empty neighbourhoods occupy the lowest retail bin."]
    values,mixes,shares,n,response,errors=population([r for r in rows if r["case"]["mark"]=="known"])
    table(lines,"Invasion table",("Invader","Resident","Known rounds","Mean / best"),[(x,y,len(v),decimal(mean(v))) for (x,y),v in sorted(values.items()) if v])
    table(lines,"Population response",("Strategy","Measured mixtures","Held-out mixtures","Held-out mean absolute ratio error"),
          [(k,len(v),len(errors.get(k,[])),decimal(mean(errors[k])) if errors.get(k) else "—") for k,v in sorted(mixes.items())])
    table(lines,"Fitted resident shares",("Focal strategy","Resident","Fitted ratio at 100% resident","Observed invasion rounds"),
          [(x,y,decimal(v),len(values.get((x,y),[]))) for x,w in sorted(response.items()) for y,v in sorted(w.items())])
    examples={}
    for f in ("blind","weak","mixed"):
        c=case("scenario",0,f,sunday=True)|{"absent":0}
        examples[f]=[name for _,name,_ in field_for_case(c,{"genes":{}})[1:]]
    examples["some hostile"]=[sid(s) for s in hackathon_mix("scenario",0,19)]
    forecasts=[]
    for label,roster in examples.items():
        counts=Counter(roster)
        for s,w in sorted(response.items()):
            seen={y for y in counts if values.get((s,y)) or any(not test and y in cs for cs,_,test in mixes[s])}
            support=sum(counts[y] for y in seen)
            estimate=sum(w[y]*n for y,n in counts.items())/len(roster) if counts.keys()<=w.keys() else None
            forecasts.append((label,s,decimal(estimate),f"{support}/{len(roster)}"))
    table(lines,"Hackathon population scenarios",("Generated roster","Focal strategy","Fitted ratio","Seats with measured resident exposure"),forecasts)
    lines+=["","The scenario fields use these generated 19-seat compositions. "+". ".join(
        label+" – "+tally(Counter(roster)) for label,roster in examples.items())+"."]
    lines.extend(["","A mixture prediction weights these coefficients by the 19 residents’ shares. Sparse coefficients shrink toward the invasion estimate or the focal mean."])
    lines+=["",f"Replicator shares on the complete measured submatrix ({n} strategies): "+
            (", ".join(f"{k} {v:.1%}" for k,v in shares if v>.001) or "insufficient pair coverage") + "."]
    if shares:
        payoffs={s:sum(response[s][resident]*mass for resident,mass in shares) for s,_ in shares}
        gain=max(payoffs.values())-sum(payoffs[s]*mass for s,mass in shares)
        lines+=["",f"After 200 updates the best response within that submatrix gains {gain:.4f} ratio points over its population mean. "
                "A positive residual measures the remaining incentive to change strategy."]
    model=fit_value(rows)
    lines+=["","## Auction value model",""]
    if model:
        lines+=[f"Ridge fit on {model['train']} rounds across {model['train_maps']} maps. On {model['test']} rounds across {model['test_maps']} held-out maps, mean absolute error "
                f"{model['mae']:,.0f} credits, R² {decimal(model['r2'])}.",
                "", "The valuation uses public wholesale prices, a 500-tick prior and demand of 1.5 per customer."]
        table(lines,"Auction value coefficients",("Observable term","Weight in millions of credits"),
              [(label,decimal(v)) for label,v in zip(VALUE_TERMS,model["beta"])])
        if (model["r2"] or 0)<=0:
            lines+=["","The held-out fit fails to improve on a constant mean. Its cap losses are diagnostics. Full-match confirmation samples the cap range independently of these predictions."]
    else:
        lines+=["Insufficient independent training and evaluation maps."]
    candidates=defaultdict(list)
    for r in auction:
        if model:
            candidates[r["cid"]].append((predict(model,r["m"],r["case"]),r))
    table(lines,"Auction cap trials",("Strategy","First cap/cash","Second cap/cash","Value cutoff","Deadline guard (ms)","Paired predicted hindsight loss"),
          [(s,sp["fine"].get("first_cap"),sp["fine"].get("second_cap"),sp["fine"].get("site_quantile"),sp["fine"].get("bid_guard_ms"),
            round(mean(losses))) for s,sp,losses in auction_losses(candidates,specs)])
    best_prediction={cid:max(x for x,_ in contenders) for cid,contenders in candidates.items()}
    cap_samples=defaultdict(list)
    for r in auction:
        if len(r["m"])==len(METRICS)+7:
            left,seekers,prior,cash,people,bid,owned=r["m"][-7:]
            # The best setting for the same field predicts the ex post opportunity cost.
            contenders=candidates.get(r["cid"],[])
            if not contenders:
                continue
            best=best_prediction[r["cid"]]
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
    groups=sensitivity_groups(rows)
    table(lines,"Map and hidden-setting sensitivity",("Dimension","Range","Comparable strategies","Common known or varied cases","Leading strategy","Leader ratio"),
          sensitivity(groups))
    table(lines,"Changes in the leading strategy",("Dimension","First range","First winner","Paired cases","Ratio gain",
          "Second range","Second winner","Paired cases","Ratio gain"),choice_changes(groups))
    lines+=["","A change requires the two strategies to exchange the lead on common cases in each range, with both paired gains above the noise threshold. "
            "Several settings vary together. These associations do not isolate the effect of changing one rule."]
    table(lines,"Calibrating the pressure fields",("Resident strategy","Centre vs uniform residents","Measured cells","Reached by pressure fields"),
          calibration(rows))
    table(lines,"Observable switch rules",("Rule strategy","If observed during play","Use option","Known triplets","Varied triplets","Gain vs base","Gain vs always on","Both gains exceed noise"),
          [(k,f"{rule['when']} ≥ {rule['threshold']}",f"{rule['key']} = {rule['option']}",n,stress,decimal(a),decimal(b),passed)
           for k,rule,n,a,b,passed,stress in rules])
    table(lines,"Paired constant-option contrasts",("Condition","Switch","Option","Pairs","Mean ratio gain","95% half-width"),intervention_rules(rows))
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


def sensitivity_groups(rows):
    groups=defaultdict(lambda:defaultdict(dict))
    observed={}
    for r in rows:
        c=r["case"]
        if r["stage"] not in (3,4,5):
            continue
        if r["cid"] not in observed:
            gm=cached_map(c["family"],c["map_seed"],c["teams"],wire(c["params"]))[0]
            zones=gm["zones"]
            n=len(gm["stores"])
            pop=sum(z["population"] for z in zones)
            prices=[d["pricePerUnit"] for d in gm["suppliers"]]
            observed[r["cid"]]={
                "total outposts":n,
                "outposts in multiple zones":sum(len(z["stores"]) for z in zones)-n,
                "shelf per customer":sum(s["shelfCapacity"] for s in gm["stores"])/pop,
                "drill capacity / demand":r["m"][12]/(pop*c["settings"]["demandPerCustomer"]),
                "highest / lowest list price":max(prices)/min(prices)}
        for name,value in observed[r["cid"]].items():
            edges={"total outposts":(38,40,41),"outposts in multiple zones":(4,12,24),
                   "shelf per customer":(1,2,4),"drill capacity / demand":(.5,1,2),
                   "highest / lowest list price":(1.25,1.75,3)}[name]
            lower=max((n for n in edges if n<=value),default=0)
            upper=next((str(n) for n in edges if n>value),"∞")
            groups[f"measured map {name} ({c['mark']})",f"[{lower}, {upper})"][r["s"]][r["cid"]]=r["ratio"]
        if c["mark"]=="known":
            for name in ("demandPerCustomer","maxContractDurationFraction","playingTicks","auctionRoundDurationSeconds"):
                groups[name+" (known)",c["settings"][name]][r["s"]][r["cid"]]=r["ratio"]
            for name in ("seat","absent"):
                groups[name+" (known)",c[name]][r["s"]][r["cid"]]=r["ratio"]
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
    return groups

def common_cohort(group):
    by_case=defaultdict(dict)
    for s,values in group.items():
        for cid,v in values.items():
            by_case[cid][s]=v
    cohorts=defaultdict(list)
    for vals in by_case.values():
        if len(vals)>=2:
            cohorts[tuple(sorted(vals))].append(vals)
    if cohorts:
        contestants,data=max(cohorts.items(),key=lambda a:(len(a[1]),len(a[0]),a[0]))
        return {s:mean(v[s] for v in data) for s in contestants},len(data)

def sensitivity(groups):
    for (name,tag),g in sorted(groups.items(),key=lambda x:str(x[0])):
        cohort=common_cohort(g)
        if cohort:
            scores,n=cohort
            best=max(scores,key=scores.get)
            yield name,tag,len(scores),n,best,decimal(scores[best])
        else:
            yield name,tag,0,0,"—","—"

def choice_changes(groups):
    from itertools import combinations
    contenders=defaultdict(list)
    for name,tag,_,n,best,_ in sensitivity(groups):
        if n>=3:
            contenders[name].append((tag,best))
    for name,bands in contenders.items():
        for (lower,a),(upper,b) in combinations(bands,2):
            if a==b:
                continue
            margins=[]
            for band,first,second in ((lower,a,b),(upper,b,a)):
                data=groups[name,band]
                left,right=data.get(first,{}),data.get(second,{})
                margins.append([left[c]-right[c] for c in sorted(left.keys() & right.keys())])
            if all(len(x)>=3 and mean(x)>interval(x) for x in margins):
                x,y=margins
                yield name,lower,a,len(x),decimal(mean(x)),upper,b,len(y),decimal(mean(y))

def calibration(rows):
    cells={region(r) for r in rows if r["case"]["field"]=="pressure"}
    residents=defaultdict(list)
    for r in rows:
        c=r["case"]
        if c["field"]=="invasion" and len(c["rivals"])==1 and r["spec"]=={"genes":{}}:
            residents[sid(c["rivals"][0])].append(region(r))
    for s in sorted(set(FIXED)|set(residents)):
        tested=residents.get(s,[])
        reached=sum(c in cells for c in tested)
        yield s,len(tested),", ".join(map(str,sorted(set(tested)))) or "—",f"{reached}/{len(tested)}"
