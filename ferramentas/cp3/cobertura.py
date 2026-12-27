"""MT07: cobertura e sequência; planos e aceites exigem prova independente."""
from .validacao import require

SESSION8 = tuple(("analysis", i, min(i+14,132)) for i in range(1,133,15)) + (
    ("causal_reconciliation", None, None),
    ("identity_audit", None, None),
    ("consolidation", None, None),
)

def validate_coverage(request, index, *, approval_verifier=None, plan_verifier=None):
    session = request["session"]
    count = index["count"]
    messages = index["messages"]
    require(type(count) is int and count > 0 and len(messages)==count, "Contagem inválida")
    by_position = {m["position"]:m["code"] for m in messages}
    require(set(by_position)==set(range(1,count+1)), "Posições oficiais incompletas")
    if session == "SES-000008":
        require(count == 132, "Contagem da sessão 8 divergente")
        plan = SESSION8
    else:
        require(callable(plan_verifier), "Plano autorizado indisponível")
        plan = plan_verifier(request, index)
        require(isinstance(plan,(tuple,list)) and plan, "Plano inválido")
    expected_positions = []
    for kind, start, end in plan:
        if kind == "analysis":
            require(type(start) is int and type(end) is int and 1 <= start <= end <= count, "Intervalo do plano inválido")
            expected_positions.extend(range(start,end+1))
        else:
            require(kind in ("causal_reconciliation","identity_audit","consolidation") and start is None and end is None, "Etapa do plano inválida")
    require(expected_positions == list(range(1,count+1)), "Plano com lacunas, duplicidades ou desordem")
    lot = request["lot"]
    n = lot["number"]
    require(type(n) is int and 1 <= n <= len(plan), "Número de lote inválido")
    kind,start,end = plan[n-1]
    require((lot["kind"],lot["start"],lot["end"])==(kind,start,end), "Escopo do lote não autorizado")
    require(lot["previous_approval"] is None if n==1 else isinstance(lot["previous_approval"],str) and bool(lot["previous_approval"].strip()), "Referência de aceite anterior inválida")
    seen = set()
    covered = set()
    context = set()
    for row in request["coverage"]:
        pos = row["position"]
        require(type(pos) is int and pos in by_position and row["t"]==by_position[pos], "Posição ou T divergente")
        require(pos not in seen, "Posição duplicada")
        seen.add(pos)
        require(isinstance(row["reason"],str) and row["reason"].strip(), "Justificativa ausente")
        disposition = row["disposition"]
        require(disposition in ("occurrence","no_occurrence","candidate","context_only"), "Classificação inválida")
        if kind=="analysis":
            inside = start <= pos <= end
            require(inside == (disposition!="context_only"), "Contexto confundido com cobertura")
        if disposition=="context_only":
            context.add(pos)
        else:
            covered.add(pos)
    if kind=="analysis":
        require(covered==set(range(start,end+1)), "Cobertura incompleta")
    else:
        require(callable(plan_verifier), "Escopo referencial de revisão exige prova independente")
        scope = plan_verifier(request,index,scope_only=True)
        require(isinstance(scope,(set,list,tuple)) and covered==set(scope), "Escopo referencial divergente")
    require(callable(approval_verifier), "Verificador independente de aceites indisponível")
    require(approval_verifier(request, tuple(range(1,n))) is True, "CP2 ou sequência de aceites não comprovados")
    return {"lot":n,"kind":kind,"covered":sorted(covered),"context":sorted(context),"count":len(covered)}
