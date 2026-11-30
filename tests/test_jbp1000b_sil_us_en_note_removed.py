"""JBP-1000B-SIL US/en Git-only release: operator-removed POWER ON/OFF note."""
from __future__ import annotations

import difflib
import importlib.util
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

from tools.web.external_source_store import resolve_source_identity
from tools.web.frozen_ai_web import replay_package
from tools.web.language_release_evidence import _file_inventory, require_publishable_manual_ir
from tools.web.prepared_style_audit import audit_prepared_package_locale
from tools.web.symbol_asset_admission import require_symbol_asset_admission

ROOT = Path(__file__).resolve().parents[1]
FAMILY = ROOT / "data/manual_sources/JBP-1000B-SIL/US"
PACKAGE = FAMILY / "git-20261130-7afcb2a1-en-note-removed"
PARENT = FAMILY / "git-20261110-7afcb2a1-lcd-linebreak"
PUBLISHED = FAMILY / "git-20261008-7afcb2a1"
POINTER = "Jackery Battery Pack-1.pdf"
MARKDOWN = "manual_jbp1000bsil_us_en.md"
NOTE = "The product will automatically shut down if it is not charged or no loads are connected for 2 hours."


def read(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def load(name: str):
    spec = importlib.util.spec_from_file_location(f"jbp_note_{name}", PACKAGE / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    previous, sys.dont_write_bytecode = sys.dont_write_bytecode, True  # keep the package inventory clean
    try:
        spec.loader.exec_module(module)
    finally:
        sys.dont_write_bytecode = previous
    return module


class JbpUsEnNoteRemovedTests(unittest.TestCase):
    def test_manifest_binds_the_exact_inventory_and_unchanged_authority(self):
        manifest = read(PACKAGE / "source_manifest.json")
        actual = list(_file_inventory(PACKAGE, excluded_roots=(PACKAGE / "source_manifest.json",)))
        self.assertEqual(manifest["inputs"], actual)
        self.assertEqual(manifest["target"], {"model": "JBP-1000B-SIL", "region": "US", "languages": ["en"],
                                              "technical_version": PACKAGE.name})
        self.assertEqual(resolve_source_identity(PACKAGE / POINTER), resolve_source_identity(PUBLISHED / POINTER))
        self.assertEqual(manifest["source_errata"][0]["id"], "JBP1000BSIL-US-EN-P7-POWER-NOTE")

    def test_release_is_publishable_and_recorded(self):
        require_publishable_manual_ir(PACKAGE / "web/en")
        approval = read(PACKAGE / "source/approval.json")
        self.assertEqual(approval["comparison_source"]["sha256"],
                         "9430c0c169281b65f89e9bb47ac8606b7f4eaafb050956956f2a2bc2f96f14fb")
        self.assertEqual([d["choice"] for d in approval["decisions"]], ["delete"])

    def test_only_the_note_differs_from_the_parent(self):
        parent = (PARENT / "web/en" / MARKDOWN).read_text(encoding="utf-8")
        release = (PACKAGE / "web/en" / MARKDOWN).read_text(encoding="utf-8")
        removed = [line for line in difflib.ndiff(parent.splitlines(), release.splitlines())
                   if line.startswith(("- ", "+ "))]
        self.assertEqual(len(removed), 2)
        before, after = removed[0][2:], removed[1][2:]
        self.assertIn(NOTE, before)
        self.assertNotIn(NOTE, release)
        table = before[before.index('<table class="manual-callout-table'):before.index("</table>") + 8]
        self.assertEqual(before.replace(table, ""), after)
        for relative in ("_static/source_presentation.css", "_static/web_manual.css", "conf.py", "index.md"):
            self.assertEqual((PACKAGE / "web/en" / relative).read_bytes(),
                             (PARENT / "web/en" / relative).read_bytes())
        for asset in (PARENT / "web/en/assets").iterdir():
            self.assertEqual((PACKAGE / "web/en/assets" / asset.name).read_bytes(), asset.read_bytes())

    def test_native_coverage_keeps_only_the_bound_exception(self):
        validator = load("validate_source")
        report = validator.validate(PACKAGE / "web/en")
        self.assertEqual(report["operator_removed_blocks"], [[7, 2]])
        with tempfile.TemporaryDirectory() as temp:
            web = Path(temp) / "en"
            shutil.copytree(PACKAGE / "web/en", web)
            markdown = web / MARKDOWN
            markdown.write_text(markdown.read_text(encoding="utf-8") + f"\n<p>{NOTE}</p>\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "operator-removed text still rendered"):
                validator.validate(web)

    def test_shared_style_and_symbol_admission(self):
        manifest = read(PACKAGE / "source_manifest.json")
        self.assertEqual(audit_prepared_package_locale(PACKAGE, PACKAGE / "web/en", manifest)["issues"], [])
        self.assertEqual(len(require_symbol_asset_admission(PACKAGE / "web/en", PACKAGE, manifest, "en")), 7)

    def test_cold_derivation_and_replay_match(self):
        with tempfile.TemporaryDirectory() as temp:
            out = Path(temp) / "cold"
            load("derive_release").derive(out)
            for path in out.rglob("*"):
                if path.is_file():
                    self.assertEqual(path.read_bytes(), (PACKAGE / path.relative_to(out)).read_bytes(), path)
            (out / "web/en" / MARKDOWN).unlink()
            replay_package(out / "web/en")
            self.assertEqual((out / "web/en" / MARKDOWN).read_bytes(),
                             (PACKAGE / "web/en" / MARKDOWN).read_bytes())


if __name__ == "__main__":
    unittest.main()
