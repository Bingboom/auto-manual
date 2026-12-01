"""Import the published JA-TS05A-INSTALL US/en bundle from Hello-Docs, byte-exact.

The published version ``git-20261118-c777011a-install-web-r2`` was built from a
local-only source commit that no remote holds. Its only durable copy is the
Hello-Docs stored bundle ``docs/publish/sources/web/JA-TS05A-INSTALL/US/en/md``.
This script reads that tree at one Hello-Docs commit with ``git show`` and
writes:

* ``base/<stored path>.stored`` -- every non-asset file, byte-exact. The suffix
  keeps the copied ``manual.ir.json``/MyST out of repository corpus scans;
* ``web/en/assets/*`` -- the published artwork, byte-exact (not duplicated);
* ``base/provenance.json`` -- repository, commits and size/SHA-256 of every
  stored file.

Usage (from the repository root, with a Hello-Docs clone)::

    python manual_sources/JA-TS05A-INSTALL/US/en/git-20261130-c777011a-install-web-r3/import_stored_bundle.py \\
        --hello-docs ../hello-docs --commit 8eb906d7288c9ff9bd38cc9c760f60fa257cda6a
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import subprocess

PACKAGE = Path(__file__).resolve().parent
ROUTE = 'JA-TS05A-INSTALL/US/en/md'
STORED_ROOT = 'docs/publish/sources/web/' + ROUTE
PUBLISHED_VERSION = 'git-20261118-c777011a-install-web-r2'


def git(repo: Path, *args: str) -> bytes:
    return subprocess.run(['git', '-C', str(repo), *args], check=True, capture_output=True).stdout


def main(hello_docs: Path, commit: str) -> dict:
    commit = git(hello_docs, 'rev-parse', commit + '^{commit}').decode().strip()
    listed = git(hello_docs, 'ls-tree', '-r', '--name-only', '-z', commit, STORED_ROOT + '/')
    paths = sorted(p.decode() for p in listed.split(b'\0') if p)
    if not paths:
        raise ValueError('stored bundle not found at ' + commit)
    files = []
    for full in paths:
        relative = full.removeprefix(STORED_ROOT + '/')
        data = git(hello_docs, 'show', f'{commit}:{full}')
        target = (PACKAGE / 'web/en' / relative if relative.startswith('assets/')
                  else PACKAGE / 'base' / (relative + '.stored'))
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        files.append({'path': relative, 'size': len(data), 'sha256': hashlib.sha256(data).hexdigest(),
                      'copy': target.relative_to(PACKAGE).as_posix()})
    meta = json.loads((PACKAGE / 'base/publish_meta.json.stored').read_text(encoding='utf-8'))
    if meta['version'] != PUBLISHED_VERSION or meta['route'] != ROUTE:
        raise ValueError('stored bundle is not the expected published version')
    introduced = git(hello_docs, 'log', '-1', '--format=%H', commit, '--', STORED_ROOT).decode().strip()
    provenance = {
        'schema_version': 'stored-web-bundle-import/v1',
        'repository': 'Bingboom/Hello-Docs',
        'hello_docs_commit': commit,
        'last_changed_in': introduced,
        'stored_root': STORED_ROOT,
        'route': ROUTE,
        'published_version': meta['version'],
        'published_git_ref': meta['git_ref'],
        'published_git_ref_note': 'Local-only source commit, not present in any remote '
                                  '(code-as-doc/reviews/single_language_web_batch_2026-11-18.md).',
        'files': files,
    }
    (PACKAGE / 'base/provenance.json').write_text(
        json.dumps(provenance, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    return {'commit': commit, 'files': len(files)}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--hello-docs', type=Path, required=True)
    parser.add_argument('--commit', required=True)
    args = parser.parse_args()
    print(json.dumps(main(args.hello_docs, args.commit), indent=2))
