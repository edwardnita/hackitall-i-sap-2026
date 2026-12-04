"""Small deterministic tests. The build verification also exercises independent CLI processes."""
import json
import os
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

from ..engine import Engine
from ..mapgen import generate,load_kit_default
from ..run_match import view
from .analysis import metrics,series,sid,surviving
from .cases import case,field_for_case,field_label,stress_field,FIXED,FLAGS
from .design import wire
from .genome import GeneBot,OPTIONS
from .genome import observed_order_gap
from .match import simulate,encode_scores,decode_scores,METRICS
from .plans import CENTER_SPEC,make_plan,make_context,screens,factorial
from .runner import ordered_units
from .storage import Pool,Journal,FullJournal,full_records,ROTATE,NewFormat,atomic,filename,valid_plan


def little_case(i):
    c=case("unit",i,"weak")
    c.update(teams=8,shape="robustness")
    c["settings"]["playingTicks"]=50
    return c

class AtlasTests(unittest.TestCase):
    def plan(self):
        return make_plan(1,0,12,"test","leader",make_context(1,[],"test"),[],[],None)

    def test_strata(self):
        c=[case("field",i) for i in range(192)]
        self.assertEqual(len({tuple(x["cell"]) for x in c}),64)
        self.assertEqual(sum(r["mark"]=="varied" for r in c),48)
        self.assertEqual({r["family"] for r in c if r["family"]!="sampled"},set(__import__("sim.mapgen",fromlist=["FAMILIES"]).FAMILIES))
        for r in c:
            self.assertEqual(r,case("field",r["index"]))
            if r["shape"]=="sunday":
                self.assertEqual(r["teams"],20)
                self.assertIn(r["params"]["outposts_per_team"],(1.9,2.0))

    def test_mentor_settings(self):
        from collections import Counter
        cases=[case("sunday",i,sunday=True) for i in range(400)]
        self.assertEqual(Counter(c["params"]["outposts_per_team"] for c in cases),{2.:350,1.9:50})
        self.assertEqual(Counter(c["settings"]["playingTicks"] for c in cases),
                         {300:50,400:50,500:200,600:50,700:50})
        self.assertEqual(Counter(c["settings"]["auctionRoundDurationSeconds"] for c in cases),{3:100,5:100,10:200})
        visible=[c for c in cases if any(c["settings"][k] for k in FLAGS)]
        self.assertEqual(len(visible),10)
        self.assertTrue(all(c["mark"]=="varied" for c in visible))
        c=next(c for c in cases if c["absent"]==2)
        for field in ("weak","pressure"):
            seats=field_for_case(c|{"field":field},CENTER_SPEC)
            self.assertEqual(sum(name=="disconnected" for _,name,_ in seats),2)
            self.assertEqual(seats[0][0],1)
        self.assertEqual(case("sunday",0,"invasion")["absent"],0)

    def test_cross_platform_case(self):
        c=little_case(9)
        with patch.dict(os.environ,SPICE_NO_KIT="1"):
            self.assertEqual(len(load_kit_default()["stores"]),24)
            compact,full=simulate(CENTER_SPEC,c)
        self.assertEqual(simulate(CENTER_SPEC,c)[0],compact)
        self.assertEqual(len(decode_scores(compact[0])),8)
        self.assertEqual(len(full["teams"]),8)
        self.assertEqual(sum(v[2] for v in full["auction"]),sum(r["auction_spend"] for r in full["teams"]))

    def test_paired_auction(self):
        c=little_case(5)
        full=simulate(CENTER_SPEC,c)[1]
        auction=simulate(CENTER_SPEC,c,True)[1]
        self.assertEqual(full["cash"],auction["cash"])
        self.assertEqual(full["auction"],auction["auction"])
        self.assertTrue(auction["events"])

    def test_hidden_finish_and_auction_transcript(self):
        c=little_case(11)
        c["field"]="pressure"
        alternate=c|{"settings":c["settings"]|{"playingTicks":700}}
        a=simulate(CENTER_SPEC,c,True)[1]
        b=simulate(CENTER_SPEC,alternate,True)[1]
        self.assertEqual(a["timeline"],b["timeline"])
        self.assertEqual(len(a["teams"]),c["teams"])
        self.assertEqual(len(a["auction"]),sum(x[1]=="close" for x in a["timeline"]))
        self.assertEqual(sum(r["balance"] for r in a["teams"])+sum(lot[2] for lot in a["auction"]),
                         c["teams"]*c["settings"]["startingBalance"])

    def test_spawn_upgrade_exit_and_partial_rows(self):
        import subprocess
        import sys
        with TemporaryDirectory() as tmp:
            root=Path(tmp)
            atomic(root/"incoming/leader/plan/stage-1.json",{"format":999})
            rc=subprocess.run([sys.executable,"-m","sim.atlas","run","--helper","--hours",".001","--workers","1",
                               "--data-dir",str(root/"helper"),"--in-dir",str(root/"incoming"),
                               "--start-method","spawn"],env=os.environ|{"SPICE_NO_KIT":"1"},timeout=10)
            self.assertEqual(rc.returncode,75)
        pool=Pool()
        p=self.plan()
        pool.plans[p["id"]]=p
        si,ci,_=p["units"][0]
        for packed in ("","iz!","izzzz","x"):
            pool.accept([p["id"],0,"mirror",si,ci,packed,[0]*len(METRICS)])
        self.assertFalse(pool.done(p))

    def test_genome_options(self):
        for k,options in OPTIONS.items():
            for opt in options:
                GeneBot({k:opt})
        self.assertEqual(len({sid(s) for s in screens("k")}),len(screens("k")))
        axes={"a":[1,2],"b":[1,2,3]}
        self.assertEqual(len({wire(factorial(axes,i,"salt")) for i in range(6)}),6)
        self.assertTrue(all(k in FIXED for k in ("edge_twin_bid","anti_queue@manifest","reference")))

    def test_player_projection_and_ids(self):
        events=dict(contracts=[{"contractId":13}],expired=[8],cancelled=[10])
        self.assertEqual(observed_order_gap(5,0,events),(13,2))
        self.assertEqual(observed_order_gap(13,2,events),(13,2))
        gm=generate(94,8)
        for mask in range(1<<len(FLAGS)):
            flags={name:bool(mask&(1<<i)) for i,name in enumerate(FLAGS)}
            e=Engine(gm,dict(playingTicks=50,**flags),["A","B"])
            e.start_auction()
            for s in range(2):
                e.owner[s]=s
                e.owned[s].append(s)
            e.start_play()
            sids=[e.stores[s]["id"] for s in range(2)]
            d=e.suppliers[0]
            for t in (0,1,1,0):
                e.action(t,"POST","/contracts",dict(supplierId=d["id"],storeId=sids[t],offeredPrice=d["pricePerUnit"],quantityPerTick=1,durationTicks=4))
            v=view(e,0,None,[[0,0],[0,0]])
            self.assertEqual([c["contractId"] for c in v["contracts"]["contracts"]],[1,4])
            self.assertEqual("queuedQuantity" in v["suppliers"][0],flags["exposeQueuedDemand"])
            self.assertEqual("inventory" in v["storeDetails"][1],flags["publicStoreVisibility"])
            self.assertEqual(v["stores"][1]["pricing"] is not None,flags["publicStoreVisibility"])
            self.assertIn("inventory",v["storeDetails"][0])
            self.assertEqual("supplierLinks" in v,flags["playerSupplierAssociationsVisibility"])
            self.assertEqual(v["suppliers"][0]["activeTeams"] is not None,flags["playerSupplierAssociationsVisibility"])
            revenues=v["storeDetails"][1]["financials"] or {}
            self.assertEqual("totalRevenue" in revenues,flags["playerStoreRevenueVisibility"])
            self.assertEqual("recentRevenue" in revenues,flags["playerStoreRevenueSummaryVisibility"])
            self.assertEqual(set(r["teamName"] for r in v["leaderboard"]),{"A","B"})

    def test_wire_and_pool(self):
        p=self.plan()
        self.assertTrue(valid_plan(p))
        self.assertEqual(p,self.plan())
        self.assertNotEqual(ordered_units(p,"first",True),ordered_units(p,"second",True))
        self.assertEqual(sorted(ordered_units(p,"first",True)),list(range(12)))
        pool=Pool()
        pool.plans[p["id"]]=p
        s,c,_=p["units"][0]
        v=encode_scores([123]*p["cases"][c]["teams"])
        r=[p["id"],0,"helper",s,c,v,[0]*len(METRICS)]
        pool.accept(r)
        pool.accept(r[:2]+["leader"]+r[3:])
        self.assertEqual(len(pool.resolved()),1)
        self.assertEqual(pool.resolved()[0]["machine"],"leader")
        pool.accept(r[:2]+["bad"]+r[3:-1]+[[1]*len(METRICS)])
        self.assertEqual(pool.bad,{"bad"})
        pool.accept(r[:1]+[9999]+r[2:])
        self.assertEqual(pool.done(p),{0})

    def test_rotation_and_half_copy(self):
        p=self.plan()
        with TemporaryDirectory() as tmp:
            d=Path(tmp)
            atomic(d/"plan"/filename(p),p)
            s,c,_=p["units"][0]
            r=[p["id"],0,"leader",s,c,encode_scores([4]*p["cases"][c]["teams"]),[0]*len(METRICS)]
            f=d/"rows-00000000.jsonl"
            line=wire(r)
            f.write_text(line[:-3],encoding="utf-8")
            pool=Pool()
            pool.discover([d])
            pool.scan([d])
            self.assertFalse(pool.done(p))
            with f.open("a",encoding="utf-8") as out:
                out.write(line[-3:]+"\n")
            pool.scan([d])
            self.assertEqual(pool.done(p),{0})
            with patch("sim.atlas.storage.ROTATE",1100):
                j=Journal(d)
                for _ in range(15):
                    j.append(r)
            self.assertTrue(all(f.stat().st_size<1100 for f in d.glob("rows-*")))
            atomic(d/"plan/stage-2.json",{"format":999})
            with self.assertRaises(NewFormat):
                pool.discover([d],check_format=True)

    def test_classification(self):
        rows=[dict(case={"map_seed":i},scores=[9000 if i else -9001,1,0],ratio=2) for i in range(3)]
        self.assertEqual(series(rows),[3])
        self.assertEqual(metrics(rows)["dnq"],1)
        self.assertEqual(series(rows[:2]),[])
        self.assertEqual(surviving([]),{k:list(v) for k,v in OPTIONS.items()})

    def test_long_full_transcript(self):
        from .design import digest
        with TemporaryDirectory() as tmp, patch("sim.atlas.storage.ROTATE",1400):
            folder=Path(tmp)
            j=FullJournal(folder)
            full=dict(plan="trial",unit=2,machine="build",timeline=[digest(i) for i in range(180)])
            j.append(full)
            shards=list(folder.glob("rows-*.jsonl"))
            self.assertGreater(len(shards),1)
            self.assertTrue(all(f.stat().st_size<1400 for f in shards))
            self.assertEqual(list(full_records(folder)),[full])

    def test_paired_championship_panel(self):
        ctx=make_context(4,[],"panel")
        p=make_plan(4,0,320,"panel","leader",ctx,[],[],None)
        self.assertTrue(valid_plan(p))
        appearances=[]
        for si,ci,_ in p["units"][2::10]:
            c=p["cases"][ci]
            appearances.append((p["specs"][si],c))
        for k in range(16):
            self.assertEqual(appearances[k][1],appearances[k+16][1])
        for start in range(0,16,4):
            cases=[c for _,c in appearances[start:start+4]]
            self.assertEqual([x["mark"] for x in cases],["known"]*3+["varied"])
            self.assertEqual(len({x["map_seed"] for x in cases}),4)
            self.assertEqual(len({(x["roster_seed"],x["teams"],x["absent"]) for x in cases}),1)
        self.assertEqual(field_label(appearances[15][1]),"population with some hostile rivals")
        self.assertFalse(stress_field(appearances[15][1]))
        self.assertTrue(stress_field({"field":"invasion","rivals":[{"fixed":"anti_queue@manifest"}]}))

    def test_paired_ranking_and_guard(self):
        from .analysis import auction_disqualifications,behavior_labels,rank_candidates
        c=case("controls",0,"mixed",sunday=True)|{"mark":"known"}
        sample=dict(case=c,cid="shared",spec={"genes":{"rating":"none"}},scores=[10,20],ratio=.5)
        rows=[sample|dict(s="a"),sample|dict(s="b",ratio=.6),sample|dict(s="unpaired",cid="solo",ratio=2)]
        ranked,_,_=rank_candidates(rows)
        self.assertEqual(ranked,["b","a","unpaired"])
        c["settings"]["publicStoreVisibility"]=False
        self.assertEqual(auction_disqualifications([dict(case=c,s="failed",auction=True,m=[0]*20)]),{"failed"})
        aliases=behavior_labels([{"s":sid(CENTER_SPEC),"spec":CENTER_SPEC},{"s":"ours","spec":{"fixed":"ours"}}])
        self.assertEqual(len(set(aliases.values())),1)

    def test_measured_pressure_extension_keeps_its_pair(self):
        from .refine import pressure_evidence,target_pressure_case
        from .storage import valid_case
        c=next(c for i in range(8) if (c:=case("frontier",i,sunday=True))["mark"]=="known")
        r=dict(stage=4,case=c,auction=False,extra=False,spec=CENTER_SPEC,s="center",cid="one",
               m=[1,1,1000,1000]+[0]*16,ratio=1.)
        evidence=pressure_evidence([r])
        target=target_pressure_case(c,"frontier",11,evidence)
        self.assertIn("target_cell",target)
        self.assertTrue(valid_case(target))
        ctx=make_context(4,[],"frontier")
        first=make_plan(4,0,7,"frontier","leader",ctx,[],[],None)
        second=make_plan(4,1,10,"frontier","leader",ctx,[first],[r|{"machine":"fixture"}],first["id"])
        self.assertEqual(first["cases"][first["units"][6][1]],second["cases"][second["units"][9][1]])

if __name__=="__main__":
    unittest.main()
