"""Registra e recupera o método que a governança da campanha adotou."""
import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path, PurePosixPath

if __name__ == "__main__":
    sys.dont_write_bytecode = True

from operar_registro import ReconciliationPending, git_entries, git_evidence, git_file
from registro_ids import digest, dumps

ENTRY = "configuracao/entrada-operacional.json"
MANIFEST = "governanca/MANIFESTO-ADOTADOS.md"
LEGACY_MANIFEST = "00-configuracao/MANIFESTO-ADOTADOS.md"
ACT_KIND = "rpg.method_adoption"
PENDING = "pendente-de-ato-competente"
ADOPTED = "adotada"
OPEN = b"<!-- adocao-metodo -->"
CLOSE = b"<!-- /adocao-metodo -->"
BLOCK = re.compile(OPEN + rb"\r?\n```json\r?\n(.*?)\r?\n```\r?\n" + CLOSE, re.S)


def initial_method():
    return dict(name="Inteligência Dramática", adoption_manifest=MANIFEST, adoption=PENDING,
                version=None, source=None, revision=None, source_sha256=None, act=None)


def json_object(data):
    def unique(pairs):
        result = dict(pairs)
        if len(result) != len(pairs):
            raise ValueError("Campos duplicados no registro JSON")
        return result

    result = json.loads(data, object_pairs_hook=unique)
    if not isinstance(result, dict):
        raise ValueError("Registro deve ser um objeto JSON")
    return result


def manifest_block(raw):
    if raw is None or (OPEN not in raw and CLOSE not in raw):
        return None
    match = BLOCK.search(raw)
    if match is None or raw.count(OPEN) != 1 or raw.count(CLOSE) != 1:
        raise ValueError("Bloco de adoção inválido ou ambíguo no manifesto")
    return match


def manifest_record(raw):
    block = manifest_block(raw)
    return json_object(block[1]) if block else None


def validate_manifest_edit(path, before, after):
    if path == MANIFEST and manifest_record(before) != manifest_record(after):
        raise ValueError("Alterar o registro de adoção exige method-adopt")


def with_manifest_record(raw, campaign_id, method):
    record = dict(schema_version="1.0", campaign_id=campaign_id, method=method)
    block = OPEN + b"\n```json\n" + dumps(record) + b"```\n" + CLOSE
    match = manifest_block(raw)
    if match:
        return raw[:match.start()] + block + raw[match.end():]
    if raw is None:
        raw = "# Instrumentos e atos de adoção\n".encode()
    if not raw.endswith(b"\n"):
        raw += b"\n"
    return raw + "\n## Método dramático\n\n".encode() + block + b"\n"


def committed_file(root, revision, path, *, optional=False):
    entries = git_entries(root, revision, [path])
    if path not in entries and optional:
        return None
    blob = entries.get(path)
    if blob is None:
        raise ValueError(f"Arquivo regular ausente em {revision}: {path}")
    return git_file(root, revision, path, blob)


def text_field(value):
    return (isinstance(value, str) and bool(value) and value.strip() == value
            and not any(char in value for char in "\x00\r\n"))


def reference(path, revision, *, governance=False):
    if not text_field(path) or "\\" in path:
        raise ValueError("Caminho documental inválido")
    target = PurePosixPath(path)
    if (target.is_absolute() or str(target) != path or not target.parts
            or ".." in target.parts or ".git" in target.parts
            or (governance and not path.startswith("governanca/"))):
        raise ValueError("Caminho documental inválido: " + path)
    if not isinstance(revision, str) or re.fullmatch(r"[0-9a-f]{40}", revision) is None:
        raise ValueError("A referência exige o SHA completo de um commit Git")
    return path, revision


def ancestor_file(root, reference_path, revision, cut):
    try:
        object_type = git_evidence(root, "cat-file", "-t", revision)
        if object_type != b"commit\n":
            raise ValueError("A revisão deve identificar um commit: " + revision)
        git_evidence(root, "merge-base", "--is-ancestor", revision, cut)
        return committed_file(root, revision, reference_path)
    except ReconciliationPending as exc:
        raise ReconciliationPending(f"revisão {revision} de {reference_path} não comprovada no histórico de {cut}") from exc


def act_reference(pointer):
    if not isinstance(pointer, dict) or pointer.keys() != {"path", "revision"}:
        raise ValueError("Referência do ato deve conter caminho e revisão")
    return reference(pointer["path"], pointer["revision"], governance=True)


def method_from_act(root, cut, campaign_id, pointer):
    path, revision = act_reference(pointer)
    act = json_object(ancestor_file(root, path, revision, cut))
    if act.get("kind") != ACT_KIND or act.get("campaign_id") != campaign_id:
        raise ValueError("Ato de adoção inválido ou de outra campanha: " + path)
    for field in ("authority", "authorization", "scope", "date"):
        if not text_field(act.get(field)):
            raise ValueError("Campo obrigatório no ato de adoção: " + field)
    if date.fromisoformat(act["date"]).isoformat() != act["date"]:
        raise ValueError("Data do ato deve usar AAAA-MM-DD")
    if "supersedes" not in act:
        raise ValueError("O ato deve declarar se substitui uma adoção")
    if act["supersedes"] is not None:
        act_reference(act["supersedes"])
    instrument = act.get("instrument")
    if (not isinstance(instrument, dict) or instrument.keys() != {"version", "source", "revision"}
            or not text_field(instrument["version"])):
        raise ValueError("O ato deve identificar versão, fonte e revisão do instrumento")
    source, source_revision = reference(instrument["source"], instrument["revision"])
    raw = ancestor_file(root, source, source_revision, revision)
    content = raw.decode("utf-8")
    if not content.strip():
        raise ValueError("Fonte do instrumento está vazia: " + source)
    method = dict(initial_method(), **instrument, adoption=ADOPTED,
                  source_sha256=digest(raw), act=pointer)
    return method, act, content


def reconcile(root, cut, entry, manifest):
    method = entry.get("method")
    if manifest is None and not (isinstance(method, dict) and "adoption_manifest" in method):
        return dict(status="legacy", method=method,
                    detail="Consultar a entrada legada, o manifesto textual e os atos da campanha.")
    if (manifest is None or manifest.get("schema_version") != "1.0"
            or not text_field(entry.get("campaign_id"))
            or manifest.get("campaign_id") != entry["campaign_id"]
            or not isinstance(method, dict) or not isinstance(manifest.get("method"), dict)):
        raise ValueError("Divergência entre entrada e manifesto de adoção")
    recorded = manifest["method"]
    if recorded != method:
        fields = sorted(k for k in recorded.keys() | method.keys()
                        if k not in recorded or k not in method or recorded[k] != method[k])
        raise ValueError("Entrada e manifesto de adoção divergem em " + ", ".join(fields))
    if recorded == initial_method():
        return dict(status="pending", method=recorded,
                    detail="Adoção do método pendente de ato competente.")
    adopted, _, content = method_from_act(root, cut, entry["campaign_id"], recorded.get("act"))
    if recorded != adopted:
        raise ValueError("Os registros de adoção divergem do ato ou da fonte na revisão indicada")
    return dict(status="adopted", method=adopted, source_text=content)


def read_adoption(root, revision="HEAD"):
    cut = None
    try:
        if git_evidence(root, "rev-parse", "--show-prefix").strip():
            raise ValueError("Informe a raiz Git da campanha")
        cut = git_evidence(root, "rev-parse", "--verify", "--end-of-options",
                           revision + "^{commit}").decode("ascii").strip()
        entry_raw = committed_file(root, cut, ENTRY, optional=True)
        manifest_raw = committed_file(root, cut, MANIFEST, optional=True)
        manifest_path = MANIFEST if manifest_raw is not None else None
        if manifest_path is None and committed_file(root, cut, LEGACY_MANIFEST, optional=True) is not None:
            manifest_path = LEGACY_MANIFEST
        if entry_raw is None and manifest_path is None:
            raise ReconciliationPending("entrada operacional e manifesto ausentes no corte")
        entry = json_object(entry_raw) if entry_raw is not None else {}
        result = reconcile(root, cut, entry, manifest_record(manifest_raw))
        return dict(result, commit=cut, campaign_id=entry.get("campaign_id"), manifest=manifest_path)
    except ReconciliationPending as exc:
        return dict(status="reconciliation_pending", commit=cut, detail=str(exc))
    except ValueError as exc:
        return dict(status="divergence", commit=cut, detail=str(exc))


def prepare_adoption(root, cut, campaign_id, action):
    entry_raw = committed_file(root, cut, ENTRY)
    manifest_raw = committed_file(root, cut, MANIFEST, optional=True)
    if action.get("expected_sha256") != digest(entry_raw):
        raise ValueError("Conflito na revisão da entrada operacional")
    manifest_sha = digest(manifest_raw) if manifest_raw is not None else None
    if "expected_manifest_sha256" not in action or action["expected_manifest_sha256"] != manifest_sha:
        raise ValueError("Conflito na revisão do manifesto de adoção")

    entry = json_object(entry_raw)
    if entry.get("campaign_id") != campaign_id:
        raise ValueError("Campanha incorreta na entrada operacional")
    current = reconcile(root, cut, entry, manifest_record(manifest_raw))
    method, act, _ = method_from_act(root, cut, campaign_id, action.get("act"))
    prior = current["method"]["act"] if current["status"] == "adopted" else None
    if act["supersedes"] != prior:
        raise ValueError("O ato não autoriza a substituição da adoção atualmente vigente")
    entry["method"] = method
    return {ENTRY: dumps(entry), MANIFEST: with_manifest_record(manifest_raw, campaign_id, method)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", required=True, type=Path)
    parser.add_argument("--commit", default="HEAD")
    args = parser.parse_args()
    result = read_adoption(args.repo.resolve(), args.commit)
    sys.stdout.buffer.write(dumps(result))
    return 0 if result["status"] == "adopted" else 2


if __name__ == "__main__":
    raise SystemExit(main())
