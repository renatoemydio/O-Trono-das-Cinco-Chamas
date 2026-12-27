"""Carregamento do contrato publicado; validação semântica em etapas posteriores."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CONTRACT = ROOT / "implantacao/cp3/CONTRATO-PEDIDO.md"

def load_schema():
    return json.loads(CONTRACT.read_text(encoding="utf-8").split("```json\n", 1)[1].split("```", 1)[0])

def load_request(path):
    with Path(path).open(encoding="utf-8") as stream:
        request = json.load(stream)
    if not isinstance(request, dict):
        raise ValueError("Pedido deve ser objeto JSON")
    return request
