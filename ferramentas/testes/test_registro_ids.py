"""Ensaios isolados; prefixo ZZZ apenas em diretórios temporários, sem campanha real."""
import copy
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import registro_ids as ri
import operar_registro as op
import indices_particionados as ix

FIXTURE_CAMPAIGN = "00000000-0000-4000-8000-000000000001"

def prepare_fixture(root, request):
    return op.prepare(root, request, permitir_fixture_sem_git=True)

def write_package_fixture(root, request, out):
    return op.write_package(root, request, out, permitir_fixture_sem_git=True)


def apply(root, changes):
    for path, raw in changes.items():
        target = ri.safe(root, path)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(raw)


def bank_fixture(count=3):
    columns = ["Código", "Classe", "Estado", "ID físico", "Número", "Origem", "Proprietário", "Prova", "URL físico"]
    rows = []
    for i in range(1, count + 1):
        code = f"ZZZ-{i:06d}"
        rows.append(dict(ordinal=i, properties=dict(zip(columns,
            [code, "Ensaio", "Confirmado", "ensaio", str(i), "sintético", "teste", "prova", ""])),
            raw_values=["á", "\r\n"], property_values={"histórico": {"x": None}},
            record_page=dict(source_key=f"fixture-{i}", path=f"controle/identidades/{code}.md"),
            association={}, source_property_representations_differ=False,
            resolved_references=[], unknown_field={"unicode": "e\u0301", "null": None, "array": [1, False]}))
    return dict(schema_version="1.0", campaign_id=FIXTURE_CAMPAIGN, database_id="fixture",
                columns=columns, row_count=count, unknown_root={"x": [None, 2]}, records=rows)


class RegistryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name) / "repo"
        self.root.mkdir()
        (self.root / "configuracao").mkdir()
        (self.root / "configuracao/entrada-operacional.json").write_text(json.dumps({"campaign_id": FIXTURE_CAMPAIGN, "control_banks": []}), encoding="utf-8")
        self.bank = bank_fixture()
        self.legacy = dict(path="arquivo-legado/fixture.json", sha256="fixture", git_blob="fixture")
        self.write_bank(self.bank)
        self.request = dict(campaign_id=FIXTURE_CAMPAIGN, cause="fixture-cause", author="tester",
                            authorization="ensaio sintético isolado", expected_commit="a" * 40)

    def tearDown(self):
        self.temp.cleanup()

    def git(self, *args):
        return subprocess.check_output(["git", "-C", str(self.root), *args], text=True).strip()

    def commit(self, message):
        self.git("add", "--all")
        self.git("commit", "-qm", message)
        self.request["expected_commit"] = self.git("rev-parse", "HEAD")

    def start_history(self):
        self.git("init", "-q")
        self.git("config", "user.email", "test@example.invalid")
        self.git("config", "user.name", "Teste sintético")
        self.commit("base fictícia")

    def write_bank(self, bank):
        apply(self.root, ri.build(bank, self.legacy))
        for row in bank["records"]:
            p = ri.safe(self.root, row["record_page"]["path"])
            p.write_text("# Ensaio sintético\n")

    def update(self, row):
        props = copy.deepcopy(row["properties"])
        props["Prova"] = "atualizada"
        return dict(kind="identity-update", source_key=ri.row_key(row),
                    expected_record_sha256=ri.semantic(row), properties=props,
                    page_expected_sha256=ri.digest(ri.safe(self.root, row["record_page"]["path"]).read_bytes()),
                    page_content="# Ensaio sintético\n")

    def queue(self, state="Livre", next_number=4):
        path = "controle/numeracao/ensaio.md"
        row = dict(ordinal=1, properties={"Classe": "Ensaio", "Prefixo": "ZZZ",
                   "Próximo disponível": str(next_number), "Último emitido": "3",
                   "Situação": state, "Conferência": "sintético"},
                   record_page=dict(path=path), raw_values=["histórico"], property_values={})
        queue = dict(campaign_id=FIXTURE_CAMPAIGN, database_id="queue", columns=list(row["properties"]),
                     row_count=1, records=[row])
        raw = ri.dumps(queue)
        apply(self.root, {"controle/numeracao/registros.json": raw, path: b"# Fila sintetica\n"})
        return raw

    def creation(self, count=60):
        raw = self.queue()
        props = copy.deepcopy(self.bank["records"][0]["properties"])
        props.pop("Código")
        props.pop("Número")
        return dict(kind="identity-create", prefix="ZZZ", expected_next=4,
                    expected_queue_sha256=ri.digest(raw),
                    queue_page_expected_sha256=ri.digest(b"# Fila sintetica\n"),
                    records=[dict(properties=props, page_content="# Ensaio novo\n") for _ in range(count)])

    def existing_session_fixture(self):
        # O reparo usa Git real inclusive no ensaio; nenhuma página real é acessada.
        import shutil
        shutil.rmtree(self.root / "controle/identidades")
        self.bank = bank_fixture(1)
        row = self.bank["records"][0]
        row["properties"].update({"Código": "SES-000001", "Número": "1", "Classe": "Sessão",
                                  "Proprietário": "Histórico", "ID físico": "historico/SES-000001/SESSAO.md"})
        row["record_page"] = {"source_key": "git:controle/identidades/SES-000001.md", "path": "controle/identidades/SES-000001.md"}
        self.write_bank(self.bank)
        pp = row["record_page"]["path"]
        apply(self.root, {pp: op.current_block(row["properties"], "# Sessão 1 sintética\n"),
                          "historico/SES-000001/SESSAO.md": b"# Sessao 1\n"})
        qpp = "controle/numeracao/SES.md"
        qp = {"Classe": "Sessões", "Prefixo": "SES", "Próximo disponível": "2", "Último emitido": "1", "Situação": "Livre", "Conferência": "sintético"}
        queue = dict(campaign_id=FIXTURE_CAMPAIGN, database_id="queue", columns=list(qp), row_count=1,
                     records=[dict(ordinal=1, properties=qp, record_page=dict(path=qpp))])
        qpath = "controle/numeracao/registros.json"
        apply(self.root, {qpath: ri.dumps(queue), qpp: op.current_block(qp, "# Fila sintética\n")})
        self.start_history()
        sp = "historico/SES-000002/SESSAO.md"
        apply(self.root, {sp: b"# Sessao 2 aberta\n"}); self.commit("abertura")
        opening = self.request["expected_commit"]
        pp = "controle/identidades/SES-000002.md"
        props = copy.deepcopy(row["properties"])
        props.update({"Código": "SES-000002", "Número": "2", "ID físico": sp})
        page = op.current_block(props, "# Segunda identidade existente\n")
        apply(self.root, {pp: page}); self.commit("página de identidade órfã")
        identity = self.request["expected_commit"]
        apply(self.root, {sp: b"# Sessao 2 aberta\nEncerramento preservado.\n"}); self.commit("encerramento")
        sha = lambda p: ri.digest(ri.safe(self.root, p).read_bytes())
        action = dict(kind="identity-reconcile-existing", code="SES-000002", expected_next=2,
                      page_expected_sha256=sha(pp), expected_session_sha256=sha(sp),
                      expected_queue_sha256=sha(qpath), queue_page_expected_sha256=sha(qpp),
                      opening_commit=opening, identity_commit=identity)
        self.request["actions"] = [action]
        return action, pp, sp, page

    def test_reconcile_existing_session_no_new_emission_and_retry(self):
        action, pp, sp, page = self.existing_session_fixture()
        spec = importlib.util.spec_from_file_location("validate_ids_fixture", Path(__file__).resolve().parents[1] / "validar-registro-ids.py")
        validator = importlib.util.module_from_spec(spec); spec.loader.exec_module(validator)
        with self.assertRaisesRegex(ValueError, "sem registro canônico"):
            validator.validate_page_coverage(self.root, ri.Registry(self.root).export())
        before = ri.Registry(self.root).export(); session_before = ri.safe(self.root, sp).read_bytes()
        changes, receipt = op.prepare(self.root, self.request)
        self.assertEqual(receipt["emitted_codes"], [])
        self.assertEqual(receipt["reconciled_existing_codes"], ["SES-000002"])
        self.assertFalse(receipt["effect_execution"])
        self.assertNotIn(pp, changes); self.assertNotIn(sp, changes)
        self.assertFalse(any("SES-000003.md" in p for p in changes))
        apply(self.root, changes)
        after = ri.Registry(self.root).export()
        self.assertEqual(after["records"][:-1], before["records"])
        self.assertEqual(after["records"][-1]["ordinal"], 2)
        self.assertEqual(after["records"][-1]["properties"], op.existing_operational_properties(page))
        self.assertEqual(ri.safe(self.root, pp).read_bytes(), page)
        self.assertEqual(ri.safe(self.root, sp).read_bytes(), session_before)
        validator.validate_page_coverage(self.root, after)
        q = json.loads(ri.safe(self.root, "controle/numeracao/registros.json").read_bytes())["records"][0]["properties"]
        self.assertEqual((q["Último emitido"], q["Próximo disponível"], q["Situação"]), ("2", "3", "Livre"))
        self.commit("reconciliação fictícia")
        repeat, saved = op.prepare(self.root, self.request)
        self.assertEqual(repeat, {}); self.assertEqual(saved, receipt)
        self.request["cause"] = "nova-causa-indevida"
        with self.assertRaisesRegex(ValueError, "já cadastrado"):
            op.prepare(self.root, self.request)

    def test_reconcile_rejects_wrong_number_proof_and_stale_page_queue(self):
        action, pp, sp, page = self.existing_session_fixture()
        original = copy.deepcopy(action)
        for key, value in (("code", "SES-000003"), ("expected_next", 3), ("identity_commit", action["opening_commit"]),
                           ("page_expected_sha256", "0" * 64), ("expected_queue_sha256", "0" * 64),
                           ("expected_session_sha256", "0" * 64), ("queue_page_expected_sha256", "0" * 64)):
            self.request["actions"] = [dict(original, **{key: value})]
            with self.subTest(key=key), self.assertRaises(ValueError):
                op.prepare(self.root, self.request)
        self.request["actions"] = [original]
        altered = page.replace(b"Segunda", b"Alterada")
        apply(self.root, {pp: altered}); self.commit("adulteração da página posterior")
        original["page_expected_sha256"] = ri.digest(altered)
        with self.assertRaisesRegex(ValueError, "diverge da origem"):
            op.prepare(self.root, self.request)

    def test_roundtrip_preserves_unknown_fields_and_unicode(self):
        self.assertEqual(ri.Registry(self.root).export(), self.bank)

    def test_duplicate_code_is_list_not_overwritten(self):
        b = copy.deepcopy(self.bank)
        b["records"][1]["properties"].update({"Código": "ZZZ-000001", "Estado": "Cancelado", "Número": "1"})
        self.write_bank(b)
        self.assertEqual(len(ri.Registry(self.root).records("ZZZ-000001")), 2)

    def test_exact_read_does_not_read_unrelated_shard(self):
        b = bank_fixture(30)
        self.write_bank(b)
        (self.root / "controle/identidades/registros/ZZZ/000026-000050.json").write_text("corrupt")
        self.assertEqual(len(ri.Registry(self.root).records("ZZZ-000001")), 1)
        with self.assertRaises(ValueError):
            ri.Registry(self.root).export()

    def test_hash_tamper_is_not_missing_record(self):
        p = self.root / "controle/identidades/registros/ZZZ/000001-000025.json"
        p.write_bytes(p.read_bytes() + b" ")
        with self.assertRaises(ValueError):
            ri.Registry(self.root).records("ZZZ-000001")

    def test_missing_shard_is_error(self):
        (self.root / "controle/identidades/registros/ZZZ/000001-000025.json").unlink()
        with self.assertRaises(OSError):
            ri.Registry(self.root).records("ZZZ-000001")

    def test_local_overflow_split(self):
        b = bank_fixture(30)
        for row in b["records"][:25]:
            row["large_history"] = "á" * 7000
        files = ri.build(b, self.legacy)
        self.assertIn("controle/identidades/registros/ZZZ/000026-000050.json", files)
        fragments = [v for k, v in files.items() if k.startswith("controle/identidades/registros/")]
        self.assertGreater(len(fragments), 2)
        self.assertLessEqual(max(map(len, fragments)), ri.MAX_DATA)

    def test_single_oversized_record_refused(self):
        b = copy.deepcopy(self.bank)
        b["records"][0]["too_large"] = "x" * ri.MAX_DATA
        with self.assertRaises(ValueError):
            ri.build(b, self.legacy)

    def test_many_updates_same_shard_coalesced(self):
        self.request["actions"] = [self.update(r) for r in self.bank["records"][:2]]
        changes, receipt = prepare_fixture(self.root, self.request)
        shards = [p for p in changes if p.startswith("controle/identidades/registros/")]
        self.assertEqual(len(shards), 1)
        apply(self.root, changes)
        b = ri.Registry(self.root).export()
        self.assertEqual(b["records"][0]["raw_values"], self.bank["records"][0]["raw_values"])
        self.assertEqual(b["records"][1]["properties"]["Prova"], "atualizada")

    def test_lost_response_retry_returns_receipt_without_new_write(self):
        self.request["actions"] = [self.update(self.bank["records"][0])]
        self.start_history()
        changes, receipt = op.prepare(self.root, self.request)
        apply(self.root, changes)
        self.commit("gravação fictícia")
        repeated, recovered = op.prepare(self.root, self.request)
        self.assertEqual(repeated, {})
        self.assertEqual(recovered, receipt)

    def test_fixture_without_git_cannot_confirm_a_receipt(self):
        self.request["actions"] = [self.update(self.bank["records"][0])]
        changes, _ = prepare_fixture(self.root, self.request)
        apply(self.root, changes)
        with self.assertRaises(op.ReconciliationPending):
            prepare_fixture(self.root, self.request)

    def test_same_cause_changed_input_refused(self):
        self.request["actions"] = [self.update(self.bank["records"][0])]
        changes, _ = prepare_fixture(self.root, self.request)
        apply(self.root, changes)
        self.request["actions"][0]["properties"]["Prova"] = "outro"
        with self.assertRaises(ValueError):
            prepare_fixture(self.root, self.request)

    def test_stale_record_and_page_refused(self):
        action = self.update(self.bank["records"][0])
        self.request["actions"] = [action]
        action["expected_record_sha256"] = "0" * 64
        with self.assertRaises(ValueError):
            prepare_fixture(self.root, self.request)
        action["expected_record_sha256"] = ri.semantic(self.bank["records"][0])
        action["page_expected_sha256"] = "0" * 64
        with self.assertRaises(ValueError):
            prepare_fixture(self.root, self.request)

    def test_bulk_sixty_ids_queue_pages_catalog_and_receipt(self):
        self.request["actions"] = [self.creation()]
        self.start_history()
        changes, receipt = op.prepare(self.root, self.request)
        self.assertEqual(len(receipt["emitted_codes"]), 60)
        self.assertEqual(receipt["emitted_codes"][0], "ZZZ-000004")
        self.assertEqual(receipt["emitted_codes"][-1], "ZZZ-000063")
        apply(self.root, changes)
        self.assertEqual(len(ri.Registry(self.root).export()["records"]), 63)
        q = json.loads((self.root / "controle/numeracao/registros.json").read_bytes())
        self.assertEqual(q["records"][0]["properties"]["Próximo disponível"], "64")
        self.assertEqual(q["records"][0]["raw_values"], ["histórico"])
        self.commit("emissão fictícia")
        self.assertEqual(op.prepare(self.root, self.request)[0], {})

    def test_competing_writer_stale_queue_cannot_allocate(self):
        self.request["actions"] = [self.creation(2)]
        second = copy.deepcopy(self.request)
        second["cause"] = "other-cause"
        changes, _ = prepare_fixture(self.root, self.request)
        apply(self.root, changes)
        with self.assertRaises(ValueError):
            prepare_fixture(self.root, second)

    def test_cancelled_or_reserved_number_not_reused(self):
        action = self.creation(1)
        self.request["actions"] = [action]
        raw = self.queue(state="Bloqueada")
        action["expected_queue_sha256"] = ri.digest(raw)
        with self.assertRaises(ValueError):
            prepare_fixture(self.root, self.request)
        raw = self.queue(next_number=2)
        action.update(expected_queue_sha256=ri.digest(raw), expected_next=2)
        with self.assertRaises(ValueError):
            prepare_fixture(self.root, self.request)

    def test_package_contains_hashes_not_inline_content(self):
        self.request["actions"] = [self.update(self.bank["records"][0])]
        package = write_package_fixture(self.root, self.request, self.root.parent / "package")
        self.assertTrue(all("content" not in e and "sha" in e for e in package["tree_elements"]))
        self.assertEqual(package["expected_commit"], "a" * 40)

    def test_code_and_number_immutable(self):
        self.request["actions"] = [self.update(self.bank["records"][0])]
        self.request["actions"][0]["properties"]["Código"] = "ZZZ-000099"
        with self.assertRaises(ValueError):
            prepare_fixture(self.root, self.request)

    def test_unsafe_path_refused(self):
        for name in ("../x", "/tmp/x", ".git/config", "x/../../x"):
            with self.assertRaises(ValueError):
                ri.safe(self.root, name)

    def test_index_single_key_many_pages_and_roundtrip(self):
        data = dict(scope="fixture", entries={"chave": [{"n": n, "text": "á" * 600} for n in range(150)],
                                             "última": [{"n": 999}]})
        files = ix.build_index("fixture.json", data)
        apply(self.root, files)
        self.assertGreater(len(files), 3)
        self.assertLessEqual(max(map(len, files.values())), ri.MAX_INDEX)
        self.assertEqual(ix.read_index(self.root, "fixture.json"), data)
        self.assertEqual(ix.read_index(self.root, "fixture.json", "ULTIMA")["entries"], {"última": [{"n": 999}]})

    def test_stale_index_cannot_mask_canonical_identity(self):
        apply(self.root, ix.build_index("identidades-logicas.json", {"entries": {}}))
        self.assertEqual(len(ri.Registry(self.root).records("ZZZ-000001")), 1)

    def complete_fixture(self):
        self.queue()
        apply(self.root, ri.catalogs(self.bank))
        apply(self.root, ix.build_index("identidades-logicas.json", ix.project_identity_index(self.bank)))
        apply(self.root, ix.build_index("identidades-declaradas.json", {"entries": {}}))
        apply(self.root, ix.build_index("identidades-por-ordinal.json", ri.identity_locators(self.bank, "ordinal")))
        apply(self.root, ix.build_index("identidades-por-origem.json", ri.identity_locators(self.bank, "source_key")))
        apply(self.root, ix.build_index("por-codigo.json", {"entries": {}}))
        b = dict(database_id="fixture", path=ri.ROOT, rows=3, pages=sorted(ri.catalogs(self.bank)))
        apply(self.root, {"controle/catalogos/manifesto.json": ri.dumps({"banks": [b]}),
                         "configuracao/entrada-operacional.json": ri.dumps({"campaign_id": FIXTURE_CAMPAIGN, "control_banks": [b]})})
        spec = importlib.util.spec_from_file_location("validate_ids", Path(__file__).resolve().parents[1] / "validar-registro-ids.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module.validate

    def test_partial_queue_without_records_rejected(self):
        validate = self.complete_fixture()
        self.assertTrue(validate(self.root)["ok"])
        path = self.root / "controle/numeracao/registros.json"
        data = json.loads(path.read_bytes())
        data["records"][0]["properties"].update({"Último emitido": "63", "Próximo disponível": "64"})
        path.write_bytes(ri.dumps(data))
        with self.assertRaises(ValueError):
            validate(self.root)

    def test_stale_catalog_rejected(self):
        validate = self.complete_fixture()
        path = self.root / "controle/catalogos/identidades/pagina-0001.json"
        data = json.loads(path.read_bytes())
        data["records"].pop()
        path.write_bytes(ri.dumps(data))
        with self.assertRaises(ValueError):
            validate(self.root)

    def test_duplicate_confirmed_code_rejected(self):
        b = copy.deepcopy(self.bank)
        b["records"][1]["properties"]["Código"] = "ZZZ-000001"
        with self.assertRaises(ValueError):
            ri.build(b, self.legacy)

    def test_locate_ordinal_and_source_key_confirm_authority(self):
        self.complete_fixture()
        registry = ri.Registry(self.root)
        self.assertEqual(registry.locate(ordinal=2)[0]["ordinal"], 2)
        self.assertEqual(registry.locate(source_key="fixture-3")[0]["ordinal"], 3)

    def test_rollback_export_keeps_new_ids_and_queue(self):
        self.request["actions"] = [self.creation(60)]
        changes, _ = prepare_fixture(self.root, self.request)
        apply(self.root, changes)
        current = ri.Registry(self.root).export()
        (self.root / ri.LEGACY).write_bytes(ri.dumps(current))
        (self.root / ri.ROOT).unlink()
        with self.assertRaises(ValueError):
            ri.Registry(self.root)
        self.assertEqual(len(current["records"]), 63)
        q = json.loads((self.root / "controle/numeracao/registros.json").read_bytes())
        self.assertEqual(q["records"][0]["properties"]["Próximo disponível"], "64")

    def test_git_ref_compare_and_swap_and_atomic_tree(self):
        bare = self.root.parent / "git-test"
        bare.mkdir()
        def run(*args, check=True, data=None):
            return subprocess.run(["git", *args], cwd=bare, input=data, stdout=subprocess.PIPE,
                                  stderr=subprocess.PIPE, check=check)
        run("init")
        run("config", "user.name", "Fixture")
        run("config", "user.email", "fixture@example.invalid")
        tree = run("mktree", data=b"").stdout.decode().strip()
        base = run("commit-tree", tree, "-m", "base").stdout.decode().strip()
        first = run("commit-tree", tree, "-p", base, "-m", "first").stdout.decode().strip()
        second = run("commit-tree", tree, "-p", base, "-m", "second").stdout.decode().strip()
        run("update-ref", "refs/heads/test", base)
        run("update-ref", "refs/heads/test", first, base)
        self.assertNotEqual(run("update-ref", "refs/heads/test", second, base, check=False).returncode, 0)
        self.assertEqual(run("rev-parse", "refs/heads/test").stdout.decode().strip(), first)


if __name__ == "__main__":
    unittest.main()
