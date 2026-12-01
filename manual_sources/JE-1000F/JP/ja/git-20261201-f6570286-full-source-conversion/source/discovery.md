# JE-1000F JP V2 — source discovery and artwork reuse record

Recorded before extraction, per the Web artwork reuse order
(`docs/renderers/contracts/STYLE_DEFINITION/web-artwork-reuse.md`).

## Source

- 说明书转网页 record `reczz28SfbsHcVX8` (table `tbljbjaXaTD6V9PO`, field 单语言, child material 16-0102-000373):
  「【Jackery ポータブル電源 1000 New】说明书-JP.pdf」, 6,803,814 bytes, SHA-256
  `f6570286d5467dfe9e58faefe2e05be88e19bfd236e92731259570440b95daa2`, used locally as `JE-1000F-JP-JA.pdf` and pinned by
  `JE-1000F-JP-JA.pdf.source-pointer.json` (the PDF is not committed).
- 27 pages, 368.79 × 524.69 pt (130 × 185 mm). No fonts and no text layer: every glyph is outlined; artwork is vector.
  p1 cover (Jackery ポータブル電源 1000 New 取扱説明書, 型番：JE-1000F/JE-1000F-SG, V2, 国内専用/For use only in Japan),
  p2 目次 (JP 日本語 01-24), p3–p26 printed 01–24, p27 back cover (App text, badges and QR).
- Layout generation: the same 1000 New Japanese layout as JE-1000G JP V3 (same chapters, 25-position LCD, same component
  blocks); JE-1000F prints one AC output button (JE-1000G: AC1/AC2), so every product drawing, the key-combination table,
  the frequency/energy-saving/Wi-Fi instructions and the App control panel differ.

## Inventory searched

| Candidate root | What was compared |
| --- | --- |
| `manual_sources/JE-1000F/JP/ja/git-20260930-d88b32fe-jp-reviewed/web/ja/assets` (replaced page) | LCD map, in-box art, shared buttons, 12H icon, symbols; its operation/charging art is textless redraws with HTML labels (`native-*.svg`), not complete source panels |
| `manual_sources/JE-1000G/JP/ja/git-20261103-6cf12013-shared-symbols/assets` (same-family reference) | every panel (content-cropped 3x raster comparison and difference maps), 26 LCD icons, in-box documents, App art |
| `manual_sources/JE-1500D/JP/ja/git-20261019-6ddeef54-v2/assets`, `manual_sources/JE-1000F/US/en/git-20261130-951ba3e4-full-source-conversion/assets` | in-box, LCD and button candidates |
| `docs/renderers/web/assets/shared/symbols/manifest.json` (`canonical_groups`) | the ten 絵表示の説明 symbols: confirmed group canonical, `compare_symbol` 2% or caption release |

## Decisions (summary; per-file rows in `asset_decisions.json`)

| Slot | Decision | Reason | Background |
| --- | --- | --- | --- |
| LCD map | reuse the replaced page's `pdf-lcd-overview.svg` byte-identical | same LCD art (0.23% content raster difference against p9) | complete map |
| App badges, App steps 2.1/2.2 and 2.3–2.5 | reuse JE-1000G JP `app-store.png`, `app-add.png`, `app-results.png` byte-identical | same App screens and badges (1.55% / 0.54% / 0.26% raster difference, sub-pixel anti-aliasing only) | App frames kept |
| front / right overview, POWER, AC, 50/60Hz, USB/car, energy-saving, LED and LCD-screen panels, UPS, AC/solar/car charging, App QR, App control panel | new complete panels at 3x from this PDF | the JE-1000F product drawing (single AC button), labels or QR modules differ from JE-1000G (0.27%–7.2% raster difference, localized in the product front panel or labels); the replaced page has no complete panels | panel, leader lines, captions, phone frames kept; in-panel body copy removed by `strip` and carried as native text |
| 26 LCD icons | reuse the JE-1000G JP files byte-identical | each passes the fixed 2% comparison against this PDF's paths (0.26%–1.98%) | transparent |
| key-combination buttons (POWER, AC, DC/USB, LIGHT) | reuse the replaced page's `shared-buttons/*.svg` byte-identical | 0.54%–1.53%; POWER, DC/USB and LIGHT are the same bytes as the JE-1000G buttons | transparent |
| in-box unit, documents | reuse the replaced page's `inbox-unit.svg` (1.20%) and JE-1000G `inbox-documents.svg` (1.40%) | same drawings | transparent |
| in-box AC cable, Li-ion 32, two crossed-bin marks, inline 12H | native vector extraction | no existing file within 2% (the replaced page's `energy-12h.svg` is a hand-drawn approximation that fails the comparison; the second crossed bin is new in this edition) | transparent |
| ten safety symbols | bind each operator-confirmed group canonical (SCG-20261103) | warning 1.65%, read-manual 1.13%, keep-away-from-children 1.52%, do-not-dismantle 1.13%, mandatory 1.64%, prohibited 0.39% pass the fixed 2%; no-open-flame 2.11%, unplug 3.13%, no-wet-hands 4.83%, keep-dry 5.48% released through their listed captions | transparent |

No body text or table is an image: all copy is native HTML from `transcription.json`.
