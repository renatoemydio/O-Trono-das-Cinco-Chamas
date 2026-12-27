"""MT08: validação estrutural; não interpreta nem aplica efeitos."""
import re
from .validacao import require

CATEGORIES = frozenset(("fato","percepcao","relato","intencao","hipotese","decisao","compromisso","efeito"))
def nonempty(value):
    return isinstance(value,str) and bool(value.strip())
def key(value):
    return nonempty(value) and value == value.strip()
def validate_occurrences(request, index, coverage, *, history_verifier=None):
    """Histórico independente deve fornecer chaves, efeitos e candidatos prévios.
    Sem adaptador confiável, falhar fechado, inclusive no primeiro lote.
    """
    require(callable(history_verifier), "Verificador independente do histórico indisponível")
    previous = history_verifier(request)
    require(isinstance(previous,dict) and previous.get("verified") is True and previous.get("session")==request["session"], "Histórico não comprovado")
    old_keys = set(previous["occurrence_keys"])
    old_effects = set(previous["effect_keys"])
    old_candidates = previous["candidates"]
    require(isinstance(old_candidates,dict), "Candidatos anteriores inválidos")
    official = {m["code"]:m["position"] for m in index["messages"]}
    allowed = set(coverage["covered"]) | set(coverage["context"])
    covered = set(coverage["covered"])
    keys, effects, candidate_keys = set(),set(),set()
    fingerprints = set()
    occurrence_positions, candidate_positions = set(),set()
    def evidence(row, prior=()):
        refs = row["evidence"]
        require(isinstance(refs,list) and refs and all(isinstance(t,str) and t in official for t in refs), "Evidência T inválida")
        require(len(set(refs))==len(refs), "Evidência duplicada")
        require(all(official[t] in allowed or t in prior for t in refs), "Evidência fora do escopo")
        return {official[t] for t in refs}
    for row in request["occurrences"]:
        k = row["key"]
        require(key(k) and k not in keys and k not in old_keys, "Chave de ocorrência duplicada ou inválida")
        keys.add(k)
        require(row["category"] in CATEGORIES, "Categoria inválida")
        require(all(nonempty(row[field]) for field in ("title","epistemic_state","agent","description","cause","destination")), "Campo obrigatório ausente")
        require(all(row[field] is None or nonempty(row[field]) for field in ("time","location")), "Tempo/local inválido")
        positions = evidence(row)
        require(bool(positions & covered), "Ocorrência sem prova no escopo analisado")
        occurrence_positions.update(positions & covered)
        fingerprint = (row["category"],row["agent"].strip().casefold(),row["description"].strip().casefold(),tuple(sorted(row["evidence"])))
        require(fingerprint not in fingerprints, "Ocorrência repetida no pedido")
        fingerprints.add(fingerprint)
        effect = row["effect_key"]
        if row["category"] == "efeito":
            require(key(effect) and effect not in effects and effect not in old_effects, "Chave de efeito ausente ou duplicada")
            effects.add(effect)
        else:
            require(effect is None, "Categoria não efetiva não pode lançar chave de efeito")
    for row in request["candidates"]:
        k = row["key"]
        require(key(k) and k not in candidate_keys, "Candidato duplicado ou inválido")
        candidate_keys.add(k)
        status = row["status"]
        require(status in ("open","resolved","rejected") and nonempty(row["description"]), "Candidato inválido")
        prior = old_candidates.get(k)
        if prior is not None:
            require(prior["status"]=="open", "Candidato encerrado não pode ser reaberto")
            require(set(prior["evidence"]).issubset(row["evidence"]), "Provas anteriores descartadas")
        positions = evidence(row, prior["evidence"] if prior else ())
        if prior is None or status!="open":
            require(bool(positions & covered), "Candidato novo ou encerrado sem prova no escopo")
        candidate_positions.update(positions & covered)
        require(row["resolution"] is None if status=="open" else nonempty(row["resolution"]), "Resolução incompatível com estado")
    require(all(k in candidate_keys for k,v in old_candidates.items() if v["status"]=="open"), "Candidato aberto anterior omitido")
    for row in request["coverage"]:
        pos = row["position"]
        disposition = row["disposition"]
        if disposition=="occurrence":
            require(pos in occurrence_positions, "Cobertura sem ocorrência correspondente")
        elif disposition=="candidate":
            require(pos in candidate_positions, "Cobertura sem candidato correspondente")
        elif disposition=="no_occurrence":
            require(pos not in occurrence_positions and pos not in candidate_positions, "Cobertura contraditória")
    return {"occurrence_keys":sorted(keys),"effect_keys":sorted(effects),"candidate_keys":sorted(candidate_keys),"execution_enabled":False}
