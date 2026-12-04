"""Portable append-only journals and bounded, incremental JSON import."""
from collections import defaultdict, Counter
import base64
import json
import math
import os
from pathlib import Path
import re
import shutil
import time
import zlib
from .analysis import sid, ratio
from .cases import FIXED, FLAGS, HIDDEN, KNOWN_SETTINGS, MAP_AXES, LAYOUTS, FAMILIES, case
from .design import digest,wire
from .genome import BLOCKS,CENTER,OPTIONS,RANGES
from .conditions import valid_rule
from .match import METRICS,decode_scores
from .plans import FORMAT, CENTER_SPEC
from .pressure import PARAMS,PROFILES

ROTATE = 3_900_000
PLAN_LIMIT = 12_000_000
LIMIT = 5_000_000_000
PLAN_NAME = re.compile(r"stage-([1-5])(?:-ext([1-9][0-9]{0,8}))?\.json\Z")
class NewFormat(Exception):
    pass

def bounded_json(path,limit):
    if path.is_symlink() or not path.is_file() or path.stat().st_size>limit:
        return None
    with path.open("rb") as f:
        blob=f.read(limit+1)
    if len(blob)>limit:
        return None
    return json.loads(blob.decode("utf-8"))

def atomic(path,obj):
    path.parent.mkdir(parents=True,exist_ok=True)
    tmp=path.with_suffix(".tmp-"+str(os.getpid()))
    with tmp.open("w",encoding="utf-8",newline="\n") as f:
        f.write((obj if isinstance(obj,str) else wire(obj))+"\n")
    for attempt in range(5):
        try:
            tmp.replace(path)
            break
        except PermissionError:
            if attempt==4:
                raise
            # Windows readers can briefly hold the prior file during a copy.
            time.sleep(.025*2**attempt)

def folders(roots,in_dir):
    result=list(roots)
    if in_dir.is_dir():
        result.extend(p for p in sorted(in_dir.iterdir()) if not p.is_symlink() and p.is_dir()
                      and not p.name.endswith("-full"))
    return list(dict.fromkeys(p.resolve() for p in result))

def valid_spec(s):
    if set(s)=={"fixed"}:
        return s["fixed"] in FIXED
    if not set(s)<={"genes","fine","rules"} or "genes" not in s:
        return False
    if len(s.get("rules",[]))>1 or not all(valid_rule(r,OPTIONS) for r in s.get("rules",[])):
        return False
    if not all(k in OPTIONS and v in OPTIONS[k] for k,v in s["genes"].items()):
        return False
    bounds=dict(first_cap=(0,1),second_cap=(0,1),bid_guard_ms=(1,1000),site_quantile=(0,1),twin_discount=(0,3))
    for k,v in s.get("fine",{}).items():
        if k.startswith("band_") and k[5:] in RANGES:
            if not (isinstance(v,list) and len(v)==2 and all(type(n)==int for n in v) and 0<=v[0]<v[1]<=2**24):
                return False
        elif k not in bounds or type(v) not in (float,int) or not bounds[k][0]<=v<=bounds[k][1]:
            return False
    return True

def valid_case(c):
    required={"seed","roster_seed","map_seed","teams","family","params","shape","settings","mark","seat",
              "field","absent","index","cell","layout"}
    if not required<=c.keys() or c["shape"] not in ("sunday","robustness"):
        return False
    if c["shape"]=="sunday" and (c["teams"]!=20 or c["params"].get("outposts_per_team") not in (1.9,2.)):
        return False
    settings=c["settings"]
    if set(c)-{"seed","roster_seed","map_seed","teams","family","params","shape","settings","mark","seat","field",
              "absent","index","cell","layout","rivals","refine","pressure_seed","auction_grid","profile","target_cell","allocation"}:
        return False
    if "allocation" in c and ("target_cell" not in c or c["allocation"]!=c["target_cell"]):
        return False
    if "target_cell" in c and not (c["field"]=="pressure" and isinstance(c["target_cell"],list)
            and len(c["target_cell"])==3 and all(type(n)==int and 0<=n<4 for n in c["target_cell"])):
        return False
    if type(c.get("absent",0))!=int or c.get("absent",0) not in (0,1,2):
        return False
    if c.get("profile") not in (None,*PROFILES):
        return False
    if "pressure_seed" in c and (type(c["pressure_seed"]) not in (str,int) or len(str(c["pressure_seed"]))>128):
        return False
    if "auction_grid" in c and (type(c["auction_grid"])!=int or not 0<=c["auction_grid"]<=100):
        return False
    if "refine" in c:
        v=c["refine"]
        if not (isinstance(v,list) and len(v)==3 and v[0] in PARAMS and type(v[1])==type(v[2])==int and 0<=v[1]<v[2]<=2**24):
            return False
    if c["family"] not in (*FAMILIES,"sampled") or c["teams"] not in (8,12,20):
        return False
    if c["field"] not in ("weak","mixed","blind","hostile","mirror","pressure","invasion","population"):
        return False
    if not (c["seat"] in ("first","seeded","last") and c["mark"] in ("known","varied") and
            c["layout"] in LAYOUTS and len(c["cell"])==3 and all(type(x)==int and 0<=x<4 for x in c["cell"])):
        return False
    if set(settings)!=set((*HIDDEN,*FLAGS,"auctionRoundDurationSeconds","auctionStrategy","playingTicks")):
        return False
    if not (settings["playingTicks"] in (50,300,400,500,600,700,1800) and settings["auctionStrategy"] in ("SEQUENTIAL","ZONE_PARALLEL")
            and settings["auctionRoundDurationSeconds"] in (3,5,10)):
        return False
    if not all(type(settings[k]) is bool for k in FLAGS):
        return False
    if c["mark"]=="known" and any(settings[k] for k in FLAGS):
        return False
    if c["mark"]=="known" and any(settings[k] not in allowed for k,allowed in KNOWN_SETTINGS.items()):
        return False
    for k,(lo,hi) in HIDDEN.items():
        if type(settings[k]) not in (int,float) or not lo<=settings[k]<=hi:
            return False
    for k in ("startingBalance","contractCancelPenaltyPercent"):
        if type(settings[k])!=int:
            return False
    for k in ("people_per_team","supplier_count","base_price"):
        if k in c["params"] and type(c["params"][k])!=int:
            return False
    for k,v in c["params"].items():
        if k in ("allow_monopoly","allow_duopoly","allow_complete_shelf"):
            if type(v) is not bool:
                return False
        elif k not in MAP_AXES or type(v) not in (int,float) or not MAP_AXES[k][0]<=v<=MAP_AXES[k][1]:
            return False
    if c["field"] in ("invasion","population"):
        if not 1<=len(c["rivals"])<=19 or not all(valid_spec(s) for s in c["rivals"]):
            return False
    elif "rivals" in c:
        return False
    return all(type(c[k])==int and 0<=c[k]<2**63 for k in ("map_seed","index","seed","roster_seed"))

def valid_plan(p):
    if p.get("format")!=FORMAT:
        return False
    if p["id"]!=digest({k:v for k,v in p.items() if k!="id"})[:16]:
        return False
    kinds={1:("screen",),2:("factorial","auction","confirmation","race"),3:("cross",),
           4:("population",),5:("conditions",)}
    if p.get("kind") not in kinds.get(p.get("stage"),()):
        return False
    if not isinstance(p.get("leader"),str) or not 1<=len(p["leader"])<=128:
        return False
    ctx=p["context"]
    if not valid_spec(ctx["base"]) or "genes" not in ctx["base"]:
        return False
    if set(ctx["options"])!=set(OPTIONS) or any(not v or len(v)>len(OPTIONS[k]) or
            any(choice not in OPTIONS[k] for choice in v) for k,v in ctx["options"].items()):
        return False
    if not 1<=ctx["breadth"]<=40 or set(ctx["blocks"])!=set(BLOCKS):
        return False
    if any(not 1<=len(v)<=10 or not all(valid_spec(s) and "genes" in s for s in v)
           for v in ctx["blocks"].values()):
        return False
    if not 1<=len(ctx["finalists"])<=40 or not all(valid_spec(s) for s in ctx["finalists"]):
        return False
    s,c,u=p["specs"],p["cases"],p["units"]
    return (p["stage"] in range(1,6) and type(p["ext"])==int and 0<=p["ext"]<=99999999
            and isinstance(p["key"],str) and len(p["key"])<=128
            and 0<len(s)<=10000 and 0<len(c)<=10000 and 0<len(u)<=100000
            and all(valid_spec(a) for a in s) and all(valid_case(a) for a in c)
            and all(type(a)==int and 0<=a<len(s) and type(b)==int and 0<=b<len(c) and t in (0,1)
                    for a,b,t in u))

def filename(p):
    return "stage-"+str(p["stage"])+(f'-ext{p["ext"]}' if p["ext"] else "")+".json"

class Journal:
    def __init__(self,path):
        self.path=path
        self.path.mkdir(exist_ok=True,parents=True)
        files=sorted(path.glob("rows-????????.jsonl"))
        self.index=int(files[-1].stem[5:]) if files else 0
        self.size=files[-1].stat().st_size if files else 0
        if self.size:
            with files[-1].open("rb") as f:
                f.seek(-1,2)
                if f.read()!=b"\n":
                    self.index+=1
                    self.size=0

    def append(self,obj):
        blob=(wire(obj)+"\n").encode("utf-8")
        return self.write_line(blob)

    def write_line(self,blob):
        if len(blob)>=ROTATE:
            raise ValueError("one result exceeds the journal limit")
        if self.size+len(blob)>=ROTATE:
            self.index+=1
            self.size=0
        with (self.path/f"rows-{self.index:08}.jsonl").open("ab") as f:
            f.write(blob)
        self.size+=len(blob)
        return len(blob)

class FullJournal(Journal):
    """Keep unusually long auction transcripts without exceeding a shard's limit."""
    def __init__(self,path):
        super().__init__(path)
        # Also protect custom --data-dir names outside the default data tree.
        try:
            with (path/".gitignore").open("x",encoding="utf-8",newline="\n") as f:
                f.write("*\n")
        except FileExistsError:
            pass

    def append(self,obj):
        blob=(wire(obj)+"\n").encode("utf-8")
        if len(blob)<ROTATE:
            return self.write_line(blob)
        key={k:obj[k] for k in ("plan","unit","machine")}
        key["encoding"]="zlib-base64"
        size=(ROTATE-len(wire(key))-96)*3//4
        if size<1:
            raise ValueError("journal limit too small for a full-record header")
        payload=zlib.compress(blob)
        count=(len(payload)+size-1)//size
        written=0
        for i in range(count):
            part=base64.b64encode(payload[i*size:(i+1)*size]).decode("ascii")
            written+=super().append(key|dict(part=i,parts=count,data=part))
        return written

def full_records(folder):
    """Yield complete logical matches from a local full journal in write order."""
    pending=[]
    identity=None
    for path in sorted(folder.glob("rows-????????.jsonl")):
        with path.open(encoding="utf-8") as file:
            for line in file:
                if not line.endswith("\n"):
                    break
                row=json.loads(line)
                if row.get("encoding")!="zlib-base64":
                    pending=[]
                    identity=None
                    yield row
                    continue
                key=(row["plan"],row["unit"],row["machine"],row["parts"])
                if row["part"]==0:
                    pending=[]
                    identity=key
                if key==identity and row["part"]==len(pending):
                    pending.append(base64.b64decode(row["data"],validate=True))
                    if len(pending)==row["parts"]:
                        yield json.loads(zlib.decompress(b"".join(pending)))
                        pending=[]
                        identity=None

class Pool:
    def __init__(self):
        self.plans={}
        self.files={}
        self.plan_files={}
        self.rows=defaultdict(dict)
        self.bad=set()
        self.conflicts=set()
        self.replicas=0
        self.extra_cases={}
        self._done=defaultdict(set)
        self._indexes={}
        self._resolved={}
        self.origins=defaultdict(set)
        self.sources={}
        self.pending=defaultdict(set)
        self._discovery={}
        self.plans[BOOT["id"]]=BOOT

    def discover(self, dirs, *, check_format=False, seconds=None):
        deadline = time.monotonic()+seconds if seconds is not None else float("inf")
        for d in dirs:
            folder=d/"plan"
            if folder.is_symlink() or not folder.is_dir():
                continue
            # Keep our position even in a mirror containing many broken files.
            # Exhausting the iterator rescans on the next batch for new plans.
            iterator=self._discovery.setdefault(folder,folder.glob("stage-*.json"))
            for path in iterator:
                m=PLAN_NAME.fullmatch(path.name)
                if m:
                    try:
                        stat=path.stat()
                        signature=(stat.st_size,stat.st_mtime_ns,stat.st_ino)
                        if self.plan_files.get(path)!=signature:
                            p=bounded_json(path,PLAN_LIMIT)
                            if isinstance(p,dict):
                                if check_format and type(p.get("format")) is int and p["format"]!=FORMAT:
                                    raise NewFormat()
                                if valid_plan(p) and (p["stage"],p["ext"])==(int(m[1]),int(m[2] or 0)):
                                    self.plans[p["id"]]=p
                                    self.origins[p["id"]].add(d.resolve())
                                    for pending_path in self.pending.pop(p["id"],()):
                                        self.files.pop(pending_path,None)
                            self.plan_files[path]=signature
                    except (ValueError,TypeError,KeyError,OSError,RecursionError,AttributeError,OverflowError):
                        pass
                if time.monotonic()>=deadline:
                    return
            self._discovery.pop(folder,None)

    def scan(self,dirs,*,seconds=2):
        end=time.monotonic()+seconds
        for d in dirs:
            identity=None
            try:
                status=bounded_json(d/"status.json",64000)
                if isinstance(status,dict):
                    identity=status.get("machine")
            except (OSError,ValueError,TypeError,RecursionError):
                pass
            # glob streams the directory. Resume where the scan yielded, so a
            # damaged mirror cannot permanently starve later result shards.
            key=("rows",d)
            iterator=self._discovery.setdefault(key,d.glob("rows-????????.jsonl"))
            for path in iterator:
                if time.monotonic()>end:
                    return False
                try:
                    stat=path.stat()
                    if path.is_symlink() or not path.is_file() or stat.st_size>ROTATE:
                        continue
                    token=(stat.st_ino,stat.st_mtime_ns,stat.st_size)
                    old,offset=self.files.get(path,(None,0))
                    if old==token and offset==stat.st_size:
                        continue
                    if old and (old[0]!=token[0] or old[2]>token[2] or (old[1]!=token[1] and old[2]==token[2])):
                        offset=0
                    with path.open("rb") as f:
                        f.seek(offset)
                        while time.monotonic()<end:
                            line=f.readline(8192)
                            if not line:
                                break
                            if not line.endswith(b"\n"):
                                if len(line)==8192:
                                    # Skip malformed long records up to the file size bound.
                                    while line and not line.endswith(b"\n"):
                                        line=f.readline(65536)
                                    offset=f.tell()
                                break
                            offset=f.tell()
                            try:
                                row=json.loads(line.decode("utf-8"))
                                if type(row)!=list or len(row)!=7 or not isinstance(row[0],str):
                                    continue
                                if identity and row[2]!=identity:
                                    continue
                                plan=self.plans.get(row[0])
                                if not plan:
                                    if len(self.pending)<256 and re.fullmatch(r"[a-f0-9]{16}",row[0]):
                                        self.pending[row[0]].add(path)
                                    continue
                                if row[2]==plan["leader"] and d.resolve() not in self.origins[row[0]]:
                                    continue
                                self.accept(row)
                            except (KeyError,ValueError,AttributeError,IndexError,TypeError,OverflowError,RecursionError):
                                continue
                    self.files[path]=(token,offset)
                except OSError:
                    continue
            self._discovery.pop(key,None)
        return True

    def accept(self,row):
        plan,u,machine,si,ci,packed,m=row
        p=self.plans.get(plan)
        if not p or not isinstance(machine,str) or not 1<=len(machine)<=128:
            return
        if type(si)!=int or type(ci)!=int:
            return
        if type(u)==int:
            if not 0<=u<len(p["units"]) or p["units"][u][:2]!=[si,ci]:
                return
            auction=p["units"][u][2]
            c=p["cases"][ci]
        else:
            # Extras name their seed and ordinal; the plan fixes all admitted strategies.
            if not isinstance(u,str) or not re.fullmatch(r"x[0-9a-f]{16}-[0-9]{1,10}",u):
                return
            if type(si)!=int or not 0<=si<len(p["specs"]) or ci!=-1:
                return
            token,index=u[1:].split("-")
            if si!=int(index)%len(p["specs"]):
                return
            if (plan,u) not in self.extra_cases:
                self.extra_cases[plan,u]=extra_case(token,int(index),p)
            c=self.extra_cases[plan,u]
            auction=False
        if not (isinstance(packed,str) and len(packed)<=405 and type(m)==list and len(m) in ((len(METRICS),len(METRICS)+7) if auction else (len(METRICS),))
                and all(type(v)==int and -1<=v<=10**12 for v in m)):
            return
        wallet=c["settings"]["startingBalance"]
        if not (0<=m[0]<=wallet and -1<=m[1]<=wallet and 0<=m[8]<=wallet and 0<=m[9]<=2
                and 0<=m[4]<=2*(c["teams"]-1) and m[18]<=m[12]):
            return
        if not auction and not (0<=m[2]<=1000 and 0<=m[3]<=1000):
            return
        try:
            scores=decode_scores(packed)
        except (ValueError,TypeError,OverflowError):
            return
        if len(scores)!=(0 if auction else c["teams"]):
            return
        old=self.rows[plan,u]
        if machine in old and old[machine]==row:
            return
        disputed=any(value[3:]!=row[3:] for value in old.values())
        old[machine]=row
        previous_bad=set(self.bad) if disputed or (plan,u) in self.conflicts else self.bad
        if disputed or (plan,u) in self.conflicts:
            self.conflicts.add((plan,u))
            # A later leader replay can clear the helper which agreed with it.
            self.bad.clear()
            for k in self.conflicts:
                copies=self.rows[k]
                leader=self.plans[k[0]]["leader"]
                if leader not in copies:
                    self.bad.update(copies)
                else:
                    truth=copies[leader][3:]
                    self.bad.update(m for m,r in copies.items() if m!=leader and r[3:]!=truth)
        if previous_bad!=self.bad:
            self._done.clear()
            for k in self.rows:
                if type(k[1])==int and self.winner(k):
                    self._done[k[0]].add(k[1])
        elif type(u)==int:
            if self.winner((plan,u)):
                self._done[plan].add(u)
            else:
                self._done[plan].discard(u)

    def winner(self,k):
        copies=self.rows[k]
        lead=self.plans[k[0]]["leader"]
        if lead in copies:
            return copies[lead]
        return next((copies[m] for m in sorted(copies) if m not in self.bad),None)

    def done(self,p):
        return self._done[p["id"]]

    def resolved(self,allowed=None):
        out=[]
        for k in self.rows:
            if allowed is not None and k[0] not in allowed:
                continue
            r=self.winner(k)
            if not r:
                continue
            cached=self._resolved.get(k)
            if cached and cached[0] is r:
                out.append(cached[1])
                continue
            pid,u,machine,si,ci,packed,m=r
            p=self.plans[pid]
            c=p["cases"][ci] if ci>=0 else self.extra_cases[k]
            spec=p["specs"][si]
            if pid not in self._indexes:
                self._indexes[pid]=([sid(s) for s in p["specs"]],[digest(x)[:16] for x in p["cases"]])
            ids,cids=self._indexes[pid]
            scores=decode_scores(packed)
            out.append(dict(plan=pid,unit=u,machine=machine,stage=p["stage"],kind=p["kind"],case=c,spec=spec,s=ids[si],
                            cid=cids[ci] if ci>=0 else digest(c)[:16],scores=scores,ratio=ratio(scores) if scores else 0,
                            m=m,auction=not scores,extra=ci<0))
            if p["stage"]==2 and scores and "genes" in spec:
                anchor=p["context"]["base"]["genes"]
                diff={axis for axis,v in (CENTER|spec["genes"]).items() if v!=anchor.get(axis,CENTER[axis])}
                if spec.get("fine"):
                    diff.add("first_cap")
                out[-1]["blocks"]=[block for block,axes in BLOCKS.items() if diff<=axes.keys()]
            self._resolved[k]=(r,out[-1])
        return sorted(out,key=lambda r:(r["plan"],type(r["unit"]) is str,r["unit"]))

def extra_case(token,index,p):
    panel=index//len(p["specs"])
    fields=("pressure","mixed","pressure","blind","pressure","weak","pressure","hostile") if p["stage"]==4 else ("mixed","blind","weak","pressure")
    return case(token,panel,fields[panel%len(fields)])

# The initial survivor is part of the interchange format. A helper can play
# reproducible extra cases before the first leader plan is copied.
_BOOT_BODY=dict(format=FORMAT,stage=0,ext=0,kind="bootstrap",key="bootstrap",
                leader="",specs=[CENTER_SPEC],cases=[],units=[],parent=None)
BOOT=_BOOT_BODY|{"id":digest(_BOOT_BODY)[:16]}

def free_full(path):
    return shutil.disk_usage(path).free>=LIMIT
