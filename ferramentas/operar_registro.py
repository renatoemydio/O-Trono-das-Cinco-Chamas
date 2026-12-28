"""Preparador transacional v2. Não publica, não concede aceites e não aplica efeitos."""
from __future__ import annotations
import copy
import json
import os
import re
import subprocess
from pathlib import Path, PurePosixPath
from corte_conector import ConnectorEvidenceMissing, active_cut
from registro_ids import (ROOT, Registry, build, campaign_for, catalogs, code_parts,
                          digest, dumps, git_blob, safe, semantic, validate_rows, identity_locators, navigation_entries)
from indices_particionados import build_index, project_identity_index


class ReconciliationPending(ValueError):
    def __init__(self, detail):
        super().__init__("Conciliação pendente: " + detail)

    def package_status(self):
        return dict(status="reconciliation_pending", already_recorded=False, detail=str(self))


def package_status(recorded_commit):
    if recorded_commit is None:
        return dict(status="prepared", already_recorded=False)
    return dict(status="already_recorded", already_recorded=True, recorded_commit=recorded_commit)


def receipt_path(cause, campaign_id):
    return "controle/operacoes/recibos/" + digest((campaign_id + "\0" + cause).encode()) + ".json"


def semantic_request(request):
    def strip(value):
        if isinstance(value, dict):
            return {k: strip(v) for k, v in value.items() if not k.startswith("expected_")
                    and k not in {"page_expected_sha256", "queue_page_expected_sha256"}}
        if isinstance(value, list):
            return [strip(v) for v in value]
        return value
    return semantic(strip(request))


def git_evidence(root, *args):
    # A prova deve vir dos objetos locais e não pode depender de objetos substituídos.
    try:
        return subprocess.check_output(
            ["git", "--no-replace-objects", *args], cwd=root, stderr=subprocess.DEVNULL,
            env={**os.environ, "GIT_NO_LAZY_FETCH": "1"})
    except (OSError, subprocess.CalledProcessError) as exc:
        raise ReconciliationPending("objetos ou histórico Git indisponíveis") from exc


def git_entries(root, revision, paths):
    cut = active_cut(root)
    if cut is not None:
        return cut.entries(revision, paths)
    raw = git_evidence(root, "ls-tree", "-z", "--full-tree", revision, "--",
                       *(f":(literal){path}" for path in paths))
    entries = {}
    for row in raw.split(b"\0"):
        if row:
            info, path = row.split(b"\t", 1)
            mode, kind, blob = info.split()
            regular = kind == b"blob" and mode in (b"100644", b"100755")
            entries[os.fsdecode(path)] = blob.decode("ascii") if regular else None
    return entries


def git_file(root, revision, path, blob):
    cut = active_cut(root)
    if cut is not None:
        return cut.file(revision, path).read_bytes()
    return git_evidence(root, "cat-file", "blob", blob)


def receipt_introductions(root, base, head, path):
    cut = active_cut(root)
    if cut is not None:
        yield from cut.introductions(path)
        return
    history = git_evidence(root, "log", "--full-history", "--diff-filter=A", "--no-renames",
                           "--no-notes", "--no-show-signature", "--no-decorate", "--format=%H %P",
                           f"{base}..{head}", "--", f":(literal){path}").decode("ascii")
    for line in history.splitlines():
        revision, *parents = line.split()
        yield revision, parents


def receipt_files(receipt, path):
    base, files = receipt.get("base_commit"), receipt.get("files")
    if (not isinstance(base, str) or not re.fullmatch(r"[0-9a-f]{40}", base)
            or not isinstance(files, list) or not files):
        raise ReconciliationPending("recibo sem base Git ou sem inventário de arquivos válido")
    paths = {path}
    for entry in files:
        name = entry.get("path") if isinstance(entry, dict) else None
        if not isinstance(name, str) or not name or "\0" in name or "\\" in name:
            raise ReconciliationPending("caminho inválido no recibo")
        target = PurePosixPath(name)
        if (target.is_absolute() or str(target) != name or target == PurePosixPath(".")
                or ".." in target.parts or ".git" in target.parts or name in paths):
            raise ReconciliationPending("caminho inválido ou repetido no recibo: " + name)
        paths.add(name)
        for key, length in (("git_blob", 40), ("sha256", 64)):
            value = entry.get(key)
            if not isinstance(value, str) or not re.fullmatch(rf"[0-9a-f]{{{length}}}", value):
                raise ReconciliationPending("hash inválido no recibo: " + name)
        if type(entry.get("size_bytes")) is not int or entry["size_bytes"] < 0:
            raise ReconciliationPending("tamanho inválido no recibo: " + name)
    return base, files


def recover_receipt(root, path, request, fingerprint, head):
    try:
        return _recover_receipt(root, path, request, fingerprint, head)
    except ConnectorEvidenceMissing as exc:
        raise ReconciliationPending(str(exc)) from exc


def _recover_receipt(root, path, request, fingerprint, head):
    if head is None:
        # Fixtures podem preparar um pacote, mas não comprovar sua publicação.
        local = safe(root, path)
        if not local.exists():
            return None
        raw = local.read_bytes()
    else:
        entries = git_entries(root, head, [path])
        if path not in entries:
            if safe(root, path).exists():
                raise ReconciliationPending("recibo ausente da árvore Git da ponta")
            return None
        blob = entries[path]
        if blob is None:
            raise ReconciliationPending("recibo na árvore Git deve ser um arquivo regular")
        raw = git_file(root, head, path, blob)
    try:
        receipt = json.loads(raw)
    except ValueError as exc:
        raise ReconciliationPending("recibo ilegível") from exc
    if not isinstance(receipt, dict) or receipt.get("kind") != "rpg.document_receipt":
        raise ReconciliationPending("formato de recibo inválido")
    previous_fingerprint = receipt.get("request_sha256")
    if not isinstance(previous_fingerprint, str) or not re.fullmatch(r"[0-9a-f]{64}", previous_fingerprint):
        raise ReconciliationPending("recibo sem impressão digital válida do pedido")
    if (receipt.get("campaign_id") != request["campaign_id"]
            or receipt.get("cause") != request["cause"]
            or previous_fingerprint != fingerprint):
        raise ValueError("Mesma causa com insumos diferentes ou recibo de outra campanha")
    if head is None:
        raise ReconciliationPending("recibo sem histórico Git recuperável")
    base, files = receipt_files(receipt, path)
    # O contrato publica a operação e seu recibo juntos em um commit filho da base.
    detail = "commit que introduziu o recibo sobre a base declarada não encontrado"
    for revision, parents in receipt_introductions(root, base, head, path):
        if parents != [base]:
            continue
        entries = git_entries(root, revision, [path, *(f["path"] for f in files)])
        if entries.get(path) != blob:
            continue
        for entry in files:
            name = entry["path"]
            if entries.get(name) == entry["git_blob"]:
                data = git_file(root, revision, name, entry["git_blob"])
                if len(data) == entry["size_bytes"] and digest(data) == entry["sha256"]:
                    continue
            detail = f"arquivo ausente ou divergente em {revision}: {name}"
            break
        else:
            return receipt, revision
    raise ReconciliationPending(detail)


def current_block(properties, body):
    body = re.sub(r"<!-- estado-operacional-atual -->.*?<!-- /estado-operacional-atual -->\s*",
                  "", body, flags=re.S)
    return ("<!-- estado-operacional-atual -->\n## Propriedades operacionais atuais\n\n"
            + "```json\n" + json.dumps(properties, ensure_ascii=False, indent=2)
            + "\n```\n<!-- /estado-operacional-atual -->\n\n" + body).encode()


def existing_operational_properties(raw):
    """Extrai um único bloco existente; nunca aceita propriedades propostas."""
    text = raw.decode("utf-8")
    if (text.count("<!-- estado-operacional-atual -->") != 1
            or text.count("<!-- /estado-operacional-atual -->") != 1):
        raise ValueError("Página sem bloco operacional único")
    match = re.match(r"<!-- estado-operacional-atual -->\s*## Propriedades operacionais atuais\s*```json\s*(.*?)\s*```\s*<!-- /estado-operacional-atual -->", text, re.S)
    if not match:
        raise ValueError("Bloco operacional inválido")
    props = json.loads(match[1])
    if not isinstance(props, dict):
        raise ValueError("Propriedades operacionais inválidas")
    return props


def prove_existing_session(root, head, pp, raw_page, sp, raw_session, action):
    """Exige histórico Git real. Não há criação, remoção nem substituição de página."""
    if head is None or active_cut(root) is not None:
        raise ValueError("Reconciliação exige histórico Git local verificável")
    opening, identity = action["opening_commit"], action["identity_commit"]
    for revision in (opening, identity):
        if not isinstance(revision, str) or not re.fullmatch(r"[0-9a-f]{40}", revision):
            raise ValueError("Commit de origem inválido")
    if opening == identity:
        raise ValueError("Provas de origem devem demonstrar a abertura e a página órfã")
    git_evidence(root, "merge-base", "--is-ancestor", opening, identity)
    git_evidence(root, "merge-base", "--is-ancestor", identity, head)
    for revision, path, current, exact in ((opening, sp, raw_session, False), (identity, pp, raw_page, True)):
        parents = git_evidence(root, "rev-list", "--parents", "-n", "1", revision).decode("ascii").split()
        if len(parents) != 2 or parents[0] != revision:
            raise ValueError("Introdução deve ter pai histórico único recuperável")
        if path in git_entries(root, parents[1], [path]):
            raise ValueError("Commit não introduziu o documento de origem: " + path)
        blob = git_entries(root, revision, [path]).get(path)
        if not blob:
            raise ValueError("Documento ausente da revisão de origem: " + path)
        original = git_file(root, revision, path, blob)
        if not original or git_blob(original) != blob or (current != original if exact else not current.startswith(original)):
            raise ValueError("Conteúdo atual diverge da origem comprovada: " + path)
    if git_entries(root, identity, [sp]).get(sp) != git_entries(root, opening, [sp]).get(sp):
        raise ValueError("Página e abertura não correspondem à mesma sessão original")
    return {"opening_commit": opening, "identity_commit": identity,
            "identity_blob": git_blob(raw_page), "session_blob": git_blob(raw_session)}


def serialize_receipt(receipt):
    """Preserva o JSON integral; dispensa indentação quando necessária ao teto."""
    data = dumps(receipt)
    if len(data) > 65536:
        data = (json.dumps(receipt, ensure_ascii=False, separators=(",", ":"),
                           allow_nan=False) + "\n").encode()
    if len(data) > 65536:
        raise ValueError("Recibo excede 64 KiB; reduzir lote sem separar uma unidade lógica")
    return data


def prepare(root, request, *, permitir_fixture_sem_git=False):
    changes, receipt, _ = _prepare(root, request, permitir_fixture_sem_git=permitir_fixture_sem_git)
    return changes, receipt


def _prepare(root, request, *, permitir_fixture_sem_git=False):
    campaign_id = campaign_for(root)
    if request.get("campaign_id") != campaign_id:
        raise ValueError("Campanha incorreta")
    for name in ("cause", "author", "authorization", "expected_commit"):
        if not isinstance(request.get(name), str) or not request[name].strip():
            raise ValueError("Campo obrigatório: " + name)
    if not re.fullmatch(r"[0-9a-f]{40}", request["expected_commit"]):
        raise ValueError("Commit esperado inválido")
    rp = receipt_path(request["cause"], campaign_id)
    fingerprint = semantic_request(request)
    head = None
    cut = active_cut(root)
    if cut is not None:
        head = cut.head
    elif (Path(root) / ".git").exists():
        head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()
        if head != request["expected_commit"]:
            raise ValueError("Checkout não corresponde ao commit esperado")
        if subprocess.check_output(["git", "status", "--porcelain", "--untracked-files=all"], cwd=root):
            raise ValueError("Preparação operacional exige checkout limpo no corte esperado")
        committed = subprocess.check_output(["git", "show", head + ":" + ROOT], cwd=root)
        if committed != safe(root, ROOT).read_bytes():
            raise ValueError("Manifesto fora do corte esperado")
    elif not permitir_fixture_sem_git:
        raise ValueError("Preparação requer repositório Git no commit esperado")
    recovered = recover_receipt(root, rp, request, fingerprint, head)
    if recovered is not None:
        receipt, recorded_commit = recovered
        return {}, receipt, recorded_commit
    registry = Registry(root)
    if registry.manifest is None:
        raise ValueError("Escritor v2 exige migração explícita")
    bank = registry.export()
    changes, touched, emitted, reconciled = {}, set(), [], []
    queue = None
    qpath = "controle/numeracao/registros.json"

    def expected(path, value):
        p = safe(root, path)
        data = p.read_bytes() if p.exists() else None
        if (digest(data) if data is not None else None) != value:
            raise ValueError("Pré-condição divergente: " + path)
        return data

    def history(row, before):
        row.setdefault("operational_history", []).append(dict(
            cause=request["cause"], author=request["author"], authorization=request["authorization"],
            expected_commit=request["expected_commit"], before=before, after=copy.deepcopy(row["properties"])))

    for action in request.get("actions", []):
        kind = action["kind"]
        if kind == "identity-update":
            candidates = [r for r in bank["records"] if r["record_page"]["source_key"] == action["source_key"]]
            if len(candidates) != 1 or action["source_key"] in touched:
                raise ValueError("Linha ambígua ou repetida no pedido")
            row = candidates[0]
            if semantic(row) != action["expected_record_sha256"]:
                raise ValueError("Registro alterado")
            touched.add(action["source_key"])
            props = action["properties"]
            if props["Código"] != row["properties"]["Código"] or props["Número"] != row["properties"]["Número"]:
                raise ValueError("Código e número são imutáveis")
            pp = row["record_page"]["path"]
            expected(pp, action["page_expected_sha256"])
            before = copy.deepcopy(row["properties"])
            row["properties"] = copy.deepcopy(props)
            history(row, before)
            if not action["page_content"].strip():
                raise ValueError("Página vazia")
            changes[pp] = current_block(props, action["page_content"])
        elif kind == "identity-create":
            if queue is not None:
                raise ValueError("Coalescer emissões num único lote por pedido")
            raw = expected(qpath, action["expected_queue_sha256"])
            queue = json.loads(raw)
            if queue["campaign_id"] != campaign_id:
                raise ValueError("Fila de outra campanha")
            prefix = action["prefix"]
            queues = [r for r in queue["records"] if r["properties"]["Prefixo"] == prefix]
            if len(queues) != 1:
                raise ValueError("Prefixo não autorizado na fila")
            q = queues[0]
            qp = q["properties"]
            first = int(qp["Próximo disponível"])
            if qp["Situação"] != "Livre" or first != action["expected_next"]:
                raise ValueError("Fila reservada, bloqueada ou alterada")
            items = action["records"]
            if not items or len(items) > 1000:
                raise ValueError("Lote vazio ou excessivo")
            occupied = {r["properties"]["Código"] for r in bank["records"]}
            keys = {r["record_page"]["source_key"] for r in bank["records"]}
            for offset, item in enumerate(items):
                number = first + offset
                code = f"{prefix}-{number:06d}"
                code_parts(code)
                if code in occupied:
                    raise ValueError("Código já existente, inclusive cancelado")
                props = copy.deepcopy(item["properties"])
                if "Código" in props or "Número" in props:
                    raise ValueError("Código/número são atribuídos pela fila, não pelo texto do pedido")
                props.update({"Código": code, "Número": str(number)})
                pp = f"controle/identidades/{code}.md"
                expected(pp, None)
                source = "git:" + pp
                if source in keys or not item["page_content"].strip():
                    raise ValueError("Identidade repetida ou página vazia")
                row = dict(ordinal=len(bank["records"]) + 1, raw_values=None,
                           properties=props, property_values={},
                           record_page=dict(source_key=source, path=pp),
                           association=copy.deepcopy(item.get("association", {})),
                           source_property_representations_differ=False,
                           resolved_references=copy.deepcopy(item.get("resolved_references", [])),
                           source_origin="github")
                history(row, None)
                bank["records"].append(row)
                changes[pp] = current_block(props, item["page_content"])
                emitted.append(code)
                occupied.add(code)
                keys.add(source)
            qpp = q["record_page"]["path"]
            old_page = expected(qpp, action["queue_page_expected_sha256"])
            before = copy.deepcopy(qp)
            qp["Último emitido"] = str(first + len(items) - 1)
            qp["Próximo disponível"] = str(first + len(items))
            qp["Conferência"] = request["cause"] + "; emissão documental conjunta, sem efeitos mecânicos."
            history(q, before)
            changes[qpath] = dumps(queue)
            changes[qpp] = current_block(qp, old_page.decode())
            changes.update(catalogs(queue, "numeracao", qpath))
        elif kind == "identity-reconcile-existing":
            # Reparo exclusivo de uma sessão já aberta documentalmente. Não emite código.
            if len(request["actions"]) != 1 or queue is not None:
                raise ValueError("Reconciliação de sessão exige pedido isolado")
            code = action["code"]
            prefix, number = code_parts(code)
            if prefix != "SES":
                raise ValueError("Reconciliação limitada à fila SES")
            pp = f"controle/identidades/{code}.md"
            sp = f"historico/{code}/SESSAO.md"
            source = "git:" + pp
            if any(r["properties"]["Código"] == code or r["record_page"]["path"] == pp
                   or r["record_page"]["source_key"] == source or r["properties"].get("ID físico") == sp
                   for r in bank["records"]):
                raise ValueError("Identidade, página ou destino já cadastrado; não duplicar")
            known = [code_parts(r["properties"]["Código"])[1] for r in bank["records"]
                     if code_parts(r["properties"]["Código"])[0] == prefix]
            if sorted(known) != list(range(1, number)):
                raise ValueError("Fila SES possui lacuna, duplicidade ou número posterior")
            raw_page = expected(pp, action["page_expected_sha256"])
            raw_session = expected(sp, action["expected_session_sha256"])
            if raw_page is None or raw_session is None:
                raise ValueError("Página e sessão existentes são indispensáveis")
            props = existing_operational_properties(raw_page)
            if (set(props) != set(bank["columns"]) or not all(isinstance(v, str) for v in props.values())
                    or props["Código"] != code or props["Número"] != str(number)
                    or props["Estado"] != "Confirmado" or props["Classe"] != "Sessão"
                    or props["Proprietário"] != "Histórico" or props["ID físico"] != sp
                    or not props["Origem"].strip() or not props["Prova"].strip()):
                raise ValueError("Propriedades da identidade existente incompatíveis")
            evidence = prove_existing_session(root, head, pp, raw_page, sp, raw_session, action)
            queue = json.loads(expected(qpath, action["expected_queue_sha256"]))
            if queue["campaign_id"] != campaign_id:
                raise ValueError("Fila de outra campanha")
            qs = [r for r in queue["records"] if r["properties"]["Prefixo"] == prefix]
            if len(qs) != 1:
                raise ValueError("Fila SES ausente ou ambígua")
            q = qs[0]; qp = q["properties"]
            if (qp["Situação"] != "Livre" or int(qp["Próximo disponível"]) != number
                    or int(qp["Último emitido"]) != number - 1 or action["expected_next"] != number):
                raise ValueError("Fila SES não corresponde à identidade órfã imediatamente próxima")
            qpp = q["record_page"]["path"]
            if qpp != "controle/numeracao/SES.md":
                raise ValueError("Página da fila SES divergente")
            old_queue_page = expected(qpp, action["queue_page_expected_sha256"])
            if old_queue_page is None or existing_operational_properties(old_queue_page) != qp:
                raise ValueError("Propriedades da página da fila não correspondem ao registro")
            row = dict(ordinal=len(bank["records"]) + 1, raw_values=None,
                       properties=copy.deepcopy(props), property_values={},
                       record_page=dict(source_key=source, path=pp), association={},
                       source_property_representations_differ=False, resolved_references=[], source_origin="github")
            history(row, None)
            row["operational_history"][-1]["reconciliation"] = dict(existing_identity=True, **evidence)
            bank["records"].append(row)
            touched.add(source)
            reconciled.append(code)
            before = copy.deepcopy(qp)
            qp["Último emitido"] = str(number)
            qp["Próximo disponível"] = str(number + 1)
            qp["Conferência"] = request["cause"] + "; reconciliação de identidade existente, sem nova emissão ou efeitos mecânicos."
            history(q, before)
            changes[qpath] = dumps(queue)
            changes[qpp] = current_block(qp, old_queue_page.decode())
            changes.update(catalogs(queue, "numeracao", qpath))
        elif kind == "document":
            from adocao_metodo import ENTRY, validate_manifest_edit

            path = PurePosixPath(action["path"]).as_posix()
            if "expected_sha256" not in action:
                raise ValueError("Pré-condição documental obrigatória")
            if (path.split("/")[0] not in {"configuracao", "governanca", "livro", "atlas", "aventuras",
                    "nucleos", "preparacao", "historico", "implantacao", "referencias"}
                    or path in {ENTRY, "configuracao/manifesto-instrumentos.json"}
                    or path in changes or "/originais/" in path or path.endswith("/original.md")):
                raise ValueError("Documento fora do escopo ou original imutável")
            before = expected(path, action["expected_sha256"])
            after = action["content"].encode()
            validate_manifest_edit(path, before, after)
            changes[path] = after
        else:
            raise ValueError("Operação v2 não suportada: " + str(kind))
    if not request.get("actions"):
        raise ValueError("Pedido vazio")
    bank["row_count"] = len(bank["records"])
    validate_rows(bank, campaign_id)
    changes.update(build(bank, registry.manifest["legacy"], registry.ranges()))
    changes.update(catalogs(bank))
    changes.update(build_index("identidades-logicas.json", project_identity_index(bank)))
    changes.update(build_index("identidades-por-ordinal.json", identity_locators(bank, "ordinal")))
    changes.update(build_index("identidades-por-origem.json", identity_locators(bank, "source_key")))

    # Catálogo e entrada possuem contagens e referências, nunca valores alternativos.
    cat_path = "controle/catalogos/manifesto.json"
    if safe(root, cat_path).exists():
        cat = json.loads(safe(root, cat_path).read_bytes())
        for b in cat["banks"]:
            if b["database_id"] == bank["database_id"]:
                b.update(path=ROOT, rows=bank["row_count"],
                         pages=sorted(p for p in changes if p.startswith("controle/catalogos/identidades/")))
        changes[cat_path] = dumps(cat)
    entry_path = "configuracao/entrada-operacional.json"
    if safe(root, entry_path).exists():
        entry = json.loads(safe(root, entry_path).read_bytes())
        for b in entry["control_banks"]:
            if b["database_id"] == bank["database_id"]:
                b.update(path=ROOT, rows=bank["row_count"])
        changes[entry_path] = dumps(entry)
    # Navegação nativa é derivada; o índice de identidades é confirmado no canônico.
    affected = [r for r in bank["records"] if r["record_page"]["source_key"] in touched
                or r["properties"]["Código"] in emitted]
    if affected:
        from indices_particionados import read_index
        additions_by_index = navigation_entries(affected)
        affected_paths = {r["record_page"]["path"] for r in affected}
        names = ["por-codigo.json", "por-nome.json", "por-tipo.json", "por-componente.json",
                 "por-sessao.json", "por-aventura.json", "por-operacao.json"]
        for name in names:
            if not safe(root, "controle/indices/" + name).exists():
                continue
            index = read_index(root, name)
            index["entries"] = {key: remaining for key, values in index["entries"].items()
                                if (remaining := [v for v in values if v.get("path") not in affected_paths])}
            additions = additions_by_index.get(name, {})
            for key, values in additions.items():
                paths = {v["path"] for v in values}
                index["entries"][key] = [v for v in index["entries"].get(key, []) if v.get("path") not in paths] + values
            changes.update(build_index(name, index))
        overlay_path = "controle/indices/operacional-nativo.json"
        if safe(root, overlay_path).exists():
            overlay = json.loads(safe(root, overlay_path).read_bytes())
            for name in names:
                if name in overlay:
                    for key, values in list(overlay[name].get("entries", {}).items()):
                        overlay[name]["entries"][key] = [v for v in values if v.get("path") not in affected_paths]
            changes[overlay_path] = dumps(overlay)

    if cut is not None:
        changed = {p: b for p, b in changes.items() if not cut.unchanged(p, b)}
    else:
        changed = {p: b for p, b in changes.items() if not safe(root, p).exists() or safe(root, p).read_bytes() != b}
    receipt = dict(schema_version="2.0", kind="rpg.document_receipt", campaign_id=campaign_id,
                   cause=request["cause"], author=request["author"], authorization=request["authorization"],
                   request_sha256=fingerprint, base_commit=request["expected_commit"],
                   emitted_codes=emitted, effect_execution=False,
                   files=[dict(path=p, sha256=digest(b), git_blob=git_blob(b), size_bytes=len(b))
                          for p, b in sorted(changed.items())])
    if reconciled:
        receipt["reconciled_existing_codes"] = reconciled
    changed[rp] = serialize_receipt(receipt)
    return changed, receipt, None


def write_package(root, request, out, *, permitir_fixture_sem_git=False):
    root, out = Path(root).resolve(), Path(out).resolve()
    if out.exists() or out.is_relative_to(root):
        raise ValueError("Saída deve ser nova e externa ao repositório")
    try:
        changes, _, recorded_commit = _prepare(root, request, permitir_fixture_sem_git=permitir_fixture_sem_git)
        status = package_status(recorded_commit)
    except ReconciliationPending as exc:
        changes, status = {}, exc.package_status()
    out.mkdir(parents=True)
    files = []
    for path, data in sorted(changes.items()):
        p = safe(out, path)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
        files.append(dict(path=path, size_bytes=len(data), sha256=digest(data), git_blob=git_blob(data)))
    package = dict(schema_version="2.0", expected_commit=request["expected_commit"],
                   cause=request["cause"], files=files,
                   tree_elements=[dict(path=f["path"], mode="100644", type="blob", sha=f["git_blob"]) for f in files],
                   receipt_path=receipt_path(request["cause"], campaign_for(root)),
                   remote_applied=False,
                   publication="Criar blobs locais; conferir SHAs; árvore sobre base; commit pai esperado; ref sem force; reler.",
                   **status)
    (out / "pacote-git.json").write_bytes(dumps(package))
    return package
