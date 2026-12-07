"""Leituras locais de um corte obtido pelo conector GitHub, sem Git ou rede."""
from collections import defaultdict
from contextlib import contextmanager
from contextvars import ContextVar
from hashlib import sha1
import json
from pathlib import Path, PurePosixPath
import re


_active = ContextVar("corte_conector", default=None)
_sha = re.compile(r"[0-9a-f]{40}\Z")
_modes = {"100644": "blob", "100755": "blob", "120000": "blob",
          "040000": "tree", "160000": "commit"}
_regular = {"100644", "100755"}


class ConnectorEvidenceMissing(ValueError):
    """Os objetos ainda precisam ser recuperados no conector."""


def object_sha(kind, data):
    return sha1(kind.encode() + b" " + str(len(data)).encode() + b"\0" + data).hexdigest()


def snapshot_path(name):
    path = PurePosixPath(name)
    if (not path.parts or path.is_absolute() or str(path) != name or ".." in path.parts
            or ".git" in path.parts or "\\" in name or "\0" in name):
        raise ValueError("Caminho inválido no corte: " + name)
    return path


def verify_tree(raw):
    if raw.get("truncated") is not False or not _sha.fullmatch(raw.get("sha", "")):
        raise ValueError("Árvore do conector incompleta ou inválida")
    entries = {}
    directories = defaultdict(list)
    for row in raw["tree"]:
        path = snapshot_path(row["path"])
        mode, kind, sha = row["mode"], row["type"], row["sha"]
        if _modes.get(mode) != kind or not _sha.fullmatch(sha) or str(path) in entries:
            raise ValueError("Entrada Git inválida ou duplicada: " + str(path))
        entries[str(path)] = (mode, sha)
        directories[str(path.parent)].append((path.name.encode(), mode, sha))
    trees = {".": raw["sha"], **{p: sha for p, (mode, sha) in entries.items() if mode == "040000"}}
    if directories.keys() - trees.keys():
        raise ValueError("Diretório sem objeto de árvore")
    for path, sha in trees.items():
        children = sorted(directories.get(path, ()), key=lambda x: x[0] + (b"/" if x[1] == "040000" else b""))
        data = b"".join(mode.lstrip("0").encode() + b" " + name + b"\0" + bytes.fromhex(child)
                        for name, mode, child in children)
        if object_sha("tree", data) != sha:
            raise ValueError("SHA da árvore não confere: " + path)
    return entries


class ConnectorCut:
    def __init__(self, root, manifest, expected_commit):
        self.root = Path(root).resolve()
        manifest = Path(manifest).resolve()
        value = json.loads(manifest.read_bytes())
        self.head = expected_commit
        self.revisions = {}
        self.history = value.get("receipt_history", {})
        self._add(value["current"], self.root, self.head)
        for item in value.get("revisions", []):
            commit = item["commit"]["sha"]
            if not _sha.fullmatch(commit) or commit in self.revisions:
                raise ValueError("Revisão histórica inválida ou repetida")
            self._add(item, manifest.parent / "revisoes" / commit, commit)

    def _add(self, item, root, commit):
        tree = item["tree"]
        if item["commit"]["sha"] != commit or item["commit"]["tree"]["sha"] != tree["sha"]:
            raise ValueError("Árvore divergente do commit " + commit)
        self.revisions[commit] = (root, verify_tree(tree))

    def _index(self, revision):
        if revision not in self.revisions:
            raise ConnectorEvidenceMissing("Recupere a árvore do commit pelo conector: " + revision)
        return self.revisions[revision]

    def entries(self, revision, paths):
        _, index = self._index(revision)
        return {p: index[p][1] if index[p][0] in _regular else None for p in paths if p in index}

    def file(self, revision, path):
        root, index = self._index(revision)
        local = root / snapshot_path(path)
        if any(p.is_symlink() for p in [local, *local.parents]):
            raise ValueError("Link simbólico recusado: " + path)
        entry = index.get(path)
        if entry is None:
            if local.exists():
                raise ValueError("Arquivo local não pertence ao corte: " + path)
            return local
        mode, sha = entry
        if mode not in _regular:
            raise ValueError("O caminho não é um arquivo Git regular: " + path)
        if not local.is_file():
            raise ConnectorEvidenceMissing("Recupere os bytes pelo conector: " + revision + ":" + path)
        if object_sha("blob", local.read_bytes()) != sha:
            raise ValueError("Recupere os bytes exatos pelo conector: " + revision + ":" + path)
        return local

    def unchanged(self, path, data):
        snapshot_path(path)
        entries = self.entries(self.head, [path])
        if path in entries and entries[path] is None:
            raise ValueError("O caminho não é um arquivo Git regular: " + path)
        return entries.get(path) == object_sha("blob", data)

    def introductions(self, path):
        evidence = self.history.get(path)
        if evidence is None or evidence.get("head") != self.head:
            raise ConnectorEvidenceMissing("Recupere o histórico do recibo pelo conector: " + path)
        # A lista vem da rota commits?sha=<head>&path=<path>; o detalhe do
        # candidato confirma que o recibo foi criado naquele commit.
        candidates = {row["sha"] for row in evidence["commits"]}
        for commit in evidence["details"]:
            revision = commit["sha"]
            if revision not in candidates:
                raise ValueError("Commit de recibo fora do histórico consultado")
            if any(f["filename"] == path and f["status"] == "added" for f in commit["files"]):
                yield revision, [p["sha"] for p in commit["parents"]]


@contextmanager
def connector_cut(root, manifest, expected_commit):
    cut = ConnectorCut(root, manifest, expected_commit) if manifest else None
    token = _active.set(cut)
    try:
        yield
    finally:
        _active.reset(token)


def active_cut(root):
    cut = _active.get()
    return cut if cut is not None and Path(root).resolve() == cut.root else None
