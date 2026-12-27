"""MT14: entrada restrita do workflow; falha fechada sem provas concretas."""
import json
import os
import re
import subprocess
from pathlib import Path
from cp3.contratos import ROOT
from cp3.validacao import require, git
from cp3.orquestrador import prepare

def prepare_trial(path,output,root):
    require(os.environ.get("GITHUB_EVENT_NAME")=="workflow_dispatch" and os.environ.get("GITHUB_ACTOR")=="renatoemydio","Ensaio não autorizado")
    require(os.environ.get("CP3_MODE")=="ensaio" and "SES-999999" in str(path),"Escopo sintético obrigatório")
    request=json.loads(Path(path).read_bytes())
    require(request["session"]=="SES-999999" and not request["occurrences"],"Ensaio sem emissão obrigatório")
    from cp3 import provas
    require(provas.ROOT==root,"Raiz sintética divergente")
    return prepare(path,output,root=root,authorization_verifier=provas.authorization_verifier,proof_verifier=provas.proof_verifier,plan_verifier=provas.plan_verifier)

def main():
    require(os.environ.get("GITHUB_REPOSITORY")=="renatoemydio/O-Trono-das-Cinco-Chamas","Repositório divergente")
    require(os.environ.get("GITHUB_REF")=="refs/heads/main" and os.environ.get("GITHUB_ACTOR")=="renatoemydio","Acionamento não autorizado")
    require(os.environ.get("GITHUB_EVENT_NAME")=="workflow_dispatch","Evento inválido")
    head=os.environ["CP3_HEAD"]
    require(re.fullmatch(r"[0-9a-f]{40}",head) and head==os.environ["GITHUB_SHA"]==git("rev-parse","HEAD"),"Revisão divergente")
    remote=json.loads(subprocess.check_output(["gh","api","repos/renatoemydio/O-Trono-das-Cinco-Chamas/git/ref/heads/main"],text=True))
    require(remote["object"]["sha"]==head,"Main remota avançou")
    path=os.environ["CP3_REQUEST"]
    require(re.fullmatch(r"historico/SES-[0-9]{6}/pedidos-cp3/[A-Za-z0-9_-]+\.json",path),"Caminho inválido")
    # A identidade do acionador não substitui prova específica de autorização,
    # aceite CP2, aceites anteriores e integridade dos documentos proprietários.
    try:
        from cp3.provas import authorization_verifier, proof_verifier, plan_verifier
    except ImportError as exc:
        raise ValueError("Bloqueio MT14: adaptadores concretos de provas ainda indisponíveis") from exc
    result=prepare(ROOT/path,Path(os.environ["RUNNER_TEMP"])/"cp3",
                   authorization_verifier=authorization_verifier,
                   proof_verifier=proof_verifier,plan_verifier=plan_verifier)
    remote=json.loads(subprocess.check_output(["gh","api","repos/renatoemydio/O-Trono-das-Cinco-Chamas/git/ref/heads/main"],text=True))
    require(remote["object"]["sha"]==head,"Main avançou durante preparação; conciliar")
    print(json.dumps(result,ensure_ascii=False))

if __name__=="__main__":
    main()
