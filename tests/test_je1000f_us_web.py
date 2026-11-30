"""JE-1000F US Git-only conversion: source identity, verbatim copy, artwork and replay."""
from __future__ import annotations

import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

from bs4 import BeautifulSoup

from tools.manual_ir.hashing import file_sha256
from tools.word.bundle_docx_pandoc import resolve_pandoc_binary
from tools.web.external_source_store import cold_replay_ir_matches, resolve_source_identity

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "manual_sources/JE-1000F/US/en/git-20261130-951ba3e4-full-source-conversion"
SOURCE_SHA = "951ba3e4d234f2f39162e04df3baaa97a47ba59bf40e98f1f02d1eaa6798984d"
MARKDOWN = "manual_je1000f_us.md"
CHAPTERS = ["IMPORTANT SAFETY INFORMATION", "MEANING OF SYMBOLS", "FCC", "WHAT'S IN THE BOX",
            "PRODUCT OVERVIEW", "LCD DISPLAY", "OPERATIONS", "UNINTERRUPTIBLE POWER SUPPLY (UPS)",
            "CHARGING", "STORAGE", "TROUBLESHOOTING", "SPECIFICATIONS", "WARRANTY", "APP SETUP"]
# Content the replaced template-built page lacked (operator audit 2026-11-30), physical PDF pages 11 and 14.
AUDIT_ADDITIONS = {
    "eco.warn": "refrigerators, routers, security cameras, or aquarium air pumps",
    "ups.c.i4": "Do not connect multiple portable power stations in series (cascade connection).",
    "ups.w.p1": "Do not use this product for applications such as data servers or medical devices",
    "ups.w.p3": "Individuals who wear a cardiac pacemaker (pacemaker implant recipients) must not use this product.",
}


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def read(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def squash(value: str) -> str:
    return "".join(value.split())


def visible_text(markdown: str) -> str:
    soup = BeautifulSoup(markdown, "html.parser")
    for node in soup.find_all(["style", "script"]):
        node.decompose()
    return squash(soup.get_text(""))


def web_lines() -> list[dict]:
    pages = read(PACKAGE / "source/transcription.json")["pages"]
    return [line for page in pages if page["web"] for line in page["lines"]]


def source_available() -> bool:
    name = read(PACKAGE / "source_manifest.json")["original_source"]["filename"]
    return (PACKAGE / name).is_file() or (PACKAGE / (name + ".source-pointer.json")).is_file()


class Je1000fUsWebTests(unittest.TestCase):
    def test_identity_route_and_status(self):
        manifest = read(PACKAGE / "source_manifest.json")
        self.assertEqual(manifest["target"]["model"], "JE-1000F")
        self.assertEqual((manifest["target"]["region"], manifest["target"]["languages"]), ("US", ["en"]))
        self.assertEqual(manifest["target"]["technical_version"], PACKAGE.name)
        self.assertEqual(manifest["route"], "JE-1000F/US/en/md")
        self.assertEqual(manifest["manual_filename"], MARKDOWN)
        self.assertIs(manifest["legacy_default"], True)
        self.assertEqual(manifest["legacy_route"], "JE-1000F/US/md")
        self.assertEqual(manifest["legacy_aliases"], ["manual_je1000f_us"])
        self.assertEqual(manifest["base_record"]["record_id"], "reczz28Sj9nxxBKS")
        self.assertEqual(manifest["base_record"]["material_number"], "16-0102-000404")
        self.assertEqual(manifest["original_source"]["sha256"], SOURCE_SHA)
        self.assertTrue((PACKAGE / "web/en" / MARKDOWN).is_file())
        ir = read(PACKAGE / "web/en/manual.ir.json")
        if manifest["publication_status"] == "operator-authorized-git-only-release":
            self.assertTrue(ir["metadata"]["publication_eligible"])
        else:
            self.assertEqual(manifest["publication_status"], "candidate-pending-operator-review")
            self.assertFalse(ir["metadata"]["publication_eligible"])
            self.assertFalse((PACKAGE / "source/approval.json").exists())

    def test_source_identity(self):
        if not source_available():
            self.skipTest("authoritative PDF and its external-source pointer are not present")
        name = read(PACKAGE / "source_manifest.json")["original_source"]["filename"]
        self.assertEqual(resolve_source_identity(PACKAGE / name)[1], SOURCE_SHA)

    def test_inputs_are_pinned(self):
        manifest = read(PACKAGE / "source_manifest.json")
        for row in manifest["inputs"]:
            if row["path"].endswith(".pdf") and not (PACKAGE / row["path"]).is_file():
                continue  # uncommitted authoritative PDF; identity is checked by test_source_identity
            self.assertEqual(file_sha256(PACKAGE / row["path"]), row["sha256"], row["path"])
        listed = {row["path"] for row in manifest["inputs"]}
        for folder in ("source", "assets"):
            for path in (PACKAGE / folder).rglob("*"):
                if path.is_file():
                    self.assertIn(path.relative_to(PACKAGE).as_posix(), listed)

    def test_every_web_line_is_text_in_the_page(self):
        markdown = (PACKAGE / "web/en" / MARKDOWN).read_text(encoding="utf-8")
        page = visible_text(markdown)
        soup = BeautifulSoup(markdown, "html.parser")
        alts = squash(" ".join(img.get("alt", "") for img in soup.find_all("img")))
        missing = []
        for line in web_lines():
            text = squash(line["text"]).replace("[+]", "+")
            if text not in page and text not in alts:
                missing.append(line["id"])
        self.assertEqual(missing, [])
        self.assertEqual(len(web_lines()), 498)

    def test_audit_additions_present(self):
        rows = {line["id"]: line["text"] for line in web_lines()}
        page = visible_text((PACKAGE / "web/en" / MARKDOWN).read_text(encoding="utf-8"))
        for key, fragment in AUDIT_ADDITIONS.items():
            self.assertIn(fragment, rows[key])
            self.assertIn(squash(fragment), page, key)

    def test_chapters_and_print_only_pages_excluded(self):
        markdown = (PACKAGE / "web/en" / MARKDOWN).read_text(encoding="utf-8")
        headings = [squash(BeautifulSoup(line, "html.parser").get_text())
                    for line in markdown.splitlines() if line.startswith("## ")]
        self.assertEqual([h.lstrip("#") for h in headings], [squash(c) for c in CHAPTERS])
        for print_only in ("TABLE OF CONTENTS", "CONTACT US"):
            self.assertNotIn(print_only, markdown)

    def test_model_facts_come_from_this_source(self):
        markdown = (PACKAGE / "web/en" / MARKDOWN).read_text(encoding="utf-8")
        for fact in ("JE-1000F /JE-1000F-SG", "1024 Wh (20Ah/51.2V⎓)", "About 23.4 lbs/10.6 kg",
                     "4000 cycles to 70%+ capacity", "Jackery Explorer 1000", "SolarSaga 200 × 2"):
            self.assertIn(fact, markdown)
        for foreign in ("JHP-1000A", "HomePower", "AC1", "AC 2", "6000 cycles", "2 × USB-C"):
            self.assertNotIn(foreign, markdown)

    def test_every_symbol_passes_admission(self):
        admission = read(PACKAGE / "source_manifest.json")["symbol_asset_admission"]["locales"]["en"]
        self.assertEqual(len(admission), 11)
        for row in admission:
            if row["max_mean_channel_error"] > 0.02:
                self.assertIn(row.get("canonical_group"), {"no-open-flame", "keep-away-from-children"}, row["asset_ref"])

    def test_assets_reuse_and_decisions(self):
        recipe = read(PACKAGE / "source/asset_recipe.json")
        catalog = read(ROOT / "docs/renderers/web/assets/shared/symbols/manifest.json")
        keys = {row["key"]: row for row in catalog["assets"]}
        for symbol in recipe["symbols"]:
            shared = keys[symbol["shared_symbol_key"]]
            self.assertEqual(shared["path"], symbol["shared_path"])
            self.assertEqual(file_sha256(PACKAGE / symbol["path"]), shared["sha256"])
        for item in recipe["reused"]:
            self.assertEqual(file_sha256(PACKAGE / item["path"]), item["sha256"])
            self.assertEqual(file_sha256(ROOT / item["from"]), item["sha256"])
        markdown = (PACKAGE / "web/en" / MARKDOWN).read_text(encoding="utf-8")
        for img in BeautifulSoup(markdown, "html.parser").find_all("img"):
            self.assertTrue((PACKAGE / "web/en" / img["src"]).is_file(), img["src"])
        decisions = {row["slot"] for row in read(PACKAGE / "source/asset_decisions.json")["rows"]}
        actual = {p.relative_to(PACKAGE).as_posix() for p in (PACKAGE / "assets").iterdir()}
        self.assertEqual(decisions, actual)

    def test_content_is_rebuilt_from_transcription(self):
        builder = load("je1000f_us_build_content", PACKAGE / "build_content.py")
        built = json.loads(json.dumps(builder.build(), ensure_ascii=False))
        self.assertEqual(built, read(PACKAGE / "source/en/content.json"))

    def test_cold_replay_matches_stored_candidate(self):
        if not source_available():
            self.skipTest("authoritative PDF and its external-source pointer are not present")
        try:
            subprocess.run([resolve_pandoc_binary(None), "--version"], check=True, capture_output=True)
        except (OSError, RuntimeError, subprocess.CalledProcessError):
            self.skipTest("Pandoc unavailable")
        rebuild = load("je1000f_us_rebuild", PACKAGE / "rebuild.py")
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "replay"
            rebuild.rebuild(output)
            for name in (MARKDOWN, "_static/source_geometry.css"):
                self.assertEqual((output / name).read_bytes(), (PACKAGE / "web/en" / name).read_bytes(), name)
            self.assertTrue(cold_replay_ir_matches(read(output / "manual.ir.json"),
                                                   read(PACKAGE / "web/en/manual.ir.json"),
                                                   read(PACKAGE / "source_manifest.json")), "manual.ir.json")

    def test_changed_source_input_is_rejected(self):
        module = load("je1000f_us_rebuild_copy", PACKAGE / "rebuild.py")
        with tempfile.TemporaryDirectory() as temp:
            source = Path(temp) / "source"
            shutil.copytree(PACKAGE, source, ignore=shutil.ignore_patterns("web", "evidence", "__pycache__", "*.pdf"))
            path = source / "source/en/content.json"
            path.write_text(path.read_text(encoding="utf-8").replace("1024 Wh", "1025 Wh"), encoding="utf-8")
            module.SOURCE_ROOT = source
            with self.assertRaisesRegex(ValueError, "input missing or changed"):
                module.rebuild(Path(temp) / "out")


if __name__ == "__main__":
    unittest.main()
