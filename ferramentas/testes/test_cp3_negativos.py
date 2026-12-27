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

class CP3Negative(unittest.TestCase):
    def test_rejections(self):
        from unittest.mock import patch
        from cp3 import orquestrador as orch
        from cp3 import provas
        import hashlib
        import os
        import shutil
        for populated in (True,):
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
                    from cp3.fontes import validate_original
                    from cp3.indice import validate_index
                    from cp3.validacao import validate_preconditions
                    from cp3.controle import recover
                    from copy import deepcopy
                    with patch.object(provas,"ROOT",root),patch.dict(os.environ,{"GITHUB_ACTOR":"renatoemydio","GITHUB_EVENT_NAME":"workflow_dispatch"}):
                        self.assertTrue(provas.authorization_verifier(request,head))
                        idx=validate_index(request,root=root)
                        for field,validator in [("source_sha256",validate_original),("index_sha256",validate_index)]:
                            bad=deepcopy(request)
                            bad["cp2"][field]="0"*64
                            with self.subTest(field=field),self.assertRaises(ValueError):
                                validator(bad,root=root)
                        for field,value in [("expected_commit","0"*40),("campaign_id","invalid")]:
                            bad=dict(request,**{field:value})
                            with self.subTest(field=field),self.assertRaises(ValueError):
                                validate_preconditions(bad,path,root=root,approval_verifier=provas.authorization_verifier)
                        with patch.dict(os.environ,{"GITHUB_ACTOR":"fixture-unauthorized"}),self.assertRaises(ValueError):
                            provas.authorization_verifier(request,head)
                        bad=deepcopy(request)
                        bad["coverage"].pop()
                        with self.assertRaises(ValueError):
                            validate_coverage(bad,idx,approval_verifier=lambda q,p:True,plan_verifier=provas.plan_verifier)
                        cov=validate_coverage(request,idx,approval_verifier=lambda q,p:True,plan_verifier=provas.plan_verifier)
                        hist=recover(request,root=root,proof_verifier=provas.proof_verifier)
                        bad=deepcopy(request)
                        bad["occurrences"].append(deepcopy(bad["occurrences"][0]))
                        with self.assertRaises(ValueError):
                            validate_occurrences(bad,idx,cov,history_verifier=lambda q:hist)
                        bad=deepcopy(request)
                        bad["lot"]["number"]=2
                        with self.assertRaises(ValueError):
                            recover(bad,root=root,proof_verifier=provas.proof_verifier)
                        for field,value in [("source_path","invalid.md"),("index_path","invalid.json")]:
                            bad=deepcopy(request)
                            bad["cp2"][field]=value
                            with self.subTest(field=field),self.assertRaises(ValueError):
                                (validate_original if field=="source_path" else validate_index)(bad,root=root)
                        for field,value in [("cause","different"),("authorization",dict(request["authorization"],approved_by="invalid"))]:
                            with self.subTest(field=field),self.assertRaises(ValueError):
                                provas.authorization_verifier(dict(request,**{field:value}),head)
                        bad=deepcopy(request)
                        bad["cp2"]["index_sha256"]="f"*64
                        with self.assertRaises(ValueError):
                            provas.proof_verifier(bad,None)
                        for change in ("duplicate","wrong_t","context"):
                            bad=deepcopy(request)
                            if change=="duplicate": bad["coverage"].append(deepcopy(bad["coverage"][0]))
                            elif change=="wrong_t": bad["coverage"][0]["t"]="T-000002"
                            else: bad["coverage"][0]["disposition"]="context_only"
                            with self.subTest(change=change),self.assertRaises(ValueError):
                                validate_coverage(bad,idx,approval_verifier=lambda q,p:True,plan_verifier=provas.plan_verifier)
                        for field,value in [("category","invalid"),("evidence",["T-999999"]),("effect_key","invalid")]:
                            bad=deepcopy(request)
                            bad["occurrences"][0][field]=value
                            with self.subTest(field=field),self.assertRaises(ValueError):
                                validate_occurrences(bad,idx,cov,history_verifier=lambda q:hist)
                        with self.assertRaises(ValueError):
                            recover(request,root=root,proof_verifier=None)
                        from cp3.recibos import verify_control_receipt
                        with self.assertRaises(ValueError):
                            verify_control_receipt(root,{"receipt_reference":"invalid"},dict(cause=request["cause"],campaign_id=request["campaign_id"]))
                        result=orch.prepare(path,out,root=root,authorization_verifier=provas.authorization_verifier,proof_verifier=provas.proof_verifier,plan_verifier=provas.plan_verifier)
                        payload=json.loads((out/"pedido-transacional.json").read_bytes())
                        from cp3.recibos import reference
                        receipt=out/"pacote"/reference(payload)
                        row=json.loads(receipt.read_bytes())
                        row["effect_execution"]=True
                        receipt.write_bytes(ri.dumps(row))
                        package={"status":"prepared","already_recorded":False,"receipt_path":reference(payload),"files":[]}
                        with self.assertRaisesRegex(ValueError,"Efeitos indevidos"):
                            verify_package_receipt(package,payload,out/"pacote")
                        self.assertEqual(fixture.git("rev-parse","HEAD"),head)
                        self.assertEqual(fixture.git("status","--porcelain"),"")
                finally:
                    fixture.tearDown()
