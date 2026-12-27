"""Adaptador CP2: prepara pacote oficial, sem publicar ou conceder aceite."""
import hashlib
import json
import os
import re
import subprocess
from pathlib import Path
from registro_ids import Registry
from operar_registro import write_package

ROOT = Path(__file__).resolve().parents[1]
def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT).decode().strip()
def digest(raw):
    return hashlib.sha256(raw).hexdigest()
def require(ok, msg):
    if not ok:
        raise ValueError(msg)
def main():
    event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text())
    require(os.environ["GITHUB_REF"] == "refs/heads/main", "Ramo incorreto")
    head = git("rev-parse", "HEAD")
    require(head == os.environ["GITHUB_SHA"], "Corte incorreto")
    require(git("status", "--porcelain") == "", "Checkout alterado")
    if os.environ["GITHUB_EVENT_NAME"] == "push":
        paths = git("diff", "--name-only", event["before"], head).splitlines()
    else:
        paths = git("ls-files", "historico/*/pedidos-cp2/*.json").splitlines()
    paths = [p for p in paths if re.fullmatch(r"historico/SES-\d{6}/pedidos-cp2/[^/]+\.json", p)]
    require(len(paths) == 1, "Exige exatamente um pedido")
    req = json.loads((ROOT / paths[0]).read_text())
    session = paths[0].split("/")[1]
    require(req["session"] == session and req["campaign_id"] == "1f5b0631-cee3-42a1-aa4a-b7fb67453163", "Vinculo incorreto")
    require(req["authorization"].strip() and req["cp1_commit"], "Aceite CP1 ausente")
    source = f"historico/{session}/transcricoes/cp1-01/original.md"
    raw = (ROOT / source).read_bytes()
    require(digest(raw) == req["source_sha256"], "Original divergente")
    require(git("show", req["cp1_commit"] + ":" + source) == raw.decode().strip(), "Original CP1 divergente")
    matches = list(re.finditer(rb"(?m)^## (Prompt|Response):\r?\n(\d{2}/\d{2}/\d{4}, \d{2}:\d{2}:\d{2}[^\r\n]*)", raw))
    require(len(matches) == req["message_count"] and matches, "Contagem divergente")
    footer = re.search(rb"\n+---\r?\nPowered by \[ChatGPT Exporter\]", raw)
    end = footer.start() if footer else len(raw)
    require(end > matches[-1].start(), "Rodape invalido")
    registry = Registry(ROOT).export()
    existing = [r for r in registry["records"] if r.get("association", {}).get("session") == session and r["properties"]["Código"].startswith("T-")]
    require(not existing, "Identidades existentes: conciliar antes de emitir")
    qpath = ROOT / "controle/numeracao/registros.json"
    queue = json.loads(qpath.read_bytes())
    q, = [r for r in queue["records"] if r["properties"]["Prefixo"] == "T"]
    first = int(q["properties"]["Próximo disponível"])
    records = []
    intervals = []
    for i, m in enumerate(matches):
        a = m.start()
        b = matches[i+1].start() if i+1 < len(matches) else end
        block = raw[a:b]
        role = "jogador" if m[1] == b"Prompt" else "mestre"
        label = role.capitalize()
        lo = raw[:a].count(b"\n")+1
        hi = lo + block.rstrip(b"\r\n").count(b"\n")
        anchor = f"{source}#L{lo}-L{hi}"
        h = digest(block)
        assoc = dict(session=session, import_id="cp1-01", position=i+1, role=role, source_path=source, line_start=lo, line_end=hi, byte_start=a, byte_end_exclusive=b, message_sha256=h, export_timestamp=m[2].decode(), original_byte_start=a, original_byte_end_exclusive=b, original_message_sha256=h)
        records.append(dict(properties={"Classe":"Mensagem","Estado":"Confirmado","Proprietário":"Histórico","ID físico":anchor,"URL físico":f"https://github.com/renatoemydio/O-Trono-das-Cinco-Chamas/blob/{req['cp1_commit']}/{anchor}","Origem":f"{session} / cp1-01 / posição {i+1} / {label}","Prova":f"CP1 aprovado; linhas {lo} a {hi}; SHA-256 {h}"}, association=assoc, page_content=f"# Mensagem {i+1} de {session}\n\n{anchor}\n\nBytes {a} a {b}; SHA-256: {h}.\n"))
        intervals.append(assoc)
    require(b"".join(raw[x["byte_start"]:x["byte_end_exclusive"]] for x in intervals)==raw[matches[0].start():end], "Cobertura divergente")
    index = dict(session=session, source=source, sha256=digest(raw), preamble=[0,matches[0].start()], footer=[end,len(raw)], messages=intervals)
    request = dict(campaign_id=req["campaign_id"], cause=f"{session}/encerramento/cp2/posicoes-000001-{len(records):06d}", author="Mestre", authorization=req["authorization"], expected_commit=head, actions=[dict(kind="identity-create", prefix="T", expected_next=first, expected_queue_sha256=digest(qpath.read_bytes()), queue_page_expected_sha256=digest((ROOT/q["record_page"]["path"]).read_bytes()), records=records),dict(kind="document", path=f"historico/{session}/transcricoes/cp1-01/indice-cp2.json", expected_sha256=None, content=json.dumps(index,ensure_ascii=False,indent=2)+"\n")])
    import shutil
    import sys
    out = Path(os.environ["RUNNER_TEMP"])/"cp2"
    out.mkdir()
    # Preparar lotes em checkout descartavel, sem alterar o checkout original.
    work = out.parent / "cp2-work"
    subprocess.check_call(["git","clone","--quiet","--no-hardlinks",str(ROOT),str(work)])
    def wg(*args):
        return subprocess.check_output(["git",*args],cwd=work).decode().strip()
    wg("checkout","--detach",head)
    wg("config","user.name","CP2 executor")
    wg("config","user.email","cp2@users.noreply.github.com")
    pos = 0
    size = 40
    batches = []
    while pos < len(records):
        n = min(size,len(records)-pos)
        base = wg("rev-parse","HEAD")
        qraw = (work/"controle/numeracao/registros.json").read_bytes()
        qrow, = [x for x in json.loads(qraw)["records"] if x["properties"]["Prefixo"]=="T"]
        action = dict(request["actions"][0], records=records[pos:pos+n], expected_next=first+pos, expected_queue_sha256=digest(qraw), queue_page_expected_sha256=digest((work/qrow["record_page"]["path"]).read_bytes()))
        require(int(qrow["properties"]["Próximo disponível"])==first+pos,"Fila divergente")
        actions = [action]
        if pos+n == len(records):
            for j,x in enumerate(index["messages"]):
                x["code"] = f"T-{first+j:06d}"
            actions.append(dict(request["actions"][1],content=json.dumps(index,ensure_ascii=False,indent=2)+"\n"))
        sub = dict(request,expected_commit=base,cause=f"{session}/encerramento/cp2/posicoes-{pos+1:06d}-{pos+n:06d}",actions=actions)
        dest = out/f"lote-{pos+1:06d}"
        try:
            package = write_package(work,sub,dest)
        except ValueError as exc:
            if "Recibo excede" not in str(exc) or n==1:
                raise
            if dest.exists(): shutil.rmtree(dest)
            size = max(1,n//2)
            continue
        require(bool(package["files"]),"Pacote vazio")
        for f in package["files"]:
            data = (dest/f["path"]).read_bytes()
            require(digest(data)==f["sha256"],"Hash divergente")
            target = work/f["path"]
            target.parent.mkdir(parents=True,exist_ok=True)
            target.write_bytes(data)
        subprocess.check_call([sys.executable,str(work/"ferramentas/validar-registro-ids.py"),"--repo",str(work)],cwd=work)
        wg("add","--all")
        wg("commit","-m",sub["cause"])
        batches.append(dict(start=pos+1,end=pos+n,base=base,commit=wg("rev-parse","HEAD"),receipt=package["receipt_path"]))
        pos += n
    final = wg("rev-parse","HEAD")
    rows = [r for r in Registry(work).export()["records"] if r.get("association",{}).get("session")==session and r["properties"]["Código"].startswith("T-")]
    require(len(rows)==len(records),"Contagem final divergente")
    require(sorted(r["association"]["position"] for r in rows)==list(range(1,len(records)+1)),"Posicoes divergentes")
    wg("bundle","create",str(out/"cp2.bundle"),f"{head}..{final}","HEAD")
    (out/"resultado.json").write_text(json.dumps(dict(base=head,final=final,batches=batches,session=session,count=len(rows),published=False),indent=2)+"\n")
    shutil.rmtree(work)
    print("Lotes preparados e validados localmente; publicacao ainda necessaria.")
if __name__ == "__main__":
    main()
