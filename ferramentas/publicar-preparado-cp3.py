"""Publica exclusivamente ref de preparação; nunca main."""
import hashlib
import json
import os
import re
import subprocess
from pathlib import Path

def git(*args):
    return subprocess.check_output(["git",*args],text=True).strip()

def require(condition, message):
    if not condition:
        raise ValueError(message)

def main():
    require(os.environ.get("GITHUB_REPOSITORY")=="renatoemydio/O-Trono-das-Cinco-Chamas" and os.environ.get("GITHUB_REF")=="refs/heads/main" and os.environ.get("GITHUB_ACTOR")=="renatoemydio" and os.environ.get("GITHUB_EVENT_NAME")=="workflow_dispatch","Contexto de publicação inválido")
    require(os.environ.get("CP3_MODE") in ("ensaio","operacional"),"Modo inválido")
    p=Path(os.environ["RUNNER_TEMP"])/"cp3"
    r=json.loads((p/"resultado.json").read_bytes())
    base,final=r["base"],r["final"]
    require(r["status"]=="prepared" and r["remote_applied"] is False,"Precondição de publicação não satisfeita")
    trial=os.environ.get("CP3_MODE")=="ensaio"
    official_head=os.environ["GITHUB_SHA"]
    if trial:
        if r["session"]!="SES-999999" or os.environ.get("GITHUB_EVENT_NAME")!="workflow_dispatch" or os.environ.get("GITHUB_ACTOR")!="renatoemydio":
            raise ValueError("Ensaio inválido")
        receipt=json.loads((p/"pacote"/r["receipt_path"]).read_bytes())
        if receipt["emitted_codes"] or receipt["effect_execution"] is not False:
            raise ValueError("Ensaio com efeitos")
    else:
        require(base==official_head==git("rev-parse","HEAD"),"Precondição de publicação não satisfeita")
    require(re.fullmatch(r"[0-9a-f]{40}",final) and re.fullmatch(r"SES-[0-9]{6}",r["session"]),"Precondição de publicação não satisfeita")
    require(type(r["lot"]) is int and r["lot"]>0,"Precondição de publicação não satisfeita")
    bundle=p/"cp3.bundle"
    require(hashlib.sha256(bundle.read_bytes()).hexdigest()==r["bundle_sha256"],"Precondição de publicação não satisfeita")
    if trial:
        # O bundle incremental exige a base sintética, arquivada pelo ensaio.
        git("fetch",str(p/"base.bundle"),"HEAD")
        require(git("rev-parse","FETCH_HEAD")==base,"Precondição de publicação não satisfeita")
    git("bundle","verify",str(bundle))
    git("fetch",str(bundle),"HEAD")
    require(git("rev-parse","FETCH_HEAD")==final and git("rev-parse",final+"^")==base,"Precondição de publicação não satisfeita")
    require(git("ls-remote","origin","refs/heads/main").split()[0]==official_head,"Precondição de publicação não satisfeita")
    ref=f"refs/heads/cp3-preparado/{r['session']}-L{r['lot']:02d}-{os.environ['GITHUB_RUN_ID']}-{os.environ['GITHUB_RUN_ATTEMPT']}"
    if trial:
        ref=f"refs/heads/cp3-ensaio/MT19-{os.environ['GITHUB_RUN_ID']}-{os.environ['GITHUB_RUN_ATTEMPT']}"
    require(not git("ls-remote","origin",ref),"Precondição de publicação não satisfeita")
    git("push","--force-with-lease="+ref+":","origin",final+":"+ref)
    require(git("ls-remote","origin",ref).split()[0]==final,"Precondição de publicação não satisfeita")
    if git("ls-remote","origin","refs/heads/main").split()[0]!=official_head:
        raise ValueError("Main avançou; conciliar")
    print(json.dumps(dict(ref=ref,base=base,final=final,main_unchanged=git("ls-remote","origin","refs/heads/main").split()[0]==official_head)))

if __name__=="__main__":
    main()
