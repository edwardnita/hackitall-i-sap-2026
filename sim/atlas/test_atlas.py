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
from .cases import case,field_for_case,FIXED
from .design import wire
from .genome import GeneBot,OPTIONS
from .match import simulate,encode_scores,decode_scores
from .plans import CENTER_SPEC,make_plan,make_context,screens,factorial
from .runner import ordered_units
from .storage import Pool,Journal,ROTATE,NewFormat,atomic,filename,valid_plan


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
                self.assertEqual((r["teams"],r["params"]["outposts_per_team"]),(20,1.9))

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

    def test_genome_options(self):
        for k,options in OPTIONS.items():
            for opt in options:
                GeneBot({k:opt})
        self.assertEqual(len({sid(s) for s in screens("k")}),len(screens("k")))
        axes={"a":[1,2],"b":[1,2,3]}
        self.assertEqual(len({wire(factorial(axes,i,"salt")) for i in range(6)}),6)
        self.assertTrue(all(k in FIXED for k in ("edge_twin_bid","anti_queue@manifest","reference")))

    def test_player_projection_and_ids(self):
        gm=generate(94,8)
        for enabled in (False,True):
            e=Engine(gm,dict(playingTicks=50,publicStoreVisibility=enabled,
                 exposeQueuedDemand=enabled,playerStoreRevenueVisibility=enabled,
                 playerStoreRevenueSummaryVisibility=enabled,playerSupplierAssociationsVisibility=enabled),["A","B"])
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
            self.assertEqual("queuedQuantity" in v["suppliers"][0],enabled)
            self.assertEqual("inventory" in v["storeDetails"][1],enabled)
            self.assertEqual("supplierLinks" in v,enabled)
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
        r=[p["id"],0,"helper",s,c,v,[0]*17]
        pool.accept(r)
        pool.accept(r[:2]+["leader"]+r[3:])
        self.assertEqual(len(pool.resolved()),1)
        self.assertEqual(pool.resolved()[0]["machine"],"leader")
        pool.accept(r[:2]+["bad"]+r[3:-1]+[[1]*17])
        self.assertEqual(pool.bad,{"bad"})
        pool.accept(r[:1]+[9999]+r[2:])
        self.assertEqual(pool.done(p),{0})

    def test_rotation_and_half_copy(self):
        p=self.plan()
        with TemporaryDirectory() as tmp:
            d=Path(tmp)
            atomic(d/"plan"/filename(p),p)
            s,c,_=p["units"][0]
            r=[p["id"],0,"leader",s,c,encode_scores([4]*p["cases"][c]["teams"]),[0]*17]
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
        self.assertEqual(series(rows),[3,3,3])
        self.assertEqual(metrics(rows)["dnq"],1)
        self.assertEqual(series(rows[:2]),[])
        self.assertEqual(surviving([]),{k:list(v) for k,v in OPTIONS.items()})

if __name__=="__main__":
    unittest.main()
