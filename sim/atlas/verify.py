"""Reproduce offline build measurements. Proof output belongs in a fresh trial directory."""
import argparse
from collections import Counter,defaultdict
from concurrent.futures import ProcessPoolExecutor
import cProfile
import hashlib
import json
import multiprocessing
from pathlib import Path
import pstats
from statistics import mean
import time

from .analysis import region
from .cases import case, FIXED, FAMILIES, FLAGS, cached_map, field_for_case
from .design import digest, seed, stratum, wire
from .genome import ANCHORS,OPTIONS,anchor
from .match import simulate,decode_scores,METRICS
from .plans import CENTER_SPEC,gene
from .storage import Journal,FullJournal,free_full
from .pressure import PROFILES
from .refine import pressure_evidence,target_pressure_case
from ..tournament import play

def random_gene(key,i):
    return gene({k:v[stratum((key,k),i,len(v))] for k,v in OPTIONS.items()})

def proof_jobs(kind):
    if kind=="anchors":
        for i in range(20):
            c=case(8248,i,("mixed","blind","weak")[i%3],sunday=True)
            for name in ANCHORS:
                yield {"fixed":name},c
                yield gene(anchor(name)),c
    elif kind in ("envelope","widen","cashflow"):
        c=case("calibration",0,"invasion",sunday=True)
        for rival in [*({"fixed":k} for k in FIXED),*(random_gene("envelope",i) for i in range(12))]:
            if kind=="envelope":
                yield CENTER_SPEC,c|{"rivals":[rival]}
        for i in range(64*3*len(PROFILES)):
            if kind in ("widen","cashflow") and PROFILES[i//192]!=("service" if kind=="widen" else "cashflow"):
                continue
            cell=stratum("calibration-cells",i%192,64)
            yield CENTER_SPEC,c|dict(field="pressure",cell=[cell//16,cell//4%4,cell%4],
                                     layout=("uniform","mixed","concentrated")[i//64%3],index=i%192,pressure_seed="envelope",
                                     profile=PROFILES[i//192])
    elif kind=="hybrids":
        for i in range(128):
            c=case("portable hybrids",i,("weak","pressure","blind","mixed")[i%4])
            settings=c["settings"]|dict(playingTicks=50,auctionStrategy=("ZONE_PARALLEL","SEQUENTIAL")[i%2])
            if i%3==0:
                settings.update({k:True for k in FLAGS})
                c["mark"]="varied"
            yield random_gene("portable hybrids",i),c|dict(shape="robustness",settings=settings)
    elif kind=="crossmap":
        families=(*sorted(FAMILIES),"sampled")
        for panel in range(2*len(families)):
            family=families[panel%len(families)]
            # A common known map for each set of 64 interventions. Choose
            # odd indices so the sampled family has its full parameter draw.
            i=2*panel+1
            map_key=("held-out pressure maps",panel)
            c=case(map_key,i,sunday=True)
            while c["mark"]!="known":
                i+=2*len(families)
                c=case(map_key,i,sunday=True)
            params=c["params"] if family=="sampled" else {"outposts_per_team":2.}
            for step in range(64):
                j=panel*64+step
                level=stratum(("held-out pressure cells",panel),step,64)
                yield CENTER_SPEC,c|dict(family=family,params=params,index=j,
                    cell=[level//16,level//4%4,level%4],
                    layout=("uniform","mixed","concentrated")[stratum("held-out layouts",j,3)],
                    profile=PROFILES[stratum("held-out funding",j,len(PROFILES))])
    elif kind=="parity":
        for i in range(50):
            c=case("parity",i,("mixed","blind","weak")[i%3],sunday=True)
            yield {"fixed":ANCHORS[i%5]},c

def job(task):
    kind,s,c=task
    if kind=="parity":
        f=field_for_case(c,s)
        order=c["seat"] if c["seat"]=="seeded" else c["seat"]+":"+f[0][1]
        m=cached_map(c["family"],c["map_seed"],c["teams"],wire(c["params"]))
        original=play(f,"atlas",c["settings"],c["seed"],order,map_data=m,horizon_prior=500)
    compact,full=simulate(s,c)
    if kind=="parity":
        expected=sorted((r["team"],r["net_worth"]) for r in original)
        full["baseline_scores"]=expected
        assert expected==[(r["team"],r["net_worth"]) for r in full["teams"]]
    return compact,full

def frontier_jobs(source):
    examples=list(proof_jobs("crossmap"))
    evidence=[]
    for path in sorted(source.glob("rows-*.jsonl")):
        with path.open(encoding="utf-8") as f:
            for line in f:
                if not line.endswith("\n"):
                    continue
                row=json.loads(line)
                spec,c=examples[row[1]]
                evidence.append(dict(auction=False,spec=spec,case=c,cid=digest(c)[:16],m=row[-1]))
    if len(evidence)!=len(examples):
        raise ValueError("the frontier proof requires a complete crossmap proof directory")
    bank=pressure_evidence(evidence)
    for i in range(768):
        key=("measured coverage",i)
        j=0
        fresh=case(key,j,sunday=True)
        while fresh["mark"]!="known":
            j+=1
            fresh=case(key,j,sunday=True)
        yield CENTER_SPEC,target_pressure_case(fresh,"pressure validation",i,bank)

def run_proof(kind,destination,start_method=None,evidence_dir=None):
    if destination.exists() or Path(str(destination)+"-full").exists():
        raise ValueError("use a fresh trial directory")
    compact=Journal(destination)
    full=FullJournal(Path(str(destination)+"-full"))
    started=time.monotonic()
    jobs=list(frontier_jobs(evidence_dir) if kind=="frontier" else proof_jobs(kind))
    pid=digest(kind,jobs)[:16]
    checksum=hashlib.sha256()
    realized=Counter()
    with ProcessPoolExecutor(8,mp_context=multiprocessing.get_context(start_method)) as pool:
        for i,(r,f) in enumerate(pool.map(job,[(kind,s,c) for s,c in jobs],chunksize=1)):
            f.update(plan=pid,unit=i,machine="build")
            if free_full(full.path):
                full.append(f)
            compact.append([pid,i,"build",i,i,*r])
            checksum.update((wire(r)+"\n").encode("ascii"))
            if kind in ("crossmap","frontier"):
                realized[region(dict(m=r[-1],case=jobs[i][1]))]+=1
    duration=time.monotonic()-started
    result=dict(kind=kind,units=len(jobs),seconds=duration,rate=len(jobs)/duration,results_sha256=checksum.hexdigest())
    if kind in ("crossmap","frontier"):
        result.update(maps=len({c["map_seed"] for _,c in jobs}),requested_cells=len({tuple(c["cell"]) for _,c in jobs}),
                      measured_cells={str(k):n for k,n in sorted(realized.items())})
    if kind=="anchors":
        scores=defaultdict(list)
        journal=(json.loads(line) for path in sorted(compact.path.glob("rows-*.jsonl"))
                 for line in path.read_text(encoding="utf-8").splitlines())
        for name,fixed,gene_row in ((name,next(journal),next(journal)) for _ in range(20) for name in ANCHORS):
            f,g=decode_scores(fixed[-2]),decode_scores(gene_row[-2])
            scores[name].append((abs(f[0]+int(f[0]<0)),abs(g[0]+int(g[0]<0)),f==g))
        result["anchors"]={name:dict(fixed=mean(r[0] for r in pairs),gene=mean(r[1] for r in pairs),
                                          identical=sum(r[2] for r in pairs),pairs=len(pairs))
                           for name,pairs in scores.items()}
    if kind=="envelope":
        data=[json.loads(line) for p in sorted(compact.path.glob("rows-*.jsonl")) for line in p.read_text(encoding="utf-8").splitlines()]
        press=[r[-1] for (_,c),r in zip(jobs,data) if c["field"]=="pressure"]
        ref=jobs[0][1]
        cells={region(dict(m=r,case=ref)) for r in press}
        result.update(cells=len(cells),envelope=[(min(v),max(v)) for v in zip(*press)],calibration=[])
        for (_,c),r in zip(jobs,data):
            if c["field"]!="invasion":
                continue
            row=r[-1]
            cell=region(dict(m=row,case=c))
            result["calibration"].append(dict(spec=c["rivals"][0],region=cell,covered=cell in cells,
                          outside=[METRICS[j] for j,(lo,hi) in enumerate(result["envelope"][:8]) if not lo<=row[j]<=hi],
                          observed=row[:8]))
    (destination/"measurement.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(kind,len(jobs),round(duration,2),round(result["rate"],3),flush=True)
    if kind=="envelope":
        misses=[r for r in result["calibration"] if not r["covered"] or r["outside"]]
        if misses:
            raise AssertionError(f"{len(misses)} reference fields lie outside the measured envelope; see measurement.json")

def map_proof(destination):
    """Check individual generated maps against the fixture invariants."""
    from ..mapgen import Settings,FAMILIES
    families=Counter()
    shapes=Counter()
    recorded=set()
    for i in range(4096):
        c=case("build-map-census",i)
        gm=cached_map(c["family"],c["map_seed"],c["teams"],wire(c["params"]))[0]
        settings=FAMILIES.get(c["family"],{})|c["params"]
        sites=gm["stores"]
        zones=gm["zones"]
        drills=gm["suppliers"]
        for records in (sites,zones,drills):
            names=[r["name"] for r in records]
            assert len(set(names))==len(names) and all(0<len(n)<=100 for n in names)
        names={r["name"] for r in sites}
        degrees=Counter(s for z in zones for s in z["stores"])
        minimum=3 if not settings.get("allow_duopoly",True) else 1 if settings.get("allow_monopoly") else 2
        assert set(degrees)==names and set(degrees.values())<={1,2}
        assert all(len(set(z["stores"]))==len(z["stores"])>=minimum and z["population"]>0 for z in zones)
        assert all(r["shelfCapacity"]>0 for r in sites)
        assert all(d["pricePerUnit"]>0 and d["capacityPerTick"]>0 for d in drills)
        assert sum(z["population"] for z in zones)==c["teams"]*settings.get("people_per_team",335)
        if c["shape"]=="sunday":
            assert len(sites) in (38,40)
        shapes[c["shape"],len(sites)]+=1
        families[c["family"]]+=1
        recorded.add(c["map_seed"])
    result=dict(maps=len(recorded),families=families,shapes={str(k):n for k,n in sorted(shapes.items())})
    destination.write_text(wire(result)+"\n",encoding="utf-8")
    print("Validated",len(recorded),"distinct map seeds",flush=True)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kind",choices=("anchors","parity","envelope","widen","cashflow","crossmap","frontier","hybrids","profile","maps"))
    parser.add_argument("destination",type=Path)
    parser.add_argument("--start-method",choices=("spawn","fork"))
    parser.add_argument("--evidence-dir",type=Path)
    args=parser.parse_args()
    if args.kind=="frontier" and not args.evidence_dir:
        parser.error("frontier requires --evidence-dir with the completed crossmap sample")
    if args.kind=="maps":
        map_proof(args.destination)
    elif args.kind=="profile":
        p=cProfile.Profile()
        p.runcall(simulate,CENTER_SPEC,case(8248,0,"mixed",sunday=True))
        with args.destination.open("w",encoding="utf-8") as f:
            pstats.Stats(p,stream=f).strip_dirs().sort_stats("tottime").print_stats(30)
    else:
        run_proof(args.kind,args.destination,args.start_method,args.evidence_dir)

if __name__=="__main__":
    main()
