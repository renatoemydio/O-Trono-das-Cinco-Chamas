"""Autorizacao de plano, recibos tecnicos e aceite final distintos.
Nao inventa atos humanos nem autentica um chat por seu texto.
A fronteira de confianca semantica e a atestacao registrada pelo coordenador,
com evidencias privadas dos revisores e verificador tecnico independente.
"""
import hashlib
import json
import re
from pathlib import Path
from cp3.validacao import CAMPAIGN, REPOSITORY, require, git
from cp3.fontes import git_bytes
from cp3.recibos import verify_control_receipt
from operar_registro import semantic_request

VERSION = "E05-CP3-V3"
MODEL = "E05-CP3-V3-CANDIDATE"
REF_KINDS = ("causal_reconciliation", "identity_audit", "consolidation")
OWNER = "renatoemydio"
COORDINATOR = "Gepeto"

def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False, separators=(",", ":")).encode("utf-8")

def digest(raw):
    return hashlib.sha256(raw).hexdigest()

def sha(value, length=64):
    return isinstance(value, str) and re.fullmatch("[0-9a-f]{%d}" % length, value) is not None

def opaque(value):
    return isinstance(value, str) and re.fullmatch(r"[A-Za-z0-9_-]{8,100}", value) is not None

def session_allowed(session, synthetic=False):
    require(isinstance(session, str) and re.fullmatch(r"SES-\d{6}", session), "Sessao invalida")
    require(session == "SES-999999" if synthetic else 10 <= int(session[4:]) < 999999,
            "V3 nao pode migrar a sessao 9 nem sessoes anteriores")

def plan_path(session):
    return f"historico/{session}/cp3/aceites/plano-v3.json"

def technical_path(session, number):
    return f"historico/{session}/cp3/aceites/lote-{number:02d}-tecnico-v3.json"

def review_path(session, number):
    return f"historico/{session}/cp3/aceites/lote-{number:02d}-revisao-v3.json"

def read_act(root, revision, path):
    require(sha(revision, 40) or revision == "HEAD", "Revisao invalida")
    return json.loads(git_bytes(root, "show", revision + ":" + path))

def immutable(root, ancestor, head, path):
    a = git_bytes(root, "show", ancestor + ":" + path)
    b = git_bytes(root, "show", head + ":" + path)
    require(a == b, "Ato alterado depois da autorizacao")
    return json.loads(b)

def scope_rows(plan, count):
    require(type(count) is int and count > 0, "Contagem invalida")
    rows = plan.get("plan")
    require(isinstance(rows, list) and 4 <= len(rows) <= 99, "Plano fora do limite tecnico")
    require(rows[-3:] == [[kind, None, None] for kind in REF_KINDS], "Fases referenciais ausentes ou fora de ordem")
    expected = 1
    for row in rows[:-3]:
        require(isinstance(row,list) and len(row)==3, "Linha do plano invalida")
        kind, start, end = row
        require(kind == "analysis" and type(start) is int and type(end) is int and
                start == expected and start <= end <= count and end-start+1 <= 64,
                "Cobertura analitica desordenada, incompleta ou excessiva")
        expected = end+1
    require(expected == count+1, "Cobertura analitica incompleta")
    refs = plan.get("review_positions")
    require(isinstance(refs,dict) and set(refs)=={str(n) for n in range(len(rows)-2,len(rows)+1)}, "Escopo referencial invalido")
    for pos in refs.values():
        require(isinstance(pos,list) and all(type(p) is int and 1 <= p <= count for p in pos) and
                pos==sorted(set(pos)), "Posicoes referenciais invalidas")
    return rows

def validate_plan(plan, request, *, count, synthetic=False):
    session_allowed(request["session"], synthetic)
    require(plan.get("kind")=="cp3-plan-authorization" and plan.get("version")==VERSION and
            plan.get("campaign_id")==request["campaign_id"]==CAMPAIGN and plan.get("session")==request["session"],
            "Ato de plano divergente")
    require(plan.get("approved_by")==OWNER and request["authorization"]["approved_by"]==OWNER and
            plan.get("coordinator")==COORDINATOR and sha(plan.get("decision_evidence_sha256")),
            "Ato humano do plano ausente")
    require(plan.get("scope")=="DOCUMENTARY_ONLY" and plan.get("effects_authorized") is False and
            plan.get("final_player_approval_required") is True and plan.get("material_decisions_reserved") is True,
            "Escopo ou reservas de autoridade invalidos")
    require(request["authorization"]["reference"]==plan_path(request["session"]) and plan["cp2"]==request["cp2"],
            "CP2 ou referencia do plano divergente")
    require(plan.get("source_count")==count and sha(plan.get("planner_sha256")), "Fonte/planejador nao fixados")
    rows=scope_rows(plan,count)
    require(plan.get("plan_sha256")==digest(canonical({"plan":rows,"review_positions":plan["review_positions"],"cp2":plan["cp2"],"source_count":count,"version":VERSION})),
            "Hash do plano divergente")
    lot=request["lot"]; n=lot["number"]
    require(type(n) is int and 1 <= n <= len(rows) and
            [lot["kind"],lot["start"],lot["end"]]==rows[n-1], "Lote fora do plano")
    require(request["cause"]==f"{request['session']}-CP3-LOTE-{n:02d}", "Causa divergente")
    require(lot.get("previous_approval") == (None if n==1 else technical_path(request["session"],n-1)),
            "Predecessor tecnico divergente")
    require(all(row.get("effect_key") is None and row.get("category")!="efeito" for row in request["occurrences"]),
            "V3 nao consolida efeito mecanico; use candidato e gate posterior")
    return rows

ADOPTION="configuracao/operacional/cp3-v3-adocao.json"
EXECUTOR_FILES=("ferramentas/cp3_v3/__init__.py","ferramentas/cp3_v3/provas.py","ferramentas/cp3_v3/consolidacao.py",
                "ferramentas/executor-workflow-cp3-v3.py",".github/workflows/cp3-v3-preparacao.yml",".github/workflows/cp3-v3-consolidacao.yml",".github/workflows/cp3-v3-aceite-final.yml")
def validate_adoption(root,revision):
    row=read_act(root,revision,ADOPTION)
    require(row.get("kind")=="cp3-v3-model-adoption" and row.get("version")==VERSION and row.get("status")=="HOMOLOGADO" and
            row.get("approved_by")==OWNER and row.get("session_minimum")==10 and
            row.get("v2_unchanged") is True and row.get("final_player_approval_required") is True and
            sha(row.get("model_approval_evidence_sha256")) and sha(row.get("planner_sha256")) and
            sha(row.get("planner_commit"),40),"Adocao ou escopo invalido")
    files=row.get("executor_files_sha256")
    require(isinstance(files,dict) and set(files)==set(EXECUTOR_FILES),"Manifesto de executor invalido")
    for path,expected in files.items():
        require(sha(expected) and digest(git_bytes(root,"show",revision+":"+path))==expected,"Executor alterado apos homologacao")
    return row

def cp2_act(root, request, revision):
    c=request["cp2"]; path=c["approval_reference"]
    require(re.fullmatch("historico/"+request["session"]+r"/cp3/aceites/[A-Za-z0-9_-]+\.json",path) is not None, "Referencia CP2 invalida")
    row=read_act(root,revision,path)
    require(row.get("kind")=="cp2-approval" and row.get("approved_by")==OWNER and
            row.get("campaign_id")==CAMPAIGN and row.get("session")==request["session"] and
            all(row.get(k)==c.get(k) for k in ("approved_commit","index_sha256","source_sha256")),
            "Aceite CP2 divergente")
    return row

def review_keys(request):
    return {"P:"+str(r["position"]) for r in request["coverage"] if r["disposition"]!="context_only"} |            {"O:"+r["key"] for r in request["occurrences"]} | {"C:"+r["key"] for r in request["candidates"]}

def validate_review(review, request, *, candidate, base, payload_sha, plan_sha, material_verifier=None):
    require(review.get("kind")=="cp3-lot-technical-review" and review.get("version")==VERSION and
            review.get("campaign_id")==CAMPAIGN and review.get("session")==request["session"] and
            review.get("lot")==request["lot"]["number"], "Identidade da revisao divergente")
    require(review.get("candidate")==candidate and review.get("base")==base and
            review.get("transaction_sha256")==payload_sha and review.get("plan_sha256")==plan_sha and
            all(sha(v,40) for v in (candidate,base)) and sha(payload_sha) and sha(plan_sha), "Revisao nao vinculada ao pacote exato")
    require(review.get("coordinator")==COORDINATOR and review.get("effect_execution") is False and
            review.get("verdict")=="FAVORAVEL" and sha(review.get("coordinator_evidence_sha256")), "Parecer tecnico insuficiente")
    workers=review.get("extraction_refs")
    require(isinstance(workers,list) and workers and all(opaque(v) for v in workers) and len(set(workers))==len(workers),"Extratores nao identificados")
    groups=review.get("groups")
    require(isinstance(groups,list) and groups, "Revisao independente ausente")
    seen=set(); reviewers=set()
    for group in groups:
        rid=group.get("reviewer_ref"); keys=group.get("keys")
        require(opaque(rid) and rid not in workers and rid not in reviewers and group.get("model")=="Instant" and
                group.get("verdict")=="FAVORAVEL" and sha(group.get("evidence_sha256")) and
                isinstance(keys,list) and 1<=len(keys)<=25 and len(set(keys))==len(keys) and
                not seen.intersection(keys),"Grupo de revisao incompleto, duplicado ou nao independente")
        reviewers.add(rid);seen.update(keys)
    require(seen==review_keys(request), "Cobertura de revisao nao corresponde ao pedido")
    pending=review.get("material_decisions")
    require(isinstance(pending,list), "Classificacao de decisoes materiais ausente")
    for decision in pending:
        require(callable(material_verifier) and material_verifier(decision,request,candidate) is True,
                "Decisao material sem ato humano especifico")
    return True

def validate_technical(row, request, lot, *, root, revision, plan, technical_request):
    require(row.get("kind")=="cp3-lot-technical-verification" and row.get("version")==VERSION and
            row.get("verified_by")==COORDINATOR and "approved_by" not in row and
            row.get("campaign_id")==CAMPAIGN and row.get("session")==request["session"] and
            row.get("lot")==lot["number"] and row.get("receipt_reference")==lot["receipt_reference"],
            "Recibo tecnico nao equivale a aceite humano")
    require(row.get("plan_sha256")==plan["plan_sha256"] and row.get("effect_execution") is False and
            row.get("review_reference")==review_path(request["session"],lot["number"]), "Recibo tecnico divergente")
    payload=row["transaction_payload"]; cand=row["recorded_commit"]
    require(sha(cand,40) and sha(row.get("request_sha256")) and sha(row.get("review_sha256")) and
            row.get("transaction_sha256")==semantic_request(payload), "Vinculo transacional invalido")
    require(git("merge-base",cand,revision,root=root)==cand,"Candidato nao ancestral")
    req_raw=git_bytes(root,"show",cand+"^:"+row["request_path"])
    require(digest(req_raw)==row["request_sha256"] and json.loads(req_raw)==technical_request, "Pedido tecnico divergiu")
    require(technical_request["lot"]["number"]==lot["number"] and technical_request["authorization"]==request["authorization"] and
            technical_request["cp2"]==request["cp2"],"Pedido anterior fora do plano")
    validate_plan(plan,technical_request,count=plan["source_count"],synthetic=request["session"]=="SES-999999")
    result=verify_control_receipt(root,lot,payload)
    require(result["recorded_commit"]==cand and result["receipt"]["effect_execution"] is False,"Recibo oficial divergente")
    review_raw=git_bytes(root,"show",revision+":"+row["review_reference"])
    require(digest(review_raw)==row["review_sha256"],"Revisao persistida alterada")
    review=json.loads(review_raw)
    validate_review(review,technical_request,candidate=cand,base=git("rev-parse",cand+"^",root=root),payload_sha=row["transaction_sha256"],plan_sha=plan["plan_sha256"],material_verifier=lambda d,q,c: verify_material(root,revision,d,q,c))
    inventory={x["path"]:x for x in result["receipt"]["files"]}
    require(digest(git_bytes(root,"show",revision+":"+lot["document"]))==inventory[lot["document"]]["sha256"],"Documento historico alterado")
    return True

def verify_material(root, revision, decision, request, candidate):
    ref=decision.get("approval_reference","")
    if not isinstance(ref,str) or re.fullmatch("historico/"+request["session"]+r"/cp3/aceites/material-v3-[A-Za-z0-9_-]+\.json",ref) is None:
        return False
    row=read_act(root,revision,ref)
    return (row.get("kind")=="cp3-material-approval" and row.get("approved_by")==OWNER and
            row.get("version")==VERSION and row.get("session")==request["session"] and row.get("campaign_id")==CAMPAIGN and
            row.get("lot")==request["lot"]["number"] and row.get("candidate")==candidate and
            sha(row.get("decision_sha256")) and row["decision_sha256"]==decision.get("decision_sha256") and
            sha(row.get("decision_evidence_sha256")) and row.get("documentary_only") is True)

class Proofs:
    def __init__(self,root,*,actor,event,synthetic=False):
        self.root=Path(root).resolve(); self.actor=actor; self.event=event; self.synthetic=synthetic
    def plan(self,request,index=None,scope_only=False):
        head=git("rev-parse","HEAD",root=self.root)
        row=immutable(self.root,request["expected_commit"],head,plan_path(request["session"]))
        count=index["count"] if index is not None and "count" in index else row["source_count"]
        rows=validate_plan(row,request,count=count,synthetic=self.synthetic)
        if not self.synthetic: require(row["planner_sha256"]==validate_adoption(self.root,head)["planner_sha256"],"Planejador nao homologado")
        return row["review_positions"][str(request["lot"]["number"])] if scope_only else rows
    def authorize(self,request,head):
        require(self.actor==OWNER and self.event=="workflow_dispatch","Acionamento oficial do proprietario obrigatorio")
        self.plan(request)
        cp2_act(self.root,request,head)
        return True
    def verify(self,request,lot):
        current=git("rev-parse","HEAD",root=self.root)
        cp2_act(self.root,request,current)
        if lot is None:
            self.plan(request); return True
        ref=technical_path(request["session"],lot["number"])
        require(lot["approval_reference"]==ref,"Predecessor tecnico incorreto")
        row=read_act(self.root,current,ref)
        expected_request_path=row.get("request_path","")
        require(isinstance(expected_request_path,str) and re.fullmatch("historico/"+request["session"]+r"/pedidos-cp3/[A-Za-z0-9_-]+\.json",expected_request_path), "Caminho do pedido anterior invalido")
        req=json.loads(git_bytes(self.root,"show",row["recorded_commit"]+"^:"+expected_request_path))
        plan=read_act(self.root,current,plan_path(request["session"]))
        if not self.synthetic: require(plan["planner_sha256"]==validate_adoption(self.root,current)["planner_sha256"],"Planejador nao homologado")
        return validate_technical(row,request,lot,root=self.root,revision=current,plan=plan,technical_request=req)
