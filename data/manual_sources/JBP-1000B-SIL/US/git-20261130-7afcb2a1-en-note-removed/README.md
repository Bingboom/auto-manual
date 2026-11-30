# JBP-1000B-SIL / US / English — POWER ON/OFF note removed

English-only Git release candidate for the route `JBP-1000B-SIL/US/en/md`. French and Spanish are not part of this package; their routes stay on the published `../git-20261008-7afcb2a1`.

## Source

- Authority: the unchanged 52-page `Jackery Battery Pack-1.pdf` (SHA-256 `7afcb2a1e9e7b2011ddbfbe3ed81aa6c5ec5d196e4d9ad008208195fa06b6137`), resolved through the same source pointer as the parent packages. English uses physical pages 2, 4–19 and 52.
- Parent: `../git-20261110-7afcb2a1-lcd-linebreak`, the newest English candidate on main. It already carries the DC Input line break and the migration to shared theme skins that the prepared-document shared-style gate requires of any re-frozen locale. It stays unchanged.
- Comparison: the current Feishu vertical print `16-0102-000421` (`JBP-1000B-SIL_16-0102-000421.pdf`, SHA-256 `9430c0c1…`, 说明书转网页 record `reczz28SlRGJj8nY`). It is recorded in `source/approval.json` only to identify the deletion. It is not committed and it does not replace the authority.

## Change from the parent

The English POWER ON/OFF `HB-CALLOUT-STRIP` Note on physical page 7 (native block 2) is removed: "The product will automatically shut down if it is not charged or no loads are connected for 2 hours." The current vertical print has no such note on its English POWER ON/OFF page (physical page 7). The operator decided on 2026-11-30 to remove it (`source/approval.json`). This is recorded as source erratum `JBP1000BSIL-US-EN-P7-POWER-NOTE` in the IR metadata and the manifest; the authority PDF is unchanged.

Compared with the published English page, the result also inherits the parent's two pending changes: one `<br />` before `Off:` in LCD row 6 (DC Input), as both PDFs print it, and shared operation/optional-accessory skins in place of the old private panel classes and source paint. No other copy, value or artwork changes. All 50 artwork files are byte-identical.

The `power-panel` geometry rules for the inset Note in `source/presentation.css` now match nothing. They are kept so the stylesheet stays byte-identical to the parent.

## Rebuild and verify

From the repository root:

```sh
PKG=data/manual_sources/JBP-1000B-SIL/US/git-20261130-7afcb2a1-en-note-removed
python3 $PKG/derive_release.py                       # rewrite sources and web/en
python3 $PKG/refresh_manifest.py                     # re-pin and inventory
python3 $PKG/derive_release.py --output /tmp/jbp-en-cold   # cold replay, new dir
python3 $PKG/validate_source.py --output /tmp/jbp-en-cold/web/en
python3 -m sphinx -n -W --keep-going -b html $PKG/web/en /tmp/jbp-en-html
python3 $PKG/validate_source.py --output /tmp/jbp-en-html
python3 -m unittest tests.test_jbp1000b_sil_us_en_note_removed
```

`derive_release.py` rebuilds the Manual IR from `source/en/content.json` with the parent's frozen shared metadata, so only the Note changes. It runs the shared-style admission and replays the MyST. `validate_source.py` requires every visible native English line, except the one removed block. That exception is bound to the block's exact text and its erratum, and the Note text must be absent.

## Release

Visual acceptance status is in `source/approval.json`. After acceptance, set it to `accepted`, then rerun `derive_release.py` and `refresh_manifest.py`. The publication status changes and the inventory is rebound. Then seal the English evidence at the real source commit (input-paths.md §2.2) and assemble only the `en` route.
