"""Refine neighbouring bands only when their empirical response changes."""
from collections import defaultdict
from math import log
from statistics import mean
from .analysis import interval
from .design import seed
from .genome import RANGES, numeric_decisions
from .pressure import PARAMS, parameters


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
                                                  c["layout"],0,c["teams"]-1,c.get("refine"),c.get("profile"))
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
