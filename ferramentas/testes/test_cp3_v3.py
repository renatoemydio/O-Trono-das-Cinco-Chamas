"""V3 tests: fixtures only, no real campaign history changed."""
import copy
import hashlib
import json
import shutil
import subprocess
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from cp3.validacao import CAMPAIGN, REPOSITORY
from cp3.orquestrador import prepare
from cp3_v3.provas import (VERSION, OWNER, COORDINATOR, Proofs, canonical, digest, plan_path, technical_path,
                           validate_plan, validate_review, review_keys, validate_adoption, ADOPTION, EXECUTOR_FILES)
from cp3_v3.consolidacao import validate_prepared, validate_final_approval, verify_review_ref, verify_workflow, WORKFLOW
from operar_registro import semantic_request
import test_registro_ids as fixtures
import registro_ids as ri

SESSION="SES-999999"
def plan_make(cp2,count=2,session=SESSION,partition=1):
    plan=[[ "analysis",s,min(s+partition-1,count)] for s in range(1,count+1,partition)]
    plan += [[k,None,None] for k in ("causal_reconciliation","identity_audit","consolidation")]
    refs={str(n):list(range(1,count+1)) for n in range(len(plan)-2,len(plan)+1)}
    fields=dict(plan=plan,review_positions=refs,cp2=cp2,source_count=count,version=VERSION)
    return dict(**fields,kind="cp3-plan-authorization",session=session,campaign_id=CAMPAIGN,approved_by=OWNER,
                coordinator=COORDINATOR,scope="DOCUMENTARY_ONLY",effects_authorized=False,
                final_player_approval_required=True,material_decisions_reserved=True,decision_evidence_sha256="a"*64,
                planner_sha256="b"*64,plan_sha256=digest(canonical(fields)))

def request_make(plan,n,base="c"*40):
    kind,start,end=plan["plan"][n-1]; sess=plan["session"]
    positions=list(range(start,end+1)) if kind=="analysis" else plan["review_positions"][str(n)]
    return dict(schema_version="1.0",campaign_id=CAMPAIGN,session=sess,cause=f"{sess}-CP3-LOTE-{n:02d}",author="Mestre",
                authorization=dict(reference=plan_path(sess),approved_by=OWNER),expected_commit=base,cp2=plan["cp2"],
                lot=dict(number=n,kind=kind,start=start,end=end,previous_approval=None if n==1 else technical_path(sess,n-1)),
                coverage=[dict(position=p,t=f"T-{p:06d}",disposition="no_occurrence",reason="Fixture") for p in positions],
                occurrences=[],candidates=[])

def review_make(req,plan,cand="d"*40,base="c"*40,payload_sha="e"*64):
    keys=sorted(review_keys(req))
    return dict(kind="cp3-lot-technical-review",version=VERSION,campaign_id=CAMPAIGN,session=req["session"],
                lot=req["lot"]["number"],candidate=cand,base=base,transaction_sha256=payload_sha,plan_sha256=plan["plan_sha256"],
                coordinator=COORDINATOR,effect_execution=False,verdict="FAVORAVEL",coordinator_evidence_sha256="f"*64,
                extraction_refs=["EXTRACTOR-01"],groups=[dict(reviewer_ref=f"REVIEWER-{i:03d}",model="Instant",verdict="FAVORAVEL",evidence_sha256="1"*64,keys=keys[k:k+25]) for i,k in enumerate(range(0,len(keys),25))],
                material_decisions=[])

def run_make(run,base):
    return dict(id=run,run_attempt=1,status="completed",conclusion="success",event="workflow_dispatch",head_sha=base,
                head_branch="main",path=WORKFLOW,actor=dict(login=OWNER),repository=dict(full_name=REPOSITORY))

class V3GateTests(unittest.TestCase):
    def test_sizes(self):
        for count in (1,143,200,400,1000):
            p=plan_make({"source_sha256":"a"*64},count,partition=64)
            q=request_make(p,1)
            self.assertEqual(validate_plan(p,q,count=count,synthetic=True),p["plan"])
            self.assertTrue(validate_review(review_make(q,p),q,candidate="d"*40,base="c"*40,payload_sha="e"*64,plan_sha=p["plan_sha256"]))
    def test_negative_plan(self):
        p=plan_make({"source_sha256":"a"*64});q=request_make(p,1)
        for field,value in [("kind","cp3-lot-authorization"),("approved_by","Gepeto"),("version","V2"),("effects_authorized",True),
                            ("material_decisions_reserved",False),("final_player_approval_required",False),("plan_sha256","0"*64),
                            ("plan",[["analysis",2,2]]+p["plan"][-3:]),("source_count",1)]:
            with self.subTest(field=field),self.assertRaises(ValueError): validate_plan({**p,field:value},q,count=2,synthetic=True)
    def test_no_migration_session9(self):
        p=plan_make({},session="SES-000009");q=request_make(p,1)
        with self.assertRaises(ValueError): validate_plan(p,q,count=2)
    def test_exact_plan_scope(self):
        p=plan_make({});q=request_make(p,1)
        for change in [{"cause":"wrong"},{"cp2":{"wrong":1}},{"lot":{**q["lot"],"end":2}},{"occurrences":[{"category":"efeito","effect_key":"x"}]}]:
            with self.assertRaises(ValueError): validate_plan(p,{**q,**change},count=2,synthetic=True)
    def test_review_negatives(self):
        p=plan_make({});q=request_make(p,1);r=review_make(q,p)
        for field,value in [("candidate","0"*40),("base","0"*40),("transaction_sha256","0"*64),("effect_execution",True),
                            ("verdict","RETER"),("groups",[]),("material_decisions",[{"approval_reference":"missing"}]),
                            ("extraction_refs",["REVIEWER-000"])]:
            with self.subTest(field=field),self.assertRaises(ValueError):
                validate_review({**r,field:value},q,candidate="d"*40,base="c"*40,payload_sha="e"*64,plan_sha=p["plan_sha256"])
        for group in [{**r["groups"][0],"model":"Thinking"},{**r["groups"][0],"keys":["P:2"]},{**r["groups"][0],"keys":["P:1","P:1"]}]:
            with self.assertRaises(ValueError): validate_review({**r,"groups":[group]},q,candidate="d"*40,base="c"*40,payload_sha="e"*64,plan_sha=p["plan_sha256"])
    def test_adoption_manifest_fails_closed(self):
        f=fixtures.RegistryTests();f.setUp()
        try:
            f.start_history()
            data={name:("fixture:"+name).encode() for name in EXECUTOR_FILES}
            row=dict(kind="cp3-v3-model-adoption",version=VERSION,status="HOMOLOGADO",approved_by=OWNER,session_minimum=10,
                     v2_unchanged=True,final_player_approval_required=True,model_approval_evidence_sha256="a"*64,
                     planner_sha256="b"*64,planner_commit="c"*40,executor_files_sha256={p:digest(b) for p,b in data.items()})
            fixtures.apply(f.root,{**data,ADOPTION:ri.dumps(row)});f.commit("synthetic adoption")
            self.assertEqual(validate_adoption(f.root,"HEAD")["planner_sha256"],"b"*64)
            fixtures.apply(f.root,{EXECUTOR_FILES[0]:b"changed"});f.commit("tampered executor")
            with self.assertRaises(ValueError): validate_adoption(f.root,"HEAD")
        finally:f.tearDown()
    def test_workflow_exact(self):
        run=run_make(12,"c"*40)
        self.assertTrue(verify_workflow(run,run_id=12,attempt=1,base="c"*40))
        for k,v in [("head_sha","a"*40),("head_branch","kg/fake"),("conclusion","failure"),("path",".github/workflows/cp3.yml"),
                    ("event","push"),("actor",{"login":"not-owner"}),("run_attempt",2)]:
            with self.assertRaises(ValueError): verify_workflow({**run,k:v},run_id=12,attempt=1,base="c"*40)

class V3Integrated(unittest.TestCase):
    def test_two_lots_reference_phases_and_final_gate(self):
        f=fixtures.RegistryTests();f.setUp()
        try:
            root=f.root
            bank=fixtures.bank_fixture()
            for row in bank["records"]:
                row["properties"].update({"Código":f"I-{row['ordinal']:06d}","Classe":"Ocorrência","Proprietário":"Histórico"})
                row["record_page"]["path"]=f"controle/identidades/I-{row['ordinal']:06d}.md"
            source=f"historico/{SESSION}/transcricoes/cp1-01/original.md";index_path=source.replace("original.md","indice-cp2.json")
            blocks=[b"## Prompt:\n27/12/2026, 10:00:00\nSynthetic A\n",b"## Response:\n27/12/2026, 10:00:01\nSynthetic B\n"]
            raw=b"".join(blocks);messages=[];offset=0
            for n,block in enumerate(blocks,1):
                h=digest(block);lo=raw[:offset].count(b"\n")+1
                assoc=dict(session=SESSION,import_id="cp1-01",position=n,role="jogador" if n==1 else "mestre",source_path=source,
                           line_start=lo,line_end=lo+block.rstrip(b"\r\n").count(b"\n"),byte_start=offset,byte_end_exclusive=offset+len(block),
                           message_sha256=h,export_timestamp=f"27/12/2026, 10:00:0{n-1}",original_byte_start=offset,
                           original_byte_end_exclusive=offset+len(block),original_message_sha256=h)
                code=f"T-{n:06d}";row=fixtures.bank_fixture(1)["records"][0]
                row.update(ordinal=3+n,association=assoc,record_page=dict(source_key=f"synthetic-T-{n}",path=f"controle/identidades/{code}.md"))
                row["properties"].update({"Código":code,"Número":str(n),"Classe":"Mensagem","Proprietário":"Histórico"})
                bank["records"].append(row);messages.append(dict(assoc,code=code));offset+=len(block)
            bank.update(row_count=len(bank["records"]),campaign_id=CAMPAIGN)
            index_raw=ri.dumps(dict(session=SESSION,source=source,sha256=digest(raw),preamble=[0,0],footer=[len(raw),len(raw)],messages=messages))
            fixtures.apply(root,{source:raw,index_path:index_raw});f.write_bank(bank);f.queue()
            qpath=root/"controle/numeracao/registros.json";q=json.loads(qpath.read_bytes())
            q["records"][0]["properties"].update({"Prefixo":"I","Classe":"Ocorrência"});q["campaign_id"]=CAMPAIGN;qpath.write_bytes(ri.dumps(q))
            from indices_particionados import build_index, project_identity_index
            catalog=ri.catalogs(bank);fixtures.apply(root,catalog)
            desc=dict(database_id=bank["database_id"],path=ri.ROOT,rows=len(bank["records"]),pages=sorted(catalog))
            fixtures.apply(root,{"controle/catalogos/manifesto.json":ri.dumps({"banks":[desc]})})
            entry=root/"configuracao/entrada-operacional.json";cfg=json.loads(entry.read_bytes())
            cfg.update(campaign_id=CAMPAIGN,repository=dict(full_name=REPOSITORY,operational_branch="main"),control_banks=[desc]);entry.write_bytes(ri.dumps(cfg))
            for name,obj in [("identidades-logicas.json",project_identity_index(bank)),("identidades-por-ordinal.json",ri.identity_locators(bank,"ordinal")),
                             ("identidades-por-origem.json",ri.identity_locators(bank,"source_key")),("identidades-declaradas.json",{"entries":{}})]:
                fixtures.apply(root,build_index(name,obj))
            shutil.copytree(Path(__file__).resolve().parents[1],root/"ferramentas",ignore=shutil.ignore_patterns("__pycache__"))
            f.start_history();f.git("branch","-M","main")
            cp2ref=f"historico/{SESSION}/cp3/aceites/cp2.json"
            cp2=dict(approved_commit=f.request["expected_commit"],approval_reference=cp2ref,source_path=source,source_sha256=digest(raw),index_path=index_path,index_sha256=digest(index_raw))
            plan=plan_make(cp2)
            fixtures.apply(root,{cp2ref:ri.dumps(dict(kind="cp2-approval",session=SESSION,campaign_id=CAMPAIGN,approved_by=OWNER,**cp2)),
                                 plan_path(SESSION):ri.dumps(plan)})
            f.commit("synthetic plan authorized")
            for n in range(1,6):
                req=request_make(plan,n,f.request["expected_commit"])
                if n==1:
                    req["coverage"][0]["disposition"]="occurrence"
                    req["occurrences"]=[dict(key="synthetic-a",title="Fixture",category="fato",epistemic_state="confirmed",agent="Fixture",time=None,location=None,
                                            description="Synthetic A",cause=req["cause"],destination="Histórico",effect_key=None,evidence=["T-000001"])]
                path=f"historico/{SESSION}/pedidos-cp3/lote-{n:02d}.json";fixtures.apply(root,{path:ri.dumps(req)});f.commit("synthetic request")
                base=f.request["expected_commit"];f.git("update-ref","refs/remotes/origin/main",base)
                proof=Proofs(root,actor=OWNER,event="workflow_dispatch",synthetic=True)
                with self.assertRaises(ValueError): Proofs(root,actor="other",event="workflow_dispatch",synthetic=True).authorize(req,base)
                out=root.parent/f"output-{n}"
                res=prepare(root/path,out,root=root,authorization_verifier=proof.authorize,proof_verifier=proof.verify,plan_verifier=proof.plan)
                self.assertFalse(res["remote_applied"]);cand=res["final"]
                # Create isolated review ref from base; no production refs.
                payload=json.loads((out/"pedido-transacional.json").read_bytes())
                review=review_make(req,plan,cand,base,semantic_request(payload))
                revpath=f"historico/{SESSION}/cp3/aceites/lote-{n:02d}-revisao-v3.json"
                fixtures.apply(root,{revpath:ri.dumps(review)});f.commit("synthetic independent review")
                revcommit=f.request["expected_commit"]
                rraw=verify_review_ref(root,base=base,review_commit=revcommit,session=SESSION,number=n)
                # Move only isolated fixture branch back to base then checkout bundle.
                f.git("checkout","--detach",base);f.git("fetch",str(out/"cp3.bundle"),"HEAD");f.git("checkout","--detach",cand)
                changes,technical=validate_prepared(root,out,base=base,candidate=cand,request_path=path,review_raw=rraw,
                                                  workflow_run=run_make(n,base),run_id=n,attempt=1,synthetic=True)
                self.assertFalse(technical["effect_execution"]);self.assertNotIn("approved_by",technical)
                self.assertEqual(len(technical["verification"]["emitted_codes"]),1 if n==1 else 0)
                fixtures.apply(root,changes);f.commit("synthetic technical seal")
                seal=f.request["expected_commit"];f.git("branch","-f","main",seal);f.git("checkout","main")
                with self.assertRaises(ValueError): validate_prepared(root,out,base=base,candidate=cand,request_path=path,review_raw=rraw,workflow_run=run_make(n,base),run_id=n,attempt=1,synthetic=True)
                if n<5:
                    with self.assertRaises(ValueError): validate_final_approval(root,req,f"historico/{SESSION}/cp3/aceites/aceite-final-v3.json",synthetic=True)
            finalref=f"historico/{SESSION}/cp3/aceites/aceite-final-v3.json"
            with self.assertRaises((ValueError,subprocess.CalledProcessError)): validate_final_approval(root,req,finalref,synthetic=True)
            control=(root/f"historico/{SESSION}/cp3/controle-lotes.json").read_bytes()
            final=dict(kind="cp3-final-approval",version=VERSION,session=SESSION,campaign_id=CAMPAIGN,approved_by=OWNER,
                       plan_sha256=plan["plan_sha256"],control_sha256=digest(control),decision_evidence_sha256="9"*64,effects_authorized=False)
            fixtures.apply(root,{finalref:ri.dumps(final)});f.commit("synthetic explicit final approval")
            self.assertTrue(validate_final_approval(root,req,finalref,synthetic=True))
        finally:f.tearDown()

if __name__=="__main__":
    unittest.main()
