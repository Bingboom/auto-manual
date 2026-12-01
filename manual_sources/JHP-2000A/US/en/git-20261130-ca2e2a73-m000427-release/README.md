# JHP-2000A US English — source update to 16-0102-000427

Route `JHP-2000A/US/en/md`, file `manual_jhp2000a_us_en.md`, legacy alias metadata unchanged.

## Source

- Authoritative PDF: 「16-0102-000427_Jackery_HomePower_2000_Plus_EN.pdf」, 24 pages, 3,172,367 bytes,
  SHA-256 `ca2e2a73ec9a7edefb22f131c192ab9f631b37cf2a8c7caac75dc1a96a84e3c6`, Feishu 说明书转网页
  `tbljbjaXaTD6V9PO` record `reczz28SlRGJgwo3`. Outlined text; printed version still V2.
- It replaces 16-0102-000349 (`5b60448e…`), the source of the published package
  `../git-20261103-5b60448e-full-source-alignment-release`.
- The PDF is not committed: `JHP-2000A-US-en-16-0102-000427.pdf.source-pointer.json` binds it (Feishu
  `tbljbjaXaTD6V9PO` / `reczz28SlRGJgwo3`, field 单语言). `derive_release.py` needs a local copy beside this
  README (fetch it with `python -m tools.web.external_source_store fetch <pointer>`); `rebuild.py` replays from
  the pointer alone.

## Base

`../git-20261110-5b60448e-layout-fixes` (registered candidate with the operator-requested LED step
alignment and full contact-QR border, same copy as the published edition). Both parents stay unchanged.

## Changes (physical pages of 16-0102-000427)

1. p6 WHAT'S IN THE BOX: four cards; new 「USB-C Cable」 card (art reused byte-identical from the
   same-family JHP-1000B US card after a shape comparison); Documents becomes card 4.
2. p13 ENERGY SAVING MODE: new WARNING after the NOTE.
3. p14: the AC AND DC OUTPUT RESUME FUNCTION table moves here from p15; wording unchanged.
4. p15 UPS: new WARNING (data servers / medical devices, three-item list, pacemaker) before the
   CAUTION; CAUTION gains a fourth bullet, kept as printed (「outlet.Do」).
5. p24: the contact QR now encodes 160102000427; the contact panel is re-rendered from the new PDF
   with the unchanged recipe rectangle and text strips.

Every other page matches 16-0102-000349 (tolerant 300 dpi pixel diff, Tesseract word diff, visual
reads). p2 of the new PDF is a raster cut off after 「…any update, revision, or」; the preface keeps
the published wording (operator decision 2026-12-01, `source_concerns`).

## Rebuild and verify

```sh
python manual_sources/JHP-2000A/US/en/git-20261130-ca2e2a73-m000427-release/derive_release.py
python -m sphinx -n -W --keep-going -b html manual_sources/JHP-2000A/US/en/git-20261130-ca2e2a73-m000427-release/web/en /tmp/jhp2000a-html
python -m unittest tests.test_jhp2000a_m000427_us_web
```

`derive_release.py` writes the transcription, assets, symbol admission, content, manifest,
`source/approval.json` and `web/en`; `rebuild.py --output <unused dir>` replays the frozen inputs.
## Release authority

`source/approval.json`: 「按最新 PDF 更新这几本网页」 (2026-11-30), then after the 1280/390 renders
「1 通过 2 可以 3 保留 4 保留 5 接受 授权合入」 (2026-12-01): visual acceptance passed, source pointer
approved, source typos (incl. 「outlet.Do」) kept as printed, p2 published wording kept, merge authorized
(MA row recorded by the coordinator).
