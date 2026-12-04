"""Finite ordered chunks of a reproducible design. Each unit contains one match."""
from collections import Counter,defaultdict
from itertools import combinations, product
from math import gcd,prod
from statistics import mean
from .analysis import auction_disqualifications,choose,contest_regret,fit_value,predict,rank_candidates,sid,surviving,interval
from .cases import FIXED, case, hackathon_mix
from .design import digest, seed, stratum, wire
from .genome import BLOCKS, CENTER, OPTIONS, anchor
from .refine import pressure_evidence,proposals,split_genome,target_pressure_case

FORMAT = 4
SHARES = (.18,.22,.12,.40,.08)
BACKGROUNDS = ("mixed","blind","weak","pressure")
CENTER_SPEC = {"genes":{}}

def gene(values, fine=None):
    spec = {"genes":{k:v for k,v in sorted(values.items()) if v!=CENTER[k]}}
    if fine:
        spec["fine"] = fine
    return spec

def shuffle(items,key):
    return sorted(items,key=lambda item:digest(key,item))

from functools import lru_cache

@lru_cache(maxsize=4)
def screens(key):
    single,pairs = [],[]
    for block,axes in BLOCKS.items():
        for k,options in axes.items():
            single.extend(gene({k:v}) for v in options[1:])
        for a,b in combinations(axes,2):
            pairs.extend(gene({a:x,b:y}) for x,y in product(axes[a][1:],axes[b][1:]))
    return [CENTER_SPEC,*shuffle(single,(key,"single")),*shuffle(pairs,(key,"pair"))]

def permute_index(key,i,n):
    if n==1:
        return 0
    stride = seed(key,"stride")%n or 1
    while gcd(stride,n)!=1:
        stride += 1
    return (seed(key,"offset")+i*stride)%n

def factorial(axes,i,key):
    """Permuted mixed-radix index, including products too large to materialize."""
    n = prod(map(len,axes.values()))
    pos = permute_index(key,i,n)
    values = {}
    for k,opts in sorted(axes.items()):
        pos,j = divmod(pos,len(opts))
        values[k] = opts[j]
    return values

def ranking(rows):
    names,_,_ = rank_candidates(rows)
    specs = {r["s"]:r["spec"] for r in rows}
    return [specs[k] for k in names]

def varied_behaviors(rows, n):
    candidates = ranking(rows)
    if len(candidates)<=n:
        return candidates
    samples = defaultdict(list)
    for r in rows:
        m=r["m"]
        samples[r["s"]].append([m[8]/r["case"]["settings"]["startingBalance"],m[9]/2,
                                 m[13]/max(1,m[11]),m[14]/max(1,m[11]),
                                 min(2,m[15]/100),min(2,m[16]/100)])
    vectors = {k:list(map(mean,zip(*v))) for k,v in samples.items()}
    elite = candidates[:max(n,2*n)]
    chosen = [elite.pop(0)]
    while elite and len(chosen)<n:
        def distance(spec):
            v=vectors[sid(spec)]
            return min(sum((a-b)**2 for a,b in zip(v,vectors[sid(s)])) for s in chosen)
        chosen.append(elite.pop(max(range(len(elite)),key=lambda i:distance(elite[i]))))
    return chosen

def make_context(stage,rows,key,breadth=40):
    known = [r for r in rows if r["case"]["mark"]=="known" and not r["auction"]]
    genes = [r for r in known if "fixed" not in r["spec"]]
    disqualified=auction_disqualifications(rows)
    if stage>=3:
        genes=[r for r in genes if r["s"] not in disqualified]
    ranked = ranking(genes)
    base = ranked[0] if ranked else CENTER_SPEC
    options = surviving(genes) if stage>=2 else OPTIONS
    block_top = {}
    for name,axes in BLOCKS.items():
        source = [r for r in genes if r["stage"]==2 and r["kind"] in ("factorial","race","confirmation")
                  and name in r.get("blocks",())]
        top = ranking(source) or ranked
        values = []
        for s in top+[CENTER_SPEC]:
            g = {k:v for k,v in s["genes"].items() if k in axes}
            pick = gene(g,s.get("fine") if name=="auction" else None)
            if pick not in values:
                values.append(pick)
            if len(values)>=10:
                break
        block_top[name]=values
    finalists = varied_behaviors([r for r in genes if r["stage"]==3] or genes,breadth)
    ctx=dict(base=base,options=options,blocks=block_top,finalists=finalists or [CENTER_SPEC],
             breadth=breadth)
    if stage==5:
        from .conditions import nominated_rules
        ranked=ranking([r for r in genes if r["stage"]==4])
        full=[r for r in rows if not r["auction"]]
        ratio_best,_,_,failures=choose(full,disqualified)
        contest_best,_=contest_regret(full,failures)
        priority={k:i for i,k in enumerate(dict.fromkeys([contest_best,ratio_best])) if k}
        selected=sorted(ranked or ctx["finalists"],key=lambda s:priority.get(sid(s),3))[:4]
        ctx["rules"]=nominated_rules(known,selected,options,CENTER,max(8,breadth))
    return ctx


def racing(rows):
    groups=defaultdict(list)
    for r in rows:
        groups[r["s"]].append(r)
    if not groups:
        return []
    order=ranking(rows)
    if not order:
        return []
    best = {r["cid"]:r["ratio"] for r in groups[sid(order[0])]}
    retained=[]
    for spec in order:
        diffs=[r["ratio"]-best[r["cid"]] for r in groups[sid(spec)] if r["cid"] in best]
        if len(retained)<(len(order)+1)//2 or not diffs or mean(diffs)>=-interval(diffs):
            retained.append(spec)
    return retained

def fine_setting(index, key, base, fine_step=1000):
    levels=100000//fine_step+1
    # Both caps visit every step in each cycle. Independent permutations break alignment.
    a=permute_index((key,"first",index//levels),index,levels)/ (levels-1)
    b=permute_index((key,"second",index//levels),index,levels)/ (levels-1)
    vals=dict(first_cap=round(a,6),second_cap=round(b,6),site_quantile=(index%11)/10,
              twin_discount=(0,.25,.5,1,2)[stratum((key,"discount"),index,5)],
              bid_guard_ms=(100,150,250,450,700)[stratum((key,"guard"),index,5)])
    return gene(base["genes"]|dict(edge_twin_bid="on",bid=("late","jump","steps","open_cap")[index%4]),vals)

def make_plan(stage, ext, budget, key, leader, ctx, prior, rows, parent):
    """Allocate by stable stream offsets, independent of which machine finishes first."""
    key = str(key)
    base,options,top,finalists=(ctx[k] for k in ("base","options","blocks","finalists"))
    previous=[p for p in prior if p["stage"]==stage]
    kind={1:"screen",2:("factorial","auction","confirmation","race")[ext%4],3:"cross",4:"population",5:"conditions"}[stage]
    pos=sum(len(p["units"]) for p in previous if p["kind"]==kind)
    specs,cases,units=[],[],[]
    si,ci={},{}
    def add(s,c,auction=False):
        a,b=sid(s),digest(c)[:16]
        if a not in si:
            si[a]=len(specs)
            specs.append(s)
        if b not in ci:
            ci[b]=len(cases)
            cases.append(c)
        units.append([si[a],ci[b],int(auction)])
    @lru_cache(maxsize=256)
    def baseline_case(index,bg):
        return case(key,index,bg)
    def normal(index,bg):
        c=baseline_case(index,bg)
        return c | {"cell":c["cell"].copy()}
    axes=sorted(BLOCKS)
    if stage==1:
        candidates=screens(key)
    gene_splits=proposals([r for r in rows if r["stage"]<=2],"genes") if kind=="race" else []
    pressure_splits=proposals([r for r in rows if r["stage"]==4],"pressure") if stage==4 and ext else []
    frontier=pressure_evidence(rows) if stage==4 and ext else None
    if kind=="race":
        raced=[r for r in rows if r["stage"]==2 and r["kind"] in ("factorial","race") and not r["spec"].get("fine")]
        candidates=racing(raced) or [base]
    if kind=="confirmation":
        model=fit_value([r for r in rows if not r["auction"]])
        predictive=model is not None and (model["r2"] or 0)>0
        predictions=defaultdict(list)
        auction_cases=defaultdict(list)
        auction_specs={}
        disqualified=auction_disqualifications(rows)
        for r in rows:
            if r["auction"] and r["s"] not in disqualified:
                k=r["s"]
                value=predict(model,r["m"],r["case"]) if predictive else r["m"][10]
                auction_cases[r["cid"]].append((k,value))
                auction_specs[k]=r["spec"]
        for samples in auction_cases.values():
            if len({k for k,_ in samples})<2:
                continue
            best=max(v for _,v in samples)
            for k,v in samples:
                predictions[k].append(best-v)
        front=sorted(predictions,key=lambda k:(mean(predictions[k]),-len(predictions[k]),k))
        if not predictive:
            # A failed holdout gives no basis for ranking cap trials. Confirm
            # settings across the first-cap range with actual trading instead.
            eligible=sorted(auction_specs,key=lambda k:(auction_specs[k].get("fine",{}).get("first_cap",0),k))
            front=[eligible[i*(len(eligible)-1)//9] for i in range(10)] if eligible else []
        candidates=[base]+[auction_specs[k] for k in dict.fromkeys(front[:10])]
    auction_neighbors=[]
    if kind=="auction" and ext>1:
        model=fit_value([r for r in rows if not r["auction"]])
        if model and (model["r2"] or 0)>0:
            coarse=defaultdict(list)
            for r in rows:
                if r["auction"] and "fine" in r["spec"]:
                    f=r["spec"]["fine"]
                    for axis in ("first_cap","second_cap"):
                        coarse[axis,round(f[axis]*100)].append(predict(model,r["m"],r["case"])/1e6)
            for (axis,bin_id),v in sorted(coarse.items()):
                w=coarse.get((axis,bin_id+1),[])
                if len(w)>=3 and len(v)>=3 and abs(mean(w)-mean(v))>interval(v)+interval(w):
                    auction_neighbors.append((axis,bin_id))
    if stage==4:
        pop=[CENTER_SPEC,*finalists]+[{"fixed":k} for k in sorted(FIXED)]
        registry={sid(s):s for s in pop}
        anchors=["ours","blind_astra","blind_sol","blind_opus","reference","rival_best","edge_refinance_portfolio"]
        core_genes=list(dict.fromkeys([sid(CENTER_SPEC),*(sid(s) for s in finalists)]))
        core=core_genes[:max(1,ctx.get("breadth",40)-len(anchors))]+anchors
        other=[s for s in registry if s not in core]
        population_ids=core+other
        extra_pairs=[(x,y) for x in population_ids for y in population_ids if x in other or y in other]
        # All core pairs precede the supplementary fixed-policy matrix. Both use common cases per resident.
        core_pairs=shuffle(list(product(core,core)),(key,"core pairs"))
        extra_pairs=shuffle(extra_pairs,(key,"benchmark pairs"))
        invasion_pairs=core_pairs+extra_pairs
        # A centre/challenger pair is ten units apart. An extension may
        # recompute its priorities between them; retain the published control.
        paired_cases={}
        offset=pos
        for old in reversed(previous):
            offset-=len(old["units"])
            for u in range(max(0,pos-10-offset),len(old["units"])):
                absolute=offset+u
                if absolute%20==6:
                    paired_cases[absolute//20]=old["cases"][old["units"][u][1]]
            if offset<=pos-10:
                break
    if stage==5:
        ranked=ranking([r for r in rows if r["stage"]==4 and not r["auction"] and "fixed" not in r["spec"]])
        finalists=(ranked or finalists)[:4]
    for j in range(pos,pos+budget):
        if stage==1:
            # Complete a four-background screen before allocating another
            # replicate. Centre controls accompany each cohort's pressure field.
            group,b=divmod(j,4)
            count=len(candidates)-1
            groups=(count+15)//16
            epoch,within=divmod(group,count+groups)
            cohort,slot=divmod(within,17)
            s=CENTER_SPEC if slot==0 else candidates[16*cohort+slot]
            panel=epoch if b<3 and epoch%2==0 else epoch*groups+cohort
            c=case(key,panel*4+b,BACKGROUNDS[b],sunday=not epoch and b<3)
            if b==3:
                cell=stratum((key,"screen pressure"),panel,64)
                c["cell"]=[cell//16,cell//4%4,cell%4]
            add(s,c)
        elif kind=="auction":
            idx,b=divmod(j,4)
            # A cohort of strategies meets exactly the same four auction fields.
            # As cohorts repeat, rival caps sweep every 1,000-credit level too.
            cohort,slot=divmod(idx,101)
            c=normal(8000+cohort*4+b,"pressure" if b<3 else "blind")
            c["cell"][0]=(cohort+b)%4
            c["auction_grid"]=permute_index((key,"rival cap"),cohort*4+b,101)
            s=fine_setting(idx,key,base)
            if auction_neighbors and idx%3==0:
                axis,band=auction_neighbors[idx%len(auction_neighbors)]
                # 100-credit local resolution between disagreeing 1,000-credit neighbours.
                s["fine"][axis]=round((band+(idx%10+.5)/10)/100,6)
            add(s,c,True)
        elif kind in ("confirmation","race"):
            ci2,idx=divmod(j,len(candidates))
            b=ci2%4
            s=candidates[idx]
            if kind=="race" and gene_splits and ci2%3:
                target=gene_splits[(ci2//3)%len(gene_splits)]
                s=split_genome(s,target,ci2%3-1)
            add(s,normal((4000 if kind=="race" else 6000)+ci2,BACKGROUNDS[b]))
        elif stage==2:
            group,arm=divmod(j,8)
            b=arm%4
            name=axes[group%len(axes)]
            choices={k:options[k] for k in BLOCKS[name]}
            index=group//len(axes)
            total=prod(map(len,choices.values()))
            s=gene(base["genes"]|factorial(choices,index,(key,name)),base.get("fine") if name!="auction" else None)
            panel=index//total if arm<4 else 1000+index//4
            add(s,normal(2000+b+4*panel,BACKGROUNDS[b]))
        elif stage==3:
            group,arm=divmod(j,8)
            b=arm%4
            choices=factorial(top,group,(key,"cross"))
            g={}
            fine={}
            for part in choices.values():
                g.update(part["genes"])
                fine.update(part.get("fine",{}))
            panel=group//prod(map(len,top.values())) if arm<4 else 1000+group//4
            add(gene(g,fine),normal(10000+b+4*panel,BACKGROUNDS[b]))
        elif stage==4:
            group,channel=divmod(j,10)
            if channel in (1,5,8):
                idx=group*3+(1,5,8).index(channel)
                epoch,position=divmod(idx,len(invasion_pairs))
                invader,resident=invasion_pairs[position]
                m=12000+population_ids.index(resident)+epoch*len(population_ids)
                c=case(key,m,"invasion",sunday=True)
                c["rivals"]=[registry[resident]]
                add(registry[invader],c)
            elif channel==6:
                # Continuously widen the map sample, always with a paired
                # centre. Refinements jitter the two halves on separate maps.
                pair,arm=divmod(group,2)
                c=normal(1000000+pair,"pressure")
                if frontier and (not pressure_splits or pair%2==0):
                    c=target_pressure_case(c,key,pair,frontier)
                elif pressure_splits:
                    target=pressure_splits[(pair//2)%len(pressure_splits)]
                    c["refine"]=list(target)
                    axis,band,steps=target
                    dim=0 if axis in ("cash","multiple") else 2 if axis=="price" else 1
                    c["cell"][dim]=3-4*band//steps if axis=="price" else 4*band//steps
                focal=core[1+pair%max(1,len(core)-1)] if len(core)>1 else core[0]
                if arm:
                    c=paired_cases.pop(pair,c)
                else:
                    paired_cases[pair]=c
                add(registry[focal] if arm else CENTER_SPEC,c)
            elif channel==7:
                # A common focal strategy exposes the resident's measured pressure.
                resident=population_ids[group%len(population_ids)]
                c=case(key,16000+group//len(population_ids),"invasion",sunday=True)
                c["rivals"]=[registry[resident]]
                add(CENTER_SPEC,c)
            elif channel in (2,9):
                cycle,within=divmod(group,4*len(population_ids))
                idx,field_idx=divmod(within,4)
                epoch=cycle*4+field_idx
                s=registry[population_ids[idx]]
                case_no=epoch
                if channel==2:
                    # In a short run finish paired three-round contests for a
                    # few challengers before widening to every benchmark.
                    tour,arm=divmod(group,16*len(population_ids))
                    challenger,leg=divmod(arm,16)
                    field_index,round_index=divmod(leg,4)
                    field=("mixed","blind","weak","hostile")[field_index]
                    panel=14000+64*tour+16*field_index
                    band="varied" if round_index==3 else "known"
                    sample=[baseline_case(panel+j,field) for j in range(12)]
                    # Twelve consecutive indices include at least three of
                    # both marks. The focal and all challengers share the map.
                    eligible_maps=[x for x in sample if x["mark"]==band]
                    c=eligible_maps[0 if round_index==3 else round_index]
                    c=c|{"roster_seed":sample[0]["roster_seed"],"absent":sample[0]["absent"]}
                    # Keep team count stable across a championship.
                    if c["shape"]!="sunday":
                        c=case(key,c["index"],field,sunday=True)|{"roster_seed":c["roster_seed"],"absent":c["absent"]}
                    if field=="hostile":
                        c=c|{"field":"population","absent":0,"rivals":hackathon_mix(key,tour,c["teams"]-1)}
                    s=registry[population_ids[challenger]]
                else:
                    c=case(key,15000+case_no,"population",sunday=True)
                    roster=case_no//3
                    size=(2,4,8,len(population_ids))[roster%4]
                    mix=shuffle(population_ids,(key,"mixture",roster))[:size]
                    c["rivals"]=[registry[mix[seed(key,roster,seat)%len(mix)]] for seat in range(c["teams"]-1)]
                add(s,c)
            else:
                idx=group*3+(0,3,4).index(channel)
                # First cover all 64 regions for the competitive core. Larger pools
                # add independent maps per region and expand the fixed benchmarks.
                cycle,offset=divmod(idx,64*(2*len(core)+len(population_ids)))
                if offset < 128*len(core):
                    leg,offset=divmod(offset,64*len(core))
                    eligible=core
                else:
                    leg=2
                    offset-=128*len(core)
                    eligible=population_ids
                epoch=3*cycle+leg
                pass_no,position=divmod(offset,len(eligible))
                s=registry[eligible[position]]
                design=(pass_no+7*(position//4))%64
                c=normal(13056+64*epoch+design,"pressure")
                add(s,c)
        else:
            # Compare the adaptive rule to both constant endpoints on unseen maps.
            triplet,arm=divmod(j,3)
            candidates=ctx.get("rules") or [[base,dict(key="price",option="midpoint",when="elapsed_share",threshold=.75)]]
            repeat,index=divmod(triplet,len(candidates))
            s,rule=candidates[index]
            c=normal(20000+repeat,("mixed","pressure","blind","weak","hostile","pressure")[repeat%6])
            if arm==1:
                s=gene(s["genes"]|{rule["key"]:rule["option"]},s.get("fine"))
            elif arm==2:
                s=s|{"rules":[rule]}
            add(s,c)
    body=dict(format=FORMAT,stage=stage,ext=ext,key=key,leader=leader,parent=parent,kind=kind,
              specs=specs,cases=cases,units=units,context=ctx,
              input_matches=dict(sorted(Counter(r["machine"] for r in rows).items())))
    return body|{"id":digest(body)[:16]}
