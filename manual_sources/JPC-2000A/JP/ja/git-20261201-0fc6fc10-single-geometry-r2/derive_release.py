"""Derive the r2 Web release of JPC-2000A JP/ja from the byte-exact published r1 bundle.

Run from the repository root after ``import_stored_bundle.py``. It verifies
``base/`` and ``web/ja/assets`` against ``base/provenance.json`` and against the
published receipt, then writes ``web/ja``:

* the English manufacturer block (「Manufacturer/Factory: Shenzhen Hello Tech
  Energy Co.,Ltd.」 and its three factory-address lines, body-source physical
  page 7) is removed from the Manual IR per the operator decision 「2 删」 of
  2026-12-01. Those four paragraphs were the only Web content of physical
  page 7, so the IR page ``source_p07`` is dropped (the IR forbids empty pages);
* the block count and document hash are recomputed, every kept block hash is
  checked unchanged; the stylesheets, conf.py, index.md and artwork are the
  published bytes;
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
MARKDOWN = 'manual_jpc2000a_jp_ja.md'
SERVING_COPIES = ('_static/source_geometry.css', '_static/web_manual.css', 'conf.py', 'index.md')
REMOVED_PAGE = 'source_p07'
REMOVED_LINES = (
    'Manufacturer/Factory: Shenzhen Hello Tech Energy Co.,Ltd.',
    'Jiaanda Science and technology industrial park,',
    'the east side of Huafan Road, Tongsheng Community, Dalang Street,',
    'Longhua District, Shenzhen, Guangdong, China.',
)
DECISION = ('2026-12-01 operator: 「2 删」 -- delete the English manufacturer block from the Japanese '
            'page (same handling as JS-40A JP/ja r2 「3 删」). Nothing else changes.')
STATUS = {
    'pending': 'operator-approved-content-pending-visual-acceptance',
    'accepted': 'operator-approved-git-only-release',
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verified_inputs() -> dict:
    """Bind base/ and web/ja/assets to the provenance record and the published receipt."""
    provenance = json.loads((BASE / 'provenance.json').read_text(encoding='utf-8'))
    for row in provenance['files']:
        copy = PACKAGE / row['copy']
        if copy.stat().st_size != row['size'] or sha256(copy) != row['sha256']:
            raise ValueError('stored input changed: ' + row['path'])
    stored = {row['path']: {k: row[k] for k in ('path', 'size', 'sha256')} for row in provenance['files']}
    assets = {p.relative_to(PACKAGE / 'web/ja').as_posix() for p in (PACKAGE / 'web/ja/assets').iterdir()}
    if assets != {path for path in stored if path.startswith('assets/')}:
        raise ValueError('artwork set differs from the stored bundle')
    receipt = json.loads((BASE / 'evidence/language_projection_receipt.json.stored').read_text(encoding='utf-8'))
    if [stored.get(row['path']) for row in receipt['markdown']['files']] != receipt['markdown']['files']:
        raise ValueError('stored bundle differs from its sealed receipt')
    return provenance


def paragraph_text(block) -> str | None:
    payload = block.payload
    if block.kind != 'flow' or not isinstance(payload, dict) or payload.get('kind') != 'paragraph':
        return None
    children = payload.get('children', [])
    if len(children) != 1 or children[0].get('kind') != 'text':
        return None
    return children[0]['text']


def publication_status() -> str:
    approval = json.loads((PACKAGE / 'source/approval.json').read_text(encoding='utf-8'))
    return STATUS[approval['visual_acceptance']['status']]


def derive(out: Path) -> dict:
    if out != PACKAGE and out.exists():
        raise ValueError('use an unused output directory')
    provenance = verified_inputs()
    web = out / 'web/ja'
    web.mkdir(parents=True, exist_ok=True)
    for relative in SERVING_COPIES:
        (web / relative).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(BASE / (relative + '.stored'), web / relative)
    if out != PACKAGE:
        shutil.copytree(PACKAGE / 'web/ja/assets', web / 'assets', copy_function=shutil.copyfile)

    ir = read_manual_ir(BASE / 'manual.ir.json.stored')
    removed_pages = [page for page in ir.pages if page.page_id == REMOVED_PAGE]
    if (len(removed_pages) != 1 or ir.pages[-1] is not removed_pages[0]
            or tuple(paragraph_text(b) for b in removed_pages[0].blocks) != REMOVED_LINES):
        raise ValueError('expected the trailing page to hold exactly the English manufacturer block')
    page = removed_pages[0]
    removed = [{
        'id': 'JPC2000A-JP-P07-MANUFACTURER-REMOVED', 'physical_page': 7,
        'page_id': page.page_id, 'page_source_ref': page.source_ref,
        'block_ids': [b.block_id for b in page.blocks], 'removed_text': list(REMOVED_LINES),
        'status': 'operator-approved', 'operator_decision': DECISION,
    }]
    pages = [p for p in ir.pages if p is not page]
    hashes = [value_sha256({'kind': b.kind, 'payload': b.payload}) for p in pages for b in p.blocks]
    if hashes != [b.content_sha256 for p in pages for b in p.blocks]:
        raise ValueError('kept block hashes changed')
    metadata = dict(ir.metadata)
    metadata.update(
        block_count=len(hashes),
        publication_eligible=True, pending_source_review=[],
        publication_status=publication_status(),
        source_block_removals=removed,
        source_revision={
            'published_version': provenance['published_version'],
            'published_git_ref': provenance['published_git_ref'],
            'stored_bundle': {'repository': provenance['repository'],
                              'commit': provenance['hello_docs_commit'],
                              'path': provenance['stored_root']},
            'provenance_sha256': sha256(BASE / 'provenance.json'),
            'inherited_frozen_source_manifest': 'metadata.frozen_source_manifest is the r1 source '
                                                'record, kept unchanged; source_block_removals '
                                                'supersede its retention of physical page 7.',
        },
    )
    ir = replace(ir, pages=tuple(pages), metadata=metadata, content_sha256=value_sha256({
        'page_ids': [p.page_id for p in pages], 'block_hashes': hashes}))
    validate_document(ir)
    write_manual_ir(ir, web / 'manual.ir.json')
    replay_package(web)
    markdown = (web / MARKDOWN).read_text(encoding='utf-8')
    if 'Manufacturer' in markdown or 'Shenzhen' in markdown:
        raise ValueError('manufacturer block survives in the MyST')
    return {'output': str(out), 'removed': removed[0]['block_ids'],
            'block_count': len(hashes), 'publication_status': metadata['publication_status']}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--output', type=Path, help='new directory for a cold replay')
    args = parser.parse_args()
    print(json.dumps(derive(args.output.resolve() if args.output else PACKAGE), indent=2,
                     ensure_ascii=False))
