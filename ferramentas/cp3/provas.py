"""MT15: provas persistentes, vinculadas a revisões e ao acionamento humano.
Não cria aceites. Exige atos independentes previamente publicados.
"""
import hashlib
import json
import os
import re
from .contratos import ROOT
from .validacao import require, git
from .fontes import git_bytes
from .recibos import verify_control_receipt

def act(reference,session,kind):
    require(isinstance(reference,str) and re.fullmatch(r"historico/"+session+r"/cp3/aceites/[A-Za-z0-9_-]+\.json",reference),"Referência de ato inválida")
    raw=git_bytes(ROOT,"show","HEAD:"+reference)
    row=json.loads(raw)
    require(row["session"]==session and row["kind"]==kind and row["approved_by"]=="renatoemydio","Ato divergente")
    require(row["campaign_id"]=="1f5b0631-cee3-42a1-aa4a-b7fb67453163","Campanha divergente")
    return row

def authorization_verifier(request,head):
    require(os.environ.get("GITHUB_ACTOR")=="renatoemydio" and os.environ.get("GITHUB_EVENT_NAME")=="workflow_dispatch","Acionamento humano não comprovado")
    row=act(request["authorization"]["reference"],request["session"],"cp3-lot-authorization")
    require(request["authorization"]["approved_by"]=="renatoemydio","Autor divergente")
    require(row["lot"]==request["lot"] and row["cause"]==request["cause"] and row["cp2"]==request["cp2"],"Escopo do ato divergente")
    # O ato deve anteceder o pedido; o acionamento humano confirma a revisão integral.
    require(git_bytes(ROOT,"show",request["expected_commit"]+":"+request["authorization"]["reference"])==git_bytes(ROOT,"show",head+":"+request["authorization"]["reference"]),"Ato alterado")
    return True

def proof_verifier(request,lot):
    cp2=request["cp2"]
    row=act(cp2["approval_reference"],request["session"],"cp2-approval")
    require(row["approved_commit"]==cp2["approved_commit"] and row["index_sha256"]==cp2["index_sha256"] and row["source_sha256"]==cp2["source_sha256"],"Aceite CP2 divergente")
    if lot is None:
        return True
    approval=act(lot["approval_reference"],request["session"],"cp3-lot-approval")
    require(approval["lot"]==lot["number"] and approval["receipt_reference"]==lot["receipt_reference"],"Aceite do lote divergente")
    payload=approval["transaction_payload"]
    result=verify_control_receipt(ROOT,lot,payload)
    require(result["recorded_commit"]==approval["recorded_commit"],"Revisão do lote divergente")
    raw=git_bytes(ROOT,"show","HEAD:"+lot["document"])
    inventory={x["path"]:x for x in result["receipt"]["files"]}
    require(hashlib.sha256(raw).hexdigest()==inventory[lot["document"]]["sha256"],"Documento histórico alterado")
    return True

def plan_verifier(request,index,scope_only=False):
    row=act(request["authorization"]["reference"],request["session"],"cp3-lot-authorization")
    if scope_only:
        return row["review_positions"]
    return row["plan"]
