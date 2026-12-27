"""Localiza o vínculo de ficha de um personagem em um corte Git da campanha."""
import argparse
import sys
from pathlib import Path

if __name__ == "__main__":
    sys.dont_write_bytecode = True

from adocao_metodo import ENTRY, committed_file, json_object, text_field
from operar_registro import ReconciliationPending, git_evidence
from registro_ids import dumps

TEXT_FIELDS = ("character_id", "technical_id", "url", "adapter", "scope")
FIELDS = set(TEXT_FIELDS) | {"verified"}


def validate_bindings(bindings):
    if not isinstance(bindings, list):
        raise ValueError("owners.fichas deve ser uma lista de vínculos")
    pairs = set()
    for index, binding in enumerate(bindings, 1):
        if not isinstance(binding, dict) or binding.keys() != FIELDS:
            raise ValueError(f"Vínculo {index} em owners.fichas deve conter apenas "
                             + ", ".join((*TEXT_FIELDS, "verified")))
        for field in TEXT_FIELDS:
            if not text_field(binding[field]):
                raise ValueError(f"Campo {field} inválido no vínculo {index} em owners.fichas")
        if not isinstance(binding["verified"], bool):
            raise ValueError(f"Campo verified deve ser booleano no vínculo {index} em owners.fichas")
        pair = binding["character_id"], binding["technical_id"]
        if pair in pairs:
            raise ValueError(f"Par character_id e technical_id duplicado em owners.fichas: {pair}")
        pairs.add(pair)


def legacy_reference(value):
    if not isinstance(value, dict):
        raise ValueError("owners.ficha deve ser um objeto")
    for field in TEXT_FIELDS:
        if value.get(field) is not None and not isinstance(value[field], str):
            raise ValueError(f"Campo {field} inválido em owners.ficha")
    if "verified" in value and not isinstance(value["verified"], bool):
        raise ValueError("Campo verified deve ser booleano em owners.ficha")
    return {field: value[field] for field in (*TEXT_FIELDS, "verified") if field in value}


def resolve_binding(entry, *, character_id=None, technical_id=None):
    """Resolve somente o vínculo documental, sem consultar ou operar o serviço."""
    if character_id is not None and not text_field(character_id):
        return dict(status="invalid_query", required_query="identify_character",
                    detail="Informe o identificador estável do personagem.")
    if technical_id is not None and not text_field(technical_id):
        return dict(status="invalid_query", required_query="identify_technical_id",
                    detail="Informe o identificador técnico exato da ficha.")

    owners = entry.get("owners", {})
    if not isinstance(owners, dict):
        raise ValueError("owners deve ser um objeto na entrada operacional")
    if "ficha" in owners and "fichas" in owners:
        raise ValueError("owners.ficha e owners.fichas coexistem na entrada operacional")
    missing = dict(status="missing", required_query="find_binding",
                   detail="Recupere o vínculo solicitado nos registros da campanha e confirme "
                          "o identificador técnico no serviço adotado.")
    if "ficha" in owners:
        binding = legacy_reference(owners["ficha"])
        if not any(binding.get(field) for field in ("url", "technical_id", "adapter")):
            return missing
        if (character_id is not None and binding.get("character_id") not in (None, character_id)
                or technical_id is not None and binding.get("technical_id") not in (None, technical_id)):
            return missing
        return dict(status="legacy", required_query="confirm_legacy_binding", binding=binding,
                    detail="Confirme o personagem, o identificador técnico e o escopo da ficha "
                           "legada em Vinculação e Fontes e no serviço.")

    bindings = owners.get("fichas", [])
    validate_bindings(bindings)
    if character_id is None:
        return dict(status="character_required", required_query="identify_character",
                    detail="Recupere o identificador estável do personagem na Configuração ou na sessão.")
    matches = [binding for binding in bindings if binding["character_id"] == character_id
               and (technical_id is None or binding["technical_id"] == technical_id)]
    if not matches:
        return missing
    if len(matches) > 1:
        return dict(status="ambiguous", required_query="identify_technical_id",
                    candidate_technical_ids=sorted(binding["technical_id"] for binding in matches),
                    detail="Confirme o identificador técnico adotado para esse personagem no escopo da sessão.")
    binding = matches[0]
    if not binding["verified"]:
        return dict(status="verification_pending", required_query="verify_binding", binding=binding,
                    detail="Confirme a identidade e o escopo no serviço pelo adaptador registrado.")
    return dict(status="resolved", binding=binding)


def read_binding(root, revision="HEAD", *, character_id=None, technical_id=None):
    result = dict(commit=None, entry=ENTRY,
                  query=dict(character_id=character_id, technical_id=technical_id))
    try:
        if git_evidence(root, "rev-parse", "--show-prefix").strip():
            raise ValueError("Informe a raiz Git da campanha")
        cut = git_evidence(root, "rev-parse", "--verify", "--end-of-options",
                           revision + "^{commit}").decode("ascii").strip()
        result["commit"] = cut
        raw = committed_file(root, cut, ENTRY, optional=True)
        if raw is None:
            raise ReconciliationPending(f"Recupere {ENTRY} no corte {cut}")
        entry = json_object(raw)
        if not text_field(entry.get("campaign_id")):
            raise ValueError("Identidade da campanha ausente na entrada operacional")
        result["campaign_id"] = entry["campaign_id"]
        result.update(resolve_binding(entry, character_id=character_id, technical_id=technical_id))
    except ReconciliationPending as exc:
        result.update(status="reconciliation_pending", required_query="recover_entry", detail=str(exc))
    except ValueError as exc:
        result.update(status="divergence", required_query="reconcile_entry", detail=str(exc))
    return result


def read_resume_binding(root, revision, opening_revision, *, character_id=None, technical_id=None):
    """Compara o vínculo da abertura com o mesmo par no corte de retomada."""
    query = dict(character_id=character_id, technical_id=technical_id)
    opening = read_binding(root, opening_revision, **query)
    opening_commit = opening["commit"]
    if opening["status"] != "resolved":
        return dict(opening, opening_commit=opening_commit)
    if technical_id is None:
        opening.pop("binding")
        return dict(opening, opening_commit=opening_commit, status="invalid_query",
                    required_query="identify_technical_id",
                    detail="Recupere na sessão o identificador técnico vinculado na abertura.")

    current = dict(read_binding(root, revision, **query), opening_commit=opening_commit)
    if current["status"] != "resolved":
        return current
    try:
        git_evidence(root, "merge-base", "--is-ancestor", opening_commit, current["commit"])
    except ReconciliationPending:
        detail = "Confirme a relação entre o commit de abertura e o corte de retomada."
    else:
        if current["campaign_id"] == opening["campaign_id"] and current["binding"] == opening["binding"]:
            return current
        detail = "Concilie a identidade, o serviço, o adaptador e o escopo com o vínculo da abertura."
    current.pop("binding")
    return dict(current, status="reconciliation_pending", required_query="reconcile_binding", detail=detail)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", required=True, type=Path)
    parser.add_argument("--commit", default="HEAD")
    parser.add_argument("--commit-abertura", help="Comparar com o par registrado na abertura da sessão")
    parser.add_argument("--personagem-id")
    parser.add_argument("--ficha-id")
    args = parser.parse_args()
    query = dict(character_id=args.personagem_id, technical_id=args.ficha_id)
    root = args.repo.resolve()
    if args.commit_abertura is None:
        result = read_binding(root, args.commit, **query)
    else:
        result = read_resume_binding(root, args.commit, args.commit_abertura, **query)
    sys.stdout.buffer.write(dumps(result))
    return 0 if result["status"] == "resolved" else 2


if __name__ == "__main__":
    raise SystemExit(main())
