#!/usr/bin/env python3
"""Validação operacional do Registro de IDs v2 genérico."""
from __future__ import annotations
import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path
from registro_ids import (Registry, ROOT, MAX_DATA, MAX_INDEX, catalogs, digest, dumps,
                          git_blob, safe, semantic, identity_entries, identity_locators)
from indices_particionados import read_index

def validate_page_coverage(root, bank):
    """Confere páginas SES nos dois sentidos, sem estender a política aos demais prefixos."""
    root = Path(root)
    registered = {row["record_page"]["path"] for row in bank["records"]}
    physical = {p.relative_to(root).as_posix() for p in (root / "controle/identidades").glob("*.md")
                if re.fullmatch(r"SES-[0-9]{6}", p.stem)}
    orphan = sorted(physical - registered)
    if orphan:
        raise ValueError("Páginas de identidade sem registro canônico: " + ", ".join(orphan))


def validate(root):
    root = Path(root)
    registry = Registry(root)
    bank = registry.export()
    if registry.manifest is None:
        raise ValueError("Validador operacional exige registro v2")
    for prefix, ref in registry.shard_refs():
        if ref["size_bytes"] > MAX_DATA:
            raise ValueError("Fragmento excessivo")
    for path in list((root / "controle/identidades/manifestos").rglob("*.json")) + [root / ROOT]:
        if path.stat().st_size > MAX_INDEX:
            raise ValueError("Manifesto excessivo: " + str(path))
    validate_page_coverage(root, bank)
    for row in bank["records"]:
        page = safe(root, row["record_page"]["path"])
        if not page.is_file():
            raise ValueError("Página ausente: " + str(page))
        text = page.read_text()
        match = re.search(r"<!-- estado-operacional-atual -->.*?```json\s*(.*?)\s*```.*?<!-- /estado-operacional-atual -->", text, re.S)
        if match and json.loads(match[1]) != row["properties"]:
            raise ValueError("Propriedades da página divergentes: " + str(page))
    for path, expected in catalogs(bank).items():
        if safe(root, path).read_bytes() != expected:
            raise ValueError("Catálogo divergente: " + path)
    actual_pages = set(p.relative_to(root).as_posix() for p in (root / "controle/catalogos/identidades").glob("pagina-*.json"))
    if actual_pages != set(catalogs(bank)):
        raise ValueError("Catálogo com página faltante ou excedente")
    cat = json.loads(safe(root, "controle/catalogos/manifesto.json").read_bytes())
    cb = [b for b in cat["banks"] if b["database_id"] == bank["database_id"]]
    if len(cb) != 1 or cb[0]["path"] != ROOT or cb[0]["rows"] != len(bank["records"]) or set(cb[0]["pages"]) != actual_pages:
        raise ValueError("Manifesto de catálogo divergente")
    entry = json.loads(safe(root, "configuracao/entrada-operacional.json").read_bytes())
    eb = [b for b in entry["control_banks"] if b["database_id"] == bank["database_id"]]
    if len(eb) != 1 or eb[0]["path"] != ROOT or eb[0]["rows"] != len(bank["records"]):
        raise ValueError("Entrada operacional divergente")
    identity_index = read_index(root, "identidades-logicas.json")
    if identity_index["entries"] != identity_entries(bank):
        raise ValueError("Índice de identidades não corresponde ao banco")
    for name, field in (("identidades-por-ordinal.json", "ordinal"), ("identidades-por-origem.json", "source_key")):
        if read_index(root, name)["entries"] != identity_locators(bank, field)["entries"]:
            raise ValueError("Localizador divergente: " + name)
    index_files = sorted((root / "controle/indices").glob("por-*.json"))
    for path in index_files + [root / "controle/indices/identidades-declaradas.json"]:
        read_index(root, path.name)
    for path in (root / "controle/indices/particoes").rglob("*.json"):
        if path.stat().st_size > MAX_INDEX:
            raise ValueError("Página de índice excessiva")
    queue_raw = safe(root, "controle/numeracao/registros.json").read_bytes()
    queue = json.loads(queue_raw)
    if queue.get("campaign_id") != registry.campaign_id:
        raise ValueError("Fila de outra campanha")
    prefix_counts = Counter(row["properties"]["Prefixo"] for row in queue["records"])
    duplicates = sorted(prefix for prefix, count in prefix_counts.items() if count > 1)
    if duplicates:
        raise ValueError("Prefixo repetido no registro de numeração: " + ", ".join(duplicates))
    codes = {r["properties"]["Código"] for r in bank["records"]}
    for row in queue["records"]:
        p = row["properties"]
        if p["Situação"] == "Livre" and f'{p["Prefixo"]}-{int(p["Próximo disponível"]):06d}' in codes:
            raise ValueError("Próximo disponível já consta do registro")
        numbers = [int(code.split("-")[1]) for code in codes if code.split("-")[0] == p["Prefixo"]]
        if int(p["Último emitido"]) != max(numbers, default=0):
            raise ValueError("Fila e identidades divergentes para " + p["Prefixo"])
        if p["Situação"] == "Livre" and int(p["Próximo disponível"]) != int(p["Último emitido"]) + 1:
            raise ValueError("Fila livre exige conciliação do próximo número")
    report = dict(ok=True, mode="operational",
                  records=len(bank["records"]), distinct_codes=len(codes),
                  fragments=sum(1 for _ in registry.shard_refs()),
                  largest_fragment=max((ref["size_bytes"] for _, ref in registry.shard_refs()), default=0),
                  logical_sha256=semantic(bank), query_indexes=len(index_files), emitted_by_validation=0)
    return report


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[1])
    cli.add_argument("--saida", type=Path)
    args = cli.parse_args()
    try:
        report = validate(args.repo)
        status = 0
    except (ValueError, KeyError, OSError, TypeError) as exc:
        report, status = dict(ok=False, error=str(exc)), 1
    if args.saida:
        args.saida.write_bytes(dumps(report))
    print(json.dumps(report, ensure_ascii=False, indent=2))
    sys.exit(status)
