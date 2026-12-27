#!/usr/bin/env python3
"""Inicializa Controle vazio para campanha nova. Não emite identidades nem aplica efeitos."""
from __future__ import annotations

import argparse
import json
import uuid
from pathlib import Path

from adocao_metodo import ENTRY, MANIFEST, initial_method, manifest_record, with_manifest_record
from indices_particionados import build_index, project_identity_index
from registro_ids import ROOT, build, catalogs, dumps, identity_locators, safe

PREFIXOS = {
    "I": "Ocorrências", "NUC": "Núcleos", "FIC": "Fichas", "OPR": "Operações",
    "AVT": "Aventuras", "HIS": "Histórico", "LIV": "Livro", "PRP": "Preparação",
    "SES": "Sessões", "DOC": "Documentos", "EVT": "Eventos", "ATL": "Atlas",
    "T": "Mensagens",
}
COLUNAS_IDENTIDADE = ["Código", "Classe", "Estado", "ID físico", "Número", "Origem",
                      "Proprietário", "Prova", "URL físico"]
COLUNAS_CONTROLE = ["Código", "Classe", "Situação", "Proprietário", "Causa", "Prova"]


def inicializar(root: Path, campaign_id: str, nome: str):
    root = Path(root).resolve()
    if str(uuid.UUID(campaign_id)) != campaign_id or not nome.strip() or "\n" in nome or "\r" in nome:
        raise ValueError("Nome ou UUID inválido")
    entry_path = safe(root, ENTRY)
    if entry_path.exists() or safe(root, ROOT).exists():
        raise FileExistsError("A instância já possui entrada ou registro; não reinicializar")
    manifest_path = safe(root, MANIFEST)
    manifest_before = manifest_path.read_bytes() if manifest_path.exists() else None
    if manifest_record(manifest_before) is not None:
        raise FileExistsError("A instância já possui registro de adoção; não reinicializar")
    banco_id = "rpg:identidades:" + campaign_id
    bank = dict(schema_version="1.0", campaign_id=campaign_id, database_id=banco_id,
                title="Registro de IDs", columns=COLUNAS_IDENTIDADE, row_count=0, records=[])
    files = build(bank, legacy_ref=None)
    queue_records = []
    for ordinal, (prefixo, classe) in enumerate(PREFIXOS.items(), 1):
        path = f"controle/numeracao/{prefixo}.md"
        props = {"Classe": classe, "Conferência": "fila inicial vazia",
                 "Prefixo": prefixo, "Próximo disponível": "1", "Situação": "Livre",
                 "Último emitido": "0"}
        queue_records.append(dict(ordinal=ordinal, properties=props, raw_values=None,
                                  property_values={}, record_page=dict(source_key="git:" + path,
                                  path=path), operational_history=[]))
        files[path] = (f"# Fila {prefixo}\n\nNenhuma identidade emitida.\n").encode()
    queue = dict(schema_version="1.0", campaign_id=campaign_id, database_id="rpg:numeracao:" + campaign_id,
                 columns=list(queue_records[0]["properties"]), row_count=len(queue_records), records=queue_records)
    files["controle/numeracao/registros.json"] = dumps(queue)
    queue_catalog = catalogs(queue, "numeracao", "controle/numeracao/registros.json")
    files.update(queue_catalog)
    banks = [
        dict(name="Fila de numeração", database_id=queue["database_id"],
             path="controle/numeracao/registros.json", rows=len(queue_records)),
        dict(name="Registro de IDs", database_id=banco_id, path=ROOT, rows=0),
    ]
    for name, label in (("operacoes", "Operações e Efeitos"), ("vinculos", "Vínculos e Referências"),
                        ("pendencias", "Pendências e Conciliação")):
        path = f"controle/{name}/registros.json"
        database_id = f"rpg:{name}:{campaign_id}"
        files[path] = dumps(dict(schema_version="1.0", campaign_id=campaign_id,
                                 database_id=database_id, title=label,
                                 columns=COLUNAS_CONTROLE, row_count=0, records=[]))
        banks.append(dict(name=label, database_id=database_id, path=path, rows=0))
    cat = dict(derived=True, banks=[
        dict(database_id=queue["database_id"], path="controle/numeracao/registros.json",
             rows=len(queue_records), pages=sorted(queue_catalog)),
        dict(database_id=banco_id, path=ROOT, rows=0, pages=[]),
        *[dict(database_id=b["database_id"], path=b["path"], rows=0, pages=[])
          for b in banks[2:]],
    ])
    files["controle/catalogos/manifesto.json"] = dumps(cat)
    index_data = {
        "identidades-logicas.json": project_identity_index(bank),
        "identidades-por-ordinal.json": identity_locators(bank, "ordinal"),
        "identidades-por-origem.json": identity_locators(bank, "source_key"),
        "identidades-declaradas.json": {"scope": "Navegação derivada", "entries": {}},
    }
    for name in ("por-codigo", "por-nome", "por-tipo", "por-componente",
                 "por-sessao", "por-aventura", "por-operacao"):
        index_data[name + ".json"] = {"scope": "Navegação derivada; confirmar na fonte", "entries": {}}
    for name, data in index_data.items():
        files.update(build_index(name, data))
    entry = dict(
        schema_version="2.0", campaign_id=campaign_id, name=nome,
        identity_status="provisoria-criada-com-o-rascunho",
        repository=dict(full_name=None, operational_branch="main", status="nao-publicado"),
        owners=dict(documentos="repositorio-da-campanha", fichas=[],
                    midias=dict(location=None, verified=False)),
        components=dict(livro="livro/README.md", atlas="atlas/README.md",
                        aventuras="aventuras/README.md", nucleos="nucleos/README.md",
                        preparacao="preparacao/README.md", historico="historico/README.md"),
        routes=dict(configuracao="configuracao/CONFIGURACAO.md",
                    vinculacao="configuracao/operacional/VINCULACAO-E-FONTES.md",
                    procedimentos="configuracao/operacional/PROCEDIMENTOS.md",
                    controle="controle/README.md"),
        control_banks=banks,
        identity_storage=dict(schema_version="2.0", manifest=ROOT,
                              compatibility_descriptor="controle/identidades/registros.json",
                              namespace="rpg", validation="local-nao-homologado"),
        method=initial_method(),
        status=dict(preparacao="nao-iniciada", sessao=None, mechanical_effects=False))
    files[ENTRY] = dumps(entry)
    files[MANIFEST] = with_manifest_record(manifest_before, campaign_id, entry["method"])
    for name, data in files.items():
        p = safe(root, name)
        if p.exists() and not (name == MANIFEST and p.read_bytes() == manifest_before):
            raise FileExistsError(f"Destino já existe; não substituir: {name}")
    for name, data in files.items():
        p = safe(root, name)
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(data)
        if p.read_bytes() != data:
            raise OSError(f"Releitura divergente: {name}")
    return entry, len(files)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", required=True, type=Path)
    parser.add_argument("--campaign-id", required=True)
    parser.add_argument("--nome", required=True)
    args = parser.parse_args()
    entry, count = inicializar(args.repo, args.campaign_id, args.nome)
    print(json.dumps({"campaign_id": entry["campaign_id"], "files": count,
                      "emitted_ids": 0, "effect_execution": False}, ensure_ascii=False))


if __name__ == "__main__":
    main()
