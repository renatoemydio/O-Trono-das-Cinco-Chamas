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

class CP3Recovery(unittest.TestCase):
    def test_recovery(self):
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
                    from cp3.recibos import reference, verify_control_receipt
                    from copy import deepcopy
                    self.assertEqual(reconcile(root,payload)["status"],"not_recorded_at_verified_head")
                    # Interrupted before publication: a second preparation must be identical.
                    retry=root.parent/"retry"
                    again=op.write_package(root,payload,retry)
                    self.assertEqual(package["files"],again["files"])
                    self.assertEqual(fixture.git("rev-parse","HEAD"),base)
                    # Partial application must not be mistaken for publication.
                    rp=reference(payload)
                    fixtures.apply(root,{rp:(out/rp).read_bytes()})
                    with self.assertRaises(ValueError):
                        reconcile(root,payload)
                    (root/rp).unlink()
                    self.assertEqual(fixture.git("status","--porcelain"),"")
                    # A committed receipt without its inventory is not a successful operation.
                    fixtures.apply(root,{rp:(out/rp).read_bytes()})
                    fixture.commit("partial synthetic publication")
                    with self.assertRaises(op.ReconciliationPending):
                        reconcile(root,payload)
                    fixture.git("reset","--hard",base)
                    fixture.request["expected_commit"]=base
                    # Publish atomically in the synthetic repository, then lose the response.
                    fixtures.apply(root,{row["path"]:(out/row["path"]).read_bytes() for row in package["files"]})
                    fixture.commit("CP3 sintético")
                    final=fixture.request["expected_commit"]
                    recovered=reconcile(root,payload)
                    self.assertEqual(recovered["recorded_commit"],final)
                    self.assertEqual(recovered["receipt"],receipt)
                    self.assertEqual(verify_control_receipt(root,dict(receipt_reference=rp,document=path),payload)["recorded_commit"],final)
                    replay=dict(payload,expected_commit=final)
                    repeated=op.write_package(root,replay,root.parent/"replay")
                    self.assertEqual(repeated["status"],"already_recorded")
                    self.assertEqual(fixture.git("rev-parse","HEAD"),final)
                    changed=deepcopy(replay)
                    changed["actions"][-1]["content"]="# Different\n"
                    with self.assertRaises(ValueError):
                        reconcile(root,changed)
                    with self.assertRaises(ValueError):
                        op.write_package(root,payload,root.parent/"stale")
                    self.assertEqual(repeated.get("files",[]),[])
                    # A conflicting writer cannot publish against the stale base.
                    competing=deepcopy(payload)
                    competing["cause"]="competing synthetic cause"
                    with self.assertRaises(ValueError):
                        op.write_package(root,competing,root.parent/"competing")
                    # Later unrelated commit must not change the recovered revision.
                    fixtures.apply(root,{"historico/SES-999999/fixture.md":b"# Later\n"})
                    fixture.commit("later")
                    self.assertEqual(reconcile(root,payload)["recorded_commit"],final)
                    self.assertEqual(fixture.git("status","--porcelain"),"")
                    # An altered receipt must not authorize a replay.
                    damaged=json.loads((root/rp).read_bytes())
                    damaged["request_sha256"]="0"*64
                    (root/rp).write_bytes(ri.dumps(damaged))
                    fixture.commit("damaged synthetic receipt")
                    with self.assertRaises(ValueError):
                        reconcile(root,payload)
                finally:
                    fixture.tearDown()
