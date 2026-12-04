"""One leader, opportunistic helpers, and passive exchange through copied directories."""
from collections import Counter,deque
from concurrent.futures import ProcessPoolExecutor
from contextlib import ExitStack
from datetime import datetime,timezone
from itertools import cycle
import multiprocessing as mp
import os
from pathlib import Path
import random
import socket
import time

from .cases import ROOT
from .design import digest,seed,wire
from .match import simulate
from .plans import SHARES,make_context,make_plan
from .storage import (BOOT,PLAN_LIMIT,Journal,FullJournal,Pool,NewFormat,atomic,bounded_json,extra_case,filename,folders,free_full)

def utc():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")

def heartbeat_rates(dirs,now=None):
    now=now or time.time()
    rates={}
    for d in dirs:
        try:
            s=bounded_json(d/"status.json",64000)
            stamp=datetime.fromisoformat(s["updated"]).timestamp()
            rate=float(s["matches_per_second"])
            if -30<=now-stamp<=600 and 0<=rate<=10000:
                rates[s["machine"]]=rate
        except (OSError,ValueError,TypeError,KeyError,AttributeError,OverflowError,RecursionError):
            continue
    return rates

def worker(job):
    u,si,ci,s,c,a=job
    compact,full=simulate(s,c,a)
    return u,si,ci,compact,full

def ordered_units(p,machine,helper):
    order=list(range(len(p["units"])))
    if helper:
        random.Random(seed(p["id"],machine)).shuffle(order)
    return order

class Runner:
    def __init__(self,args):
        self.args=args
        self.data=args.data_dir.resolve()
        self.compact=Journal(self.data)
        self.full=FullJournal(Path(str(self.data)+"-full"))
        self.machine=args.machine or socket.gethostname()
        self.role="helper" if args.helper else "leader"
        self.key=str(args.case_seed if args.case_seed is not None else (seed(self.machine) if args.helper else 20261204))
        self.extra_token=digest("extra cases",self.key)[:16]
        self.start=time.monotonic()
        self.state_path=self.data/"run.json"
        self.elapsed_before=0
        self.pool=Pool()
        self.window=deque()
        self.written=self.compact_bytes=self.full_bytes=0
        self.full_skipped=0
        self.extra_index={}
        self.full_ok=free_full(self.full.path)
        self.here=Counter()
        self.order={}
        self.started=utc()
        self.baseline=max(.05,.28*args.workers)
        self.orders_played=Counter()
        self.orders_seen={}
        self.stage_seconds=Counter()
        self.tlast=self.start

    def dirs(self):
        return folders([self.data],self.args.in_dir)

    def sync(self):
        dirs=self.dirs()
        self.pool.discover(dirs if self.args.helper else [self.data],check_format=self.args.helper,seconds=1)
        self.pool.scan(dirs)
        return dirs

    def batch(self,p,indices,pool,*,extras=False):
        jobs=[]
        for i in indices:
            if extras:
                token=self.extra_token
                u=f"x{token}-{i}"
                si,ci=i%len(p["specs"]),-1
                c=extra_case(token,i,p)
                a=False
            else:
                u=i
                si,ci,a=p["units"][i]
                c=p["cases"][ci]
            jobs.append((u,si,ci,p["specs"][si],c,a))
        self.full_ok=free_full(self.full.path)
        started=time.monotonic()
        for u,si,ci,compact,full in pool.map(worker,jobs,chunksize=1):
            row=[p["id"],u,self.machine,si,ci,*compact]
            if self.full_ok:
                self.full_ok=free_full(self.full.path)
            if self.full_ok:
                full.update(plan=p["id"],unit=u,machine=self.machine,strategy_id=si,case_id=ci)
                self.full_bytes+=self.full.append(full)
            else:
                self.full_skipped+=1
            self.compact_bytes+=self.compact.append(row)
            self.pool.accept(row)
            self.written+=1
            self.here[p["id"]]+=1
            self.window.append((time.monotonic(),1))
        wall=time.monotonic()-started
        if not extras and p["kind"]!="auction":
            rate=len(jobs)/max(.001,wall)
            self.baseline=.75*self.baseline+.25*rate
        self.stage_seconds[p["stage"]]+=wall
        self.orders_played[p["stage"]]+=len(jobs)
        self.status(p)

    def speed(self):
        now=time.monotonic()
        while self.window and self.window[0][0]<now-300:
            self.window.popleft()
        return sum(n for _,n in self.window)/max(.001,min(300,now-self.start))

    def status(self,p,finished=False):
        done=self.pool.done(p) if p else set()
        stage="ABCDE"[p["stage"]-1] if p and p["stage"] else "waiting"
        total=len(p["units"]) if p else 0
        pid=p["id"] if p else ""
        stage_plans=[q for q in self.pool.plans.values() if p and q["stage"]==p["stage"]]
        reached=sum(len(self.pool.done(q)) for q in stage_plans)
        planned=sum(len(q["units"]) for q in stage_plans)
        # Count each case once within its published plan, including helper completions.
        requested,realized,families,marks,refinements=set(),set(),set(),set(),set()
        from .analysis import region
        for q in stage_plans:
            units_seen=self.pool.done(q)
            stamp=(len(units_seen),len(self.pool.conflicts))
            if q["id"] not in self.orders_seen or self.orders_seen[q["id"]][0]!=stamp:
                summaries=[set() for _ in range(5)]
                for u in units_seen:
                    si,ci,auction=q["units"][u]
                    c=q["cases"][ci]
                    summaries[2].add(c["family"])
                    summaries[3].add(c["mark"])
                    if c.get("refine"):
                        summaries[4].add(tuple(c["refine"]))
                    if c.get("target_cell"):
                        summaries[4].add(("measured cell",*c["target_cell"]))
                    summaries[4].update((k,*v) for k,v in q["specs"][si].get("fine",{}).items() if k.startswith("band_"))
                    if c["field"]=="pressure":
                        summaries[0].add(tuple(c["cell"]))
                        if not auction:
                            row=self.pool.winner((q["id"],u))
                            summaries[1].add(region({"case":c,"m":row[-1]}))
                self.orders_seen[q["id"]]=(stamp,summaries)
            for total_set,part in zip((requested,realized,families,marks,refinements),self.orders_seen[q["id"]][1]):
                total_set.update(part)
        cover=(f"{stage} {reached}/{planned} planned units ≥1; {len(families)}/13 map families, "
               f"{len(marks)}/2 settings; pressure {len(requested)}/64 requested, "
               f"{len(realized)}/64 measured; {len(refinements)} refinements")
        stats=dict(machine=self.machine,role=self.role,workers=self.args.workers,stage=stage,
                   units_done_here=sum(self.machine in self.pool.rows[pid,u] for u in done),
                   units_done_all=len(done),units_total=total,matches=sum(self.here.values()),
                   matches_per_second=round(self.speed(),4),updated=utc(),plan=pid,coverage=cover,
                   full_tier="writing" if self.full_ok else "paused below 5 GB free",
                   conflicts=len(self.pool.conflicts),conflict_units=sorted(self.pool.conflicts,key=str)[-10:],
                   quarantined=sorted(self.pool.bad),complete=finished,
                   compact_bytes_session=self.compact_bytes,full_bytes_session=self.full_bytes,full_skipped_session=self.full_skipped,
                   stage_seconds=dict(self.stage_seconds),stage_matches=dict(self.orders_played))
        atomic(self.data/"status.json",stats)
        atomic(ROOT/"logs/atlas.status",f'{self.machine} {self.role} {cover} | {stats["matches"]} matches | {self.speed():.2f}/s | {stats["updated"]}')
        if not self.args.helper:
            atomic(self.state_path,dict(key=self.key,elapsed=self.elapsed_before+time.monotonic()-self.start,
                                       started=self.started,complete=finished))

    def leader(self,pool):
        # A previous binary's plan is immutable, even when its run stopped
        # before the first result. Never replace it with a new stage one.
        self.pool.discover([self.data],check_format=True)
        if self.state_path.exists():
            saved=bounded_json(self.state_path,10000)
            self.key=saved["key"]
            self.elapsed_before=saved["elapsed"]
            self.started=saved["started"]
            if saved["complete"]:
                return 0
        # On restart, finish reading our own durable state before scheduling.
        # Mirrored input keeps its per-batch deadline.
        self.pool.scan([self.data],seconds=float("inf"))
        self.sync()
        for (pid,u),copies in self.pool.rows.items():
            if self.machine in copies:
                self.here[pid]+=1
        prior=sorted((p for p in self.pool.plans.values() if p["stage"]),key=lambda q:(q["stage"],q["ext"]))
        if prior and self.machine!=prior[0]["leader"]:
            raise ValueError("resume the leader with the original --machine name")
        budget=self.args.hours*3600
        stages=self.args.workers
        for stage,share in enumerate(SHARES,1):
            if prior and prior[-1]["stage"]>stage:
                continue
            existing=[p for p in prior if p["stage"]==stage]
            end=self.start+budget*sum(SHARES[:stage])-self.elapsed_before
            p=existing[-1] if existing else None
            ctx=p["context"] if p else None
            context_bad=frozenset(self.pool.bad)
            while True:
                dirs=self.sync()
                if self.pool.bad!=context_bad:
                    # Previously published units remain replayable. New
                    # extensions must select from the repaired pooled evidence.
                    ctx=None
                    context_bad=frozenset(self.pool.bad)
                if self.pool.bad:
                    repaired=False
                    for old in prior:
                        if old is p:
                            continue
                        done=self.pool.done(old)
                        missing=[i for i in range(len(old["units"])) if i not in done][:stages]
                        if missing:
                            self.batch(old,missing,pool)
                            repaired=True
                            break
                    if repaired:
                        continue
                if p and len(self.pool.done(p))<len(p["units"]):
                    done=self.pool.done(p)
                    units=[i for i in range(len(p["units"])) if i not in done][:stages]
                    self.batch(p,units,pool)
                    continue
                ext=p["ext"]+1 if p else 0
                remaining=end-time.monotonic()
                # Confirm the auction-only sweep before crossing to C.
                compulsory=(ext<4 if stage==2 else ext==0)
                guard=max(4.,stages/max(.1,self.baseline)*1.8)
                if not compulsory and remaining<guard*1.6:
                    break
                rows=self.pool.resolved()
                rates=heartbeat_rates(dirs)
                others=sum(v for k,v in rates.items() if k!=self.machine and k not in self.pool.bad)
                if ctx is None:
                    breadth=min(40,max(3,int((share*budget*(self.baseline+others))**.5/2)))
                    ctx=make_context(stage,rows,self.key,breadth)
                factor=5 if stage==2 and ext%4==1 else 1
                seconds=max(1.,remaining-guard)
                if stage==2:
                    seconds/=max(1,4-ext%4)
                # Bounded commitments keep the entire unclaimed tail affordable by the leader.
                count=int(min(seconds*self.baseline*.65, min(seconds,600 if budget>=3600 else 45)*(self.baseline+others)*.8)*factor)
                count=max(1,min(32000,count))
                if count>=stages:
                    count=count//stages*stages
                if stage==4 and not existing and not ext:
                    # Nineteen full-snapshot policies can be far slower than the screen fields.
                    count=min(count,max(stages,int(max(0,remaining-guard)*.10*self.baseline)))
                while True:
                    p=make_plan(stage,ext,count,self.key,self.machine,ctx,prior,rows,prior[-1]["id"] if prior else None)
                    if max(len(p["specs"]),len(p["cases"]))<=10000 and len(wire(p))+1<=PLAN_LIMIT:
                        break
                    if count==1:
                        raise ValueError("one plan unit exceeds the interchange limit")
                    count=max(1,count//2)
                atomic(self.data/"plan"/filename(p),p)
                self.pool.origins[p["id"]].add(self.data)
                prior.append(p)
                self.pool.plans[p["id"]]=p
                self.status(p)
        self.status(prior[-1],True)
        return 0

    def helper(self,pool):
        end=self.start+self.args.hours*3600
        initialized=False
        while time.monotonic()<end:
            dirs=self.sync()
            plans=sorted((p for p in self.pool.plans.values() if p["stage"]),key=lambda p:(p["stage"],p["ext"]))
            if not initialized:
                for (pid,u),copies in self.pool.rows.items():
                    if self.machine in copies:
                        self.here[pid]+=1
                initialized=True
            if not plans:
                p=BOOT
            else:
                p=plans[-1]
            done=self.pool.done(p)
            if p["id"] not in self.order:
                self.order={p["id"]:ordered_units(p,self.machine,True)}
            remaining=[u for u in self.order[p["id"]] if u not in done]
            # Sync lags by roughly two minutes. Small/new plans still accept help
            # until a last short leader-sized batch remains.
            rates=heartbeat_rates(dirs)
            direct=self.data.parent==self.args.in_dir.resolve()
            # Directly shared folders have no transport delay. Git mirrors refresh
            # every two minutes. Always leave enough units for in-flight batches.
            delay=1 if direct else 120
            rate=sum(rates.values()) or self.baseline
            tail=max(2*self.args.workers,int(rate*2*delay))
            if len(remaining)>tail:
                self.batch(p,remaining[:self.args.workers],pool)
            else:
                idx=self.extra_index.get(p["id"],0)
                token=self.extra_token
                while (p["id"],f"x{token}-{idx}") in self.pool.rows:
                    idx+=1
                self.batch(p,range(idx,idx+self.args.workers),pool,extras=True)
                self.extra_index[p["id"]]=idx+self.args.workers
        return 0

class PoolGroup:
    """Keep each Windows executor below its native wait-handle limit."""
    def __init__(self,slots):
        self.slots=slots

    def map(self,func,items,chunksize=1):
        pending=[executor.submit(func,item) for executor,item in zip(cycle(self.slots),items)]
        return (future.result() for future in pending)


def run(args):
    runner=Runner(args)
    method=args.start_method or ("spawn" if os.name=="nt" or __import__("sys").platform=="darwin" else "fork")
    try:
        context=mp.get_context(method)
        with ExitStack() as stack:
            limit=61 if os.name=="nt" else args.workers
            slots=[]
            for start in range(0,args.workers,limit):
                size=min(limit,args.workers-start)
                executor=stack.enter_context(ProcessPoolExecutor(size,mp_context=context))
                slots.extend([executor]*size)
            if args.workers>limit:
                executor=PoolGroup(slots)
            return runner.helper(executor) if args.helper else runner.leader(executor)
    except NewFormat:
        return 75
