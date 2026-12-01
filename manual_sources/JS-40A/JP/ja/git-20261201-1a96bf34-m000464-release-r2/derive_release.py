"""Derive revision 2 of the JS-40A JP/ja Web release from the published release.

Run from the repository root. It reads only the immutable published package
``git-20261112-1a96bf34-m000464-release`` and writes this package:

* every Web serving file (conf.py, index.md, stylesheets, artwork) and every
  ``source/`` record except ``approval.json`` is copied byte for byte;
* the English manufacturer panel (「Manufacturer/Factory: Shenzhen Hello Tech
  Energy Co.,Ltd.」 with its factory address, authority physical page 28) is
  removed from the Manual IR per the operator decision 「3 删」 of 2026-12-01;
  the current Japanese single-language PDF ends with 株式会社Jackery Japan;
* the block count and document hash are recomputed, every kept block hash is
  checked unchanged, and the MyST is regenerated with ``replay_package``;
* ``source_manifest.json`` binds the operator decision and the input inventory.

With ``--output DIR`` it writes a cold derivation into an unused directory.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import shutil
import sys

PACKAGE = Path(__file__).resolve().parent
REPO = next(p for p in PACKAGE.parents if (p / 'build.py').is_file())
sys.path.insert(0, str(REPO))

from tools.manual_ir import read_manual_ir  # noqa: E402
from tools.manual_ir.hashing import value_sha256  # noqa: E402
from tools.web.frozen_ai_web import replay_package  # noqa: E402
from tools.web.language_release_evidence import _file_inventory  # noqa: E402

BASE = PACKAGE.parent / 'git-20261112-1a96bf34-m000464-release'
BASE_MANIFEST_SHA256 = '94864a02b78f11353b4b1be3e27a30bad9a3a7ad29a5f65d2310d9d2403f4186'
MARKDOWN = 'manual_js40a_jp_ja.md'
GENERATED = {'source_manifest.json', 'README.md', 'derive_release.py', 'source/approval.json',
             'web/ja/manual.ir.json', 'web/ja/' + MARKDOWN}
AUTHORED = ('README.md', 'derive_release.py', 'source/approval.json')
REMOVED_LINES = (
    'Manufacturer/Factory: Shenzhen Hello Tech Energy Co.,Ltd.',
    'Jianda Science  and technology industrial park,the east side of Huafan Road, Tongsheng Community, '
    'Dalang Street,Longhua District,Shenzhen,Guangdong,China.',
)
DECISION = ('2026-12-01 operator: 「3 删」 -- delete the English manufacturer block from the Japanese page; '
            'the current Japanese single-language PDF (b713db49...) ends its back page with '
            '株式会社Jackery Japan and has no such block.')
STATUS = {
    'pending': 'operator-approved-content-pending-visual-acceptance',
    'accepted': 'operator-approved-git-only-release',
}
ROUTE = {'route': 'JS-40A/JP/ja/md', 'manual': MARKDOWN, 'legacy_default': True,
         'legacy_route': 'JS-40A/JP/md', 'legacy_aliases': ['manual_js40a_jp_ja']}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def dump(path: Path, value) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def texts(node) -> list[str]:
    if isinstance(node, dict):
        own = [node['text']] if node.get('kind') == 'text' else []
        return own + [t for value in node.values() for t in texts(value)]
    if isinstance(node, list):
        return [t for value in node for t in texts(value)]
    return []


def is_manufacturer_panel(block: dict) -> bool:
    payload = block['payload']
    return (block['kind'] == 'flow' and payload.get('kind') == 'group'
            and payload.get('presentation', {}).get('html', {}).get('attributes', {}).get('class')
            == 'hb-text-panel'
            and tuple(texts(payload)) == REMOVED_LINES)


def verify_base() -> None:
    """The published package must be exactly the bytes its sealed manifest inventories."""
    manifest_path = BASE / 'source_manifest.json'
    if sha256(manifest_path) != BASE_MANIFEST_SHA256:
        raise ValueError('published release manifest changed')
    manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
    if manifest['inputs'] != list(_file_inventory(BASE, excluded_roots=(manifest_path,))):
        raise ValueError('published release files differ from their manifest inventory')


def copy_inherited(out: Path) -> None:
    for path in sorted(BASE.rglob('*')):
        relative = path.relative_to(BASE).as_posix()
        if path.is_file() and relative not in GENERATED:
            (out / relative).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(path, out / relative)
    if out != PACKAGE:
        for relative in AUTHORED:
            (out / relative).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(PACKAGE / relative, out / relative)


def derive_ir(out: Path, approval: dict, status: str) -> dict:
    ir = json.loads((BASE / 'web/ja/manual.ir.json').read_text(encoding='utf-8'))
    removed = []
    for page in ir['pages']:
        kept = []
        for block in page['blocks']:
            if is_manufacturer_panel(block):
                removed.append({'id': 'JS40A-JP-P28-MANUFACTURER-REMOVED', 'authority_physical_page': 28,
                                'page_id': page['page_id'], 'block_id': block['block_id'],
                                'source_ref': block['source_ref'], 'removed_text': list(REMOVED_LINES),
                                'status': 'operator-approved', 'operator_decision': DECISION})
            else:
                kept.append(block)
        page['blocks'] = kept
    if len(removed) != 1 or removed[0]['page_id'] != 'contact':
        raise ValueError('expected exactly one manufacturer panel on the contact page')
    hashes = []
    for page in ir['pages']:
        for block in page['blocks']:
            if value_sha256({'kind': block['kind'], 'payload': block['payload']}) != block['content_sha256']:
                raise ValueError('kept block hash changed: ' + block['block_id'])
            hashes.append(block['content_sha256'])
    ir['content_sha256'] = value_sha256({'page_ids': [p['page_id'] for p in ir['pages']],
                                         'block_hashes': hashes})
    metadata = ir['metadata']
    metadata['block_count'] = len(hashes)
    metadata['operator_source_acceptance'] = approval
    metadata['publication_status'] = status
    metadata['source_block_removals'] = removed
    metadata['source_revision'] = {
        'of': 'manual_sources/JS-40A/JP/ja/' + BASE.name,
        'of_manual_ir_sha256': sha256(BASE / 'web/ja/manual.ir.json'),
        'inherited_frozen_source_manifest': 'metadata.frozen_source_manifest is the reviewed candidate '
                                            'record, kept unchanged; source_block_removals supersede its '
                                            'retention of the manufacturer text.',
    }
    dump(out / 'web/ja/manual.ir.json', ir)
    read_manual_ir(out / 'web/ja/manual.ir.json')
    replay_package(out / 'web/ja')
    return metadata


def derive_manifest(out: Path, approval: dict, status: str, removed: list) -> None:
    manifest = json.loads((BASE / 'source_manifest.json').read_text(encoding='utf-8'))
    manifest['target']['technical_version'] = PACKAGE.name
    manifest['publication_status'] = status
    manifest.update(ROUTE)
    manifest['revision_of'] = 'manual_sources/JS-40A/JP/ja/' + BASE.name
    manifest['operator_instruction'] = DECISION
    manifest['source_block_removals'] = removed
    manifest['comparison_pdf'] = approval['comparison_pdf']
    manifest['normalizations'] = manifest['normalizations'] + [
        'Revision 2: the English manufacturer panel from physical page 28 is removed (operator 「3 删」, '
        '2026-12-01). Every other block, the contact QR and all artwork are the published bytes.']
    manifest['validation_boundary'] = (
        'Published release content, layout and artwork unchanged except the removed manufacturer panel; '
        'kept block hashes verified, cold derivation byte-identical, strict Sphinx and replay pass; '
        'operator visual acceptance of 1280/390 renders of the page end is recorded in '
        'source/approval.json.')
    manifest['inputs'] = []
    path = out / 'source_manifest.json'
    dump(path, manifest)
    manifest['inputs'] = list(_file_inventory(out, excluded_roots=(path,)))
    dump(path, manifest)


def derive(out: Path) -> None:
    if out != PACKAGE and out.exists():
        raise ValueError('use an unused output directory')
    verify_base()
    out.mkdir(parents=True, exist_ok=True)
    copy_inherited(out)
    approval = json.loads((PACKAGE / 'source/approval.json').read_text(encoding='utf-8'))
    status = STATUS[approval['visual_acceptance']['status']]
    metadata = derive_ir(out, approval, status)
    derive_manifest(out, approval, status, metadata['source_block_removals'])


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--output', type=Path, help='write a cold derivation into this unused directory')
    args = parser.parse_args()
    derive(args.output.resolve() if args.output else PACKAGE)


if __name__ == '__main__':
    main()
