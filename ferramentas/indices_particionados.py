"""Índices derivados v2: páginas e diretórios limitados, consulta seletiva."""
from __future__ import annotations

import copy
import json
import hashlib
import unicodedata
from collections import defaultdict
from pathlib import Path
from registro_ids import MAX_INDEX, descriptor, dumps, read_ref, safe


def folded(value):
    return "".join(c for c in unicodedata.normalize("NFKD", value.casefold())
                   if not unicodedata.combining(c)).strip()


def build_index(name, data):
    """16 grupos estáveis por hash; alterações não reempacotam o índice inteiro."""
    stem = Path(name).stem
    base = f"controle/indices/particoes/{stem}"
    files, buckets = {}, []

    def emit(path, obj):
        raw = dumps(obj)
        if len(raw) > MAX_INDEX:
            raise ValueError("Índice excede teto: " + path)
        files[path] = raw
        return descriptor(path, raw)

    grouped = defaultdict(list)
    for key in data["entries"]:
        grouped[hashlib.sha256(folded(key).encode()).hexdigest()[0]].append(key)
    for bucket, keys in sorted(grouped.items()):
        leaves, current = [], []
        current_size = 256
        def finish():
            nonlocal current_size
            if not current:
                return
            path = f"{base}/{bucket}/pagina-{len(leaves) + 1:05d}.json"
            ref = emit(path, dict(kind="rpg.index_page", schema_version="2.0", derived=True, items=list(current)))
            ref.update(min_key=folded(current[0]["key"]), max_key=folded(current[-1]["key"]))
            leaves.append(ref)
            current.clear()
            current_size = 256
        for key in sorted(keys, key=lambda k: (folded(k), k)):
            values = data["entries"][key]
            if not isinstance(values, list):
                raise ValueError("Índice com valor não listado")
            for value in values if values else [None]:
                item = dict(key=key, values=[] if not values else [value])
                encoded = dumps(item)
                item_size = len(encoded) + 4 * encoded.count(b"\n") + 16
                if current_size + item_size > MAX_INDEX:
                    finish()
                    if len(dumps(dict(kind="rpg.index_page", schema_version="2.0", derived=True, items=[item]))) > MAX_INDEX:
                        raise ValueError("Uma entrada do índice excede o teto: " + name)
                current.append(item)
                current_size += item_size
        finish()
        level, nodes = 0, leaves
        while len(nodes) > 100:
            parents = []
            for i in range(0, len(nodes), 100):
                children = nodes[i:i + 100]
                ref = emit(f"{base}/{bucket}/nivel-{level}-{i // 100:04d}.json",
                           dict(kind="rpg.index_directory", schema_version="2.0", derived=True, pages=children))
                ref.update(min_key=children[0]["min_key"], max_key=children[-1]["max_key"])
                parents.append(ref)
            nodes, level = parents, level + 1
        ref = emit(f"{base}/{bucket}/manifesto.json",
                   dict(kind="rpg.index_directory", schema_version="2.0", derived=True, pages=nodes))
        ref.update(bucket=bucket, min_key=leaves[0]["min_key"], max_key=leaves[-1]["max_key"])
        buckets.append(ref)
    metadata = {k: copy.deepcopy(v) for k, v in data.items() if k != "entries"}
    # Metadados volumosos também são índices, nunca um novo monólito na raiz.
    if len(dumps(metadata)) > MAX_INDEX // 2:
        raise ValueError("Metadados de índice precisam de projeção separada: " + name)
    manifest = emit(f"{base}/manifesto.json", dict(kind="rpg.index_directory", schema_version="2.0",
                    derived=True, metadata=metadata, pages=buckets, key_count=len(data["entries"])))
    files[f"controle/indices/{name}"] = dumps(dict(kind="rpg.index_redirect", schema_version="2.0",
                                                    derived=True, manifest=manifest))
    return files


def read_index(root, name, query=None, substring=False):
    """Busca exata lê só a(s) página(s) candidata(s); substring percorre páginas."""
    data = json.loads(safe(root, f"controle/indices/{name}").read_bytes())
    if data.get("kind") != "rpg.index_redirect":
        if "entries" not in data:
            raise ValueError("Índice incompatível")
        return data
    manifest = read_ref(root, data["manifest"])
    normalized = folded(query) if query is not None else None

    def collect(exact):
        entries = defaultdict(list)
        active = set()

        def walk(node):
            if node.get("kind") == "rpg.index_page":
                for item in node["items"]:
                    key = item["key"]
                    if normalized is None or (folded(key) == normalized if exact else normalized in folded(key)):
                        entries[key].extend(item["values"])
                return
            if node.get("kind") != "rpg.index_directory":
                raise ValueError("Página de índice incompatível")
            for ref in node["pages"]:
                if exact and normalized is not None and "bucket" in ref:
                    if ref["bucket"] != hashlib.sha256(normalized.encode()).hexdigest()[0]:
                        continue
                if exact and normalized is not None and not ref["min_key"] <= normalized <= ref["max_key"]:
                    continue
                if ref["path"] in active:
                    raise ValueError("Ciclo em índice")
                active.add(ref["path"])
                walk(read_ref(root, ref))
                active.remove(ref["path"])
        walk(manifest)
        return dict(entries)

    entries = collect(exact=not substring)
    if query is not None and not entries and not substring:
        entries = collect(exact=False)
    return {**manifest.get("metadata", {}), "entries": entries}


def project_identity_index(bank):
    from registro_ids import identity_entries
    return dict(scope="Registro de IDs vigente; projeção derivada, não autoridade independente",
                entries=identity_entries(bank))
