import unittest, copy
from produtor_incremental import produce, validate, digest, semantic, load, canonical
C="00000000-0000-4000-8000-000000000001"
def env():
    return dict(schema="1.0-candidate",package_id="TEST-1",campaign=C,session="TEST-SESSION",cutoff="TEST-CUT",author="TEST",authorization="TEST-AUTH",binding_commit="a"*40,targets={"T":dict(character="TEST",technical_id="TEST-ID",service="TEST",scope=C,base_revision="1")},sources={"CP4":"TEST-4","CP5":"TEST-5"},cp10_ref="TEST-10",package_dependencies=[],external_effects=[],empty_proof="TEST-empty")
def effect(cat="xp",op="credit",params=None,slot="1"):
    return dict(occurrence="TEST-I",slot=slot,proof="TEST-PROOF",dependencies=[],target="T",category=cat,operation=op,params=params or {"amount":100,"unit":"XP"},preconditions={"base":"1"},rule="TEST-RULE",authorization="TEST-AUTH",state="apurado_nao_aplicado")
class Tests(unittest.TestCase):
    def test_empty(self): self.assertEqual(validate(produce(env(),[])),{})
    def test_xp(self): self.assertEqual(load(canonical(produce(env(),[effect()])))["effects"][0]["params"]["amount"],100)
    def test_finance_inventory(self): produce(env(),[effect("finance","delta",{"amount":-10,"unit":"PO"}),effect("inventory","add",{"item_id":"TEST","quantity":1,"weight_lb":"2","value_po":"10"},"2")])
    def test_duplicate(self):
        with self.assertRaises(ValueError): produce(env(),[effect(),effect()])
    def test_hash(self):
        p=produce(env(),[effect()]);p["effects"][0]["params"]["amount"]=200
        with self.assertRaises(ValueError): validate(p)
    def test_wrong_target(self):
        with self.assertRaises(ValueError): validate(produce(env(),[effect()]),{"campaign":"wrong"})
    def test_dependency(self):
        e=effect();e["dependencies"]=["missing"]
        with self.assertRaises(ValueError): produce(env(),[e])
    def test_prior(self):
        p=produce(env(),[effect()]);e=p["effects"][0]; prior={e["id"]:semantic(e)}
        self.assertEqual(validate(p,prior=prior)[e["id"]],"referencia_ja_conhecida")
        q=produce(env(),[effect(params={"amount":200,"unit":"XP"})])
        with self.assertRaises(ValueError): validate(q,prior=prior)
    def test_invalid_operation(self):
        with self.assertRaises(ValueError): produce(env(),[effect("patch","replace")])
    def test_zero_weight(self):
        with self.assertRaises(ValueError): produce(env(),[effect("inventory","add",{"item_id":"TEST","quantity":1,"weight_lb":"0","value_po":"10"})])
    def test_alias_stable(self):
        p=produce(env(),[effect()]); a=env(); a["targets"]["OTHER"]=a["targets"].pop("T")
        e=effect(); e["target"]="OTHER"
        q=produce(a,[e])
        self.assertEqual(p["effects"][0]["id"],q["effects"][0]["id"])
        self.assertEqual(semantic(p["effects"][0]),semantic(q["effects"][0]))
    def test_alias_duplicate(self):
        a=env(); a["targets"]["OTHER"]=copy.deepcopy(a["targets"]["T"])
        with self.assertRaises(ValueError): produce(a,[effect()])
    def test_external_internal(self):
        p=produce(env(),[effect()]); a=env(); a["external_effects"]=[p["effects"][0]["id"]]
        with self.assertRaises(ValueError): produce(a,[effect()])
if __name__=="__main__": unittest.main()
