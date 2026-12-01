# JS-40A JP Japanese Web release, revision 2

Revision of the published [`git-20261112-1a96bf34-m000464-release`](../git-20261112-1a96bf34-m000464-release/README.md) (MA-433), which stays unchanged. This revision removes one block: the English manufacturer panel at the end of the page.

## Change

- **Removed:** the `hb-text-panel` 「Manufacturer/Factory: Shenzhen Hello Tech Energy Co.,Ltd.」 with its English factory address (Jianda Science and technology industrial park, …, Shenzhen, Guangdong, China). It comes from physical page 28 of the package authority.
- **Why:** operator decision 「3 删」, 2026-12-01. The current Japanese single-language PDF ends its back page (physical page 6) with 株式会社Jackery Japan and has no such block. That PDF is *【Jackery SolarSaga 40 Mini】说明书-JP.pdf*, SHA-256 `b713db49c5d8a6300177a6eb70d2ee7adbe1fd214bf307cd7c4a1d806dc5aa2d`, Feishu 说明书转网页 record `reczz28SfbsHf5Dc`.

Every other block, the contact QR, the stylesheets, `conf.py`, `index.md` and all artwork are the published bytes. The route `JS-40A/JP/ja/md`, the file name `manual_js40a_jp_ja.md` and the legacy metadata (`legacy_default` true, legacy route `JS-40A/JP/md`, alias `manual_js40a_jp_ja`) are unchanged.

## Source

The package authority is unchanged: `source/original.pdf` (external source pointer), the multilingual 000464 PDF *38-0001-000464 HTS003B-EU-UK-JP-JAK 说明书 RoHS REACH-Q_竖版.pdf*, SHA-256 `1a96bf34…`, 28 physical pages. The Japanese single-language PDF above is recorded only as the comparison behind the decision (`source/approval.json`, `comparison_pdf`).

## Status

`source/approval.json` records the decision. `visual_acceptance.status` is `accepted` (operator 「1 通过 2 保留」, 2026-12-01, after the 1280/390 renders), so the manifest and IR carry `operator-approved-git-only-release`. Decision 2 keeps the contact QR from authority physical page 28, although the Japanese single-language PDF has none.

## Rebuild and verify

```sh
python3 manual_sources/JS-40A/JP/ja/git-20261201-1a96bf34-m000464-release-r2/derive_release.py
python3 manual_sources/JS-40A/JP/ja/git-20261201-1a96bf34-m000464-release-r2/derive_release.py --output /tmp/js40a-cold
python3 -m sphinx -n -W --keep-going -b html manual_sources/JS-40A/JP/ja/git-20261201-1a96bf34-m000464-release-r2/web/ja /tmp/js40a-jp-html
python3 -m unittest tests.test_js40a_jp_web_r2
```
