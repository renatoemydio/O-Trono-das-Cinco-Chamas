"""MT05: leitura estritamente binária do original CP1."""
import hashlib
import re
import subprocess
from pathlib import Path
from .contratos import ROOT
from .validacao import require

def git_bytes(root, *args):
    return subprocess.check_output(["git", *args], cwd=root)

def validate_original(request, *, root=ROOT):
    root = Path(root).resolve()
    session = request["session"]
    require(isinstance(session, str) and re.fullmatch(r"SES-[0-9]{6}", session), "Sessão inválida")
    cp2 = request["cp2"]
    source = f"historico/{session}/transcricoes/cp1-01/original.md"
    require(cp2["source_path"] == source, "Caminho oficial CP1 divergente")
    expected = cp2["source_sha256"]
    revision = cp2["approved_commit"]
    require(isinstance(expected, str) and re.fullmatch(r"[0-9a-f]{64}", expected), "SHA-256 inválido")
    require(isinstance(revision, str) and re.fullmatch(r"[0-9a-f]{40}", revision), "Revisão inválida")
    target = root / source
    require(target.resolve() == target and target.is_file(), "Original ausente ou caminho indireto")
    raw = target.read_bytes()
    require(bool(raw), "Original vazio")
    require(hashlib.sha256(raw).hexdigest() == expected, "SHA-256 do original divergente")
    approved = git_bytes(root, "show", revision + ":" + source)
    current = git_bytes(root, "show", "HEAD:" + source)
    require(raw == approved == current, "Bytes do original divergentes da revisão aprovada ou HEAD")
    return {"source": source, "sha256": expected, "approved_commit": revision, "size_bytes": len(raw)}
