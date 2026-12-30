"""Consolidacao tecnica V3: nenhuma alteracao remota nesta biblioteca.
Verifica artefato de workflow oficial, candidato, recibo, revisao independente
e o estado resultante. Em caso de retorno incerto, conciliar, nunca reemitir.
"""
import json
import hashlib
import re
from pathlib import Path
from cp3.validacao import require, git, CAMPAIGN
from cp3.fontes import git_bytes
from cp3.recibos import verify_package_receipt, verify_control_receipt
from cp3.controle import location
from cp3.indice import validate_index
from operar_registro import semantic_request
from .provas import (VERSION, OWNER, COORDINATOR, Proofs, plan_path, review_path, technical_path,
                     validate_plan, validate_review, verify_material, digest, sha, read_act, session_allowed, scope_rows, validate_adoption)

WORKFLOW = ".github/workflows/cp3-v3-preparacao.yml"

def verify_workflow(run, *, run_id, attempt, base):
    require(type(run_id) is int and run_id>0 and type(attempt) is int and attempt>0, "Execucao invalida")
    require(run.get("id")==run_id and run.get("run_attempt")==attempt and run.get("status")=="completed" and
            run.get("conclusion")=="success" and run.get("event")=="workflow_dispatch" and
            run.get("head_sha")==base and run.get("head_branch")=="main" and run.get("path")==WORKFLOW and
            run.get("actor",{}).get("login")==OWNER and run.get("repository",{}).get("full_name")=="renatoemydio/O-Trono-das-Cinco-Chamas",
            "Workflow oficial de preparacao nao comprovado")
    return True

def verify_review_ref(root, *, base, review_commit, session, number):
    require(sha(review_commit,40) and git("rev-parse",review_commit+"^",root=root)==base,"Pai da revisao divergente")
    path=review_path(session,number)
    require(git("diff","--name-status",base,review_commit,root=root)=="A\t"+path, "Revisao deve ser um unico arquivo novo")
    raw=git_bytes(root,"show",review_commit+":"+path)
    return raw

def validate_prepared(root, artifact, *, base, candidate, request_path, review_raw,
                      workflow_run, run_id, attempt, synthetic=False):
    root=Path(root).resolve(); artifact=Path(artifact).resolve()
    require(not artifact.is_relative_to(root) and sha(base,40) and sha(candidate,40), "Destino ou SHA invalido")
    require(git("rev-parse","HEAD",root=root)==candidate and git("rev-parse","HEAD^",root=root)==base and
            not git("status","--porcelain",root=root), "Checkout do candidato divergente")
    verify_workflow(workflow_run,run_id=run_id,attempt=attempt,base=base)
    res=json.loads((artifact/"resultado.json").read_bytes())
    req_raw=(artifact/"pedido-original.json").read_bytes(); req=json.loads(req_raw)
    session_allowed(req["session"],synthetic)
    require(re.fullmatch("historico/"+req["session"]+r"/pedidos-cp3/[A-Za-z0-9_-]+\.json",request_path), "Caminho do pedido invalido")
    require(req_raw==git_bytes(root,"show",base+":"+request_path) and req["expected_commit"]==git("rev-parse",base+"^",root=root) and
            git("diff","--name-status",base+"^",base,root=root)=="A\t"+request_path,"Pedido publicado divergente")
    require(res.get("status")=="prepared" and res.get("remote_applied") is False and res.get("base")==base and res.get("final")==candidate and
            res.get("session")==req["session"] and res.get("lot")==req["lot"]["number"] and res.get("request_sha256")==digest(req_raw) and
            res.get("bundle_sha256")==digest((artifact/"cp3.bundle").read_bytes()),"Resultado de preparacao divergente")
    plan=read_act(root,base,plan_path(req["session"]))
    index=validate_index(req,root=root)
    validate_plan(plan,req,count=index["count"],synthetic=synthetic)
    if not synthetic: require(plan["planner_sha256"]==validate_adoption(root,base)["planner_sha256"],"Planejador nao homologado")
    payload=json.loads((artifact/"pedido-transacional.json").read_bytes())
    require(payload.get("expected_commit")==base and payload.get("cause")==req["cause"] and
            payload.get("campaign_id")==CAMPAIGN and payload.get("authorization")==req["authorization"]["reference"] and
            all(x.get("kind") in ("identity-create","document") and (x.get("kind")!="identity-create" or x.get("prefix")=="I") for x in payload["actions"]),
            "Payload fora do escopo documental")
    receipt_path=res["receipt_path"]; receipt_raw=git_bytes(root,"show",candidate+":"+receipt_path); receipt=json.loads(receipt_raw)
    require(receipt["effect_execution"] is False and receipt["request_sha256"]==semantic_request(payload),
            "Recibo incorreto ou efeito aplicado")
    rcrow={"path":receipt_path,"size_bytes":len(receipt_raw),"sha256":digest(receipt_raw),
           "git_blob":hashlib.sha1(b"blob "+str(len(receipt_raw)).encode()+b"\0"+receipt_raw).hexdigest()}
    package=dict(status="prepared",already_recorded=False,receipt_path=receipt_path,files=receipt["files"]+[rcrow])
    verify_package_receipt(package,payload,artifact/"pacote")
    require(set(git("diff","--name-only",base,candidate,root=root).splitlines())=={r["path"] for r in package["files"]},"Diff fora do pacote")
    for row in package["files"]:
        raw=git_bytes(root,"show",candidate+":"+row["path"])
        require(raw==(artifact/"pacote"/row["path"]).read_bytes() and digest(raw)==row["sha256"] and
                git("rev-parse",candidate+":"+row["path"],root=root)==row["git_blob"],"Bytes ou blob divergentes")
    state=json.loads(git_bytes(root,"show",candidate+":"+location(req["session"])))
    lot=state["lots"][-1]
    require(state["session"]==req["session"] and lot["number"]==req["lot"]["number"] and lot["state"]=="pending_approval" and
            lot["approval_reference"] is None and not lot["effect_keys"] and lot["receipt_reference"]==receipt_path,
            "Controle candidato invalido")
    result=verify_control_receipt(root,lot,payload)
    require(result["recorded_commit"]==candidate,"Recibo nao pertence ao candidato")
    review=json.loads(review_raw)
    validate_review(review,req,candidate=candidate,base=base,payload_sha=semantic_request(payload),plan_sha=plan["plan_sha256"],
                    material_verifier=lambda d,q,c: verify_material(root,base,d,q,c))
    technical=dict(kind="cp3-lot-technical-verification",version=VERSION,verified_by=COORDINATOR,campaign_id=CAMPAIGN,
                   session=req["session"],lot=lot["number"],receipt_reference=receipt_path,recorded_commit=candidate,
                   request_path=request_path,request_sha256=digest(req_raw),transaction_payload=payload,
                   transaction_sha256=semantic_request(payload),plan_sha256=plan["plan_sha256"],review_reference=review_path(req["session"],lot["number"]),
                   review_sha256=digest(review_raw),preparation_run=run_id,preparation_attempt=attempt,effect_execution=False,
                   verification=dict(files=len(package["files"]),covered=lot["covered"],candidates=len(lot["candidates"]),
                                     emitted_codes=receipt["emitted_codes"],remote_applied_at_verification=False))
    ref=technical_path(req["session"],lot["number"])
    # "approved" e a compatibilidade estrutural do controle V2: o tipo do ato
    # referenciado e tecnico, nunca cp3-lot-approval ou ato do jogador.
    lot["state"]="approved";lot["approval_reference"]=ref
    changes={location(req["session"]):(json.dumps(state,ensure_ascii=False,indent=2)+"\n").encode("utf-8"),
             ref:(json.dumps(technical,ensure_ascii=False,indent=2)+"\n").encode("utf-8"),
             technical["review_reference"]:review_raw}
    for p in (ref,technical["review_reference"]):
        require(not (root/p).exists(),"Recibo/revisao ja presente: conciliar, nao repetir")
    return changes,technical

def validate_final_approval(root, request, final_reference, *, revision="HEAD", synthetic=False):
    """Gate antes de CP4: todos os recibos tecnicos mais ato final humano."""
    root=Path(root).resolve(); head=git("rev-parse",revision,root=root)
    session=request["session"];session_allowed(session,synthetic)
    require(final_reference==f"historico/{session}/cp3/aceites/aceite-final-v3.json","Referencia final divergente")
    plan=read_act(root,head,plan_path(session));control=git_bytes(root,"show",head+":"+location(session));state=json.loads(control)
    rows=scope_rows(plan,plan["source_count"])
    if not synthetic: require(plan["planner_sha256"]==validate_adoption(root,head)["planner_sha256"],"Planejador nao homologado")
    require(state["session"]==session and len(state["lots"])==len(rows),"Plano nao concluido")
    require(git("rev-parse","HEAD",root=root)==head,"HEAD do aceite final divergente")
    verifier=Proofs(root,actor=OWNER,event="workflow_dispatch",synthetic=synthetic)
    covered=[]; keys=set()
    for n,lot in enumerate(state["lots"],1):
        require(lot["number"]==n and lot["kind"]==rows[n-1][0] and lot["state"]=="approved" and
                lot["dependencies"]==list(range(1,n)) and not lot["effect_keys"] and not keys.intersection(lot["occurrence_keys"]),"Controle final divergente")
        keys.update(lot["occurrence_keys"])
        if lot["kind"]=="analysis": covered.extend(lot["covered"])
        verifier.verify(request,lot)
    require(covered==list(range(1,plan["source_count"]+1)),"Cobertura final incompleta ou duplicada")
    approval=read_act(root,head,final_reference)
    require(approval.get("kind")=="cp3-final-approval" and approval.get("version")==VERSION and approval.get("session")==session and
            approval.get("campaign_id")==CAMPAIGN and approval.get("approved_by")==OWNER and
            approval.get("plan_sha256")==plan["plan_sha256"] and approval.get("control_sha256")==digest(control) and
            sha(approval.get("decision_evidence_sha256")) and approval.get("effects_authorized") is False,
            "Aceite final expresso nao comprovado")
    return True
