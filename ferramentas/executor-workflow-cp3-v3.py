"""Entrada oficial V3. Operacoes reais somente apos adocao expressa
e acionamento autenticado do workflow. Nao usa credenciais fora do runner."""
import json
import os
import subprocess
import sys
from pathlib import Path
from cp3.contratos import ROOT
from cp3.validacao import require, git, REPOSITORY
from cp3.orquestrador import prepare
from cp3_v3.provas import Proofs, OWNER, VERSION, session_allowed, sha, plan_path, validate_adoption
from cp3_v3.consolidacao import validate_prepared, verify_review_ref, verify_workflow, validate_final_approval

def shell(*args):
    subprocess.check_call(args,cwd=ROOT)

def api(path):
    return json.loads(subprocess.check_output(["gh","api",path],cwd=ROOT))

def remote(ref="refs/heads/main"):
    rows=git("ls-remote","origin",ref,root=ROOT).split()
    require(len(rows)==2 and rows[1]==ref and sha(rows[0],40),"Ref remota ausente ou divergente")
    return rows[0]

def runtime():
    require(os.environ.get("GITHUB_REPOSITORY")==REPOSITORY and os.environ.get("GITHUB_REF")=="refs/heads/main" and
            os.environ.get("GITHUB_ACTOR")==OWNER and os.environ.get("GITHUB_EVENT_NAME")=="workflow_dispatch",
            "Acionamento oficial nao autorizado")
    head=os.environ["CP3_HEAD"];require(sha(head,40) and head==os.environ["GITHUB_SHA"]==git("rev-parse","HEAD",root=ROOT)==remote(),"Revisao remota divergiu; conciliar")
    validate_adoption(ROOT,head)
    return head

def prepare_main():
    base=runtime()
    request_path=os.environ["CP3_REQUEST"]
    # Validacao de caminho ocorre antes de abrir o arquivo.
    import re
    require(re.fullmatch(r"historico/SES-[0-9]{6}/pedidos-cp3/[A-Za-z0-9_-]+\.json",request_path),"Caminho invalido")
    req=json.loads((ROOT/request_path).read_bytes());session_allowed(req["session"])
    proof=Proofs(ROOT,actor=os.environ["GITHUB_ACTOR"],event=os.environ["GITHUB_EVENT_NAME"])
    result=prepare(ROOT/request_path,Path(os.environ["RUNNER_TEMP"])/"cp3-v3",
                   root=ROOT,authorization_verifier=proof.authorize,proof_verifier=proof.verify,plan_verifier=proof.plan)
    require(remote()==base,"Main avancou durante preparacao")
    print(json.dumps(result,ensure_ascii=False))

def publish_prepared():
    base=runtime()
    p=Path(os.environ["RUNNER_TEMP"])/"cp3-v3";res=json.loads((p/"resultado.json").read_bytes())
    from cp3_v3.provas import digest
    require(res.get("status")=="prepared" and res.get("remote_applied") is False and
            res["base"]==base and sha(res["final"],40) and res["bundle_sha256"]==digest((p/"cp3.bundle").read_bytes()),"Artefato divergente")
    session_allowed(res["session"])
    n=res["lot"];require(type(n) is int and 1<=n<=99,"Lote invalido")
    rid=int(os.environ["GITHUB_RUN_ID"]);attempt=int(os.environ["GITHUB_RUN_ATTEMPT"])
    ref=f"refs/heads/cp3-v3-preparado/{res['session']}-L{n:02d}-{rid}-{attempt}"
    require(not git("ls-remote","origin",ref,root=ROOT) and remote()==base,"Ref ocupada/main alterada; conciliar")
    shell("git","bundle","verify",str(p/"cp3.bundle"));shell("git","fetch",str(p/"cp3.bundle"),"HEAD")
    require(git("rev-parse","FETCH_HEAD",root=ROOT)==res["final"] and git("rev-parse",res["final"]+"^",root=ROOT)==base,"Bundle/base divergente")
    shell("git","push","origin",res["final"]+":"+ref)
    require(remote(ref)==res["final"] and remote()==base,"Readback divergente; conciliar")
    print(json.dumps(dict(ref=ref,final=res["final"],main_unchanged=True)))

def consolidate_main():
    base=runtime();rid=int(os.environ["CP3_PREPARATION_RUN"]);attempt=int(os.environ["CP3_PREPARATION_ATTEMPT"])
    candidate=os.environ["CP3_CANDIDATE"];review_commit=os.environ["CP3_REVIEW_COMMIT"]
    require(sha(candidate,40) and sha(review_commit,40),"Commit invalido")
    run=api(f"repos/{REPOSITORY}/actions/runs/{rid}");verify_workflow(run,run_id=rid,attempt=attempt,base=base)
    p=Path(os.environ["RUNNER_TEMP"])/"cp3-v3-artifact"
    require(not p.exists(),"Destino existente")
    shell("gh","run","download",str(rid),"--repo",REPOSITORY,"--name","pacote-cp3-v3","--dir",str(p))
    req=json.loads((p/"pedido-original.json").read_bytes());session=req["session"];session_allowed(session)
    n=req["lot"]["number"];require(type(n) is int and 1<=n<=99,"Lote invalido")
    pref=f"refs/heads/cp3-v3-preparado/{session}-L{n:02d}-{rid}-{attempt}"
    rref=f"refs/heads/cp3-v3-revisao/{session}-L{n:02d}-{rid}-{attempt}"
    require(remote(pref)==candidate and remote(rref)==review_commit and remote()==base,"Refs ou base divergentes")
    shell("git","fetch","origin",pref,rref)
    review_raw=verify_review_ref(ROOT,base=base,review_commit=review_commit,session=session,number=n)
    shell("git","checkout","--detach",candidate)
    changes,technical=validate_prepared(ROOT,p,base=base,candidate=candidate,request_path=os.environ["CP3_REQUEST"],
                       review_raw=review_raw,workflow_run=run,run_id=rid,attempt=attempt)
    for path,raw in changes.items():
        target=(ROOT/path).resolve();require(target.is_relative_to(ROOT),"Destino invalido")
        target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(raw)
    shell("git","add","--",*changes)
    require(set(git("diff","--cached","--name-only",root=ROOT).splitlines())==set(changes),"Seal diff divergente")
    shell("git","-c","user.name=CP3 V3 verificador tecnico","-c","user.email=cp3-v3@invalid","commit","-m",f"CP3 V3 {session} selo tecnico lote {n}")
    seal=git("rev-parse","HEAD",root=ROOT)
    require(git("rev-parse","HEAD^",root=ROOT)==candidate,"Pai do selo divergente")
    # Reabrir a verificacao por recibo oficial e prova tecnica persistida.
    state=json.loads((ROOT/f"historico/{session}/cp3/controle-lotes.json").read_bytes());lot=state["lots"][-1]
    proof=Proofs(ROOT,actor=os.environ["GITHUB_ACTOR"],event=os.environ["GITHUB_EVENT_NAME"])
    require(proof.verify(req,lot),"Selo tecnico invalido")
    shell("python3","ferramentas/validar-registro-ids.py","--repo",str(ROOT))
    require(remote()==base and remote(pref)==candidate and remote(rref)==review_commit,"Concorrencia detectada")
    # Publicacao atomica de ambos commits: candidato + selo, sem force.
    shell("git","push","origin","HEAD:refs/heads/main")
    require(remote()==seal,"Retorno incerto; conciliar pelo recibo, jamais repetir")
    print(json.dumps(dict(status="technical_verified",base=base,candidate=candidate,final=seal,receipt=technical["receipt_reference"],effects=False,player_final_approval=False)))

def final_gate():
    head=runtime()
    import re
    path=os.environ["CP3_REQUEST"]
    require(re.fullmatch(r"historico/SES-[0-9]{6}/pedidos-cp3/[A-Za-z0-9_-]+\.json",path),"Pedido final invalido")
    req=json.loads((ROOT/path).read_bytes());session=req["session"];session_allowed(session)
    state=json.loads((ROOT/f"historico/{session}/cp3/controle-lotes.json").read_bytes())
    ref=state["lots"][-1]["approval_reference"]
    row=json.loads((ROOT/ref).read_bytes())
    require(row["request_path"]==path and row["lot"]==req["lot"]["number"],"Pedido nao corresponde ao ultimo lote")
    result=validate_final_approval(ROOT,req,f"historico/{session}/cp3/aceites/aceite-final-v3.json",revision=head)
    require(result is True and remote()==head,"Gate final nao comprovado")
    print(json.dumps(dict(status="final_player_approval_verified",session=session,head=head,effects=False,cp4_permitted=True)))

if __name__=="__main__":
    command=sys.argv[1] if len(sys.argv)==2 else ""
    require(command in ("prepare","publish","consolidate","final-gate"),"Comando desconhecido")
    {"prepare":prepare_main,"publish":publish_prepared,"consolidate":consolidate_main,"final-gate":final_gate}[command]()
