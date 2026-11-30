"""Derive this English release from the immutable LCD line-break candidate.

Run from the repository root. It reads only the sibling package
``git-20261110-7afcb2a1-lcd-linebreak`` (the newest English source on main,
already migrated to shared theme skins) and this package's
``source/approval.json``, then writes this package's sources and ``web/en``:

* the English POWER ON/OFF Note (authority physical page 7, native block 2)
  is removed from ``source/en/content.json`` per the operator decision of
  2026-11-30 and recorded as an operator-approved source erratum;
* the Manual IR is rebuilt from that content with the parent's frozen shared
  metadata (component registry, theme, Web contract, stylesheet hashes), so
  nothing but the Note changes; the MyST is replayed from the IR.

All other copy, artwork and presentation bytes are the parent's. With
``--output`` it writes a cold replay into a new directory instead.
French and Spanish stay on the published ``git-20261008-7afcb2a1`` package.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
import shutil
import sys

PACKAGE = Path(__file__).resolve().parent
REPO = next(p for p in PACKAGE.parents if (p / 'build.py').is_file())
sys.path.insert(0, str(REPO))

from tools.manual_ir import (  # noqa: E402
    ManualSource, SourcePage, V2_SCHEMA_VERSION, build_manual_ir_from_source, write_manual_ir,
)
from tools.manual_ir.document import validate_document  # noqa: E402
from tools.manual_ir.hashing import file_sha256, value_sha256  # noqa: E402
from tools.utils.path_utils import PathSegments  # noqa: E402
from tools.web.frozen_ai_web import replay_package  # noqa: E402
from tools.web.prepared_style_audit import require_prepared_document_styles  # noqa: E402

PARENT = PACKAGE.parent / 'git-20261110-7afcb2a1-lcd-linebreak'
POINTER = 'Jackery Battery Pack-1.pdf.source-pointer.json'
COPIED = (
    POINTER,
    'source/asset_decisions.json', 'source/figures.json', 'source/native_blocks.json',
    'source/native_exceptions.json', 'source/presentation.css', 'source/retired_assets.json',
    'web/en/_static/source_presentation.css', 'web/en/_static/web_manual.css',
    'web/en/conf.py', 'web/en/index.md',
)
COPIED_TREES = ('assets', 'web/en/assets')
NOTE_TEXT = ('The product will automatically shut down if it is not charged or no loads '
             'are connected for 2 hours.')
NOTE_BLOCK = (7, 2)  # authority physical page, native_blocks.json index
ERRATUM = {
    'id': 'JBP1000BSIL-US-EN-P7-POWER-NOTE',
    'field': 'POWER ON/OFF note (HB-CALLOUT-STRIP, chapter operations)',
    'physical_page': NOTE_BLOCK[0],
    'native_block': NOTE_BLOCK[1],
    'source_text': 'Note\n' + NOTE_TEXT,
    'web_text': None,
    'status': 'operator-approved',
    'operator_decision': '2026-11-30 operator: 「按最新 PDF 更新这几本网页」「2 删+ 去掉」; the current '
                         'Feishu vertical print PDF 16-0102-000421 (sha256 9430c0c1...) prints no such '
                         'note on its English POWER ON/OFF page (physical page 7). Removed from the Web; '
                         'the authority PDF is unchanged.',
}
STATUS = {
    'pending': 'operator-approved-content-pending-visual-acceptance',
    'accepted': 'operator-approved-git-only-release',
}


def write_json(path: Path, value, *, ascii_: bool = False, newline: bool = True) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(value, ensure_ascii=ascii_, indent=2) + ('\n' if newline else '')
    path.write_text(text, encoding='utf-8')


def is_note(node) -> bool:
    spec = node.get('component_spec') if isinstance(node, dict) else None
    return bool(spec) and spec.get('component_id') == 'HB-CALLOUT-STRIP' and any(
        slot.get('role') == 'body' and slot.get('content') == NOTE_TEXT for slot in spec['slots'])


def remove_note(node) -> int:
    """Drop the one Note component from its parent list; return how many were removed."""
    removed = 0
    if isinstance(node, dict):
        for value in node.values():
            removed += remove_note(value)
    elif isinstance(node, list):
        kept = [item for item in node if not is_note(item)]
        removed += len(node) - len(kept)
        node[:] = kept
        for item in node:
            removed += remove_note(item)
    return removed


def publication_status() -> str:
    approval = json.loads((PACKAGE / 'source/approval.json').read_text(encoding='utf-8'))
    return STATUS[approval['visual_acceptance']['status']]


def derive(out: Path) -> dict:
    if out != PACKAGE and out.exists():
        raise ValueError('use an unused output directory')
    for relative in COPIED:
        (out / relative).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(PARENT / relative, out / relative)
    for relative in COPIED_TREES:
        if (out / relative).exists():
            shutil.rmtree(out / relative)
        shutil.copytree(PARENT / relative, out / relative, copy_function=shutil.copyfile)

    source = json.loads((PARENT / 'source/en/content.json').read_text(encoding='utf-8'))
    if remove_note(source['chapters']) != 1:
        raise ValueError('expected exactly one English POWER ON/OFF note')
    if NOTE_TEXT in json.dumps(source, ensure_ascii=False):
        raise ValueError('note text survives elsewhere in the English source')
    write_json(out / 'source/en/content.json', source)

    coverage = json.loads((PARENT / 'source/en/coverage.json').read_text(encoding='utf-8'))
    blocks = [b for b in coverage['consumed_blocks'] if tuple(b) != NOTE_BLOCK]
    if len(blocks) != len(coverage['consumed_blocks']) - 1:
        raise ValueError('note block missing from parent coverage')
    coverage['consumed_blocks'] = blocks
    coverage['operator_removed_blocks'] = [{'block': list(NOTE_BLOCK), 'erratum': ERRATUM['id']}]
    write_json(out / 'source/en/coverage.json', coverage, newline=False)

    component_map = json.loads((PARENT / 'source/component_map.json').read_text(encoding='utf-8'))
    component_map['parent'] = PARENT.relative_to(REPO).as_posix()
    component_map['components']['HB-CALLOUT-STRIP'] -= 1
    write_json(out / 'source/component_map.json', component_map)

    parent_ir = json.loads((PARENT / 'web/en' / PathSegments.MANUAL_IR_JSON).read_text(encoding='utf-8'))
    metadata = {k: v for k, v in parent_ir['metadata'].items()
                if k not in ('page_count', 'block_count', 'skipped_raw')}
    metadata['component_inventory'] = dict(metadata['component_inventory'])
    metadata['component_inventory']['HB-CALLOUT-STRIP'] -= 1
    metadata['publication_eligible'] = True
    metadata['publication_status'] = publication_status()
    metadata['source_revision'] = {
        'package': PARENT.relative_to(REPO).as_posix(),
        'manifest_sha256': file_sha256(PARENT / 'source_manifest.json'),
    }
    metadata['source_errata'] = [ERRATUM]
    pages = tuple(SourcePage(
        page_id=ch['id'], source_ref='native-pdf/' + ch['id'],
        source_path='source/content.json#' + ch['id'], language=source['language'],
        source_sha256=value_sha256(ch), blocks=tuple(('flow', flow) for flow in ch['nodes']),
    ) for ch in source['chapters'])
    ir = build_manual_ir_from_source(ManualSource(
        model=source['model'], region=source['region'], language=source['language'],
        source='prepared-document', bundle_root='frozen-source',
        bundle_sha256=value_sha256(source), snapshot_sha256=None,
        layout_params_sha256=parent_ir['layout_params_sha256'],
        style_contract_sha256=parent_ir['style_contract_sha256'], pages=pages,
        metadata=metadata, schema_version=V2_SCHEMA_VERSION,
    ))
    validate_document(ir)
    manifest = json.loads((PARENT / 'source_manifest.json').read_text(encoding='utf-8'))
    require_prepared_document_styles(
        ir.to_dict(), stylesheet=(out / 'source/presentation.css').read_text(encoding='utf-8'),
        exceptions=manifest.get('shared_component_exceptions', ()),
    )
    write_manual_ir(ir, out / 'web/en' / PathSegments.MANUAL_IR_JSON)
    replay_package(out / 'web/en')
    return {'output': str(out), 'chapters': len(pages),
            'components': metadata['component_inventory'],
            'publication_status': metadata['publication_status']}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--output', type=Path, help='new directory for a cold replay')
    args = parser.parse_args()
    print(json.dumps(derive(args.output.resolve() if args.output else PACKAGE), indent=2))
