# JE-1000F / US / en — Git-only Web conversion of the current PDF

Operator decision, 2026-11-30: 「按最新 PDF 重新转换」 for the two template-built US English Web manuals. This package converts the Jackery Explorer 1000 English manual afresh from its current single-language PDF. It replaces the template-built page on route `JE-1000F/US/en/md` (`manual_je1000f_us.md`, version 2.5, built from `review/JE-1000F-US`). Route, manual file name and legacy metadata (`legacy_default: true`, `legacy_route: JE-1000F/US/md`, `legacy_aliases: [manual_je1000f_us]`) are kept identical so existing links keep working.

**Status: `operator-authorized-git-only-release`.** On 2026-12-01 the operator reviewed the 1280/390 renders of the candidate (commit `95f48fd3`) and decided 「1 通过 2 可以 3 保留 4 保留 5 接受 授权合入」: visual acceptance passed, the Feishu source pointer may be written, every printed source error stays verbatim (including the key-combination row-3 label order), the font rendering of 「x」 is accepted, and merge is authorized (MA row recorded by the coordinator). `source/approval.json` binds every reviewed `source/` and `assets/` input, and the IR is publication-eligible. Publication itself is a separate operation.

## Source authority

- 「【Jackery Explorer 1000】说明书-EN.pdf」, SHA-256 `951ba3e4d234f2f39162e04df3baaa97a47ba59bf40e98f1f02d1eaa6798984d`, 4,622,489 bytes, 22 pages, cover Model JE-1000F / JE-1000F-SG, V2. 说明书转网页 record `reczz28Sj9nxxBKS`, child material 16-0102-000404.
- The PDF is not committed. `JE-1000F-US-en-V2.pdf.source-pointer.json` binds it to the 说明书转网页 attachment (table `tbljbjaXaTD6V9PO`, field 单语言). Builds read the PDF as `JE-1000F-US-en-V2.pdf` next to this README when present, and the pointer otherwise; `refresh_manifest.py` pins the pointer.
- Every glyph is outlined. `source/transcription.json` holds the 498-line transcription, cross-checked with Tesseract in both directions. Wording, punctuation and spelling stay as printed. `source_manifest.json:source_concerns` lists suspected source errors for the source owner.
- Model facts come only from this PDF. The JHP-1000A US full-source-alignment release supplies structure, component bindings and the source-geometry method; it is the same document family.

## Layout and artwork

The Web body is the preface (physical 2) and printed pages 01–18 plus the back-cover contact (physical 4–22). The cover and paper TOC stay in the PDF. Every printed block maps to a shared component (`source_manifest.json:component_map`). `source/differences.md` lists every content change against the replaced page and every layout decision. `source/geometry.css` holds only positions and type sizes.

`source/discovery.md` and `source/asset_decisions.json` record the inventory and every reuse or extraction decision:

- Reused files: 23 LCD icons, four shared buttons, the shared FCC mark, the store badges and two warning frames.
- Shared symbol catalog variants: 11 safety symbols, admitted against this PDF. Nine pass the fixed 2% tolerance; two pass through their operator-confirmed canonical groups.
- Extracted from this PDF: complete product, operation, charging and App panels, three LCD icons and the frames that have no existing match.

## Rebuild

From the repository root (`requirements.lock`), with the PDF placed as above:

```sh
PKG=manual_sources/JE-1000F/US/en/git-20261130-951ba3e4-full-source-conversion
python "$PKG/derive_assets.py"        # artwork + symbol admission rows
python "$PKG/build_content.py"        # transcription -> source/en/content.json
python "$PKG/refresh_manifest.py"     # input inventory
python "$PKG/rebuild.py" --output tmp/je1000f-us
python -m sphinx -n -W --keep-going -b html tmp/je1000f-us tmp/je1000f-us-html
python -m unittest tests.test_je1000f_us_web
```

`rebuild.py` checks every input hash and replays the ComponentSpecs through manual-ir/v2 and the shared Web/MyST pipeline. It enforces the prepared-document shared-style gate and symbol admission. After any source change, copy a fresh render to `web/en`, then run `refresh_manifest.py frozen`.

Not touched: live Base, queue, source tables, HTML_link, asset registry, workflows and dependencies.
