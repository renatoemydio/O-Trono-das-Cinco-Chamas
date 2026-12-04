#!/usr/bin/env python3
"""Busca literal em blobs de um commit Git; não examina serviços ou semântica."""
from __future__ import annotations
import argparse
import hashlib
import json
import subprocess
from pathlib import Path


def git(root, *args):
    return subprocess.check_output(['git', '--no-replace-objects', '-C', str(root), *args],
                                   stderr=subprocess.PIPE)


def read_blob(batch, oid: str) -> bytes | None:
    object_id = oid.encode('ascii')
    batch.stdin.write(object_id + b'\n')
    batch.stdin.flush()
    header = batch.stdout.readline()
    if header == object_id + b' missing\n':
        return None
    fields = header.split()
    if (len(fields) != 3 or fields[:2] != [object_id, b'blob']
            or not fields[2].isdigit() or not header.endswith(b'\n')):
        raise OSError(f'Resposta inválida do Git ao ler o objeto {oid}')
    size = int(fields[2])
    raw = batch.stdout.read(size)
    if len(raw) != size or batch.stdout.read(1) != b'\n':
        raise OSError(f'Leitura incompleta do objeto Git {oid}')
    return raw


def search(root: Path, revision: str, terms: list[str]):
    root = root.resolve()
    if not terms or len(terms) > 8 or any(not x.strip() or '\n' in x for x in terms):
        raise ValueError('Informar de um a oito termos de uma linha')
    commit = git(root, 'rev-parse', '--verify', revision + '^{commit}').decode().strip()
    raw_tree = git(root, 'ls-tree', '-r', '-z', '--full-tree', commit)
    examined, excluded, matches = [], [], []
    complete = True
    folded_terms = [(term, term.casefold()) for term in terms]
    with subprocess.Popen(['git', '--no-replace-objects', '-C', str(root), 'cat-file', '--batch'],
                          stdin=subprocess.PIPE, stdout=subprocess.PIPE) as batch:
        for item in raw_tree.split(b'\0'):
            if not item:
                continue
            header, name = item.split(b'\t', 1)
            mode, kind, oid = header.decode().split()
            path = name.decode('utf-8', errors='surrogateescape')
            if mode not in {'100644', '100755'} or kind != 'blob':
                excluded.append(dict(path=path, reason='link, submódulo ou tipo não regular', git_object=oid))
                continue
            raw = read_blob(batch, oid)
            if raw is None:
                excluded.append(dict(path=path, reason='objeto Git indisponível', git_object=oid))
                complete = False
                continue
            if b'\0' in raw or raw.startswith(b'%PDF-') or raw.startswith(b'version https://git-lfs.github.com/spec/'):
                excluded.append(dict(path=path, reason='binário, PDF ou ponteiro LFS', git_object=oid))
                continue
            try:
                content = raw.decode('utf-8-sig')
            except UnicodeDecodeError:
                excluded.append(dict(path=path, reason='não UTF-8', git_object=oid))
                continue
            examined.append(dict(path=path, git_blob=oid, sha256=hashlib.sha256(raw).hexdigest()))
            for number, line in enumerate(content.splitlines(), 1):
                folded = line.casefold()
                for term, folded_term in folded_terms:
                    if folded_term in folded:
                        matches.append(dict(path=path, line=number, term=term))
        batch.stdin.close()
        returncode = batch.wait()
        if returncode:
            raise subprocess.CalledProcessError(returncode, batch.args)
    return dict(commit=commit, scope='blobs regulares de texto UTF-8 rastreados no commit',
                method='substring literal por linha; casefold; não normaliza acentos',
                terms=terms, examined=examined, excluded=excluded, matches=matches,
                complete_for_utf8_blobs=complete,
                warning='Não verifica PDFs, binários, LFS, links, submódulos, arquivos ausentes, serviços externos, significados ou sinônimos. Ausência é apenas para os termos e arquivos abrangidos.')


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--repo', type=Path, required=True)
    cli.add_argument('--commit', required=True)
    cli.add_argument('--termo', action='append', required=True)
    cli.add_argument('--saida', type=Path, required=True)
    args = cli.parse_args()
    root, target = args.repo.resolve(), args.saida.resolve()
    if target.is_relative_to(root) or target.exists():
        raise ValueError('Saída deve ser nova e fora do repositório examinado')
    try:
        result = search(root, args.commit, args.termo)
    except (OSError, subprocess.CalledProcessError) as error:
        cli.exit(1, f'Falha na leitura do Git. {error}\n')
    with target.open('x', encoding='utf-8') as output:
        json.dump(result, output, ensure_ascii=True, indent=2)
        output.write('\n')
    print(json.dumps(dict(commit=result['commit'], examined=len(result['examined']),
                          excluded=len(result['excluded']), matches=len(result['matches']), output=str(target))))
    if not result['complete_for_utf8_blobs']:
        cli.exit(1, 'Cobertura incompleta. Consulte os objetos Git indisponíveis no relatório.\n')


if __name__ == '__main__':
    main()
