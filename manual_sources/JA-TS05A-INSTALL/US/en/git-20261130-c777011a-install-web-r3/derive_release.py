"""Derive the r3 Web release from the byte-exact published r2 bundle.

Run from the repository root after ``import_stored_bundle.py``. It verifies
``base/`` and ``web/en/assets`` against ``base/provenance.json`` and against the
published receipt, then writes ``web/en``:

* the two editorial "NOTE — Source PDF note" ``HB-CALLOUT-STRIP`` blocks
  (source issues ATS-INSTALL-P30-REPEATED-SOLUTION on physical page 30 and
  ATS-INSTALL-P31-CONCATENATED-TEXT on physical page 31) are removed from the
  Manual IR per the operator decision of 2026-11-30; the troubleshooting rows
  keep their source wording as printed;
* block/content hashes and the block/component counts are recomputed; every
  other block, the stylesheets, conf.py, index.md and artwork are the published
  bytes;
* the MyST is regenerated from the IR with the shared ``replay_package``.

With ``--output`` it writes a cold replay into a new directory instead.
"""
from __future__ import annotations

import argparse
from dataclasses import replace
import hashlib
import json
from pathlib import Path
import shutil
import sys

PACKAGE = Path(__file__).resolve().parent
REPO = next(p for p in PACKAGE.parents if (p / 'build.py').is_file())
sys.path.insert(0, str(REPO))

from tools.manual_ir import read_manual_ir, write_manual_ir  # noqa: E402
from tools.manual_ir.document import validate_document  # noqa: E402
from tools.manual_ir.hashing import value_sha256  # noqa: E402
from tools.web.frozen_ai_web import replay_package  # noqa: E402

BASE = PACKAGE / 'base'
MARKDOWN = 'manual_jats05ainstall_us_en.md'
SERVING_COPIES = ('_static/source_geometry.css', '_static/web_manual.css', 'conf.py', 'index.md')
REMOVALS = {
    'ATS-INSTALL-P30-REPEATED-SOLUTION': {
        'id': 'ATS-INSTALL-P30-NOTE-REMOVED', 'page_id': 'p30_installation_issues', 'physical_page': 30,
        'text': 'Source PDF note: The Load Circuit Identification row repeats the preceding routing '
                'solution in the original PDF. The wording is retained as printed.',
    },
    'ATS-INSTALL-P31-CONCATENATED-TEXT': {
        'id': 'ATS-INSTALL-P31-NOTE-REMOVED', 'page_id': 'p31_operations_app_alerts', 'physical_page': 31,
        'text': 'Source PDF note: Some corrective measures contain duplicated or concatenated wording '
                'in the original PDF. These entries are retained as printed.',
    },
}
DECISION = ('2026-11-30 operator: 「按最新 PDF 更新这几本网页」「2 删+ 去掉」 -- remove the two editorial '
            'NOTE boxes; keep the affected rows as printed. Supersedes the NOTE part of the 2026-11-18 '
            'choice 「保留原文，并注明原稿问题」.')
STATUS = {
    'pending': 'operator-approved-content-pending-visual-acceptance',
    'accepted': 'operator-approved-git-only-release',
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verified_inputs() -> dict:
    """Bind base/ and web/en/assets to the provenance record and the published receipt."""
    provenance = json.loads((BASE / 'provenance.json').read_text(encoding='utf-8'))
    for row in provenance['files']:
        copy = PACKAGE / row['copy']
        if copy.stat().st_size != row['size'] or sha256(copy) != row['sha256']:
            raise ValueError('stored input changed: ' + row['path'])
    stored = {row['path']: {k: row[k] for k in ('path', 'size', 'sha256')} for row in provenance['files']}
    assets = {p.relative_to(PACKAGE / 'web/en').as_posix() for p in (PACKAGE / 'web/en/assets').iterdir()}
    if assets != {path for path in stored if path.startswith('assets/')}:
        raise ValueError('artwork set differs from the stored bundle')
    receipt = json.loads((BASE / 'evidence/language_projection_receipt.json.stored').read_text(encoding='utf-8'))
    if [stored.get(row['path']) for row in receipt['markdown']['files']] != receipt['markdown']['files']:
        raise ValueError('stored bundle differs from its sealed receipt')
    return provenance


def is_removed_note(block) -> str | None:
    spec = block.payload.get('component_spec') if isinstance(block.payload, dict) else None
    if not spec or spec.get('component_id') != 'HB-CALLOUT-STRIP':
        return None
    issue = spec.get('metadata', {}).get('source_issue')
    rule = REMOVALS.get(issue)
    body = next((s['content'] for s in spec['slots'] if s['role'] == 'body'), None)
    return issue if rule and body == rule['text'] else None


def publication_status() -> str:
    approval = json.loads((PACKAGE / 'source/approval.json').read_text(encoding='utf-8'))
    return STATUS[approval['visual_acceptance']['status']]


def derive(out: Path) -> dict:
    if out != PACKAGE and out.exists():
        raise ValueError('use an unused output directory')
    provenance = verified_inputs()
    web = out / 'web/en'
    web.mkdir(parents=True, exist_ok=True)
    for relative in SERVING_COPIES:
        (web / relative).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(BASE / (relative + '.stored'), web / relative)
    if out != PACKAGE:
        shutil.copytree(PACKAGE / 'web/en/assets', web / 'assets', copy_function=shutil.copyfile)

    ir = read_manual_ir(BASE / 'manual.ir.json.stored')
    removed: list[dict] = []
    pages = []
    for page in ir.pages:
        blocks = []
        for block in page.blocks:
            issue = is_removed_note(block)
            if issue is None:
                blocks.append(block)
                continue
            rule = REMOVALS[issue]
            if page.page_id != rule['page_id'] or block is not page.blocks[-1]:
                raise ValueError('source NOTE is not the trailing block of its page: ' + issue)
            removed.append({'id': rule['id'], 'source_issue': issue, 'physical_page': rule['physical_page'],
                            'page_id': page.page_id, 'block_id': block.block_id,
                            'removed_text': 'NOTE — ' + rule['text'], 'status': 'operator-approved',
                            'operator_decision': DECISION})
        pages.append(replace(page, blocks=tuple(blocks)))
    if sorted(r['source_issue'] for r in removed) != sorted(REMOVALS):
        raise ValueError('expected exactly the two source NOTE blocks')
    hashes = [value_sha256({'kind': b.kind, 'payload': b.payload}) for p in pages for b in p.blocks]
    if hashes != [b.content_sha256 for p in pages for b in p.blocks]:
        raise ValueError('kept block hashes changed')
    metadata = dict(ir.metadata)
    inventory = dict(metadata['component_inventory'])
    inventory['HB-CALLOUT-STRIP'] -= len(removed)
    metadata.update(
        block_count=len(hashes), component_inventory=inventory,
        publication_eligible=True, pending_source_review=[],
        publication_status=publication_status(),
        source_note_removals=removed,
        source_revision={
            'published_version': provenance['published_version'],
            'published_git_ref': provenance['published_git_ref'],
            'stored_bundle': {'repository': provenance['repository'],
                              'commit': provenance['hello_docs_commit'],
                              'path': provenance['stored_root']},
            'provenance_sha256': sha256(BASE / 'provenance.json'),
            'inherited_frozen_source_manifest': 'metadata.frozen_source_manifest is the r2 source '
                                                'record, kept unchanged; source_note_removals '
                                                'supersede its NOTE dispositions.',
        },
    )
    ir = replace(ir, pages=tuple(pages), metadata=metadata, content_sha256=value_sha256({
        'page_ids': [p.page_id for p in pages], 'block_hashes': hashes}))
    validate_document(ir)
    write_manual_ir(ir, web / 'manual.ir.json')
    replay_package(web)
    markdown = (web / MARKDOWN).read_text(encoding='utf-8')
    if 'Source PDF note' in markdown:
        raise ValueError('source NOTE survives in the MyST')
    return {'output': str(out), 'removed': [r['id'] for r in removed],
            'components': inventory, 'publication_status': metadata['publication_status']}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--output', type=Path, help='new directory for a cold replay')
    args = parser.parse_args()
    print(json.dumps(derive(args.output.resolve() if args.output else PACKAGE), indent=2,
                     ensure_ascii=False))
