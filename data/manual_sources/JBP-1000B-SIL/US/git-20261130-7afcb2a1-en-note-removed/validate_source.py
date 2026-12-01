"""Check English native copy coverage, consumed artwork and frozen replay parity.

Derived from the parent ``git-20261008-7afcb2a1/validate_source.py`` for the
English-only release. Every visible native line on the English pages must be
present, except the one operator-removed POWER ON/OFF Note (physical page 7,
native block 2, erratum JBP1000BSIL-US-EN-P7-POWER-NOTE). That exception is
bound to the exact block text and is fail-closed: the Note text must be absent
from the output, and no other line may use it.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import unicodedata

from bs4 import BeautifulSoup

PACKAGE = Path(__file__).resolve().parent
LANGUAGE = 'en'
REMOVED = {
    (7, 2): {
        'erratum': 'JBP1000BSIL-US-EN-P7-POWER-NOTE',
        'text': ('Note\nThe product will automatically shut down if it is not \n'
                 'charged or no loads are connected for 2 hours.'),
        'absent': 'The product will automatically shut down if it is not charged or no loads '
                  'are connected for 2 hours.',
    },
}


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def normalized(value: str) -> str:
    return re.sub(r'\W', '', unicodedata.normalize('NFKC', value).lower())


def _errata_ids() -> set[str]:
    ir = json.loads((PACKAGE / 'web/en/manual.ir.json').read_text(encoding='utf-8'))
    return {row['id'] for row in ir['metadata'].get('source_errata', [])}


def validate(output: Path) -> dict:
    filename = 'manual_jbp1000bsil_us_en'
    html_path = output / (filename + '.html')
    markup = (html_path if html_path.exists() else output / (filename + '.md')).read_text()
    soup = BeautifulSoup(markup, 'html.parser')
    main = soup.select_one('[role=main]') if html_path.exists() else soup
    corpus = normalized(main.get_text(' '))
    pages = json.loads((PACKAGE / 'source/native_blocks.json').read_text())
    ids = [(p, i) for p in range(4, 20) for i in range(len(pages[p - 1]['blocks']))]
    ids += [(2, i) for i in range(0, 5)] + [(52, i) for i in range(3)]
    covered = 0
    removed = []
    failures: list = []
    heading = main.select_one('h1.hb-preface-heading')
    if heading is None or heading.get_text(' ', strip=True).removesuffix('¶').strip() != 'US IMPORTANT':
        failures.append('native preface heading or region badge missing')
    fcc = main.select_one('[data-component-id="HB-SPECIAL-FCC"]')
    if fcc is None or len(fcc.select('ul > li')) != 4 or fcc.select_one('img[src="assets/fcc-mark.svg"]') is None:
        failures.append('FCC component, transparent mark or four measures missing')
    elif len(fcc.select('strong')) != 2:
        failures.append('FCC NOTE/MODIFICATION native labels must remain bold')
    errata = _errata_ids()
    for key, rule in REMOVED.items():
        block = pages[key[0] - 1]['blocks'][key[1]]
        if block['text'] != rule['text']:
            failures.append(('removed-block exception no longer matches its native block', key))
        if rule['erratum'] not in errata:
            failures.append(('removed block lacks its recorded erratum', rule['erratum']))
        if normalized(rule['absent']) in corpus:
            failures.append(('operator-removed text still rendered', key))
    for page, index in ids:
        block = pages[page - 1]['blocks'][index]
        if block['bbox'][1] >= 500:  # Printed footer is outside the Web body.
            continue
        if (page, index) in REMOVED and block['text'] == REMOVED[(page, index)]['text']:
            removed.append([page, index])
            continue
        for line in block['text'].splitlines():
            # Native ordered markers are rendered by HTML <ol>, not text nodes.
            value = re.sub(r'^\s*\d+\.\s+', '', line)
            token = normalized(value)
            if len(token) < 3 or value.strip().isnumeric():
                continue
            if token in corpus:
                covered += 1
                continue
            if (page, index, line.strip()) == (
                5, 6, 'cause harmful interference to radio communications. occur'
            ):
                # Native extraction moved the second column's 'occur' to column one.
                if all(normalized(part) in corpus for part in (
                    'cause harmful interference to radio communications.',
                    'occur in a particular installation. If this',
                )):
                    covered += 1
                    continue
            failures.append((page, index, line))
    asset_root = output / 'assets'
    for asset in (PACKAGE / 'assets').iterdir():
        candidate = asset_root / asset.name
        if not candidate.exists() or digest(candidate) != digest(asset):
            failures.append(('artwork changed', asset.name))
    retired = json.loads((PACKAGE / 'source/retired_assets.json').read_text())
    active_hashes = {digest(p) for p in asset_root.iterdir() if p.is_file()}
    if any(row['sha256'] in active_hashes for row in retired):
        failures.append('retired raster artwork reintroduced')
    if html_path.exists():
        ff = next(row for row in soup.select('tr')
                  if row.find('td') and row.find('td').get_text(strip=True) == 'FF')
        if [len(lst.find_all('li', recursive=False)) for lst in ff.find_all('ol')] != [4, 5]:
            failures.append('FF corrective steps incomplete')
    else:
        frozen = PACKAGE / 'web' / LANGUAGE
        for path in frozen.rglob('*'):
            if path.is_file() and digest(path) != digest(output / path.relative_to(frozen)):
                failures.append(('frozen replay differs', path.relative_to(frozen).as_posix()))
    if failures:
        raise ValueError(f'source coverage or frozen output failed: {failures}')
    return {'language': LANGUAGE, 'covered_native_lines': covered, 'operator_removed_blocks': removed,
            'artwork': len(list((PACKAGE / 'assets').iterdir())), 'failures': []}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    print(json.dumps(validate(args.output), indent=2))
