"""Finite ordered chunks of a reproducible design. Each unit contains one match."""
from collections import Counter,defaultdict
from itertools import combinations, product
from math import gcd,prod
from statistics import mean
from .analysis import fit_value,predict,rank_candidates,sid,surviving,interval
from .cases import FIXED, case
from .design import digest, seed, stratum, wire
from .genome import BLOCKS, CENTER, OPTIONS, anchor
from .refine import proposals, split_genome

FORMAT = 1
SHARES = (.20,.22,.14,.35,.09)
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
    ranked = ranking(genes)
    base = ranked[0] if ranked else CENTER_SPEC
    options = surviving(genes) if stage>=2 else OPTIONS
    block_top = {}
    for name,axes in BLOCKS.items():
        source = [r for r in genes if r["stage"]==2 and r["kind"] in ("factorial","race","confirmation")
                  and any(k in axes for k in r["spec"].get("genes",{}))]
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
    return dict(base=base,options=options,blocks=block_top,finalists=finalists or [CENTER_SPEC],
                breadth=breadth)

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
    start=sum(len(p["units"]) for p in previous)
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
    def normal(index,bg):
        return case(key,index,bg)
    axes=sorted(BLOCKS)
    if stage==1:
        candidates=screens(key)
    gene_splits=proposals([r for r in rows if r["stage"]<=2],"genes") if kind=="race" else []
    pressure_splits=proposals([r for r in rows if r["stage"]==4],"pressure") if stage==4 and ext else []
    if kind=="race":
        raced=[r for r in rows if r["stage"]==2 and r["kind"]=="factorial"]
        candidates=racing(raced) or [base]
    if kind=="confirmation":
        model=fit_value([r for r in rows if not r["auction"]])
        predictions=defaultdict(list)
        auction_specs={}
        for r in rows:
            if r["auction"]:
                k=r["s"]
                predictions[k].append(predict(model,r["m"],r["case"]) if model else r["m"][10])
                auction_specs[k]=r["spec"]
        front=sorted(predictions,key=lambda k:-mean(predictions[k]))
        candidates=[base]+[auction_specs[k] for k in front[:10]]
    auction_neighbors=[]
    if kind=="auction" and ext>1:
        model=fit_value([r for r in rows if not r["auction"]])
        if model:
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
        pop=finalists+[{"fixed":k} for k in sorted(FIXED)]
        registry={sid(s):s for s in pop}
        anchors=["ours","blind_astra","blind_sol","blind_opus","reference","rival_best","edge_refinance_portfolio"]
        core=([sid(s) for s in finalists[:max(1,ctx.get("breadth",40)-len(anchors))]]+anchors)[:40]
        other=[s for s in registry if s not in core]
        population_ids=core+other
        extra_pairs=[(x,y) for x in population_ids for y in population_ids if x in other or y in other]
        # All core pairs precede the supplementary fixed-policy matrix. Both use common cases per resident.
        core_pairs=shuffle(list(product(core,core)),(key,"core pairs"))
        extra_pairs=shuffle(extra_pairs,(key,"benchmark pairs"))
        invasion_pairs=core_pairs+extra_pairs
    if stage==5:
        ranked=ranking([r for r in rows if r["stage"]==4 and not r["auction"] and "fixed" not in r["spec"]])
        finalists=(ranked or finalists)[:4]
    for j in range(pos,pos+budget):
        if stage==1:
            # One control in every 16 treatments. All screens in a pass see the same four backgrounds.
            group,b=divmod(j,4)
            pass_no,idx=divmod(group,len(candidates)+(len(candidates)+15)//16)
            ix=idx-idx//17-1
            s=CENTER_SPEC if idx%17==0 else candidates[ix%len(candidates)]
            add(s,normal(4*pass_no+b,BACKGROUNDS[b]))
        elif kind=="auction":
            idx,b=divmod(j,4)
            # A cohort of strategies meets exactly the same four auction fields.
            # As cohorts repeat, rival caps sweep every 1,000-credit level too.
            cohort,slot=divmod(idx,101)
            c=normal(8000+cohort*4+b,"pressure" if b<3 else "blind")
            c["cell"][0]=(cohort+b)%4
            c["auction_grid"]=permute_index((key,"rival cap"),cohort*4+b,101)
            s=fine_setting(slot,key,base)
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
            group,b=divmod(j,4)
            name=axes[group%len(axes)]
            choices={k:options[k] for k in BLOCKS[name]}
            index=group//len(axes)
            total=prod(map(len,choices.values()))
            s=gene(base["genes"]|factorial(choices,index,(key,name)))
            add(s,normal(2000+b+4*(index//total),BACKGROUNDS[b]))
        elif stage==3:
            group,b=divmod(j,4)
            choices=factorial(top,group,(key,"cross"))
            g={}
            fine={}
            for part in choices.values():
                g.update(part["genes"])
                fine.update(part.get("fine",{}))
            add(gene(g,fine),normal(10000+b+4*(group//prod(map(len,top.values()))),BACKGROUNDS[b]))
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
            elif channel==7:
                # A common focal strategy exposes the resident's measured pressure.
                resident=population_ids[group%len(population_ids)]
                c=case(key,16000+group//len(population_ids),"invasion",sunday=True)
                c["rivals"]=[registry[resident]]
                add(CENTER_SPEC,c)
            elif channel in (2,9):
                epoch,idx=divmod(group,len(population_ids))
                s=registry[population_ids[idx]]
                # Adjacent groups share a case. Rotate each group's starting field
                # so the first short plan already includes all field types.
                case_no=(epoch+idx//4)%4 + 4*(epoch//4)
                if channel==2:
                    c=normal(14000+case_no,("mixed","weak","blind","hostile")[case_no%4])
                else:
                    c=case(key,15000+case_no,"population",sunday=True)
                    size=(2,4,8,len(population_ids))[case_no%4]
                    mix=shuffle(population_ids,(key,"mixture",case_no))[:size]
                    c["rivals"]=[registry[mix[seed(key,case_no,seat)%len(mix)]] for seat in range(c["teams"]-1)]
                add(s,c)
            else:
                idx=group*4+(0,3,4,6).index(channel)
                # First cover all 64 regions for the competitive core. Larger pools
                # add independent maps per region and expand the fixed benchmarks.
                epoch,offset=divmod(idx,len(core)*64)
                eligible=(population_ids if epoch%3==2 else core)
                pass_no,position=divmod(idx,len(eligible))
                s=registry[eligible[position]]
                design=(pass_no+7*(position//4))%64
                c=normal(13056+64*epoch+design,"pressure")
                if pressure_splits and epoch and channel==6:
                    target=pressure_splits[(pass_no//2)%len(pressure_splits)]
                    c["refine"]=list(target)
                    axis,band,steps=target
                    dimension=0 if axis in ("cash","multiple") else 2 if axis=="price" else 1
                    coarse=4*band//steps
                    c["cell"][dimension]=3-coarse if axis=="price" else coarse
                add(s,c)
        else:
            # Paired one-switch interventions, identical pregame conditions for both arms.
            pair,arm=divmod(j,2)
            k=sorted(OPTIONS)[(pair//len(finalists))%len(OPTIONS)]
            s=finalists[pair%len(finalists)]
            current=s["genes"].get(k,CENTER[k])
            alt=[v for v in OPTIONS[k] if v!=current]
            option=alt[(pair//(len(finalists)*len(OPTIONS)))%len(alt)]
            c=normal(20000+pair//len(finalists),BACKGROUNDS[pair%4])
            add(gene(s["genes"]|{k:option},s.get("fine")) if arm else s,c)
    body=dict(format=FORMAT,stage=stage,ext=ext,key=key,leader=leader,parent=parent,kind=kind,
              specs=specs,cases=cases,units=units,context=ctx,
              input_matches=dict(sorted(Counter(r["machine"] for r in rows).items())))
    return body|{"id":digest(body)[:16]}
