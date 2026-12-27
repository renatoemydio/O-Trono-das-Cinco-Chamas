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
    assert base==os.environ["GITHUB_SHA"]==git("rev-parse","HEAD")
    assert re.fullmatch(r"[0-9a-f]{40}",final) and re.fullmatch(r"SES-[0-9]{6}",r["session"])
    assert type(r["lot"]) is int and r["lot"]>0
    bundle=p/"cp3.bundle"
    assert hashlib.sha256(bundle.read_bytes()).hexdigest()==r["bundle_sha256"]
    git("bundle","verify",str(bundle))
    git("fetch",str(bundle),"HEAD")
    assert git("rev-parse","FETCH_HEAD")==final and git("rev-parse",final+"^")==base
    assert git("ls-remote","origin","refs/heads/main").split()[0]==base
    ref=f"refs/heads/cp3-preparado/{r['session']}-L{r['lot']:02d}-{os.environ['GITHUB_RUN_ID']}-{os.environ['GITHUB_RUN_ATTEMPT']}"
    assert not git("ls-remote","origin",ref)
    git("push","origin",final+":"+ref)
    assert git("ls-remote","origin",ref).split()[0]==final
    print(json.dumps(dict(ref=ref,base=base,final=final,main_unchanged=git("ls-remote","origin","refs/heads/main").split()[0]==base)))

if __name__=="__main__":
    main()
