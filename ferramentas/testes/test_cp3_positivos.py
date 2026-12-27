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
from test_registro_ids import RegistryTests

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

if __name__=="__main__":
    unittest.main()
