"""MT04: precondições de identidade e revisão; falha fechada sem prova humana."""
import json
import re
import subprocess
from pathlib import Path
from .contratos import ROOT

CAMPAIGN = "1f5b0631-cee3-42a1-aa4a-b7fb67453163"
REPOSITORY = "renatoemydio/O-Trono-das-Cinco-Chamas"

def require(condition, message):
    if not condition:
        raise ValueError(message)

def git(*args, root=ROOT):
    return subprocess.check_output(["git", *args], cwd=root, text=True).strip()

def validate_preconditions(request, path, *, approval_verifier=None, root=ROOT):
    """Verifier independente obrigatório; texto do pedido não prova autorização.
    O adaptador de prova persistente será integrado antes de habilitar execução.
    """
    root = Path(root).resolve()
    entry = json.loads((root / "configuracao/entrada-operacional.json").read_text(encoding="utf-8"))
    require(entry["campaign_id"] == request["campaign_id"] == CAMPAIGN, "Campanha divergente")
    require(entry["repository"]["full_name"] == REPOSITORY and entry["repository"]["operational_branch"] == "main", "Vínculo divergente")
    session = request["session"]
    require(isinstance(session, str) and re.fullmatch(r"SES-[0-9]{6}", session), "Sessão inválida")
    relative = Path(path).resolve().relative_to(root).as_posix()
    require(re.fullmatch(r"historico/" + session + r"/pedidos-cp3/[^/]+\.json", relative), "Caminho do pedido divergente")
    require((root / "historico" / session).is_dir(), "Sessão inexistente")
    require(request["author"] == "Mestre" and isinstance(request["cause"], str) and request["cause"].strip(), "Autoria ou causa inválida")
    require(request["schema_version"] == "1.0", "Versão inválida")
    auth = request["authorization"]
    require(isinstance(auth, dict) and all(isinstance(auth.get(k), str) and auth[k].strip() for k in ("reference", "approved_by")), "Autorização ausente")
    base = request["expected_commit"]
    cp2 = request["cp2"]["approved_commit"]
    for revision in (base, cp2):
        require(isinstance(revision, str) and re.fullmatch(r"[0-9a-f]{40}", revision), "Revisão inválida")
    head = git("rev-parse", "HEAD", root=root)
    require(not git("status", "--porcelain", root=root), "Checkout alterado")
    require(git("rev-parse", "refs/heads/main", root=root) == head, "Checkout não corresponde a main")
    require(git("rev-parse", head + "^", root=root) == base, "Base desatualizada ou pedido não isolado")
    require(git("diff", "--name-status", base, head, root=root) == "A\t" + relative, "Alterações além do pedido")
    require(git("merge-base", cp2, base, root=root) == cp2, "CP2 não ancestral")
    require(json.loads(git("show", head + ":" + relative, root=root)) == request, "Pedido não corresponde ao commit")
    require(callable(approval_verifier), "Verificador independente de autorização indisponível")
    require(approval_verifier(request, head) is True, "Autorização ou aceite anterior não comprovado")
    return {"session": session, "base": base, "head": head, "request_path": relative}
