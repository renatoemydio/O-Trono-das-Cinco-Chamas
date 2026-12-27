"""MT13: preparação isolada; nunca publica refs remotas."""
import hashlib
import json
import subprocess
import tempfile
from pathlib import Path
from .contratos import ROOT
from .validacao import require, git, validate_preconditions
from .indice import validate_index
from .cobertura import validate_coverage
from .ocorrencias import validate_occurrences
from .controle import recover, approval_adapter, prepare_control_action
from .documentos import build_documents
from .transacao import prepare_identity_package
from .recibos import reference

def run(root,*args):
    subprocess.check_call(list(args),cwd=root)

def prepare(request_path, output, *, authorization_verifier=None, proof_verifier=None,
            plan_verifier=None, root=ROOT):
    root=Path(root).resolve()
    output=Path(output).resolve()
    require(not output.exists() and not output.is_relative_to(root),"Saída inválida")
    require(callable(authorization_verifier) and callable(proof_verifier),"Provas independentes indisponíveis")
    raw=Path(request_path).read_bytes()
    request=json.loads(raw)
    context=validate_preconditions(request,request_path,approval_verifier=authorization_verifier,root=root)
    head=context["head"]
    require(git("rev-parse","refs/remotes/origin/main",root=root)==head,"Ponta remota local divergente; atualizar e conciliar")
    index=validate_index(request,root=root)
    recovered=recover(request,root=root,proof_verifier=proof_verifier)
    coverage=validate_coverage(request,index,approval_verifier=approval_adapter(root=root,proof_verifier=proof_verifier),plan_verifier=plan_verifier)
    validated=validate_occurrences(request,index,coverage,history_verifier=lambda q: recovered if q==request else None)
    output.mkdir(parents=True)
    (output/"pedido-original.json").write_bytes(raw)
    with tempfile.TemporaryDirectory(prefix="cp3-",dir=output) as tmp:
        work=Path(tmp)/"checkout"
        run(root,"git","clone","--no-local","--no-hardlinks",str(root),str(work))
        run(work,"git","checkout","--detach",head)
        records,actions=build_documents(request,root=work,verified_context=lambda q:q==request)
        actions.append(prepare_control_action(request,recovered,coverage,validated,receipt_reference=reference(request)))
        package_dir=output/"pacote"
        package=prepare_identity_package(request,records,package_dir,root=work,
            verified_context=lambda q,h,rs,ds:q==request and h==head and rs==records and list(ds)==actions,
            document_actions=actions, payload_archive=output/"pedido-transacional.json")
        require(package.get("status")=="prepared","Operação não nova; conciliar antes de publicar")
        for row in package["files"]:
            target=(work/row["path"]).resolve()
            require(target.is_relative_to(work),"Destino fora do checkout")
            data=(package_dir/row["path"]).read_bytes()
            require(hashlib.sha256(data).hexdigest()==row["sha256"],"Hash divergente")
            target.parent.mkdir(parents=True,exist_ok=True)
            target.write_bytes(data)
        run(work,"python3","ferramentas/validar-registro-ids.py","--repo",str(work))
        run(work,"git","add","--all")
        run(work,"git","-c","user.name=CP3 preparador","-c","user.email=cp3@invalid","commit","-m",f"CP3 {request['session']} lote {request['lot']['number']}")
        final=git("rev-parse","HEAD",root=work)
        require(git("rev-parse","HEAD^",root=work)==head,"Pai divergente")
        require(set(git("diff","--name-only",head,final,root=work).splitlines())=={x["path"] for x in package["files"]},"Arquivos do commit divergentes")
        for row in package["files"]:
            require(git("rev-parse",final+":"+row["path"],root=work)==row["git_blob"],"Blob do commit divergente")
        bundle=output/"cp3.bundle"
        run(work,"git","bundle","create",str(bundle),head+".."+final,"HEAD")
        run(work,"git","bundle","verify",str(bundle))
    result=dict(status="prepared",base=head,final=final,session=request["session"],lot=request["lot"]["number"],request_sha256=hashlib.sha256(raw).hexdigest(),bundle_sha256=hashlib.sha256(bundle.read_bytes()).hexdigest(),receipt_path=package["receipt_path"],remote_applied=False)
    (output/"resultado.json").write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    return result
