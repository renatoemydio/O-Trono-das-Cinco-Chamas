"""MT11: projeção persistente do Histórico; não é autoridade de identidades."""
import hashlib
import json
import re
from pathlib import Path
from .contratos import ROOT
from .validacao import require
from .fontes import git_bytes

def digest(raw):
    return hashlib.sha256(raw).hexdigest()

def location(session):
    require(isinstance(session,str) and re.fullmatch(r"SES-[0-9]{6}",session),"Sessão inválida")
    return f"historico/{session}/cp3/controle-lotes.json"

def recover(request, *, root=ROOT, proof_verifier=None):
    root = Path(root).resolve()
    session = request["session"]
    path = location(session)
    target = root/path
    require(target.resolve()==target,"Caminho indireto")
    require(callable(proof_verifier),"Verificador independente de provas indisponível")
    if target.exists():
        raw = target.read_bytes()
        require(raw==git_bytes(root,"show","HEAD:"+path),"Controle não corresponde a HEAD")
        state = json.loads(raw)
        require(state["session"]==session and state["version"]==1,"Controle divergente")
    else:
        raw = None
        state = dict(version=1,session=session,lots=[])
    covered, keys, effects, candidates = set(),set(),set(),{}
    for n,lot in enumerate(state["lots"],1):
        require(lot["number"]==n and lot["state"]=="approved","Sequência anterior não aprovada")
        require(lot["dependencies"]==list(range(1,n)),"Dependências divergentes")
        require(proof_verifier(request,lot) is True,"Documento, recibo, identidade ou aceite não comprovado")
        positions = lot["covered"]
        if lot["kind"]=="analysis":
            require(not covered.intersection(positions),"Cobertura acumulada duplicada")
            covered.update(positions)
        require(not keys.intersection(lot["occurrence_keys"]) and not effects.intersection(lot["effect_keys"]),"Chaves históricas duplicadas")
        keys.update(lot["occurrence_keys"])
        effects.update(lot["effect_keys"])
        for row in lot["candidates"]:
            candidates[row["key"]]=row
    require(request["lot"]["number"]==len(state["lots"])+1,"Lote fora da sequência")
    require(proof_verifier(request,None) is True,"CP2 ou autorização não comprovados")
    return dict(verified=True,session=session,occurrence_keys=sorted(keys),effect_keys=sorted(effects),candidates=candidates,covered=sorted(covered),state=state,expected_sha256=digest(raw) if raw is not None else None)

def history_adapter(*,root=ROOT,proof_verifier=None):
    return lambda request: recover(request,root=root,proof_verifier=proof_verifier)

def approval_adapter(*,root=ROOT,proof_verifier=None):
    def verify(request,previous):
        result=recover(request,root=root,proof_verifier=proof_verifier)
        lots=result["state"]["lots"]
        return tuple(previous)==tuple(l["number"] for l in lots) and (not lots or request["lot"]["previous_approval"]==lots[-1]["approval_reference"])
    return verify

def prepare_control_action(request, recovered, coverage, validated, *, receipt_reference):
    require(recovered.get("verified") is True and recovered["session"]==request["session"],"Histórico não verificado")
    require(isinstance(receipt_reference,str) and receipt_reference.strip(),"Referência de recibo ausente")
    n=request["lot"]["number"]
    state=recovered["state"]
    require(n==len(state["lots"])+1,"Sequência divergente")
    entry=dict(number=n,kind=request["lot"]["kind"],state="pending_approval",dependencies=list(range(1,n)),
               document=f"historico/{request['session']}/cp3/LOTE-{n:02d}.md",
               receipt_reference=receipt_reference,approval_reference=None,
               covered=coverage["covered"],context=coverage["context"],
               occurrence_keys=validated["occurrence_keys"],effect_keys=validated["effect_keys"],candidates=request["candidates"])
    updated=dict(state,lots=state["lots"]+[entry])
    return dict(kind="document",path=location(request["session"]),expected_sha256=recovered["expected_sha256"],content=json.dumps(updated,ensure_ascii=False,indent=2)+"\n")

def prepare_approval_action(session, state, expected_sha256, reference, *, proof_verifier=None):
    require(state["session"]==session and state["lots"],"Controle inválido")
    last=state["lots"][-1]
    require(last["state"]=="pending_approval" and isinstance(reference,str) and reference.strip(),"Aceite inválido")
    require(callable(proof_verifier) and proof_verifier(session,last,reference) is True,"Aceite humano não comprovado")
    updated=dict(state,lots=state["lots"][:-1]+[dict(last,state="approved",approval_reference=reference)])
    return dict(kind="document",path=location(session),expected_sha256=expected_sha256,content=json.dumps(updated,ensure_ascii=False,indent=2)+"\n")
