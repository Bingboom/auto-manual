"""Bind this release's source manifest to its exact inputs.

Run from the repository root after ``derive_release.py``. It keeps the parent's
target identity, source authority and symbol admission (artwork bytes are
unchanged), records the operator decision and source erratum, re-pins the
shared repository inputs at the current commit and rewrites the inventory.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sys

PACKAGE = Path(__file__).resolve().parent
REPO = next(p for p in PACKAGE.parents if (p / 'build.py').is_file())
sys.path.insert(0, str(REPO))

from tools.web.language_release_evidence import _file_inventory  # noqa: E402

PARENT = PACKAGE.parent / 'git-20261110-7afcb2a1-lcd-linebreak'
PUBLISHED = PACKAGE.parent / 'git-20261008-7afcb2a1'
MANIFEST = PACKAGE / 'source_manifest.json'


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    manifest = json.loads((PARENT / 'source_manifest.json').read_text(encoding='utf-8'))
    approval = json.loads((PACKAGE / 'source/approval.json').read_text(encoding='utf-8'))
    ir = json.loads((PACKAGE / 'web/en/manual.ir.json').read_text(encoding='utf-8'))
    manifest['target']['technical_version'] = PACKAGE.name
    manifest['route'] = 'JBP-1000B-SIL/US/en/md'
    manifest['legacy_default'] = True
    manifest['source_acceptance'] = {
        'status': 'operator-content-decision; visual acceptance ' + approval['visual_acceptance']['status'],
        'scope': 'English only: remove the POWER ON/OFF note; inherit the LCD line break and shared-style '
                 'migration of the parent candidate',
        'approval': 'source/approval.json',
    }
    manifest['publication_eligible'] = True
    manifest['publication_status'] = ir['metadata']['publication_status']
    manifest['revision_of'] = {
        'package': PARENT.relative_to(REPO).as_posix(),
        'manifest_sha256': sha256(PARENT / 'source_manifest.json'),
    }
    manifest['published_baseline'] = {
        'package': PUBLISHED.relative_to(REPO).as_posix(),
        'manifest_sha256': sha256(PUBLISHED / 'source_manifest.json'),
        'route_scope': 'French and Spanish routes stay on this published package; only en is replaced.',
    }
    manifest['operator_instruction'] = ('2026-11-30: ' + '; '.join(
        '「' + quote + '」' for quote in approval['operator_quotes']))
    manifest['comparison_source'] = approval['comparison_source']
    manifest['source_errata'] = ir['metadata']['source_errata']
    manifest['change_scope'] = {
        'vs_parent': 'English POWER ON/OFF HB-CALLOUT-STRIP Note removed (physical page 7, native block 2)',
        'vs_published_en': [
            'English POWER ON/OFF Note removed (physical page 7)',
            'LCD row 6 DC Input: one <br /> before the existing Off: label (physical page 7, inherited)',
            'Inherited group/carrier presentations mapped to generic geometry containers and existing '
            'shared operation/optional-accessory skins; source paint removed (inherited)',
        ],
        'native_copy_changed': 'only the operator-removed Note',
        'artwork_changed': False,
    }
    manifest['validation_boundary'] = (
        'Cold replay byte parity, native English line coverage with one bound removal exception, '
        'prepared-document shared-style admission, strict Sphinx and 1280/390 browser renders. '
        'French/Spanish are not rebuilt and stay published.')
    manifest['repo_inputs'] = [{'path': row['path'], 'sha256': sha256(REPO / row['path'])}
                               for row in manifest['repo_inputs']]
    manifest['inputs'] = []
    MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    manifest['inputs'] = list(_file_inventory(PACKAGE, excluded_roots=(MANIFEST,)))
    MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
