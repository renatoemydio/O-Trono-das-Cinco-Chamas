"""Publica exclusivamente ref de preparação; nunca main."""
import hashlib
import json
import os
import re
import subprocess
from pathlib import Path

def git(*args):
    return subprocess.check_output(["git",*args],text=True).strip()

def main():
    p=Path(os.environ["RUNNER_TEMP"])/"cp3"
    r=json.loads((p/"resultado.json").read_bytes())
    base,final=r["base"],r["final"]
    assert r["status"]=="prepared" and r["remote_applied"] is False
    trial=os.environ.get("CP3_MODE")=="ensaio"
    official_head=os.environ["GITHUB_SHA"]
    if trial:
        if r["session"]!="SES-999999" or os.environ.get("GITHUB_EVENT_NAME")!="workflow_dispatch" or os.environ.get("GITHUB_ACTOR")!="renatoemydio":
            raise ValueError("Ensaio inválido")
        receipt=json.loads((p/"pacote"/r["receipt_path"]).read_bytes())
        if receipt["emitted_codes"] or receipt["effect_execution"] is not False:
            raise ValueError("Ensaio com efeitos")
    else:
        assert base==official_head==git("rev-parse","HEAD")
    assert re.fullmatch(r"[0-9a-f]{40}",final) and re.fullmatch(r"SES-[0-9]{6}",r["session"])
    assert type(r["lot"]) is int and r["lot"]>0
    bundle=p/"cp3.bundle"
    assert hashlib.sha256(bundle.read_bytes()).hexdigest()==r["bundle_sha256"]
    if trial:
        # O bundle incremental exige a base sintética, arquivada pelo ensaio.
        git("fetch",str(p/"base.bundle"),"HEAD")
        assert git("rev-parse","FETCH_HEAD")==base
    git("bundle","verify",str(bundle))
    git("fetch",str(bundle),"HEAD")
    assert git("rev-parse","FETCH_HEAD")==final and git("rev-parse",final+"^")==base
    assert git("ls-remote","origin","refs/heads/main").split()[0]==official_head
    ref=f"refs/heads/cp3-preparado/{r['session']}-L{r['lot']:02d}-{os.environ['GITHUB_RUN_ID']}-{os.environ['GITHUB_RUN_ATTEMPT']}"
    if trial:
        ref=f"refs/heads/cp3-ensaio/MT19-{os.environ['GITHUB_RUN_ID']}-{os.environ['GITHUB_RUN_ATTEMPT']}"
    assert not git("ls-remote","origin",ref)
    git("push","origin",final+":"+ref)
    assert git("ls-remote","origin",ref).split()[0]==final
    if git("ls-remote","origin","refs/heads/main").split()[0]!=official_head:
        raise ValueError("Main avançou; conciliar")
    print(json.dumps(dict(ref=ref,base=base,final=final,main_unchanged=git("ls-remote","origin","refs/heads/main").split()[0]==official_head)))

if __name__=="__main__":
    main()
