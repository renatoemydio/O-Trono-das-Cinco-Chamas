"""MT09: adaptador do motor oficial; nenhuma publicação ou emissão na importação."""
import hashlib
import json
from pathlib import Path
from operar_registro import write_package
from .validacao import require, git
from .contratos import ROOT
from .recibos import reconcile, verify_package_receipt

def digest(raw):
    return hashlib.sha256(raw).hexdigest()

def build_identity_action(records, *, root=ROOT):
    """O motor oficial atribui os códigos; não modificar fila diretamente."""
    root = Path(root).resolve()
    require(isinstance(records,list), "Registros inválidos")
    if not records:
        return None
    for row in records:
        props = row["properties"]
        require(props.get("Classe")=="Ocorrência" and props.get("Proprietário")=="Histórico", "Classe ou proprietário inválido")
        require("Código" not in props and "Número" not in props, "Numeração fornecida indevidamente")
    qraw = (root/"controle/numeracao/registros.json").read_bytes()
    rows = [r for r in json.loads(qraw)["records"] if r["properties"]["Prefixo"]=="I"]
    require(len(rows)==1, "Fila oficial I ausente ou ambígua")
    q = rows[0]
    first = int(q["properties"]["Próximo disponível"])
    require(first>0, "Fila I inválida")
    page = (root/q["record_page"]["path"]).resolve()
    require(page.is_relative_to(root) and page.is_file(), "Página oficial da fila inválida")
    return dict(kind="identity-create",prefix="I",expected_next=first,
                expected_queue_sha256=digest(qraw),
                queue_page_expected_sha256=digest(page.read_bytes()),records=records)

def prepare_identity_package(request, records, destination, *, root=ROOT,
                             verified_context=None, document_actions=(), payload_archive=None):
    """Preparar somente em checkout descartável, após verificações integradas.
    MT10 fornecerá documentos proprietários e vínculos físicos.
    Não há chamada CLI de emissão nesta etapa.
    """
    root = Path(root).resolve()
    require(root != ROOT.resolve(), "Proibido preparar no checkout operacional")
    require(callable(verified_context), "Verificador integrado indisponível")
    head = git("rev-parse","HEAD",root=root)
    require(not git("status","--porcelain",root=root), "Checkout alterado")
    require(verified_context(request,head,records,document_actions) is True, "Precondições integradas não comprovadas")
    action = build_identity_action(records,root=root)
    actions = ([action] if action else []) + list(document_actions)
    require(actions and all(a.get("kind")=="document" for a in document_actions), "Ações inválidas ou vazias")
    require(not records or document_actions, "Ocorrências exigem documentos proprietários")
    destination = Path(destination).resolve()
    require(not destination.is_relative_to(root) and not destination.exists(), "Destino de preparação inválido")
    payload = dict(campaign_id=request["campaign_id"],cause=request["cause"],
                   author=request["author"],authorization=request["authorization"]["reference"],
                   expected_commit=head,actions=actions)
    if payload_archive is not None:
        archive = Path(payload_archive).resolve()
        require(not archive.is_relative_to(root) and not archive.exists(), 'Arquivo de pedido transacional inválido')
        with archive.open('x', encoding='utf-8') as stream:
            json.dump(payload,stream,ensure_ascii=False,indent=2)
    prior = reconcile(root,payload)
    if prior['status'] == 'already_recorded':
        return prior
    package = write_package(root,payload,destination)
    if package.get('status') != 'prepared':
        raise ValueError('Conciliação obrigatória; não repetir: '+str(package.get('status')))
    verify_package_receipt(package,payload,destination)
    require(package.get("expected_commit")==head, "Base do pacote divergente")
    require(bool(package.get("files")) and bool(package.get("receipt_path")), "Pacote ou recibo ausente; conciliar antes de repetir")
    for row in package["files"]:
        path = (destination/row["path"]).resolve()
        require(path.is_relative_to(destination) and path.is_file(), "Arquivo preparado inválido")
        require(digest(path.read_bytes())==row["sha256"], "Hash do pacote divergente")
    receipt = (destination/package["receipt_path"]).resolve()
    require(receipt.is_relative_to(destination) and receipt.is_file(), "Recibo não localizado")
    require(git("rev-parse","HEAD",root=root)==head and not git("status","--porcelain",root=root), "Preparação alterou checkout")
    return package
