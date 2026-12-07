#!/usr/bin/env python3
"""Concilia referências de revisões da ficha e efeitos já comprovados em leitura."""

import argparse
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

from operar_ficha import metadata


def same_sheet(record, binding):
    return (record.get("ficha_id") == binding["technical_id"]
            and record.get("scope") == binding["scope"])


def effect_transition(effect):
    before = effect.get("base_revision")
    after = effect.get("revision")
    hashes = effect.get("base_hash"), effect.get("state_hash")
    if (type(before) is not int or type(after) is not int or not 0 <= before < after
            or not all(isinstance(h, str) and re.fullmatch(r"[a-f0-9]{64}", h) for h in hashes)):
        raise ValueError("Efeito sem revisões e hashes de origem e destino válidos.")
    return (before, hashes[0]), (after, hashes[1])


def reconcile_interval(binding, base, current, effects, *, session_id, log_id=None):
    """Confere a continuidade; a prova, a autoridade e o corte vêm das fontes adotadas."""
    base, current = metadata(base), metadata(current)
    if not isinstance(session_id, str) or not session_id.strip():
        raise ValueError("Identifique a sessão antes de conferir o intervalo.")
    if log_id is not None and (not isinstance(log_id, str) or not log_id.strip()):
        raise ValueError("Use o identificador estável do log vinculado à sessão.")
    if not isinstance(effects, list) or any(not isinstance(effect, dict) for effect in effects):
        raise ValueError("Reúna as alterações comprovadas em uma lista.")
    if not same_sheet(base, binding) or not same_sheet(current, binding):
        raise ValueError("A base e a leitura atual devem pertencer à ficha e ao escopo vinculados.")
    if base["revision"] > current["revision"]:
        raise ValueError("A revisão atual é anterior à base consolidada.")

    first = (base["revision"], base["state_hash"])
    target = (current["revision"], current["state_hash"])
    transitions = defaultdict(set)
    by_effect = defaultdict(set)
    for effect in effects:
        if not same_sheet(effect, binding):
            continue
        effect_log = effect.get("log_id")
        effect_session = effect.get("session_id")
        has_log_reference = effect_log is not None or effect_session is not None
        if has_log_reference and (log_id is None or effect_log != log_id or effect_session != session_id):
            continue
        before, after = effect_transition(effect)
        if after[0] <= first[0] or before[0] >= target[0]:
            continue
        effect_id, proof = effect.get("effect_id"), effect.get("proof")
        if not all(isinstance(value, str) and value.strip() for value in (effect_id, proof)):
            raise ValueError("Identidade causal ou referência de prova ausente.")
        transitions[before[0]].add((effect_id, before, after))
        by_effect[effect_id].add((before, after))

    verified, used = first, []
    while verified[0] < target[0]:
        choices = transitions[verified[0]]
        if len(choices) != 1:
            break
        effect_id, before, after = next(iter(choices))
        if (before != verified or len(by_effect[effect_id]) != 1 or after[0] > target[0]
                or (after[0] == target[0] and after != target)):
            break
        verified = after
        used.append(effect_id)

    result = dict(status="reconciled" if verified == target else "reconciliation_pending",
                  verified_revision=verified[0], verified_hash=verified[1], effect_ids=used)
    if verified != target:
        result["required_query"] = "reconcile_interval"
        result["detail"] = "Confira as provas entre a última revisão comprovada e a leitura atual."
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("evidencias", type=Path, help="JSON temporário de referências conferidas")
    args = parser.parse_args()
    try:
        evidence = json.loads(args.evidencias.read_bytes())
        result = reconcile_interval(**evidence)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        result = dict(status="reconciliation_pending", required_query="recover_evidence", detail=str(exc))
    print(json.dumps(result, ensure_ascii=False))
    return 0 if result["status"] == "reconciled" else 2


if __name__ == "__main__":
    sys.exit(main())
