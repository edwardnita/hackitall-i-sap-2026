"""Reproduce offline build measurements. Proof output belongs in a fresh trial directory."""
import argparse
from collections import Counter,defaultdict
from concurrent.futures import ProcessPoolExecutor
import cProfile
import json
from pathlib import Path
import pstats
from statistics import mean
import time

from .analysis import region
from .cases import case, FIXED, cached_map, field_for_case
from .design import digest, seed, stratum, wire
from .genome import ANCHORS,OPTIONS,anchor
from .match import simulate,decode_scores,METRICS
from .plans import CENTER_SPEC,gene
from .storage import Journal,free_full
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
    elif kind=="envelope":
        c=case("calibration",0,"invasion",sunday=True)
        for rival in [*({"fixed":k} for k in FIXED),*(random_gene("envelope",i) for i in range(12))]:
            yield CENTER_SPEC,c|{"rivals":[rival]}
        for i in range(64*3):
            cell=stratum("calibration-cells",i,64)
            yield CENTER_SPEC,c|dict(field="pressure",cell=[cell//16,cell//4%4,cell%4],
                                     layout=("uniform","mixed","concentrated")[i//64],index=i,pressure_seed="envelope")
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
        original=play(f,"atlas",c["settings"],c["seed"],order,map_data=m)
    compact,full=simulate(s,c)
    if kind=="parity":
        expected=sorted((r["team"],r["net_worth"]) for r in original)
        assert expected==[(r["team"],r["net_worth"]) for r in full["teams"]]
    return compact,full

def run_proof(kind,destination):
    if destination.exists() or Path(str(destination)+"-full").exists():
        raise ValueError("use a fresh trial directory")
    compact=Journal(destination)
    full=Journal(Path(str(destination)+"-full"))
    started=time.monotonic()
    jobs=list(proof_jobs(kind))
    pid=digest(kind,jobs)[:16]
    with ProcessPoolExecutor(8) as pool:
        for i,(r,f) in enumerate(pool.map(job,[(kind,s,c) for s,c in jobs],chunksize=1)):
            f.update(plan=pid,unit=i,machine="build")
            if free_full(full.path):
                full.append(f)
            compact.append([pid,i,"build",i,i,*r])
    duration=time.monotonic()-started
    result=dict(kind=kind,units=len(jobs),seconds=duration,rate=len(jobs)/duration)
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

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kind",choices=("anchors","parity","envelope","profile"))
    parser.add_argument("destination",type=Path)
    args=parser.parse_args()
    if args.kind=="profile":
        p=cProfile.Profile()
        p.runcall(simulate,CENTER_SPEC,case(8248,0,"mixed",sunday=True))
        with args.destination.open("w",encoding="utf-8") as f:
            pstats.Stats(p,stream=f).strip_dirs().sort_stats("tottime").print_stats(30)
    else:
        run_proof(args.kind,args.destination)

if __name__=="__main__":
    main()
