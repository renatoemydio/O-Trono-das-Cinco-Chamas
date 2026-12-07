#!/usr/bin/env python3
"""Calculate a site transition with its exact rules bundle; never writes remotely."""
import argparse
import base64
import copy
import gzip
import hashlib
import json
import os
import pathlib
import re
import sys
import tempfile
import zipfile
from datetime import datetime, timezone

META = ('ficha_id', 'revision', 'scope', 'engine_hash', 'state_hash')
LABELS = {
    'resource_restore': 'Recuperação de usos solicitada.',
    'preparation_preset_save': 'Configuração da preparação salva a pedido.',
    'preparation_preset_rename': 'Configuração da preparação renomeada a pedido.',
    'preparation_preset_delete': 'Configuração da preparação excluída a pedido.',
    'preparation_preset_apply': 'Configuração da preparação aplicada a pedido.',
}


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=False, allow_nan=False)


def digest(value):
    return hashlib.sha256(canonical(value).encode()).hexdigest()


def pointer(key):
    return str(key).replace('~', '~0').replace('/', '~1')


def equal(before, after):
    # Python considers 1 == True; JSON and the Site correctly distinguish them.
    if type(before) is not type(after):
        return False
    if isinstance(before, dict):
        return before.keys() == after.keys() and all(equal(value, after[key]) for key, value in before.items())
    if isinstance(before, list):
        return len(before) == len(after) and all(equal(a, b) for a, b in zip(before, after))
    return before == after


def diff(before, after, path='', replace_whole=frozenset()):
    if equal(before, after):
        return []
    if path in replace_whole:
        return [{'op': 'replace', 'path': path, 'value': after}]
    if isinstance(before, dict) and isinstance(after, dict):
        result = []
        for key in sorted(before.keys() - after.keys()):
            result.append({'op': 'remove', 'path': path + '/' + pointer(key)})
        for key in sorted(after.keys() - before.keys()):
            result.append({'op': 'add', 'path': path + '/' + pointer(key), 'value': after[key]})
        for key in sorted(before.keys() & after.keys()):
            result.extend(diff(before[key], after[key], path + '/' + pointer(key), replace_whole))
        return result
    if isinstance(before, list) and isinstance(after, list):
        if len(after) >= len(before) and equal(before, after[:len(before)]):
            return [{'op': 'add', 'path': path + '/-', 'value': x} for x in after[len(before):]]
        if len(before) == len(after):
            return [op for i, (a, b) in enumerate(zip(before, after)) for op in diff(a, b, path + '/' + str(i), replace_whole)]
    if not path:
        raise ValueError('A troca integral de ficha não é uma operação do Mestre.')
    return [{'op': 'replace', 'path': path, 'value': after}]


def metadata(raw):
    if not isinstance(raw, dict) or any(k not in raw for k in META):
        raise ValueError('Metadados incompletos da ficha.')
    if type(raw['revision']) is not int or raw['revision'] < 0:
        raise ValueError('Revisão inválida.')
    if not isinstance(raw['ficha_id'], str) or not re.fullmatch(r'[A-Za-z0-9_-]{8,100}', raw['ficha_id']):
        raise ValueError('Identidade de ficha inválida.')
    if not isinstance(raw['scope'], str) or not raw['scope']:
        raise ValueError('Escopo inválido.')
    for key in ('engine_hash', 'state_hash'):
        if not isinstance(raw[key], str) or not re.fullmatch(r'[a-f0-9]{64}', raw[key]):
            raise ValueError('Assinatura inválida: ' + key)
    return {key: raw[key] for key in META}


def assemble(raw):
    """Accept one complete response or an unordered, complete array of parts."""
    if not isinstance(raw, list):
        metadata(raw)
        return raw
    if not raw:
        raise ValueError('Nenhuma parte recebida.')
    meta = metadata(raw[0])
    total = raw[0].get('partes')
    if type(total) is not int or total < 1 or len(raw) != total:
        raise ValueError('Reúna todas as partes da mesma revisão antes de calcular.')
    parts = {}
    for entry in raw:
        if metadata(entry) != meta or entry.get('partes') != total or entry.get('encoding') != 'gzip+base64':
            raise ValueError('Partes de ficha, revisão ou motor diferentes.')
        index = entry.get('parte')
        if type(index) is not int or not 0 <= index < total or index in parts:
            raise ValueError('Parte repetida ou fora da sequência.')
        if not isinstance(entry.get('state_base64'), str):
            raise ValueError('Parte compactada ausente.')
        parts[index] = entry['state_base64']
    return {**meta, 'encoding': 'gzip+base64', 'parte': 0, 'partes': 1,
            'state_base64': ''.join(parts[i] for i in range(total))}


def apply_patch(state, patch):
    """Same bounded add/remove/replace contract as the Site's incremental read."""
    if not isinstance(patch, list) or len(patch) > 4096:
        raise ValueError('Quantidade de alterações incrementais inválida.')
    result = copy.deepcopy(state)
    for item in patch:
        if not isinstance(item, dict) or set(item) - {'op', 'path', 'value'}:
            raise ValueError('Alteração incremental inválida.')
        op, path = item.get('op'), item.get('path')
        if op not in ('add', 'remove', 'replace') or (op == 'remove') == ('value' in item):
            raise ValueError('Operação incremental inválida.')
        if not isinstance(path, str) or not path.startswith('/') or len(path) > 2000 or re.search(r'~(?![01])', path):
            raise ValueError('Caminho incremental inválido.')
        keys = [key.replace('~1', '/').replace('~0', '~') for key in path[1:].split('/')]
        if any(key in ('__proto__', 'prototype', 'constructor') for key in keys):
            raise ValueError('Chave incremental recusada.')

        def index(key, size, adding=False):
            if adding and key == '-':
                return size
            if not re.fullmatch(r'0|[1-9][0-9]*', key):
                raise ValueError('Índice incremental inválido.')
            number = int(key)
            if number > size or (number == size and not adding):
                raise ValueError('Índice incremental fora da lista.')
            return number

        target = result
        for key in keys[:-1]:
            if isinstance(target, list):
                target = target[index(key, len(target))]
            elif isinstance(target, dict) and key in target:
                target = target[key]
            else:
                raise ValueError('Caminho incremental ausente.')
        key = keys[-1]
        if isinstance(target, list):
            number = index(key, len(target), op == 'add')
            if op == 'add':
                target.insert(number, copy.deepcopy(item['value']))
            elif op == 'remove':
                target.pop(number)
            else:
                target[number] = copy.deepcopy(item['value'])
        elif isinstance(target, dict):
            if op != 'add' and key not in target:
                raise ValueError('Campo incremental ausente.')
            if op == 'remove':
                del target[key]
            else:
                target[key] = copy.deepcopy(item['value'])
        else:
            raise ValueError('Destino incremental inválido.')
    return result


def decode(raw, base_cache=None):
    raw = assemble(raw)
    if raw.get('requires_full'):
        raise ValueError('O site exige nova leitura completa; não use a cópia local para gravar.')
    if raw.get('encoding') == 'json-patch-v1':
        if base_cache is None:
            raise ValueError('Leitura incremental exige --base-cache conferido; obtenha estado completo.')
        base = assemble(base_cache)
        if base.get('encoding') == 'json-patch-v1':
            raise ValueError('A cópia base deve conter um estado completo conferido.')
        if any(raw[k] != base[k] for k in ('ficha_id', 'scope', 'engine_hash')):
            raise ValueError('Ficha, escopo ou motor mudou; obtenha estado completo.')
        if (type(raw.get('base_revision')) is not int or raw['base_revision'] != base['revision']
                or raw.get('base_hash') != base['state_hash'] or raw['revision'] < base['revision']):
            raise ValueError('A leitura incremental não corresponde à revisão da cópia local.')
        state = apply_patch(decode(base)[1], raw.get('patch'))
    else:
        if raw.get('partes', 1) != 1 or raw.get('parte', 0) != 0:
            raise ValueError('Reúna todas as partes da mesma revisão antes de calcular.')
        if 'state_base64' in raw:
            if raw.get('encoding') != 'gzip+base64':
                raise ValueError('Codificação de estado desconhecida.')
            state = json.loads(gzip.decompress(base64.b64decode(raw['state_base64'], validate=True)))
        elif 'state' in raw and raw.get('encoding') in (None, 'json'):
            state = raw['state']
        else:
            raise ValueError('Estado completo ausente ou codificação desconhecida.')
    if digest(state) != raw['state_hash']:
        raise ValueError('O estado recebido não confere com sua assinatura.')
    return metadata(raw), state


def engine(bundle, expected):
    if hashlib.sha256(bundle.read_bytes()).hexdigest() != expected:
        raise ValueError('O motor do Mestre difere do motor publicado. Atualize a integração.')
    temp = tempfile.TemporaryDirectory(prefix='mestre-engine-')
    try:
        with zipfile.ZipFile(bundle) as archive:
            for entry in archive.infolist():
                path = pathlib.PurePosixPath(entry.filename)
                if path.is_absolute() or '..' in path.parts:
                    raise ValueError('Caminho de motor inválido.')
            archive.extractall(temp.name)
        sys.path[:0] = [temp.name, str(pathlib.Path(temp.name) / 'nucleo')]
        from dominio import apply_command, validate, view
        from ficha35.validation_cache import WorldValidationCache, reuse_validations
        return apply_command, validate, view, WorldValidationCache, reuse_validations, temp
    except Exception:
        temp.cleanup()
        raise


def select_bundle(expected):
    """Select an installed exact-match bundle during safe engine transitions."""
    assets = pathlib.Path(__file__).resolve().parents[1] / 'assets'
    candidates = [assets / 'regras.zip', *sorted(assets.glob('regras-*.zip'))]
    for bundle in candidates:
        if bundle.is_file() and hashlib.sha256(bundle.read_bytes()).hexdigest() == expected:
            return bundle
    raise ValueError('Nenhum motor instalado corresponde ao motor publicado. Atualize a integração.')


def audit_reason(command):
    reason = command.get('reason')
    if reason is None or reason == '':
        reason = LABELS.get(command['action'], 'Operação solicitada: ' + command['action'] + '.')
    if not isinstance(reason, str) or not reason.strip() or len(reason.encode()) > 500:
        raise ValueError('A causa técnica deve ser breve, com até 500 bytes.')
    return reason


def calculate(meta, state, command, bundle):
    if state is None:
        raise ValueError('A ficha ainda não foi inicializada.')
    apply_command, validate, view, Cache, reuse, temp = engine(bundle, meta['engine_hash'])
    try:
        with reuse(Cache()):
            validate(state)
            if command is None:
                return view(state)
            if not isinstance(command, dict) or not isinstance(command.get('action'), str) or not isinstance(command.get('params'), dict):
                raise ValueError('Comando incompleto: request_id, action e params são obrigatórios.')
            request_id = command.get('request_id')
            if not isinstance(request_id, str) or not re.fullmatch(r'[A-Za-z0-9_-]{8,100}', request_id):
                raise ValueError('A chave causal deve conter 8–100 letras, números, _ ou -.')
            if command['action'] in ('undo', 'restore'):
                raise ValueError('Use os controles próprios do site para desfazer ou restaurar.')
            closing = command['action'] == 'session_consolidate'
            if closing and command['params'].get('cutRevision') != meta['revision']:
                raise ValueError('A revisão conferida no encerramento diverge da ficha lida.')
            reason = audit_reason(command)
            at = command.get('calculated_at') or datetime.now(timezone.utc).isoformat(timespec='milliseconds').replace('+00:00', 'Z')
            after = apply_command(state, command['action'], command['params'], request_id, at)
            validate(after)
            sections = frozenset({'/world/operacoes', '/world/movimentos'}) if closing else frozenset()
            patch = diff(state, after, replace_whole=sections)
            if not patch:
                raise ValueError('O comando não altera a ficha; nenhuma gravação foi preparada.')
            if len(patch) > 4096:
                raise ValueError('A alteração excede o limite da integração. Divida por ocorrências reais.')
            return {'ficha_id': meta['ficha_id'], 'request_id': request_id,
                    'expected_revision': meta['revision'], 'scope': meta['scope'], 'engine_hash': meta['engine_hash'],
                    'action': command['action'], 'params': command['params'], 'calculated_at': at,
                    'base_hash': meta['state_hash'], 'state_hash': digest(after), 'patch': patch, 'reason': reason}
    finally:
        temp.cleanup()


def write_json(path, value):
    with tempfile.NamedTemporaryFile(mode='w', encoding='utf-8', dir=path.parent, delete=False) as output:
        name = output.name
        try:
            output.write(canonical(value))
            output.flush()
        except Exception:
            os.unlink(name)
            raise
    try:
        os.replace(name, path)
    finally:
        if os.path.exists(name):
            os.unlink(name)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--raw', required=True, type=pathlib.Path, help='structuredContent completo, lista de partes ou leitura incremental')
    parser.add_argument('--command', type=pathlib.Path, help='JSON: request_id, action, params; reason técnica opcional')
    parser.add_argument('--output', required=True, type=pathlib.Path)
    parser.add_argument('--bundle', type=pathlib.Path, help='Motor específico; por padrão, seleciona um pacote instalado com o hash exato da ficha')
    parser.add_argument('--base-cache', type=pathlib.Path, help='Cópia completa conferida para leitura incremental')
    parser.add_argument('--cache-output', type=pathlib.Path, help='Guardar apenas o estado recebido e conferido, nunca o candidato ainda não gravado')
    args = parser.parse_args()
    try:
        raw = json.loads(args.raw.read_text(encoding='utf-8'))
        base = json.loads(args.base_cache.read_text(encoding='utf-8')) if args.base_cache else None
        meta, state = decode(raw, base)
        command = json.loads(args.command.read_text(encoding='utf-8')) if args.command else None
        result = calculate(meta, state, command, args.bundle or select_bundle(meta['engine_hash']))
        if args.cache_output and args.cache_output.resolve() == args.output.resolve():
            raise ValueError('A saída calculada e o cache confirmado precisam de arquivos distintos.')
        if args.cache_output:
            write_json(args.cache_output, {**meta, 'state': state})
        write_json(args.output, result)
        print(json.dumps({'ok': True, 'output': str(args.output), 'calculated_only': True,
                          'patch_count': len(result.get('patch', [])) if command else None}, ensure_ascii=False))
    except Exception as error:
        print(json.dumps({'ok': False, 'error': str(error)}, ensure_ascii=False))
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
