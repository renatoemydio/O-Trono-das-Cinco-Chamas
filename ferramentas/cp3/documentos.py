"""MT10: produção documental sem escrita nem atribuição de números I."""
import hashlib
import html
import json
import re
from pathlib import Path
from .contratos import ROOT
from .validacao import require
from .transacao import prepare_identity_package

def literal(value):
    if value is None:
        return "Não estabelecido"
    return html.escape(str(value), quote=False).replace("\r","").replace("\n","&#10;").replace("|","&#124;").replace("[","&#91;").replace("]","&#93;").replace("`","&#96;").replace("*","&#42;").replace("_","&#95;")

def build_documents(request, *, root=ROOT, verified_context=None):
    root = Path(root).resolve()
    require(callable(verified_context) and verified_context(request) is True, "Pedido não validado integralmente")
    session = request["session"]
    number = request["lot"]["number"]
    require(re.fullmatch(r"SES-[0-9]{6}",session) and type(number) is int and 1<=number<=999, "Sessão ou lote inválido")
    path = f"historico/{session}/cp3/LOTE-{number:02d}.md"
    target = root/path
    require(target.resolve()==target and not target.exists(), "Documento anterior existente ou caminho indireto; conciliar")
    lines = [f"# CP3 — {session} — Lote {number:02d}", "",
             "Documento de análise; não constitui lançamento mecânico nem aceite.", "",
             f"**Causa:** {literal(request['cause'])}",
             f"**Autoria:** {literal(request['author'])}",
             f"**Autorização:** {literal(request['authorization']['reference'])}",
             f"**Revisão CP2:** {literal(request['cp2']['approved_commit'])}", ""]
    records = []
    anchors = set()
    for row in request["occurrences"]:
        anchor = "oc-" + hashlib.sha256(row["key"].encode("utf-8")).hexdigest()
        require(anchor not in anchors, "Âncora duplicada")
        anchors.add(anchor)
        physical = path+"#"+anchor
        url = "https://github.com/renatoemydio/O-Trono-das-Cinco-Chamas/blob/main/"+physical
        refs = row["evidence"]
        require(refs and all(re.fullmatch(r"T-[0-9]{6}",t) for t in refs), "Provas inválidas")
        lines.extend([f'<a id="{anchor}"></a>', "## "+literal(row["title"]), "",
                      f"**Chave:** {literal(row['key'])}"])
        for label, field in (("Categoria","category"),("Estado epistêmico","epistemic_state"),("Agente","agent"),("Tempo","time"),("Local","location"),("Causa","cause"),("Encaminhamento","destination"),("Chave de efeito","effect_key")):
            lines.append(f"**{label}:** {literal(row[field])}")
        lines.extend(["",literal(row["description"]),"",
                      "**Provas:** "+", ".join(f"[{t}](../../../controle/identidades/{t}.md)" for t in refs),""])
        records.append(dict(properties={"Classe":"Ocorrência","Estado":"Confirmado","Proprietário":"Histórico","ID físico":physical,"URL físico":url,"Origem":f"{session} / CP3","Prova":", ".join(refs)},
                            association={"session":session,"lot":number,"occurrence_key":row["key"],"category":row["category"],"effect_key":row["effect_key"],"evidence":refs},
                            page_content="# "+literal(row["title"])+"\n\n[Ocorrência no Histórico](../../"+physical+")\n\n**Categoria:** "+literal(row["category"])+"\n\n**Estado epistêmico:** "+literal(row["epistemic_state"])+"\n\n**Mensagens de origem:** "+", ".join(f"[{t}]({t}.md)" for t in refs)+"\n"))
    if not records:
        lines.extend(["## Ocorrências","Nenhuma ocorrência nova neste lote.",""])
    lines.extend(["## Candidatos",""])
    for row in request["candidates"]:
        lines.extend([f"- {literal(row['key'])} — {literal(row['status'])}: {literal(row['description'])}",
                      f"  Provas: {literal(', '.join(row['evidence']))}; resolução: {literal(row['resolution'])}"])
    lines.extend(["","## Cobertura declarada",""])
    for row in request["coverage"]:
        lines.append(f"- {row['position']} / {literal(row['t'])} / {literal(row['disposition'])}: {literal(row['reason'])}")
    content = "\n".join(lines)+"\n"
    return records,[dict(kind="document",path=path,expected_sha256=None,content=content)]

def prepare_lot_documents(request,destination,*,root=ROOT,document_verifier=None,transaction_verifier=None):
    records,actions = build_documents(request,root=root,verified_context=document_verifier)
    return prepare_identity_package(request,records,destination,root=root,verified_context=transaction_verifier,document_actions=actions)
