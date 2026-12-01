"""JA-TS05A-INSTALL US/en r3: derived from the stored r2 bundle without source NOTE boxes."""
from __future__ import annotations

import difflib
import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import unittest

from tools.web.frozen_ai_web import replay_package
from tools.web.language_release_evidence import _file_inventory, require_publishable_manual_ir
from tools.web.prepared_style_audit import audit_prepared_package_locale

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "manual_sources/JA-TS05A-INSTALL/US/en/git-20261130-c777011a-install-web-r3"
MARKDOWN = "manual_jats05ainstall_us_en.md"
SOURCE_SHA = "c777011ae93931fbd9e17dc73de997ff78bec768b82d449295d4507bc55cbd84"


def read(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def derive_module():
    spec = importlib.util.spec_from_file_location("ts05a_r3_derive", PACKAGE / "derive_release.py")
    module = importlib.util.module_from_spec(spec)
    previous, sys.dont_write_bytecode = sys.dont_write_bytecode, True  # keep the package inventory clean
    try:
        spec.loader.exec_module(module)
    finally:
        sys.dont_write_bytecode = previous
    return module


class JaTs05aInstallR3Tests(unittest.TestCase):
    def test_manifest_binds_inventory_and_keeps_source_identity(self):
        manifest = read(PACKAGE / "source_manifest.json")
        actual = list(_file_inventory(PACKAGE, excluded_roots=(PACKAGE / "source_manifest.json",)))
        self.assertEqual(manifest["inputs"], actual)
        self.assertEqual(manifest["schema_version"], "auto-manual-frozen-web-source/v1")
        self.assertEqual(manifest["target"]["technical_version"], PACKAGE.name)
        self.assertEqual(manifest["derived_single_language_source"]["sha256"], SOURCE_SHA)
        self.assertEqual(manifest["publish_target"]["legacy_aliases"], ["manual_jats05ainstall_us_en"])
        self.assertEqual(manifest["publish_target"]["manual"], MARKDOWN)

    def test_base_is_the_byte_exact_stored_bundle(self):
        provenance = read(PACKAGE / "base/provenance.json")
        self.assertEqual(provenance["published_version"], "git-20261118-c777011a-install-web-r2")
        self.assertEqual(len(provenance["files"]), 61)
        derive_module().verified_inputs()

    def test_only_the_two_source_notes_are_removed(self):
        stored = (PACKAGE / "base" / (MARKDOWN + ".stored")).read_text(encoding="utf-8").splitlines()
        release = (PACKAGE / "web/en" / MARKDOWN).read_text(encoding="utf-8").splitlines()
        delta = [line for line in difflib.ndiff(stored, release) if line.startswith(("- ", "+ "))]
        removed = [line for line in delta if "Source PDF note" in line]
        self.assertEqual(len(removed), 2)
        self.assertTrue(all(line.startswith("- ") for line in delta))
        self.assertEqual([line for line in delta if line not in removed], ["- ", "- "])
        # The printed rows themselves stay as printed.
        text = "\n".join(release)
        self.assertIn("Load Circuit Identification", text)
        self.assertIn("Check the utility power connection and supply status.household loads.", text)
        ir = read(PACKAGE / "web/en/manual.ir.json")
        self.assertEqual([r["physical_page"] for r in ir["metadata"]["source_note_removals"]], [30, 31])
        self.assertEqual(ir["metadata"]["component_inventory"]["HB-CALLOUT-STRIP"], 24)

    def test_publishable_and_shared_style_admitted(self):
        require_publishable_manual_ir(PACKAGE / "web/en")
        manifest = read(PACKAGE / "source_manifest.json")
        self.assertEqual(audit_prepared_package_locale(PACKAGE, PACKAGE / "web/en", manifest)["issues"], [])

    def test_cold_derivation_and_replay_match(self):
        with tempfile.TemporaryDirectory() as temp:
            out = Path(temp) / "cold"
            derive_module().derive(out)
            for path in (out / "web/en").rglob("*"):
                if path.is_file():
                    self.assertEqual(path.read_bytes(), (PACKAGE / path.relative_to(out)).read_bytes(), path)
            (out / "web/en" / MARKDOWN).unlink()
            replay_package(out / "web/en")
            self.assertEqual((out / "web/en" / MARKDOWN).read_bytes(),
                             (PACKAGE / "web/en" / MARKDOWN).read_bytes())


if __name__ == "__main__":
    unittest.main()
