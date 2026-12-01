"""JE-1000E-SIL US/en Git-only conversion of the current single-language PDF."""
from __future__ import annotations

import importlib.util
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

from tools.web.external_source_store import load_pointer_file
from tools.web.frozen_ai_web import replay_package
from tools.web.frozen_source_evidence import seal_frozen_web_evidence
from tools.web.language_release_evidence import _file_inventory, require_publishable_manual_ir
from tools.web.prepared_style_audit import audit_prepared_package_locale
from tools.web.symbol_asset_admission import require_symbol_asset_admission

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "manual_sources/JE-1000E-SIL/US/en/git-20261130-0f03a8a3-source-conversion"
MARKDOWN = "manual_je1000esil_us.md"
POINTER = PACKAGE / "16-0102-000422_Jackery_FridgeGuard_EN.pdf.source-pointer.json"
SOURCE_SHA256 = "0f03a8a32c0b57aa77bf202e255f21a346c364ee55b3da9bc29313f1586e91e5"


def read(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def pointer_ready() -> bool:
    try:
        load_pointer_file(POINTER)
    except ValueError:
        return False
    return True


def validator():
    spec = importlib.util.spec_from_file_location("je1000esil_validate", PACKAGE / "validate_source.py")
    module = importlib.util.module_from_spec(spec)
    previous, sys.dont_write_bytecode = sys.dont_write_bytecode, True  # keep the frozen package clean
    try:
        spec.loader.exec_module(module)
    finally:
        sys.dont_write_bytecode = previous
    return module


class Je1000esilUsWebTests(unittest.TestCase):
    def test_manifest_binds_the_exact_inventory(self):
        manifest = read(PACKAGE / "source_manifest.json")
        frozen = read(PACKAGE / "frozen_source_manifest.json")
        actual = list(_file_inventory(PACKAGE, excluded_roots=(PACKAGE / "frozen_source_manifest.json",)))
        self.assertEqual(frozen["inputs"], actual)
        self.assertEqual(manifest["target"]["technical_version"], PACKAGE.name)
        self.assertEqual(manifest["original_source"]["sha256"], SOURCE_SHA256)
        self.assertEqual(manifest["published_route"],
                         {"route": "JE-1000E-SIL/US/en/md", "manual": MARKDOWN,
                          "legacy_route": "JE-1000E-SIL/US/md", "legacy_aliases": ["manual_je1000esil_us"],
                          "replaces_version": "git-20261104-9d3b811e"})
        raw = json.loads(POINTER.read_text(encoding="utf-8"))
        self.assertEqual((raw["sha256"], raw["size_bytes"]), (SOURCE_SHA256, manifest["original_source"]["size"]))

    def test_release_is_publishable_and_styles_are_shared(self):
        require_publishable_manual_ir(PACKAGE / "web/en")
        approval = read(PACKAGE / "source/approval.json")
        self.assertIn("按最新 PDF", approval["operator_quote"])
        self.assertEqual(approval["source_sha256"], SOURCE_SHA256)
        report = audit_prepared_package_locale(PACKAGE, PACKAGE / "web/en", read(PACKAGE / "source_manifest.json"))
        self.assertEqual(report["issues"], [])

    def test_every_transcription_line_is_on_the_page_and_nothing_else(self):
        result = validator().validate(PACKAGE / "web/en")
        self.assertEqual(result["covered_body_lines"], result["body_lines"])
        self.assertEqual((result["body_lines"], result["artwork_labels"]), (370, 22))

    def test_pdf_corrections_are_present(self):
        markdown = (PACKAGE / "web/en" / MARKDOWN).read_text(encoding="utf-8")
        self.assertIn("connect multiple portable power stations in series (cascade connection)", markdown)
        self.assertIn("DC input voltage range (36.8V-56V)", markdown)
        self.assertNotIn("16V", markdown)
        self.assertNotIn("CHARGING VIA AC WALL OUTLET", markdown)
        self.assertIn("5310 Bunche Dr., Fremont, CA 94538-8301", markdown)

    def test_cold_replay_matches_stored_markdown(self):
        with tempfile.TemporaryDirectory() as temp:
            web = Path(temp) / "en"
            shutil.copytree(PACKAGE / "web/en", web)
            (web / MARKDOWN).unlink()
            replay_package(web)
            self.assertEqual((web / MARKDOWN).read_bytes(), (PACKAGE / "web/en" / MARKDOWN).read_bytes())

    def test_seal_requires_matching_markdown(self):
        with tempfile.TemporaryDirectory() as temp:
            md = Path(temp) / "md"
            shutil.copytree(PACKAGE / "web/en", md)
            (md / MARKDOWN).write_text("tampered\n", encoding="utf-8")
            with self.assertRaises(RuntimeError):
                seal_frozen_web_evidence(
                    source_manifest_path=PACKAGE / "source_manifest.json", source_root=PACKAGE,
                    language="en", markdown_dir=md, markdown_name=MARKDOWN,
                    html_dir=Path(temp) / "html", evidence_dir=Path(temp) / "ev", git_ref="test")

    @unittest.skipUnless(pointer_ready(), "source pointer still lacks the Feishu attachment field/file token")
    def test_symbol_rows_admit_against_the_source_binding(self):
        manifest = read(PACKAGE / "source_manifest.json")
        report = require_symbol_asset_admission(PACKAGE / "web/en", PACKAGE, manifest, "en")
        self.assertEqual(len(report), 7)


if __name__ == "__main__":
    unittest.main()
