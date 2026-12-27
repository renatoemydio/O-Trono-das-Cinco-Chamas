#!/usr/bin/env python3
"""Registro de IDs v2: armazenamento limitado, íntegro e sem efeitos externos."""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import re
import uuid
from collections import defaultdict
from pathlib import Path, PurePosixPath
from corte_conector import active_cut

ROOT = "controle/identidades/registro.json"
LEGACY = "controle/identidades/registros.json"
MAX_DATA = 262144
MAX_INDEX = 65536
WINDOW = 25
CODE = re.compile(r"^([A-Z][A-Z0-9]*)-([0-9]{6})$")


def dumps(value):
    return (json.dumps(value, ensure_ascii=False, indent=2, allow_nan=False) + "\n").encode()


def digest(data):
    return hashlib.sha256(data).hexdigest()


def git_blob(data):
    return hashlib.sha1(b"blob " + str(len(data)).encode() + b"\0" + data).hexdigest()


def semantic(value):
    return digest(json.dumps(value, ensure_ascii=False, sort_keys=True,
                             separators=(",", ":"), allow_nan=False).encode())


def safe(root, name):
    path = PurePosixPath(name)
    if not name or path.is_absolute() or ".." in path.parts or "\\" in name or ".git" in path.parts:
        raise ValueError("Caminho inseguro: " + str(name))
    target = Path(root).joinpath(*path.parts)
    if not target.resolve().is_relative_to(Path(root).resolve()):
        raise ValueError("Caminho fora do repositório")
    if any(p.is_symlink() for p in [target, *target.parents]):
        raise ValueError("Link simbólico recusado")
    cut = active_cut(root)
    return cut.file(cut.head, name) if cut is not None else target


def campaign_for(root):
    """Identidade da instância; nenhuma campanha é selecionada por nome."""
    config = json.loads(safe(root, "configuracao/entrada-operacional.json").read_bytes())
    campaign_id = config.get("campaign_id")
    if not isinstance(campaign_id, str) or not campaign_id.strip():
        raise ValueError("Identidade da campanha ausente na entrada operacional")
    try:
        parsed = uuid.UUID(campaign_id)
    except (ValueError, AttributeError) as exc:
        raise ValueError("Identidade de campanha não é UUID válido") from exc
    if str(parsed) != campaign_id:
        raise ValueError("UUID da campanha deve usar a forma canônica")
    return campaign_id


def code_parts(code):
    match = CODE.fullmatch(code)
    if not match or int(match[2]) < 1:
        raise ValueError("Código inválido: " + str(code))
    return match[1], int(match[2])


def row_key(row):
    return row["record_page"]["source_key"]


def descriptor(path, data, **extra):
    return dict(path=path, size_bytes=len(data), sha256=digest(data), **extra)


def read_ref(root, ref, limit=MAX_INDEX):
    data = safe(root, ref["path"]).read_bytes()
    if len(data) > limit or len(data) != ref["size_bytes"] or digest(data) != ref["sha256"]:
        raise ValueError("Referência divergente: " + ref["path"])
    return json.loads(data)


def validate_rows(bank, campaign_id=None):
    if not isinstance(bank.get("campaign_id"), str) or not bank["campaign_id"].strip():
        raise ValueError("Identidade da campanha ausente no banco")
    if campaign_id is not None and bank["campaign_id"] != campaign_id:
        raise ValueError("Campanha incorreta")
    rows = bank["records"]
    ordinals = [r["ordinal"] for r in rows]
    if any(type(n) is not int or n < 1 for n in ordinals) or len(set(ordinals)) != len(rows):
        raise ValueError("Ordinais inválidos ou repetidos")
    if sorted(ordinals) != list(range(1, len(rows) + 1)):
        raise ValueError("Cobertura dos ordinais divergente")
    keys = [row_key(r) for r in rows]
    paths = [r["record_page"]["path"] for r in rows]
    if len(set(keys)) != len(rows) or len(set(paths)) != len(rows) or not all(keys):
        raise ValueError("Identidade física de linha repetida")
    confirmed = set()
    for row in rows:
        code_parts(row["properties"]["Código"])
        if row["properties"].get("Estado") == "Confirmado":
            if row["properties"]["Código"] in confirmed:
                raise ValueError("Duas linhas confirmadas para o mesmo código")
            confirmed.add(row["properties"]["Código"])
        if set(row["properties"]) != set(bank["columns"]):
            raise ValueError("Colunas incompletas")
        if not all(isinstance(v, str) for v in row["properties"].values()):
            raise ValueError("Tipo de propriedade incompatível")
        path = PurePosixPath(row["record_page"]["path"])
        if not str(path).startswith("controle/identidades/") or ".." in path.parts:
            raise ValueError("Página fora do banco")
    if bank.get("row_count") != len(rows):
        raise ValueError("Contagem divergente")


def build(bank, legacy_ref, prior=None):
    """Transformação pura. Preserva cada objeto e limites de faixas já adotadas."""
    validate_rows(bank)
    campaign_id = bank["campaign_id"]
    files = {}
    groups = defaultdict(list)
    for row in bank["records"]:
        prefix, number = code_parts(row["properties"]["Código"])
        groups[prefix].append((number, row))
    manifest = dict(schema_version="2.0", kind="rpg.identity_registry",
                    campaign_id=campaign_id, database_id=bank["database_id"],
                    row_count=len(bank["records"]), max_ordinal=len(bank["records"]),
                    metadata={k: copy.deepcopy(v) for k, v in bank.items() if k != "records"},
                    limits=dict(data_bytes=MAX_DATA, index_bytes=MAX_INDEX),
                    partition_policy=dict(numeric_window=WINDOW, overflow="local_split"),
                    legacy=legacy_ref, prefixes=[])

    def emit(path, obj, limit=MAX_INDEX):
        data = dumps(obj)
        if len(data) > limit:
            raise ValueError("Limite excedido: " + path)
        files[path] = data
        return descriptor(path, data)

    for prefix in sorted(groups):
        numbered = groups[prefix]
        ranges = list((prior or {}).get(prefix, []))
        assigned = set()
        for a, b in ranges:
            for n, _ in numbered:
                if a <= n <= b:
                    assigned.add(n)
        for n, _ in numbered:
            if n not in assigned:
                a = ((n - 1) // WINDOW) * WINDOW + 1
                bounds = (a, a + WINDOW - 1)
                if any(not (bounds[1] < x or bounds[0] > y) for x, y in ranges):
                    raise ValueError("Faixas anteriores incompatíveis")
                ranges.append(bounds)
                assigned.update(k for k, _ in numbered if bounds[0] <= k <= bounds[1])
        refs = []

        def split(a, b, records):
            obj = dict(schema_version="2.0", kind="rpg.identity_shard",
                       campaign_id=campaign_id, database_id=bank["database_id"],
                       prefix=prefix, start=a, end=b,
                       records=sorted(records, key=lambda r: r["ordinal"]))
            data = dumps(obj)
            if len(data) > MAX_DATA:
                if a == b:
                    raise ValueError("Um número/registro excede o teto; requer revisão explícita de esquema")
                middle = (a + b) // 2
                left = [r for r in records if code_parts(r["properties"]["Código"])[1] <= middle]
                right = [r for r in records if code_parts(r["properties"]["Código"])[1] > middle]
                # Intervalos vazios preservam roteamento estável após divisão.
                split(a, middle, left)
                split(middle + 1, b, right)
                return
            path = f"controle/identidades/registros/{prefix}/{a:06d}-{b:06d}.json"
            files[path] = data
            refs.append(descriptor(path, data, start=a, end=b, rows=len(records)))

        for a, b in sorted(ranges):
            split(a, b, [r for n, r in numbered if a <= n <= b])
        pages = []
        for start in range(0, len(refs), 100):
            part = refs[start:start + 100]
            path = f"controle/identidades/manifestos/{prefix}/faixas-{start // 100 + 1:04d}.json"
            ref = emit(path, dict(schema_version="2.0", kind="rpg.identity_ranges",
                                  prefix=prefix, shards=part))
            ref.update(start=part[0]["start"], end=part[-1]["end"],
                       rows=sum(x["rows"] for x in part))
            pages.append(ref)
        prefix_path = f"controle/identidades/manifestos/{prefix}.json"
        pref = emit(prefix_path, dict(schema_version="2.0", kind="rpg.identity_prefix",
                                    prefix=prefix, pages=pages))
        pref.update(prefix=prefix, rows=len(numbered))
        manifest["prefixes"].append(pref)
    emit(ROOT, manifest)
    emit(LEGACY, dict(schema_version="2.0", kind="rpg.registry_redirect",
                     campaign_id=campaign_id, manifest=ROOT, legacy=legacy_ref,
                     notice="Descritor: usar o manifesto v2; eventual legado não é estado atual."))
    return files


class Registry:
    def __init__(self, root):
        self.root = Path(root)
        self.campaign_id = campaign_for(root)
        self.read_paths = []
        manifest_path = safe(root, ROOT)
        if manifest_path.exists():
            raw = manifest_path.read_bytes()
            if len(raw) > MAX_INDEX:
                raise ValueError("Manifesto excede o teto")
            self.manifest = json.loads(raw)
            if self.manifest.get("kind") != "rpg.identity_registry" or self.manifest.get("schema_version") != "2.0":
                raise ValueError("Manifesto não suportado")
            if self.manifest.get("campaign_id") != self.campaign_id:
                raise ValueError("Campanha incorreta")
            redirect = json.loads(safe(root, LEGACY).read_bytes())
            if (redirect.get("kind") != "rpg.registry_redirect" or redirect.get("manifest") != ROOT
                    or redirect.get("campaign_id") != self.campaign_id):
                raise ValueError("Descritor de compatibilidade divergente")
            self.old = None
        else:
            raise ValueError("Manifesto canônico v2 ausente; legado não é estado vigente")

    def _read(self, ref, limit=MAX_INDEX):
        self.read_paths.append(ref["path"])
        return read_ref(self.root, ref, limit)

    def shard_refs(self, prefix=None, number=None):
        seen = set()
        for pref in self.manifest["prefixes"]:
            if pref["prefix"] in seen:
                raise ValueError("Prefixo repetido")
            seen.add(pref["prefix"])
            if prefix is not None and pref["prefix"] != prefix:
                continue
            p = self._read(pref)
            if p.get("kind") != "rpg.identity_prefix" or p.get("schema_version") != "2.0" or p.get("prefix") != pref["prefix"]:
                raise ValueError("Manifesto de prefixo incompatível")
            previous = 0
            for page_ref in p["pages"]:
                if page_ref["start"] <= previous or page_ref["end"] < page_ref["start"]:
                    raise ValueError("Faixas de páginas sobrepostas")
                previous = page_ref["end"]
                if number is not None and not page_ref["start"] <= number <= page_ref["end"]:
                    continue
                page = self._read(page_ref)
                if page.get("kind") != "rpg.identity_ranges" or page.get("schema_version") != "2.0" or page.get("prefix") != pref["prefix"]:
                    raise ValueError("Página de faixas incompatível")
                end = page_ref["start"] - 1
                for ref in page["shards"]:
                    if ref["start"] <= end or ref["end"] < ref["start"]:
                        raise ValueError("Faixas sobrepostas")
                    end = ref["end"]
                    if number is None or ref["start"] <= number <= ref["end"]:
                        yield pref["prefix"], ref

    def records(self, code=None):
        if self.old is not None:
            rows = self.old["records"]
            return copy.deepcopy([r for r in rows if code is None or r["properties"]["Código"] == code])
        prefix, number = code_parts(code) if code else (None, None)
        rows = []
        for p, ref in self.shard_refs(prefix, number):
            shard = self._read(ref, MAX_DATA)
            if (shard.get("kind") != "rpg.identity_shard" or shard.get("schema_version") != "2.0"
                    or shard.get("campaign_id") != self.campaign_id or shard.get("prefix") != p
                    or shard.get("start") != ref["start"] or shard.get("end") != ref["end"]
                    or shard.get("database_id") != self.manifest["database_id"]
                    or len(shard["records"]) != ref["rows"]):
                raise ValueError("Fragmento fora do contrato")
            for row in shard["records"]:
                rp, n = code_parts(row["properties"]["Código"])
                if rp != p or not ref["start"] <= n <= ref["end"]:
                    raise ValueError("Registro na faixa errada")
                if code is None or row["properties"]["Código"] == code:
                    rows.append(row)
        return sorted(rows, key=lambda r: r["ordinal"])

    def export(self):
        if self.old is not None:
            return copy.deepcopy(self.old)
        result = copy.deepcopy(self.manifest["metadata"])
        result["records"] = self.records()
        validate_rows(result, self.campaign_id)
        if len(result["records"]) != self.manifest["row_count"] or self.manifest["max_ordinal"] != len(result["records"]):
            raise ValueError("Manifesto incompleto")
        return result

    def ranges(self):
        result = defaultdict(list)
        if self.manifest:
            for prefix, ref in self.shard_refs():
                result[prefix].append((ref["start"], ref["end"]))
        return dict(result)

    def locate(self, ordinal=None, source_key=None):
        if (ordinal is None) == (source_key is None):
            raise ValueError("Selecionar ordinal ou source_key")
        if self.old is not None:
            return [r for r in self.old["records"] if
                    (r["ordinal"] == ordinal if ordinal is not None else row_key(r) == source_key)]
        from indices_particionados import read_index
        name = "identidades-por-ordinal.json" if ordinal is not None else "identidades-por-origem.json"
        key = str(ordinal) if ordinal is not None else source_key
        values = read_index(self.root, name, key)["entries"].get(key, [])
        if not values:
            if ordinal is not None and ordinal > self.manifest["max_ordinal"]:
                return []
            if ordinal is not None:
                raise ValueError("Índice de ordinal incompleto")
            # Ausência em índice derivado não prova inexistência.
            return [r for r in self.records() if row_key(r) == source_key]
        result = []
        for value in values:
            matches = [r for r in self.records(value["code"]) if
                       (r["ordinal"] == ordinal if ordinal is not None else row_key(r) == source_key)]
            if not matches:
                raise ValueError("Localizador divergente do banco")
            result.extend(matches)
        return result


def catalogs(bank, bank_name="identidades", bank_path=ROOT):
    result = {}
    rows = sorted(bank["records"], key=lambda r: r["ordinal"])
    for i in range(0, len(rows), 50):
        path = f"controle/catalogos/{bank_name}/pagina-{i // 50 + 1:04d}.json"
        value = dict(campaign_id=bank["campaign_id"], database_id=bank["database_id"],
                     derived=True, bank_path=bank_path,
                     records=[dict(ordinal=r["ordinal"], key=r["properties"][bank["columns"][0]],
                                   record_page=r["record_page"]) for r in rows[i:i + 50]])
        data = dumps(value)
        if len(data) > MAX_INDEX:
            raise ValueError("Catálogo excede o teto")
        result[path] = data
    return result


def identity_entries(bank):
    entries = defaultdict(list)
    for row in bank["records"]:
        p = row["properties"]
        entries[p["Código"]].append(dict(
            record_page=row["record_page"], state=p.get("Estado"),
            target_physical_raw=p.get("ID físico"), target_url_raw=p.get("URL físico"),
            references=row["resolved_references"], owner_raw=p.get("Proprietário"),
            proof_raw=p.get("Prova")))
    return dict(entries)


def identity_locators(bank, field):
    entries = {}
    for row in bank["records"]:
        key = str(row["ordinal"]) if field == "ordinal" else row_key(row)
        entries[key] = [dict(code=row["properties"]["Código"], ordinal=row["ordinal"],
                             source_key=row_key(row), path=row["record_page"]["path"])]
    return dict(scope="Localizadores derivados; confirmar no registro canônico", entries=entries)


def navigation_entries(rows):
    result = defaultdict(lambda: defaultdict(list))
    for row in rows:
        p = row["record_page"]
        code = row["properties"]["Código"]
        ref = dict(source_key=p["source_key"], path=p["path"], title=code, reserved=False,
                   basis="cadastro documental; menção não comprova fato ou conhecimento")
        result["por-codigo.json"][code].append(ref)
        result["por-nome.json"][code].append(ref)
        result["por-tipo.json"][row["properties"]["Classe"]].append(ref)
        result["por-componente.json"]["Controle"].append(ref)
        text = json.dumps({"properties": row["properties"], "references": row["resolved_references"]}, ensure_ascii=False)
        for prefix, name in (("SES", "sessao"), ("AVT", "aventura"), ("OPR", "operacao")):
            for key in sorted(set(re.findall(prefix + r"-[0-9]{6}", text))):
                result["por-" + name + ".json"][key].append(ref)
    return {name: dict(entries) for name, entries in result.items()}


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[1])
    cli.add_argument("--codigo")
    cli.add_argument("--ordinal", type=int)
    cli.add_argument("--source-key")
    cli.add_argument("--exportar", type=Path)
    cli.add_argument("--completo", action="store_true", help="Inclui provas; somente consulta administrativa autorizada")
    args = cli.parse_args()
    registry = Registry(args.repo)
    if args.exportar:
        if args.exportar.resolve().is_relative_to(args.repo.resolve()):
            raise ValueError("Exportação deve ficar fora do repositório")
        args.exportar.write_bytes(dumps(registry.export()))
        print(json.dumps(dict(exported=str(args.exportar))))
    elif args.codigo or args.ordinal is not None or args.source_key:
        rows = registry.records(args.codigo) if args.codigo else registry.locate(args.ordinal, args.source_key)
        result = rows if args.completo else [dict(ordinal=r["ordinal"], codigo=r["properties"]["Código"],
                estado=r["properties"]["Estado"], record_page=r["record_page"]) for r in rows]
        print(json.dumps(dict(records=result, read_paths=registry.read_paths), ensure_ascii=False, indent=2))
    else:
        cli.error("Usar --codigo, --ordinal, --source-key ou --exportar")


if __name__ == "__main__":
    main()
