"""Refine neighbouring bands only when their empirical response changes."""
from collections import Counter,defaultdict
from itertools import product
from math import log
from statistics import mean
from .analysis import interval
from .design import draw,seed,stratum
from .genome import RANGES, numeric_decisions
from .pressure import PARAMS, parameters

def pressure_evidence(rows):
    """Keep distinct centre controls for inverse design on *realized* pressure."""
    from .analysis import region
    counts=Counter()
    examples=defaultdict(list)
    seen=set()
    for r in rows:
        c=r["case"]
        if (r["auction"] or c["field"]!="pressure" or c["mark"]!="known" or c["shape"]!="sunday"
                or r["spec"] not in ({"genes":{}},{"fixed":"ours"}) or r["cid"] in seen):
            continue
        seen.add(r["cid"])
        reached=region(r)
        counts[reached]+=1
        examples[reached].append((seed(r["cid"],"exemplar"),c))
    examples={k:[c for _,c in sorted(v,key=lambda x:x[0])[:8]] for k,v in examples.items()}
    return counts,examples

def target_pressure_case(fresh,key,index,evidence):
    """Repeat an informative intervention on a new map, or step into an adjacent gap."""
    from .cases import MAP_AXES
    from .pressure import PROFILES
    counts,examples=evidence
    if not examples or fresh["shape"]!="sunday" or fresh["mark"]!="known":
        return fresh
    cells=list(product(range(4),repeat=3))
    # Spread the new panels across the least observed physical cells, including zeros.
    sparse=sorted(cells,key=lambda x:(counts[x],seed(key,index//16,"target",x)))[:16]
    target=sparse[stratum((key,"target"),index,16)]
    distance=lambda x:sum(abs(y-z) for y,z in zip(target,x))
    near=min(map(distance,examples))
    neighboring=sorted(x for x in examples if distance(x)==near)
    reached=neighboring[seed(key,index,"neighbor")%len(neighboring)]
    sources=examples[reached]
    source=sources[seed(key,index,"source")%len(sources)]
    intervention=[min(3,max(0,s+(t>r)-(t<r))) for s,t,r in zip(source["cell"],target,reached)]
    params=dict(source["params"],outposts_per_team=fresh["params"]["outposts_per_team"])
    if target[1]!=reached[1] and index%3!=0:
        # Less installed capacity makes a given funded order book more binding.
        # Use the same sampled-map bounds as the ordinary design.
        band=3-target[1]
        params["capacity_multiplier"]=draw((key,"target capacity"),index,*MAP_AXES["capacity_multiplier"],band=band)
    profile=source.get("profile") or fresh.get("profile")
    if near and index%4==0:
        profile=PROFILES[stratum((key,"explore funding"),index//4,len(PROFILES))]
    out=fresh|dict(cell=intervention,target_cell=list(target),params=params,family=source["family"],
                   layout=source["layout"],profile=profile,absent=source.get("absent",0))
    if target[1]>=2 and target[2]>=1 and index%2==0:
        out["allocation"]=list(target)
        out["cell"]=list(target)
        steps=16 if target[1]==3 else 8
        params["capacity_multiplier"]=draw((key,"financed capacity"),index,*MAP_AXES["capacity_multiplier"],steps=steps,band=0)
    return out


def band_of(value,lo,hi,steps,geometric=False):
    v=max(lo,min(hi,value))
    u=log(v/lo)/log(hi/lo) if geometric else (v-lo)/(hi-lo)
    return min(steps-1,int(u*steps))


def boundaries(samples):
    """Samples are per independent case, grouped by arm and numeric bin."""
    splits=set()
    for (axis,steps),cells in samples.items():
        for j in sorted(cells):
            if j+1 not in cells:
                continue
            left,right=cells[j],cells[j+1]
            arms=sorted(k for k in left.keys() & right.keys() if min(len(left[k]),len(right[k]))>=3)
            if not arms:
                continue
            def values(cell,k):
                return list(cell[k].values())
            best_l=max(arms,key=lambda k:mean(values(left,k)))
            best_r=max(arms,key=lambda k:mean(values(right,k)))
            different=best_l!=best_r
            for arm in arms:
                l,r=values(left,arm),values(right,arm)
                different |= abs(mean(l)-mean(r))>interval(l)+interval(r)
            if different:
                splits.update([(axis,j,steps),(axis,j+1,steps)])
    return sorted(splits)


def proposals(rows,mode):
    samples=defaultdict(lambda:defaultdict(lambda:defaultdict(dict)))
    params_cache={}
    for r in rows:
        c=r["case"]
        if r["auction"] or r["extra"] or c["mark"]!="known":
            continue
        if mode=="pressure":
            if c["field"]!="pressure":
                continue
            if r["cid"] not in params_cache:
                params_cache[r["cid"]]=parameters(c.get("pressure_seed",c["seed"]),c["index"],c["cell"],
                                                  c["layout"],0,c["teams"]-1,c.get("refine"),c.get("profile"),c.get("allocation"))
            params=params_cache[r["cid"]]
            for k,(lo,hi,lg) in PARAMS.items():
                refine=c.get("refine")
                steps=refine[2]*2 if refine and len(refine)>2 and refine[0]==k else 4
                i=band_of(params[k],lo,hi,steps,lg)
                samples[k,steps][i][r["s"]][r["cid"]]=r["ratio"]
        elif "fixed" not in r["spec"]:
            spec=r["spec"]
            g=spec.get("genes",{})
            from ..run_match import stable_seed
            nums=numeric_decisions(g,spec.get("fine",{}),stable_seed("private decisions",c["seed"],1))
            for k,v in nums.items():
                if k not in RANGES or k not in g and k not in ("premium","undercut","price_premium"):
                    continue
                if k in ("premium","undercut","price_premium") and g.get("offer" if k=="premium" else "price")!=("premium" if k!="undercut" else k):
                    continue
                steps=spec.get("fine",{}).get("band_"+k,[0,4 if k in ("premium","undercut","price_premium") else 3])[1]
                i=band_of(v,*RANGES[k],steps,k in ("cover","reserve","volume"))
                # Hold the decision context fixed while comparing levels of k.
                arm=tuple(sorted((key,val) for key,val in g.items() if key!=k))
                samples[k,steps][i][arm][r["cid"]]=r["ratio"]
    return boundaries(samples)


def split_genome(base,target,idx):
    k,band,steps=target
    g=base["genes"].copy()
    if k in ("premium","price_premium","undercut"):
        if k=="premium":
            g["offer"]="premium"
        else:
            g["price"]="undercut" if k=="undercut" else "premium"
    else:
        g[k]=("low","medium","high")[min(2,3*band//steps)]
    return dict(genes=g,fine=base.get("fine",{})|{"band_"+k:[2*band+idx%2,steps*2]})
