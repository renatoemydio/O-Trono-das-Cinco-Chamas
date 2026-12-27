"""Ensaios positivos isolados; nenhuma escrita no repositório da campanha."""
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from cp3.cobertura import validate_coverage
from cp3.ocorrencias import validate_occurrences
from cp3.documentos import build_documents
from cp3.controle import prepare_control_action
import test_registro_ids as fixtures
import registro_ids as ri
import operar_registro as op
import json
import subprocess
from cp3.recibos import verify_package_receipt, reconcile
from cp3.transacao import build_identity_action

class CP3Positive(unittest.TestCase):
    def test_lots(self):
        for populated in (True,False):
            with self.subTest(populated=populated), tempfile.TemporaryDirectory() as tmp:
                session="SES-999999"
                request=dict(session=session,campaign_id="00000000-0000-4000-8000-000000000001",cause="fixture",author="Mestre",authorization={"reference":"fixture","approved_by":"fixture"},cp2={"approved_commit":"a"*40},lot=dict(number=1,kind="analysis",start=1,end=2,previous_approval=None),coverage=[dict(position=1,t="T-000001",disposition="occurrence" if populated else "no_occurrence",reason="fixture"),dict(position=2,t="T-000002",disposition="candidate" if populated else "no_occurrence",reason="fixture")],occurrences=[],candidates=[])
                if populated:
                    request["occurrences"]=[dict(key="fixture-1",title="Ensaio",category="fato",epistemic_state="observado",agent="fixture",time=None,location=None,description="Fato sintético",cause="fixture",destination="Histórico",effect_key=None,evidence=["T-000001"])]
                    request["candidates"]=[dict(key="candidate-1",status="open",description="Ensaio",evidence=["T-000002"],resolution=None)]
                index=dict(count=2,messages=[dict(position=i,code=f"T-{i:06d}") for i in (1,2)])
                coverage=validate_coverage(request,index,approval_verifier=lambda q,p: q==request and not p,plan_verifier=lambda q,i:[("analysis",1,2)])
                previous=dict(verified=True,session=session,occurrence_keys=[],effect_keys=[],candidates={},state=dict(version=1,session=session,lots=[]),expected_sha256=None)
                validated=validate_occurrences(request,index,coverage,history_verifier=lambda q:previous)
                records,actions=build_documents(request,root=Path(tmp),verified_context=lambda q:q==request)
                self.assertEqual(len(records),int(populated))
                self.assertEqual(coverage["covered"],[1,2])
                self.assertEqual(actions[0]["expected_sha256"],None)
                self.assertIn("LOTE-01.md",actions[0]["path"])
                control=prepare_control_action(request,previous,coverage,validated,receipt_reference="fixture")
                self.assertIn("pending_approval",control["content"])
                self.assertFalse(list(Path(tmp).iterdir()))

class CP3TransactionPositive(unittest.TestCase):
    def test_official_engine_and_bundle(self):
        for populated in (True,False):
            with self.subTest(populated=populated):
                fixture=fixtures.RegistryTests()
                fixture.setUp()
                try:
                    root=fixture.root
                    bank=fixtures.bank_fixture()
                    for row in bank["records"]:
                        row["properties"].update({"Código":f"I-{row['ordinal']:06d}","Classe":"Ocorrência","Proprietário":"Histórico"})
                        row["record_page"]["path"]=f"controle/identidades/I-{row['ordinal']:06d}.md"
                    fixture.write_bank(bank)
                    fixture.queue()
                    qpath=root/"controle/numeracao/registros.json"
                    q=json.loads(qpath.read_bytes())
                    q["records"][0]["properties"].update({"Prefixo":"I","Classe":"Ocorrência"})
                    qpath.write_bytes(ri.dumps(q))
                    fixture.start_history()
                    base=fixture.request["expected_commit"]
                    path="historico/SES-999999/cp3/LOTE-01.md"
                    records=[dict(properties={"Classe":"Ocorrência","Estado":"Confirmado","Proprietário":"Histórico","ID físico":path+"#fixture","URL físico":"","Origem":"fixture","Prova":"T-000001"},page_content="# Fixture")] if populated else []
                    action=build_identity_action(records,root=root)
                    payload=dict(fixture.request,actions=([action] if action else [])+[dict(kind="document",path=path,expected_sha256=None,content="# Fixture\n")])
                    out=root.parent/"package"
                    package=op.write_package(root,payload,out)
                    receipt=verify_package_receipt(package,payload,out)
                    self.assertEqual(len(receipt["emitted_codes"]),int(populated))
                    fixtures.apply(root,{row["path"]:(out/row["path"]).read_bytes() for row in package["files"]})
                    fixture.commit("CP3 sintético")
                    final=fixture.request["expected_commit"]
                    self.assertEqual(reconcile(root,payload)["recorded_commit"],final)
                    bundle=root.parent/"cp3.bundle"
                    fixture.git("bundle","create",str(bundle),base+".."+final,"HEAD")
                    fixture.git("bundle","verify",str(bundle))
                    self.assertTrue(bundle.is_file())
                finally:
                    fixture.tearDown()

class CP3AuthorizationPositive(unittest.TestCase):
    def test_independent_committed_acts(self):
        from unittest.mock import patch
        from cp3 import provas
        from cp3.validacao import CAMPAIGN
        import os
        fixture=fixtures.RegistryTests()
        fixture.setUp()
        try:
            root=fixture.root
            session="SES-999999"
            prefix=f"historico/{session}/cp3/aceites/"
            auth=prefix+"authorization.json"
            cp2ref=prefix+"cp2.json"
            lot=dict(number=1,kind="analysis",start=1,end=2,previous_approval=None)
            fixture.start_history()
            cp2=dict(approved_commit=fixture.request["expected_commit"],approval_reference=cp2ref,index_sha256="a"*64,source_sha256="b"*64)
            request=dict(session=session,campaign_id=CAMPAIGN,lot=lot,cause="synthetic",cp2=cp2,authorization=dict(reference=auth,approved_by="renatoemydio"))
            for path,row in [(auth,dict(kind="cp3-lot-authorization",lot=lot,cause="synthetic",cp2=cp2,plan=[["analysis",1,2]])),(cp2ref,dict(kind="cp2-approval",**cp2))]:
                target=root/path
                target.parent.mkdir(parents=True,exist_ok=True)
                target.write_text(json.dumps(dict(row,session=session,campaign_id=CAMPAIGN,approved_by="renatoemydio")))
            fixture.commit("atos sintéticos")
            request["expected_commit"]=fixture.request["expected_commit"]
            with patch.object(provas,"ROOT",root),patch.dict(os.environ,{"GITHUB_ACTOR":"renatoemydio","GITHUB_EVENT_NAME":"workflow_dispatch"}):
                self.assertTrue(provas.authorization_verifier(request,request["expected_commit"]))
                self.assertTrue(provas.proof_verifier(request,None))
                self.assertEqual(provas.plan_verifier(request,{}),[["analysis",1,2]])
        finally:
            fixture.tearDown()

class CP3OrchestratorPositive(unittest.TestCase):
    def test_integrated_preparation(self):
        from unittest.mock import patch
        from cp3 import orquestrador as orch
        from cp3 import provas
        import hashlib
        import os
        import shutil
        for populated in (True,False):
            with self.subTest(populated=populated):
                fixture=fixtures.RegistryTests()
                fixture.setUp()
                try:
                    root=fixture.root
                    session="SES-999999"
                    bank=fixtures.bank_fixture()
                    for row in bank["records"]:
                        row["properties"].update({"Código":f"I-{row['ordinal']:06d}","Classe":"Ocorrência","Proprietário":"Histórico"})
                        row["record_page"]["path"]=f"controle/identidades/I-{row['ordinal']:06d}.md"
                    from cp3.validacao import CAMPAIGN, REPOSITORY
                    source=f"historico/{session}/transcricoes/cp1-01/original.md"
                    index_path=source.replace("original.md","indice-cp2.json")
                    blocks=[b"## Prompt:\n27/12/2026, 10:00:00\nSynthetic A\n",b"## Response:\n27/12/2026, 10:00:01\nSynthetic B\n"]
                    raw=b"".join(blocks)
                    messages=[]
                    offset=0
                    for n,block in enumerate(blocks,1):
                        digest=hashlib.sha256(block).hexdigest()
                        lo=raw[:offset].count(b"\n")+1
                        assoc=dict(session=session,import_id="cp1-01",position=n,role="jogador" if n==1 else "mestre",source_path=source,line_start=lo,line_end=lo+block.rstrip(b"\r\n").count(b"\n"),byte_start=offset,byte_end_exclusive=offset+len(block),message_sha256=digest,export_timestamp=f"27/12/2026, 10:00:0{n-1}",original_byte_start=offset,original_byte_end_exclusive=offset+len(block),original_message_sha256=digest)
                        code=f"T-{n:06d}"
                        row=fixtures.bank_fixture(1)["records"][0]
                        row.update(ordinal=3+n,association=assoc,record_page=dict(source_key=f"synthetic-T-{n}",path=f"controle/identidades/{code}.md"))
                        row["properties"].update({"Código":code,"Número":str(n),"Classe":"Mensagem","Proprietário":"Histórico"})
                        bank["records"].append(row)
                        messages.append(dict(assoc,code=code))
                        offset+=len(block)
                    bank.update(row_count=len(bank["records"]),campaign_id=CAMPAIGN)
                    index_raw=ri.dumps(dict(session=session,source=source,sha256=hashlib.sha256(raw).hexdigest(),preamble=[0,0],footer=[len(raw),len(raw)],messages=messages))
                    fixtures.apply(root,{source:raw,index_path:index_raw})
                    fixture.write_bank(bank)
                    fixture.queue()
                    qpath=root/"controle/numeracao/registros.json"
                    q=json.loads(qpath.read_bytes())
                    q["records"][0]["properties"].update({"Prefixo":"I","Classe":"Ocorrência"})
                    q["campaign_id"]=CAMPAIGN
                    qpath.write_bytes(ri.dumps(q))
                    from indices_particionados import build_index, project_identity_index
                    catalog=ri.catalogs(bank)
                    fixtures.apply(root,catalog)
                    descriptor=dict(database_id=bank["database_id"],path=ri.ROOT,rows=len(bank["records"]),pages=sorted(catalog))
                    fixtures.apply(root,{"controle/catalogos/manifesto.json":ri.dumps({"banks":[descriptor]})})
                    entry=root/"configuracao/entrada-operacional.json"
                    config=json.loads(entry.read_bytes())
                    config.update(campaign_id=CAMPAIGN,repository=dict(full_name=REPOSITORY,operational_branch="main"),control_banks=[descriptor])
                    entry.write_bytes(ri.dumps(config))
                    for name,obj in [("identidades-logicas.json",project_identity_index(bank)),("identidades-por-ordinal.json",ri.identity_locators(bank,"ordinal")),("identidades-por-origem.json",ri.identity_locators(bank,"source_key")),("identidades-declaradas.json",{"entries":{}})]:
                        fixtures.apply(root,build_index(name,obj))
                    # Use the real validator in the isolated checkout.
                    shutil.copytree(Path(__file__).resolve().parents[1],root/"ferramentas",ignore=shutil.ignore_patterns("__pycache__"))
                    fixture.start_history()
                    fixture.git("branch","-M","main")
                    head=fixture.request["expected_commit"]
                    request=dict(session=session,campaign_id=CAMPAIGN,schema_version="1.0",cause="fixture-orchestrator",author="Mestre",authorization={"reference":"fixture","approved_by":"fixture"},cp2={"approved_commit":head},lot=dict(number=1,kind="analysis",start=1,end=2,previous_approval=None),coverage=[dict(position=1,t="T-000001",disposition="occurrence" if populated else "no_occurrence",reason="fixture"),dict(position=2,t="T-000002",disposition="no_occurrence",reason="fixture")],occurrences=[],candidates=[])
                    if populated:
                        request["occurrences"]=[dict(key="fixture-1",title="Ensaio",category="fato",epistemic_state="observado",agent="fixture",time=None,location=None,description="Fato sintético",cause="fixture",destination="Histórico",effect_key=None,evidence=["T-000001"])]
                    prefix=f"historico/{session}/cp3/aceites/"
                    request["cp2"].update(approval_reference=prefix+"cp2.json",source_path=source,source_sha256=hashlib.sha256(raw).hexdigest(),index_path=index_path,index_sha256=hashlib.sha256(index_raw).hexdigest())
                    request["authorization"]=dict(reference=prefix+"authorization.json",approved_by="renatoemydio")
                    for name,row in [("cp2.json",dict(kind="cp2-approval",**request["cp2"])),("authorization.json",dict(kind="cp3-lot-authorization",lot=request["lot"],cause=request["cause"],cp2=request["cp2"],plan=[["analysis",1,2]]))]:
                        fixtures.apply(root,{prefix+name:ri.dumps(dict(row,session=session,campaign_id=CAMPAIGN,approved_by="renatoemydio"))})
                    fixture.commit("atos independentes sintéticos")
                    request["expected_commit"]=fixture.request["expected_commit"]
                    path=root/f"historico/{session}/pedidos-cp3/fixture.json"
                    path.parent.mkdir(parents=True)
                    path.write_text(json.dumps(request))
                    fixture.commit("pedido sintético")
                    head=fixture.request["expected_commit"]
                    fixture.git("update-ref","refs/remotes/origin/main",head)
                    index=dict(count=2,messages=[dict(position=i,code=f"T-{i:06d}") for i in (1,2)])
                    out=root.parent/"output"
                    with patch.object(provas,"ROOT",root),patch.dict(os.environ,{"GITHUB_ACTOR":"renatoemydio","GITHUB_EVENT_NAME":"workflow_dispatch"}):
                        result=orch.prepare(path,out,root=root,authorization_verifier=provas.authorization_verifier,proof_verifier=provas.proof_verifier,plan_verifier=provas.plan_verifier)
                    self.assertEqual(result["status"],"prepared")
                    self.assertEqual(result["base"],head)
                    self.assertFalse(result["remote_applied"])
                    self.assertEqual(fixture.git("rev-parse","HEAD"),head)
                    self.assertEqual(fixture.git("status","--porcelain"),"")
                    self.assertEqual(hashlib.sha256((out/"cp3.bundle").read_bytes()).hexdigest(),result["bundle_sha256"])
                    self.assertEqual((out/"pedido-original.json").read_bytes(),path.read_bytes())
                    self.assertTrue((out/"pedido-transacional.json").is_file())
                finally:
                    fixture.tearDown()

if __name__=="__main__":
    unittest.main()
