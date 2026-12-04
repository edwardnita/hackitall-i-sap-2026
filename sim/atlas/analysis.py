"""Paired scoring, classification, uncertainty and held-out auction-state valuation."""
from collections import defaultdict
from functools import lru_cache
import math
from statistics import mean, stdev
from .design import digest, seed
from .genome import CENTER, OPTIONS
from .match import decode_scores

def sid(spec):
    return spec.get("fixed") or "g"+digest(spec)[:12]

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

def series(samples):
    """Stable anonymous seat across three distinct maps. Never mix team counts."""
    by_size = defaultdict(dict)
    for r in samples:
        by_size[len(r["scores"])].setdefault(r["case"]["map_seed"],r)
    ranks = []
    for group in by_size.values():
        rows = sorted(group.values(),key=lambda r:seed("competition",r["case"]["map_seed"]))
        if len(rows)<3:
            continue
        # Cyclic triples over a seeded ordering. The overlapping draws are dependent.
        for i in range(len(rows)):
            triple = [rows[(i+j)%len(rows)]["scores"] for j in range(3)]
            result = [(any(v<0 for v in seat),-sum(map(worth,seat))) for seat in zip(*triple)]
            ranks.append(1+sum(s<result[0] for s in result[1:]))
    return ranks

def metrics(rows):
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

def guard(r):
    return r["case"]["field"]=="pressure" and 3 in region(r)

def stratum_key(r):
    return r["case"]["field"] if r["case"]["field"]!="pressure" else "pressure "+str(region(r))

def rank_candidates(rows, names=None):
    """Common-case regret within field. Refuse unpaired and catastrophe-only winners."""
    groups = defaultdict(lambda:defaultdict(dict))
    excluded = set()
    for r in rows:
        k = r["s"]
        if names is not None and k not in names:
            continue
        if r["scores"][0]<0 or worth(r["scores"][0])==0:
            excluded.add(k)
        if r["case"]["mark"]!="known" or guard(r):
            continue
        groups[stratum_key(r)][k][r["cid"]] = r["ratio"]
    by = defaultdict(list)
    for field,items in groups.items():
        best = {}
        for data in items.values():
            for case,value in data.items():
                best[case] = max(best.get(case,0),value)
        for k,data in items.items():
            regret = mean(best[c]-v for c,v in data.items())
            by[k].append((field,regret,mean(data.values())))
    return sorted(by,key=lambda k:(k in excluded,-len(by[k]),max(t[1] for t in by[k]),-mean(t[2] for t in by[k]),k)),by,excluded


def surviving(rows):
    """Compare single-gene treatments on the same case. Missing evidence retains an option."""
    singles = defaultdict(lambda:defaultdict(dict))
    for r in rows:
        s = r["spec"]
        if "fixed" in s or s.get("fine") or r["case"]["mark"]!="known" or guard(r):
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
    for key,options in OPTIONS.items():
        result[key] = []
        for val in options:
            data = center if val==CENTER[key] else singles[key,val]
            if val!=CENTER[key] and center and all(
                (lambda diffs: bool(diffs) and mean(diffs)<-interval(diffs))(
                    [group[c]-baseline for c,baseline in controls.items() if c in group])
                for cell,controls in center.items() for group in [data.get(cell,{})]):
                continue
            result[key].append(val)
    return result


def features(m,c):
    return [1.,m[9],m[10]/500,m[11]/1000,m[12]/10000,(c["settings"]["startingBalance"]-m[8])/100000,
            m[4]/10,m[10]/500*(c["settings"]["startingBalance"]-m[8])/100000]

def fit_value(rows):
    train,test = [],[]
    for r in rows:
        c = r["case"]
        sample = features(r["m"],c),worth(r["scores"][0])/1e6
        (test if c["map_seed"]%5==0 else train).append(sample)
    n = 8
    if len(train)<n or not test:
        return None
    normal = [[sum(x[i]*x[j] for x,_ in train)+(.1 if i==j else 0) for j in range(n)]
              +[sum(x[i]*y for x,y in train)] for i in range(n)]
    for i in range(n):
        pivot = max(range(i,n),key=lambda j:abs(normal[j][i]))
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
                r2=1-sum(e*e for e in errors)/total if total else None)

def predict(model,m,c):
    if not model:
        return None
    return sum(a*b for a,b in zip(model["beta"],features(m,c)))*1e6
