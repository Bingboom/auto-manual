# JPC-2000A / JP / Japanese — r2: English manufacturer block removed

Git-only release candidate for the route `JPC-2000A/JP/ja/md` (manual `manual_jpc2000a_jp_ja.md`, legacy route `JPC-2000A/JP/md`, alias `manual_jpc2000a_jp_ja`; all unchanged).

## Base

The published version `git-20261118-0fc6fc10-single-geometry-r1` was built from local-only source commit `a3c40586…`, which no remote holds (see `code-as-doc/reviews/single_language_web_batch_2026-11-18.md`, row JPC-2000A JP). Its only durable copy is the Hello-Docs stored bundle. `import_stored_bundle.py` copies that bundle byte-exact from Hello-Docs `main` at `876e6aef…`; the files were last changed in `8eac7bd2…` (#333):

- `base/*.stored`: the stored IR, MyST, stylesheets, `conf.py`, `index.md`, `publish_meta.json` and the sealed r1 evidence. The `.stored` suffix keeps the copied IR and MyST out of corpus scans.
- `web/ja/assets/`: the 11 published artwork files.
- `base/provenance.json`: the repository, commits, and size/SHA-256 of all 20 files.

The body source is unchanged: material 38-0001-000637, Japanese single-language PDF, 7 pages, SHA-256 `0fc6fc10013db5ce3ee6a241c0c0e1ca6541af63eaa6bf1e67cf5c17de4ed54f`, local-only retention. It is not committed.

## Change

On 2026-12-01 the operator decided 「2 删」 (`source/approval.json`): delete the English manufacturer block from the Japanese page, as in the JS-40A JP/ja r2 revision. Removed (`JPC2000A-JP-P07-MANUFACTURER-REMOVED`, body-source physical page 7):

- Manufacturer/Factory: Shenzhen Hello Tech Energy Co.,Ltd.
- Jiaanda Science and technology industrial park,
- the east side of Huafan Road, Tongsheng Community, Dalang Street,
- Longhua District, Shenzhen, Guangdong, China.

These four paragraphs were the only Web content of physical page 7, so the IR page `source_p07` is dropped and the page now ends with the サービス warranty card. The page has no contact QR. Every other IR block keeps its payload and hash. The stylesheets, `conf.py`, `index.md` and artwork are the published bytes. The MyST is regenerated from the IR with the shared `replay_package`. The removal is recorded in IR `metadata.source_block_removals` and in the manifest; `metadata.frozen_source_manifest` is the inherited r1 source record, kept unchanged.

## Rebuild and verify

From the repository root:

```sh
PKG=manual_sources/JPC-2000A/JP/ja/git-20261201-0fc6fc10-single-geometry-r2
python3 $PKG/derive_release.py                        # verify base, write web/ja
python3 $PKG/refresh_manifest.py                      # re-pin and inventory
python3 $PKG/derive_release.py --output /tmp/jpc-cold # cold replay, new dir
python3 -m sphinx -n -W --keep-going -b html $PKG/web/ja /tmp/jpc-html
python3 -m unittest tests.test_jpc2000a_jp_ja_r2
```

## Sources and sealing

No source PDF is committed and no source pointer is needed: the page has no `HB-TABLE-SYMBOL-ICON` table, so `seal_frozen_web_evidence` resolves no original source. The operator's AI-compatible multilingual master (`38-0001-000637 HTO815A-USCAEUUKJP-JAK 说明书 RoHS REACH-Q.pdf`, SHA-256 `b34b635a…`) is recorded in `source/approval.json` for identity only.

Visual acceptance is pending (`source/approval.json`). After it is recorded, rerun `derive_release.py` and `refresh_manifest.py`, then seal the evidence at the real source commit with `seal_frozen_web_evidence` (input-paths.md §2.2).
