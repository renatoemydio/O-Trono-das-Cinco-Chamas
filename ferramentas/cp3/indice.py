"""MT06: integridade do índice CP2 e referências oficiais T."""
import hashlib
import json
import re
from pathlib import Path
from registro_ids import Registry
from .contratos import ROOT
from .fontes import validate_original, git_bytes
from .validacao import require

def digest(raw):
    return hashlib.sha256(raw).hexdigest()

def validate_index(request, *, root=ROOT):
    root = Path(root).resolve()
    original = validate_original(request, root=root)
    session = request["session"]
    cp2 = request["cp2"]
    path = f"historico/{session}/transcricoes/cp1-01/indice-cp2.json"
    require(cp2["index_path"] == path, "Caminho do índice divergente")
    target = root / path
    require(target.resolve() == target and target.is_file(), "Índice ausente ou indireto")
    data = target.read_bytes()
    require(digest(data) == cp2["index_sha256"], "Hash do índice divergente")
    require(data == git_bytes(root, "show", cp2["approved_commit"] + ":" + path) == git_bytes(root, "show", "HEAD:" + path), "Revisão do índice divergente")
    index = json.loads(data)
    raw = (root / original["source"]).read_bytes()
    require(index["session"] == session and index["source"] == original["source"] and index["sha256"] == original["sha256"], "Vínculo índice/original divergente")
    messages = index["messages"]
    require(isinstance(messages, list) and messages, "Índice vazio")
    starts = list(re.finditer(rb"(?m)^## (Prompt|Response):\r?\n(\d{2}/\d{2}/\d{4}, \d{2}:\d{2}:\d{2}[^\r\n]*)", raw))
    footer = re.search(rb"\n+---\r?\nPowered by \[ChatGPT Exporter\]", raw)
    end = footer.start() if footer else len(raw)
    require(len(starts) == len(messages), "Contagem de mensagens divergente")
    require(index["preamble"] == [0, starts[0].start()] and index["footer"] == [end, len(raw)], "Limites do original divergentes")
    rows = [r for r in Registry(root).export()["records"] if r.get("association", {}).get("session") == session and r["properties"]["Código"].startswith("T-")]
    official = {r["properties"]["Código"]: r for r in rows}
    require(len(rows) == len(official) == len(messages), "Contagem oficial T divergente")
    by_code = {}
    for i, (m, match) in enumerate(zip(messages, starts)):
        a = match.start()
        b = starts[i+1].start() if i+1 < len(starts) else end
        block = raw[a:b]
        code = m["code"]
        require(isinstance(code, str) and re.fullmatch(r"T-[0-9]{6}", code) and code in official and code not in by_code, "Identidade T inválida ou duplicada")
        lo = raw[:a].count(b"\n")+1
        hi = lo + block.rstrip(b"\r\n").count(b"\n")
        expected = dict(session=session, import_id="cp1-01", position=i+1, role="jogador" if match[1]==b"Prompt" else "mestre", source_path=original["source"], line_start=lo, line_end=hi, byte_start=a, byte_end_exclusive=b, message_sha256=digest(block), export_timestamp=match[2].decode(), original_byte_start=a, original_byte_end_exclusive=b, original_message_sha256=digest(block))
        assoc = official[code]["association"]
        require(all(m.get(k)==v and assoc.get(k)==v for k,v in expected.items()), "Metadados T divergentes: "+code)
        require(official[code]["properties"]["Classe"]=="Mensagem", "Classe T divergente")
        by_code[code] = m
    for row in request["coverage"]:
        require(row["t"] in by_code and by_code[row["t"]]["position"] == row["position"], "Referência T/posição divergente")
    for row in request["occurrences"] + request["candidates"]:
        require(all(t in by_code for t in row["evidence"]), "Evidência T fora da sessão")
    return {"index": path, "sha256": digest(data), "count": len(messages), "messages": messages}
