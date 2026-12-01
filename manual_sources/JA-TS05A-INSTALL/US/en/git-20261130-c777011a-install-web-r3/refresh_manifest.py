"""Bind this r3 release's source manifest to its exact inputs.

Run from the repository root after ``derive_release.py``. It starts from the
published r2 manifest (``base/evidence/frozen_source_manifest.json.stored``),
keeps its target identity, both source identities, exclusions, normalizations,
shared-component exceptions and symbol admission (artwork is unchanged),
records the 2026-11-30 NOTE removals, re-pins the shared repository inputs at
the current commit and rewrites the input inventory for this package.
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

MANIFEST = PACKAGE / 'source_manifest.json'
BASE_MANIFEST = PACKAGE / 'base/evidence/frozen_source_manifest.json.stored'
SHARED_REPO_INPUTS = ('tools/web/frozen_ai_web.py', 'tools/web/prepared_style_audit.py')


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    manifest = json.loads(BASE_MANIFEST.read_text(encoding='utf-8'))
    approval = json.loads((PACKAGE / 'source/approval.json').read_text(encoding='utf-8'))
    provenance = json.loads((PACKAGE / 'base/provenance.json').read_text(encoding='utf-8'))
    ir = json.loads((PACKAGE / 'web/en/manual.ir.json').read_text(encoding='utf-8'))
    removals = ir['metadata']['source_note_removals']
    by_issue = {row['source_issue']: row for row in removals}
    manifest['target']['technical_version'] = PACKAGE.name
    manifest['route'] = provenance['route']
    manifest['legacy_default'] = True
    stored_meta = json.loads((PACKAGE / 'base/publish_meta.json.stored').read_text(encoding='utf-8'))
    manifest['publish_target'] = {key: stored_meta[key] for key in (
        'route', 'manual', 'language_scope', 'legacy_default', 'legacy_route', 'legacy_aliases')}
    manifest['operator_source_issue_decision'] = {
        'date': approval['authority_date'],
        'channel': 'coordinator session chat',
        'quotes': approval['operator_quotes'],
        'handling': 'Remove the two editorial NOTE boxes added on 2026-11-18; keep the p30/p31 rows '
                    'verbatim as printed. No replacement operation or value is written.',
        'supersedes': manifest['operator_source_issue_decision'],
    }
    for issue in manifest['source_issues']:
        if issue['id'] in by_issue:
            issue['disposition'] = ('Retained verbatim as printed; the adjacent English NOTE was removed '
                                    'by operator decision ' + approval['authority_date'] + ' ('
                                    + by_issue[issue['id']]['id'] + ').')
    manifest['source_note_removals'] = removals
    manifest['publication_eligible'] = True
    manifest['publication_status'] = ir['metadata']['publication_status']
    manifest['pending_source_review'] = []
    manifest['revision_of'] = {
        'version': provenance['published_version'],
        'git_ref': provenance['published_git_ref'],
        'git_ref_note': provenance['published_git_ref_note'],
        'stored_bundle': {'repository': provenance['repository'], 'commit': provenance['hello_docs_commit'],
                          'last_changed_in': provenance['last_changed_in'], 'path': provenance['stored_root']},
        'stored_manifest_sha256': sha256(BASE_MANIFEST),
        'provenance': 'base/provenance.json',
    }
    manifest['change_scope'] = {
        'removed': [f"{row['id']} (physical page {row['physical_page']})" for row in removals],
        'native_copy_changed': False,
        'artwork_changed': False,
        'other_blocks': 'byte-identical payloads and hashes to the published r2 IR',
    }
    manifest['source_files_not_in_git'] = {
        'note': 'Neither source PDF is committed; both resolve through external-source pointers '
                '(published_docs, approved by the operator 2026-12-01).',
        'pointers': ['source/original.pdf.source-pointer.json',
                     'source/single_language.pdf.source-pointer.json'],
        'original_source': manifest['original_source']['sha256'],
        'derived_single_language_source': manifest['derived_single_language_source']['sha256'],
    }
    manifest['validation_boundary'] = (
        'Stored-bundle byte verification against provenance and the r2 receipt, cold derivation and '
        'replay parity, prepared-document shared-style admission, strict Sphinx and 1280/390 browser '
        'renders of the troubleshooting section.')
    pins = [row['path'] for row in manifest['repo_inputs']]
    pins += [path for path in SHARED_REPO_INPUTS if path not in pins]
    manifest['repo_inputs'] = [{'path': path, 'sha256': sha256(REPO / path)} for path in pins]
    manifest['inputs'] = []
    MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    manifest['inputs'] = list(_file_inventory(PACKAGE, excluded_roots=(MANIFEST,)))
    MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
