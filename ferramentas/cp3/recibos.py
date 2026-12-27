"""MT12: conciliação pelo recibo oficial; jamais repetir emissão por retorno incerto."""
import json
import re
from pathlib import Path
from operar_registro import receipt_path, recover_receipt, semantic_request
from .validacao import require, git
from .fontes import git_bytes

def reference(request):
    return receipt_path(request["cause"],request["campaign_id"])

def reconcile(root, payload):
    root=Path(root).resolve()
    head=git("rev-parse","HEAD",root=root)
    require(not git("status","--porcelain",root=root),"Checkout alterado")
    path=reference(payload)
    result=recover_receipt(root,path,payload,semantic_request(payload),head)
    if result is None:
        return dict(status="not_recorded_at_verified_head",head=head,receipt_path=path)
    receipt,revision=result
    require(receipt.get("effect_execution") is False,"Recibo com efeitos indevidos")
    return dict(status="already_recorded",recorded_commit=revision,receipt_path=path,receipt=receipt)

def verify_package_receipt(package,payload,destination):
    from hashlib import sha256
    require(package["status"]=="prepared" and not package["already_recorded"],"Pacote não preparado")
    path=reference(payload)
    require(package["receipt_path"]==path,"Referência de recibo divergente")
    destination=Path(destination).resolve()
    receipt=json.loads((destination/path).read_bytes())
    require(receipt["kind"]=="rpg.document_receipt" and receipt["campaign_id"]==payload["campaign_id"] and receipt["cause"]==payload["cause"],"Identidade do recibo divergente")
    require(receipt["request_sha256"]==semantic_request(payload) and receipt["base_commit"]==payload["expected_commit"],"Impressão digital ou base divergente")
    require(receipt["effect_execution"] is False,"Efeitos indevidos")
    inventory={x["path"]:x for x in package["files"]}
    require(len(inventory)==len(package["files"]),"Inventário duplicado")
    require(set(inventory)=={x["path"] for x in receipt["files"]}|{path},"Inventário divergente")
    for row in receipt["files"]:
        require(row==inventory[row["path"]],"Metadados divergentes")
    for name,row in inventory.items():
        target=(destination/name).resolve()
        require(target.is_relative_to(destination) and target.is_file(),"Arquivo inválido")
        raw=target.read_bytes()
        require(len(raw)==row["size_bytes"] and sha256(raw).hexdigest()==row["sha256"],"Integridade divergente")
        import hashlib
        require(hashlib.sha1(b"blob "+str(len(raw)).encode()+b"\0"+raw).hexdigest()==row["git_blob"],"Blob Git divergente")
    return receipt

def verify_control_receipt(root,lot,payload):
    require(lot["receipt_reference"]==reference(payload),"Vínculo do controle divergente")
    result=reconcile(root,payload)
    require(result["status"]=="already_recorded","Operação anterior não comprovada")
    require(lot["document"] in {x["path"] for x in result["receipt"]["files"]},"Documento ausente do recibo")
    return result
