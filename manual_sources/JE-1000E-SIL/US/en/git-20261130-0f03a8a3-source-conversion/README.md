# JE-1000E-SIL / US / en — Git-only conversion of the current PDF

Fresh Web conversion of the Jackery FridgeGuard US English manual from the current single-language PDF, replacing the phase2-projected page `git-20261104-9d3b811e` on the same route (`JE-1000E-SIL/US/en/md`, `manual_je1000esil_us.md`, legacy route `JE-1000E-SIL/US/md`, alias `manual_je1000esil_us`).

- Authority: `16-0102-000422_Jackery_FridgeGuard_EN.pdf` (SHA-256 `0f03a8a3…e91e5`, 24 raster pages, Feishu 说明书转网页 `reczz28SPRx9psLO`). Physical pages 2 and 4–24 are on the Web; the cover (1) and paper TOC (3) are not. The printed manual version is unknown; `git-20261130-0f03a8a3` is a technical identifier.
- Operator instruction 2026-11-30: 「按最新 PDF 更新这几本网页」「按最新 PDF 重新转换」 (`source/approval.json`). Operator visual acceptance precedes the Hello-Docs publish; this package claims no publication.
- `source/transcription.json`: every printed line (392 ids, 370 body lines, 22 artwork labels). `source/differences.md` lists each change against the published page; `source/discovery.md` the method; `source/component_map.json` the printed-block → ComponentSpec map; `source/asset_decisions.json` the reuse decisions.
- Source concerns kept as printed (also in `source_manifest.json:source_concerns`): p10 "outlet.Do" and the unterminated "…may fail to switch over"; p18 "…device malfunction" without a period; full-width "，" (p5) and "：" (p17).

## Build and verify

From the repository root, with new output directories:

```sh
PKG=manual_sources/JE-1000E-SIL/US/en/git-20261130-0f03a8a3-source-conversion
python $PKG/collect_assets.py            # --pdf <authoritative PDF> to regenerate the three crops
python $PKG/build_content.py
python $PKG/refresh_manifest.py
python $PKG/rebuild.py --output tmp/je1000esil-en
python $PKG/validate_source.py --output tmp/je1000esil-en
python -m sphinx -n -W --keep-going -b html tmp/je1000esil-en tmp/je1000esil-en-html
python $PKG/validate_source.py --output tmp/je1000esil-en-html
python -m unittest tests.test_je1000esil_us_web
```

`web/en` is the stored replay; `refresh_manifest.py frozen` seals the package inventory last.

`validate_source.py` requires every body line in the page text (headings and short lines as exact elements), every artwork label in live text, alt text or hash-checked art, and every visible text block to occur in the transcription.

## Operator acceptance (2026-12-01)

「1 通过 2 可以 3 保留 4 保留 5 接受 授权合入」 (`source/operator_acceptance.json`): visual acceptance passed; the source pointer (说明书转网页 `reczz28SPRx9psLO`, field 单语言) is approved and verified (7,578,966 bytes, SHA-256 `0f03a8a3…e91e5`); the source concerns stay as printed; the raster symbol-admission binding is accepted (the raster PDF has no vector glyphs, so each row binds page-5 rectangles and caption pixels with a recorded raster comparison); merge is authorized, with the MA row recorded by the coordinator. `source/approval.json` is unchanged because the stored `web/en` IR embeds it.
