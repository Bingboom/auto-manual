"""Bind this r2 release's source manifest to its exact inputs.

Run from the repository root after ``derive_release.py``. It starts from the
published r1 manifest (``base/evidence/frozen_source_manifest.json.stored``),
keeps its target identity, source identity, normalizations and component
review (artwork is unchanged), records the 2026-12-01 manufacturer-block
removal, re-pins the shared repository inputs at the current commit and
rewrites the input inventory for this package.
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
    ir = json.loads((PACKAGE / 'web/ja/manual.ir.json').read_text(encoding='utf-8'))
    removals = ir['metadata']['source_block_removals']
    removed_pages = sorted({row['physical_page'] for row in removals})
    manifest['target']['technical_version'] = PACKAGE.name
    manifest['route'] = provenance['route']
    manifest['legacy_default'] = True
    stored_meta = json.loads((PACKAGE / 'base/publish_meta.json.stored').read_text(encoding='utf-8'))
    manifest['publish_target'] = {key: stored_meta[key] for key in (
        'route', 'manual', 'language_scope', 'legacy_default', 'legacy_route', 'legacy_aliases')}
    manifest['operator_source_decision'] = {
        'date': approval['authority_date'],
        'channel': 'coordinator session chat',
        'quotes': approval['operator_quotes'],
        'handling': 'Delete the English manufacturer block (physical page 7) from the Japanese page. '
                    'Nothing else changes; the page has no contact QR.',
    }
    manifest['included_source_pages'] = [p for p in manifest['included_source_pages']
                                         if p not in removed_pages]
    manifest['excluded_pages'] = manifest['excluded_pages'] + [
        {'page': page, 'reason': 'English manufacturer block removed by operator decision '
                                 + approval['authority_date'] + ' 「2 删」'}
        for page in removed_pages]
    manifest['source_block_removals'] = removals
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
        'other_blocks': 'byte-identical payloads and hashes to the published r1 IR',
    }
    manifest['source_files_not_in_git'] = {
        'note': 'The body-source PDF is not committed and keeps the local-only retention selected for the '
                '2026-11-18 batch. No source pointer is needed: the page has no symbol table, so sealing '
                'resolves no original source. The operator master is recorded in source/approval.json.',
        'original_source': manifest['original_source']['sha256'],
    }
    manifest['validation_boundary'] = (
        'Stored-bundle byte verification against provenance and the r1 receipt, cold derivation and '
        'replay parity, prepared-document shared-style admission, strict Sphinx and 1280/390 browser '
        'renders of the end of the page.')
    pins = [row['path'] for row in manifest['repo_inputs']]
    pins += [path for path in SHARED_REPO_INPUTS if path not in pins]
    manifest['repo_inputs'] = [{'path': path, 'sha256': sha256(REPO / path)} for path in pins]
    manifest['inputs'] = []
    MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    manifest['inputs'] = list(_file_inventory(PACKAGE, excluded_roots=(MANIFEST,)))
    MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


if __name__ == '__main__':
    main()
