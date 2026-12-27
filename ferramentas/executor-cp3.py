"""Entrada CLI CP3. MT03: inspeção somente; execução bloqueada."""
import argparse
import json
import subprocess
from cp3.validacao import validate_preconditions
from cp3.fontes import validate_original
from cp3.indice import validate_index
from cp3.cobertura import validate_coverage
from cp3.ocorrencias import validate_occurrences
from cp3.contratos import load_schema, load_request

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--schema", action="store_true")
    group.add_argument("--inspect", metavar="PEDIDO")
    group.add_argument("--check-preconditions", metavar="PEDIDO")
    group.add_argument("--check-original", metavar="PEDIDO")
    group.add_argument("--check-index", metavar="PEDIDO")
    group.add_argument("--check-coverage", metavar="PEDIDO")
    group.add_argument("--check-occurrences", metavar="PEDIDO")
    args = parser.parse_args(argv)
    try:
        schema = load_schema()
        if args.schema:
            print(json.dumps(schema, ensure_ascii=False, indent=2))
            return 0
        if args.check_occurrences:
            request = load_request(args.check_occurrences)
            index = validate_index(request)
            coverage = validate_coverage(request, index)
            result = validate_occurrences(request, index, coverage)
            print(json.dumps(result, ensure_ascii=False))
            return 0
        if args.check_coverage:
            request = load_request(args.check_coverage)
            result = validate_coverage(request, validate_index(request))
            print(json.dumps(dict(result, status="coverage_only", execution_enabled=False), ensure_ascii=False))
            return 0
        if args.check_index:
            result = validate_index(load_request(args.check_index))
            result.pop("messages")
            print(json.dumps(dict(result, status="index_only", execution_enabled=False), ensure_ascii=False))
            return 0
        if args.check_original:
            result = validate_original(load_request(args.check_original))
            print(json.dumps(dict(result, status="original_only", execution_enabled=False), ensure_ascii=False))
            return 0
        if args.check_preconditions:
            request = load_request(args.check_preconditions)
            validate_preconditions(request, args.check_preconditions)
            return 0
        request = load_request(args.inspect)
        print(json.dumps({"status": "inspection_only", "validated": False, "execution_enabled": False, "fields": sorted(request)}, ensure_ascii=False))
        return 0
    except (OSError, ValueError, IndexError, KeyError, TypeError, subprocess.CalledProcessError) as exc:
        parser.exit(2, f"Erro: {exc}\n")

if __name__ == "__main__":
    raise SystemExit(main())
