"""Real process / real engine integration proof, with one shared read-only incoming parent.

    python -m sim.atlas.poolcheck
"""
import json
import os
from pathlib import Path
import subprocess
import sys
import time

from .cases import ROOT
from .design import digest
from .plans import make_context,make_plan
from .storage import Pool,atomic,filename
from .test_atlas import little_case
from .match import simulate


def launch(role,path,shared,workers,machine,seconds):
    cmd=[sys.executable,"-m","sim.atlas","run","--hours",str(seconds/3600),"--workers",str(workers),
         "--machine",machine,"--data-dir",str(path),"--in-dir",str(shared)]
    if role=="helper":
        cmd.extend(["--helper","--start-method","spawn"])
    return subprocess.Popen(cmd,cwd=ROOT,env=os.environ|{"SPICE_NO_KIT":"1","PYTHONHASHSEED":str(workers+17)},
                            start_new_session=os.name=="posix",stdout=subprocess.DEVNULL,stderr=subprocess.PIPE,encoding="utf-8")

def stop(child):
    if os.name=="posix":
        import signal
        try:
            os.killpg(child.pid,signal.SIGTERM)
        except ProcessLookupError:
            pass
    elif child.poll() is None:
        child.terminate()


def exercise(paths,helpers,kill=False):
    shared=paths[0].parent
    leader=paths[0]
    ctx=make_context(1,[],"poolcheck")
    p=make_plan(1,0,640,"poolcheck","leader",ctx,[],[],None)
    # A short, valid game with an ordinary weak field keeps this a transport test.
    # Preserve the screen candidates, real auctions, matched maps and real economic actions.
    p["cases"]=[little_case(i) for i in range(len(p["cases"]))]
    p["id"]=digest({k:v for k,v in p.items() if k!="id"})[:16]
    atomic(leader/"plan"/filename(p),p)
    workers=8//(helpers+1)
    children=[]
    try:
        children=[launch("helper",paths[i+1],shared,workers,f"helper-{i}",160) for i in range(helpers)]
        children.append(launch("leader",leader,shared,workers,"leader",1))
        deadline=time.monotonic()+210
        killed=False
        while children[-1].poll() is None:
            if time.monotonic()>deadline:
                raise TimeoutError("leader failed to finish the fixture")
            if kill and not killed:
                status=paths[1]/"status.json"
                if status.exists() and json.loads(status.read_text(encoding="utf-8"))["units_done_all"]>=320:
                    # Terminate the helper parent after a published batch. No leases survive.
                    stop(children[0])
                    killed=True
            time.sleep(.15)
        if children[-1].returncode!=0:
            raise RuntimeError(children[-1].stderr.read()[-3000:])
        for child in children[:-1]:
            if child.poll() not in (0,None) and not killed:
                raise RuntimeError(child.stderr.read()[-3000:])
        pools=Pool()
        pools.discover(paths)
        pools.scan(paths,seconds=60)
        done=pools.done(p)
        contributors={}
        dup=0
        for u in done:
            copies=pools.rows[p["id"],u]
            dup+=len(copies)-1
            r=pools.winner((p["id"],u))
            contributors[r[2]]=contributors.get(r[2],0)+1
        assert len(done)==len(p["units"]) and not pools.conflicts
        assert len(contributors)==helpers+1 and (not kill or killed)
        next_plan=json.loads((leader/"plan/stage-2.json").read_text(encoding="utf-8"))
        assert set(contributors)<=next_plan["input_matches"].keys()
        # Replay spawned helper work locally with the kit available, including
        # complete seat scores and every pressure metric in the comparison.
        for child in children[:-1]:
            stop(child)
        checked=0
        for machine in sorted(contributors.keys()-{"leader"}):
            units=[u for u in sorted(done) if machine in pools.rows[p["id"],u]][:8]
            for u in units:
                si,ci,auction=p["units"][u]
                compact,_=simulate(p["specs"][si],p["cases"][ci],auction)
                assert compact==pools.rows[p["id"],u][machine][5:]
                checked+=1
        print(json.dumps(dict(helpers=helpers,killed=killed,units=len(done),duplicates=dup,
                              spawn_replays=checked,contributors=contributors,next_inputs=next_plan["input_matches"])),flush=True)
        return dup/len(done)
    finally:
        for child in children:
            if child.poll() is None:
                stop(child)
            child.wait(timeout=15)


def main():
    from tempfile import TemporaryDirectory
    for helpers,kill in [(1,False),(1,True),(3,False)]:
        with TemporaryDirectory(prefix="atlas-pool-",dir=ROOT/"data") as tmp:
            root=Path(tmp)
            paths=[root/f"atlas-t{i+1}" for i in range(helpers+1)]
            rate=exercise(paths,helpers,kill)
            if rate>=.04:
                raise AssertionError(f"duplicate share {rate:.1%}")

if __name__=="__main__":
    main()
