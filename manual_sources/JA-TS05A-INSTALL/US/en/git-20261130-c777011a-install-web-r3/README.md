# JA-TS05A-INSTALL / US / English — r3: source NOTE boxes removed

Git-only release candidate for the route `JA-TS05A-INSTALL/US/en/md` (manual `manual_jats05ainstall_us_en.md`, legacy route `JA-TS05A-INSTALL/US/md`, alias `manual_jats05ainstall_us_en`; all unchanged).

## Base

The published version `git-20261118-c777011a-install-web-r2` was built from local-only source commit `03d7a835…`, which no remote holds (see `code-as-doc/reviews/single_language_web_batch_2026-11-18.md`, "Retained source issues"). Its only durable copy is the Hello-Docs stored bundle. `import_stored_bundle.py` copies that bundle byte-exact from Hello-Docs `main` at `8eb906d7…`; the files were last changed in `8eac7bd2…` (#333):

- `base/*.stored`: the stored IR, MyST, stylesheets, `conf.py`, `index.md`, `publish_meta.json` and the sealed r2 evidence. The `.stored` suffix keeps the copied IR and MyST out of corpus scans.
- `web/en/assets/`: the 52 published artwork files.
- `base/provenance.json`: the repository, commits, and size/SHA-256 of all 61 files.

The source PDF is unchanged: `JA-TS05A-INSTALL_16-0102-000008.pdf`, 33 pages, SHA-256 `c777011ae93931fbd9e17dc73de997ff78bec768b82d449295d4507bc55cbd84`, Feishu 说明书转网页 record `reczz28SlRGJgyuo`. It is the r2 `derived_single_language_source`. Neither source PDF is committed.

## Change

On 2026-11-30 the operator decided (`source/approval.json`) to remove the two editorial `HB-CALLOUT-STRIP` boxes added on 2026-11-18:

- `ATS-INSTALL-P30-NOTE-REMOVED`, physical page 30: "NOTE — Source PDF note: The Load Circuit Identification row repeats the preceding routing solution in the original PDF. The wording is retained as printed."
- `ATS-INSTALL-P31-NOTE-REMOVED`, physical page 31: "NOTE — Source PDF note: Some corrective measures contain duplicated or concatenated wording in the original PDF. These entries are retained as printed."

The troubleshooting rows themselves keep their source wording as printed. Every other IR block keeps its payload and hash. The stylesheets, `conf.py`, `index.md` and artwork are the published bytes. The MyST is regenerated from the IR with the shared `replay_package`. Removals are recorded in IR `metadata.source_note_removals` and in the manifest. `metadata.frozen_source_manifest` is the inherited r2 source record, kept unchanged.

## Rebuild and verify

From the repository root:

```sh
PKG=manual_sources/JA-TS05A-INSTALL/US/en/git-20261130-c777011a-install-web-r3
python3 $PKG/derive_release.py                      # verify base, write web/en
python3 $PKG/refresh_manifest.py                    # re-pin and inventory
python3 $PKG/derive_release.py --output /tmp/ts05a-cold   # cold replay, new dir
python3 -m sphinx -n -W --keep-going -b html $PKG/web/en /tmp/ts05a-html
python3 -m unittest tests.test_jats05a_install_us_en_r3
```

## Remaining before sealing

Evidence is sealed later at the real source commit with `seal_frozen_web_evidence` (input-paths.md §2.2). The seal's symbol admission resolves `original_source` (`source/original.pdf`). That is the private native vector authority, SHA-256 `f11037ba531ce334a630227ec4e5554248aa56967d600f1f7cbf1b70ca034e53`, display name `026.pdf`. The file must not enter Git. Before sealing:

1. Add `source/original.pdf.source-pointer.json` (`external-source-pointer/v1`) with its Feishu table, record, field and file token, and its size. Optionally add `source/single_language.pdf.source-pointer.json` for `c777011a…`.
2. Rerun `refresh_manifest.py`, then commit.
3. Seal at that commit.

After visual acceptance, also set `visual_acceptance.status` to `accepted` in `source/approval.json`. Then rerun `derive_release.py` and `refresh_manifest.py`.
