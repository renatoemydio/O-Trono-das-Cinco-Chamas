"""MT20: inspeção somente leitura das fontes oficiais, sem pedido ou emissão."""
import hashlib
import json
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from cp3.indice import validate_index
from cp3.validacao import require, git
from cp3.contratos import ROOT
from registro_ids import Registry

def main():
    session="SES-000008"
    prefix=f"historico/{session}/transcricoes/cp1-01/"
    source=prefix+"original.md"
    index=prefix+"indice-cp2.json"
    approved="28c83925f6f2b8ba617942fe4fbc83b478899a9d"
    def digest(path):
        return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()
    request=dict(session=session,cp2=dict(approved_commit=approved,source_path=source,source_sha256=digest(source),index_path=index,index_sha256=digest(index)),coverage=[],occurrences=[],candidates=[])
    require(not git("status","--porcelain"),"Checkout alterado")
    require(git("merge-base",approved,"HEAD")==approved,"CP2 não ancestral")
    result=validate_index(request)
    require(result["count"]==132,"Contagem CP2 divergente")
    require([m["code"] for m in result["messages"]]==[f"T-{n:06d}" for n in range(2616,2748)],"Sequência T divergente")
    require(not (ROOT/f"historico/{session}/cp3/controle-lotes.json").exists(),"CP3 já iniciado")
    require(not (ROOT/f"historico/{session}/pedidos-cp3").exists(),"Pedido CP3 já existe")
    print(json.dumps(dict(status="sources_verified",head=git("rev-parse","HEAD"),cp2=approved,source_sha256=digest(source),index_sha256=digest(index),messages=132,lot1=[1,15],first="T-002616",last="T-002630",registry_records=len(Registry(ROOT).export()["records"]),official_execution=False)))
    require(not git("status","--porcelain"),"Inspeção alterou checkout")

if __name__=="__main__":
    main()
