# JE-1000F US en — discovery and artwork inventory

Authority: 「【Jackery Explorer 1000】说明书-EN.pdf」, SHA-256 `951ba3e4d234f2f39162e04df3baaa97a47ba59bf40e98f1f02d1eaa6798984d`, 4,622,489 bytes, 22 pages of 368.79 × 524.69 pt, every glyph outlined (no text layer, no embedded raster except the App screenshots and QR codes). Cover: Model JE-1000F / JE-1000F-SG, V2. Record: 说明书转网页 `reczz28Sj9nxxBKS`, child material 16-0102-000404.

## Page map

| Physical | Printed | Content | Web |
| --- | --- | --- | --- |
| 1 | – | cover | no |
| 2 | – | EN IMPORTANT preface | yes |
| 3 | – | paper TOC | no |
| 4–5 | 01–02 | safety, operating instructions, grounding WARNING, DANGER, maintenance, meaning of symbols (4 signal rows, 6 + 5 pictograms) | yes |
| 6 | 03 | FCC, what's in the box | yes |
| 7 | 04 | product overview (front, right side) | yes |
| 8–9 | 05–06 | LCD map ①–㉕ and 26-row icon table | yes |
| 10–13 | 07–10 | operations: power, AC, DC/USB, energy saving, LED, resume, LCD screen, key combinations | yes |
| 13–14 | 10–11 | UPS | yes |
| 14–17 | 11–14 | charging, storage, troubleshooting | yes |
| 18 | 15 | specifications | yes |
| 19 | 16 | warranty | yes |
| 20–21 | 17–18 | App setup | yes |
| 22 | – | back cover contact | yes |

## Family match

The JHP-1000A US PDF (`cb256e64…`, HomePower 1000) has the same page size, typography, chapter order and component layout. Its full-source-alignment release supplies ids, component bindings and the source-geometry method. Page-level differences: JE-1000F has one AC button and a Total Output label (no AC1/AC2), 11 safety pictograms instead of 7, a rewritten TOU/UPS LCD text, a new Energy Saving Mode text and WARNING placed before the disable panel, a two-figure solar section, a 6-row output table without a 2 × USB-C group, one circled footnote, and no App NOTE after the control panel.

## Artwork inventory (before extraction)

Searched, in order: the current template-built page bundle (Hello-Docs origin/main `docs/publish/sources/web/JE-1000F/US/en/md/assets`, 73 files); the JHP-1000A US full-source-alignment release assets; JE-1000F CN/EU/JP packages; the promoted JE-1000F US App UI assets (`docs/templates/word_template/common_assets/app/je1000f_us`); the shared button, LCD and symbol catalogs. Every reuse candidate was compared with the own-PDF glyph by the fixed symbol comparison (`tools.web.symbol_asset_admission`, 2% mean channel error).

- Reused byte-exact: 23 LCD icons and the solar/LCD SVGs of the JHP-1000A release, the shared POWER / AC / DC/USB / LED buttons, the shared FCC mark, the App Store/Google Play badges (same bytes as the current page), and the JHP-1000A risk band and WARNING card frames (byte-identical renders of this PDF).
- Safety symbols: 11 shared catalog variants (no catalog file added); 9 pass the fixed tolerance, the fire and children rows pass through their operator-confirmed canonical groups (SCG-20261103).
- Extracted from this PDF: product, LCD map, operation, UPS, charging, in-box and App panels (complete, 3x), the grounding/danger/contact frames and two small glyphs (5x), and three LCD icons with no existing file within tolerance (quiet charging 0.0261, AC wall charging 0.0235, 888V 88Hz readout 0.117 against the nearest existing file).
- Not reused, with reason: current-page operation/overview art (textless or composite of an older layout, template-drawn callouts); promoted App screenshots (clipped phone frames, no step labels, scan screen lacks the printed "Explorer 1000" row); current-page QR (not in this repository).

`source/asset_decisions.json` records every slot.
