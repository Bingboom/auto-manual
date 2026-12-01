"""JPC-2000A JP/ja r2: derived from the stored r1 bundle without the English manufacturer block."""
from __future__ import annotations

import difflib
import importlib.util
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

from tools.web.frozen_ai_web import replay_package
from tools.web.language_release_evidence import _file_inventory, require_publishable_manual_ir
from tools.web.prepared_style_audit import audit_prepared_package_locale

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "manual_sources/JPC-2000A/JP/ja/git-20261201-0fc6fc10-single-geometry-r2"
MARKDOWN = "manual_jpc2000a_jp_ja.md"
SOURCE_SHA = "0fc6fc10013db5ce3ee6a241c0c0e1ca6541af63eaa6bf1e67cf5c17de4ed54f"
REMOVED = [
    "Manufacturer/Factory: Shenzhen Hello Tech Energy Co.,Ltd.",
    "Jiaanda Science and technology industrial park,",
    "the east side of Huafan Road, Tongsheng Community, Dalang Street,",
    "Longhua District, Shenzhen, Guangdong, China.",
]


def read(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def derive_module():
    spec = importlib.util.spec_from_file_location("jpc2000a_r2_derive", PACKAGE / "derive_release.py")
    module = importlib.util.module_from_spec(spec)
    previous, sys.dont_write_bytecode = sys.dont_write_bytecode, True  # keep the package inventory clean
    try:
        spec.loader.exec_module(module)
    finally:
        sys.dont_write_bytecode = previous
    return module


class Jpc2000aJpJaR2Tests(unittest.TestCase):
    def test_manifest_binds_inventory_route_and_source(self):
        manifest = read(PACKAGE / "source_manifest.json")
        actual = list(_file_inventory(PACKAGE, excluded_roots=(PACKAGE / "source_manifest.json",)))
        self.assertEqual(manifest["inputs"], actual)
        self.assertEqual(manifest["schema_version"], "auto-manual-frozen-web-source/v1")
        self.assertEqual(manifest["target"]["technical_version"], PACKAGE.name)
        self.assertEqual(manifest["original_source"]["sha256"], SOURCE_SHA)
        target = manifest["publish_target"]
        self.assertEqual((target["route"], target["manual"], target["legacy_default"],
                          target["legacy_route"], target["legacy_aliases"]),
                         ("JPC-2000A/JP/ja/md", MARKDOWN, True, "JPC-2000A/JP/md", ["manual_jpc2000a_jp_ja"]))
        self.assertEqual(manifest["included_source_pages"], [2, 3, 4, 5, 6])

    def test_base_is_the_byte_exact_stored_bundle(self):
        provenance = read(PACKAGE / "base/provenance.json")
        self.assertEqual(provenance["published_version"], "git-20261118-0fc6fc10-single-geometry-r1")
        self.assertEqual(len(provenance["files"]), 20)
        derive_module().verified_inputs()

    def test_decision_recorded_and_status_follows_visual_acceptance(self):
        approval = read(PACKAGE / "source/approval.json")
        self.assertEqual(approval["operator_quotes"], ["2 删"])
        self.assertEqual(approval["source_sha256"], SOURCE_SHA)
        status = {"pending": "operator-approved-content-pending-visual-acceptance",
                  "accepted": "operator-approved-git-only-release"}[approval["visual_acceptance"]["status"]]
        self.assertEqual(read(PACKAGE / "web/ja/manual.ir.json")["metadata"]["publication_status"], status)
        self.assertEqual(read(PACKAGE / "source_manifest.json")["publication_status"], status)

    def test_only_the_manufacturer_block_is_removed(self):
        stored = (PACKAGE / "base" / (MARKDOWN + ".stored")).read_text(encoding="utf-8").splitlines()
        release = (PACKAGE / "web/ja" / MARKDOWN).read_text(encoding="utf-8").splitlines()
        delta = [line for line in difflib.ndiff(stored, release) if line.startswith(("- ", "+ "))]
        self.assertTrue(all(line.startswith("- ") for line in delta))
        self.assertEqual([line for line in delta if line != "- "], [f"- <p>{text}</p>" for text in REMOVED])
        self.assertEqual(delta.count("- "), 4)
        text = "\n".join(release)
        self.assertNotIn("Manufacturer", text)
        self.assertNotIn("Shenzhen", text)
        self.assertIn('data-component-id="HB-WARRANTY-SECTION"', release[-1])
        base = read(PACKAGE / "base/manual.ir.json.stored")
        kept = read(PACKAGE / "web/ja/manual.ir.json")
        self.assertEqual([p["page_id"] for p in kept["pages"]],
                         [p["page_id"] for p in base["pages"] if p["page_id"] != "source_p07"])
        self.assertEqual([b["content_sha256"] for p in kept["pages"] for b in p["blocks"]],
                         [b["content_sha256"] for p in base["pages"] if p["page_id"] != "source_p07"
                          for b in p["blocks"]])
        self.assertEqual(kept["metadata"]["block_count"], base["metadata"]["block_count"] - 4)
        self.assertEqual(kept["metadata"]["component_inventory"], base["metadata"]["component_inventory"])
        removal, = kept["metadata"]["source_block_removals"]
        self.assertEqual((removal["physical_page"], removal["removed_text"]), (7, REMOVED))

    def test_publishable_and_shared_style_admitted(self):
        require_publishable_manual_ir(PACKAGE / "web/ja")
        manifest = read(PACKAGE / "source_manifest.json")
        self.assertEqual(audit_prepared_package_locale(PACKAGE, PACKAGE / "web/ja", manifest)["issues"], [])

    def test_stored_ir_replays_to_the_stored_markdown(self):
        with tempfile.TemporaryDirectory() as temp:
            web = Path(temp) / "ja"
            for relative in ("manual.ir.json", "conf.py", "index.md",
                             "_static/web_manual.css", "_static/source_geometry.css"):
                (web / relative).parent.mkdir(parents=True, exist_ok=True)
                (web / relative).write_bytes((PACKAGE / "base" / (relative + ".stored")).read_bytes())
            shutil.copytree(PACKAGE / "web/ja/assets", web / "assets")
            replay_package(web)
            self.assertEqual((web / MARKDOWN).read_bytes(),
                             (PACKAGE / "base" / (MARKDOWN + ".stored")).read_bytes())

    def test_cold_derivation_and_replay_match(self):
        with tempfile.TemporaryDirectory() as temp:
            out = Path(temp) / "cold"
            derive_module().derive(out)
            files = sorted(p.relative_to(out).as_posix() for p in (out / "web/ja").rglob("*") if p.is_file())
            self.assertEqual(files, sorted(p.relative_to(PACKAGE).as_posix()
                                           for p in (PACKAGE / "web/ja").rglob("*") if p.is_file()))
            for relative in files:
                with self.subTest(path=relative):
                    self.assertEqual((out / relative).read_bytes(), (PACKAGE / relative).read_bytes())
            (out / "web/ja" / MARKDOWN).unlink()
            replay_package(out / "web/ja")
            self.assertEqual((out / "web/ja" / MARKDOWN).read_bytes(),
                             (PACKAGE / "web/ja" / MARKDOWN).read_bytes())


if __name__ == "__main__":
    unittest.main()
