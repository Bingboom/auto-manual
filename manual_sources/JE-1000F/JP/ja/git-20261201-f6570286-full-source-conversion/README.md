# JE-1000F / JP / ja — Git-only Web conversion of the current PDF (Jackery ポータブル電源 1000 New, V2)

Operator decision, 2026-12-01: 「1 重新转换」 after the JP PDF-vs-Web audit. This package converts the JE-1000F Japanese manual afresh from its current single-language PDF. It replaces the reviewed-DOM page on route `JE-1000F/JP/ja/md` (`manual_je1000f_jp.md`, version `git-20260930-d88b32fe-jp-reviewed`, which stays frozen and unchanged). Route, manual file name and legacy metadata (`legacy_default: true`, `legacy_route: JE-1000F/JP/md`, `legacy_aliases: [manual_je1000f_jp]`) are kept identical so existing links keep working.

**Status: `operator-authorized-git-only-release`.** On 2026-12-01 the operator reviewed the 1280/390 renders of the candidate (commit `49016551`) and decided 「1 通过 2 保留 3 保留 授权合入」: visual acceptance passed, the page title 「Jackery ポータブル電源 1000 New（JE-1000F）取扱説明書」 is kept, every printed source error stays verbatim (the 26 rows of `source_manifest.json:source_concerns`), and merge is authorized (MA row recorded by the coordinator). `source/approval.json` binds every reviewed `source/` and `assets/` input, and the IR is publication-eligible. Publication itself is a separate operation.

## Source authority

- 「【Jackery ポータブル電源 1000 New】说明书-JP.pdf」, SHA-256 `f6570286d5467dfe9e58faefe2e05be88e19bfd236e92731259570440b95daa2`, 6,803,814 bytes, 27 pages, 130 × 185 mm, cover 型番：JE-1000F/JE-1000F-SG, V2. 说明书转网页 record `reczz28SfbsHcVX8`, child material 16-0102-000373.
- The PDF is not committed. `JE-1000F-JP-JA.pdf.source-pointer.json` binds it to the 说明书转网页 attachment (table `tbljbjaXaTD6V9PO`, field 单语言, token verified by the coordinator). Builds read the PDF as `JE-1000F-JP-JA.pdf` next to this README when present, and the pointer otherwise; `refresh_manifest.py` pins the pointer.
- Every glyph is outlined. `source/transcription.json` holds the 575-line Web transcription (607 with cover, TOC and back cover), read from 300 dpi renders and cross-checked with Tesseract in both directions. Wording, punctuation, full/half width and values stay as printed. `source_manifest.json:source_concerns` lists suspected source errors for the source owner.
- Model facts come only from this PDF. The same-family JE-1000G JP V3 release supplies line ids, structure and component bindings; the US counterpart `git-20261130-951ba3e4-full-source-conversion` supplies the outlined-source and pointer method.

## Layout and artwork

The Web body is printed pages 01–24 (physical 3–26); cover, paper TOC and back cover stay in the PDF. Every printed block maps to a shared component (`source_manifest.json:component_map`); the recycling box and the 省エネモード port table are declared plain tables (`shared_component_exceptions`). `source/differences.md` lists every content change against the replaced page (with PDF page numbers) and every layout decision. `source/geometry.css` holds only positions and type sizes.

`source/discovery.md` and `source/asset_decisions.json` record the inventory and every reuse or extraction decision:

- Reused byte-identically: the LCD map, four buttons and in-box unit of the replaced page; 26 LCD icons, in-box documents, App badges and App step screens of JE-1000G JP.
- Shared symbol catalog: ten safety symbols bound to their operator-confirmed canonicals (six within 2%, four released through their captions).
- Extracted from this PDF: complete product, operation, charging, App QR and App control panels (the JE-1000F drawings show one AC button), the in-box cable, the recycling marks and the inline 12H icon.

## Rebuild

From the repository root (`requirements.lock`), with the PDF placed as above:

```sh
PKG=manual_sources/JE-1000F/JP/ja/git-20261201-f6570286-full-source-conversion
python "$PKG/derive_assets.py"        # artwork + symbol admission rows
python "$PKG/build_content.py"        # transcription -> source/ja/content.json
python "$PKG/refresh_manifest.py"     # input inventory
python "$PKG/rebuild.py" --output tmp/je1000f-jp
python -m sphinx -n -W --keep-going -b html tmp/je1000f-jp tmp/je1000f-jp-html
python -m unittest tests.test_je1000f_jp_web
```

`rebuild.py` checks every input hash and replays the ComponentSpecs through manual-ir/v2 and the shared Web/MyST pipeline. It enforces the prepared-document shared-style gate and symbol admission. After any source change, copy a fresh render to `web/ja`, then run `refresh_manifest.py frozen`.

Not touched: live Base, queue, source tables, HTML_link, asset registry, shared symbols, workflows and dependencies.
