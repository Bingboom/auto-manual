"""JHP-2000A US English release for source PDF 16-0102-000427: identity, changes, artwork and replay."""
from __future__ import annotations

import hashlib
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

from bs4 import BeautifulSoup

from tools.manual_ir.hashing import file_sha256
from tools.web.external_source_store import cold_replay_ir_matches, resolve_source_identity
from tools.word.bundle_docx_pandoc import resolve_pandoc_binary

ROOT = Path(__file__).resolve().parents[1]
PACKAGE = ROOT / "manual_sources/JHP-2000A/US/en/git-20261130-ca2e2a73-m000427-release"
PARENT = ROOT / "manual_sources/JHP-2000A/US/en/git-20261110-5b60448e-layout-fixes"
SOURCE_SHA = "ca2e2a73ec9a7edefb22f131c192ab9f631b37cf2a8c7caac75dc1a96a84e3c6"
MARKDOWN = "manual_jhp2000a_us_en.md"
ECO_WARNING = ("When Energy Saving Mode is enabled, the product automatically turns off the AC output if the connected "
               "device’s power consumption remains low for the configured period. When powering devices that require "
               "continuous power, such as refrigerators, routers, security cameras, or aquarium air pumps, we "
               "recommend turning off Energy Saving Mode to prevent unexpected power loss from interrupting their "
               "operation.")
UPS_CAUTION_4 = ("The UPS function works only when a single unit is connected directly to a wall outlet.Do not connect "
                 "multiple portable power stations in series (cascade connection). In a cascaded setup, the UPS "
                 "function will not operate: the unit may fail to switch over during a power outage, causing "
                 "connected devices to shut down.")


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


def markdown() -> str:
    return (PACKAGE / "web/en" / MARKDOWN).read_text(encoding="utf-8")


def lines() -> dict[str, dict]:
    pages = read(PACKAGE / "source/transcription.json")["pages"]
    return {line["id"]: {**line, "page": page["physical_page"]} for page in pages if page["web"]
            for line in page["lines"]}


def callouts(label: str) -> list[BeautifulSoup]:
    soup = BeautifulSoup(markdown(), "html.parser")
    return [cell.find_next_sibling("td") for cell in soup.select("td.manual-callout-label")
            if cell.get_text(strip=True) == label]


class Jhp2000aM000427UsWebTests(unittest.TestCase):
    def test_identity_route_and_release_status(self):
        manifest = read(PACKAGE / "source_manifest.json")
        self.assertEqual(manifest["target"]["technical_version"], PACKAGE.name)
        self.assertEqual((manifest["target"]["model"], manifest["target"]["region"]), ("JHP-2000A", "US"))
        self.assertEqual(manifest["route"], "JHP-2000A/US/en/md")
        self.assertTrue(manifest["legacy_default"])
        self.assertEqual(manifest["original_source"]["sha256"], SOURCE_SHA)
        self.assertEqual(manifest["base_record"]["record_id"], "reczz28SlRGJgwo3")
        self.assertEqual(read(PACKAGE / "source/en/content.json")["source_sha256"], SOURCE_SHA)
        self.assertEqual(read(PACKAGE / "source/transcription.json")["source_sha256"], SOURCE_SHA)
        ir = read(PACKAGE / "web/en/manual.ir.json")
        self.assertEqual(ir["metadata"]["markdown_filename"], MARKDOWN)
        self.assertEqual(manifest["publication_status"], "operator-authorized-git-only-release")
        self.assertTrue(ir["metadata"]["publication_eligible"])
        approval = read(PACKAGE / "source/approval.json")
        self.assertEqual(approval["source_sha256"], SOURCE_SHA)
        self.assertEqual(approval["target"], manifest["target"])

    def test_source_identity_resolves(self):
        manifest = read(PACKAGE / "source_manifest.json")
        try:
            sha = resolve_source_identity(PACKAGE / manifest["original_source"]["filename"])[1]
        except ValueError:
            self.skipTest("16-0102-000427 pointer not yet added (needs the Feishu file token)")
        self.assertEqual(sha, SOURCE_SHA)

    def test_inputs_are_pinned(self):
        manifest = read(PACKAGE / "source_manifest.json")
        for row in manifest["inputs"]:
            path = PACKAGE / row["path"]
            if path.suffix == ".pdf" and not path.exists():
                continue  # the raw PDF is never committed
            self.assertEqual(file_sha256(path), row["sha256"], row["path"])
        listed = {row["path"] for row in manifest["inputs"]}
        for folder in ("source", "assets"):
            for path in (PACKAGE / folder).rglob("*"):
                if path.is_file():
                    self.assertIn(path.relative_to(PACKAGE).as_posix(), listed)

    def test_every_web_line_is_text_in_the_page(self):
        page = squash(BeautifulSoup(markdown(), "html.parser").get_text(""))
        alts = squash(" ".join(img.get("alt", "") for img in BeautifulSoup(markdown(), "html.parser").find_all("img")))
        missing = [key for key, line in lines().items()
                   if squash(line["text"]).replace("[+]", "+") not in page and squash(line["text"]) not in alts]
        self.assertEqual(missing, [])

    def test_inbox_has_four_cards_in_print_order(self):
        soup = BeautifulSoup(markdown(), "html.parser")
        inbox = soup.select_one("figure.hb-inbox-composition")
        self.assertEqual(inbox["data-card-count"], "4")
        cards = [(li.img["src"], li.get_text(" ", strip=True)) for li in inbox.select("li.hb-inbox-card")]
        self.assertEqual(cards, [("assets/inbox-unit.png", "Jackery HomePower 2000 Plus"),
                                 ("assets/inbox-cable.png", "AC Charging Cable"),
                                 ("assets/inbox-usb-c-cable.png", "USB-C Cable"),
                                 ("assets/inbox-documents.png", "Documents")])

    def test_energy_saving_warning_follows_the_note(self):
        (body,) = [b for b in callouts("WARNING") if "Energy Saving Mode is enabled" in b.get_text()]
        self.assertEqual(body.get_text(" ", strip=True), ECO_WARNING)
        text = markdown()
        self.assertLess(text.index("Manual switching is required for mode changes."),
                        text.index("connected device’s power consumption remains low"))
        self.assertLess(text.index("remains low for the configured period"), text.index("LED LIGHT ON/OFF"))

    def test_ups_warning_precedes_four_bullet_caution(self):
        text = markdown()
        warning = text.index("Do not use this product for applications such as data servers")
        caution = text.index("This product does not support 0 ms switching.")
        self.assertLess(text.index("returns to its rated output power."), warning)
        self.assertLess(warning, caution)
        (ups_warning,) = [b for b in callouts("WARNING") if "pacemaker" in b.get_text()]
        self.assertEqual([li.get_text(strip=True) for li in ups_warning.select("li")],
                         ["Medical devices and other equipment closely related to life safety.",
                          "Critical equipment such as social infrastructure and public services.",
                          "Business-critical enterprise equipment, etc."])
        (ups_caution,) = [b for b in callouts("CAUTION") if "0 ms switching" in b.get_text()]
        items = [li.get_text(" ", strip=True) for li in ups_caution.select("li")]
        self.assertEqual(len(items), 4)
        self.assertEqual(items[3], UPS_CAUTION_4)

    def test_change_lines_carry_new_physical_pages(self):
        rows = lines()
        self.assertEqual(rows["box.c3"]["text"], "USB-C Cable")
        self.assertEqual(rows["box.c4"]["text"], "Documents")
        self.assertEqual(rows["opr.eco.warn"]["page"], 13)
        self.assertEqual({rows[k]["page"] for k in rows if k.startswith("res.")}, {14})
        self.assertEqual({rows[k]["page"] for k in rows if k.startswith(("ups.warn", "ups.caut"))}, {15})

    def test_unchanged_copy_is_inherited_from_the_parent(self):
        parent = {line["id"]: line["text"] for page in read(PARENT / "source/transcription.json")["pages"]
                  for line in page["lines"]}
        rows = {key: line["text"] for key, line in lines().items()}
        added = {"box.c3", "box.c4", "opr.eco.warn.l", "opr.eco.warn", "ups.warn.l", "ups.warn1", "ups.warn2",
                 "ups.warn.l1", "ups.warn.l2", "ups.warn.l3", "ups.warn3", "ups.caut4"}
        self.assertEqual(set(rows) - set(parent), added - {"box.c3"})
        for key, value in rows.items():
            if key not in added:
                self.assertEqual(value, parent[key], key)
        self.assertEqual(parent["box.c3"], rows["box.c4"])

    def test_assets_reuse_and_rerender(self):
        recipe = read(PACKAGE / "source/asset_recipe.json")
        changed = {"assets/source-contact-frame.png"}
        for path, digest in recipe["parent_assets_sha256"].items():
            if path not in changed:
                self.assertEqual(file_sha256(PACKAGE / path), digest, path)
        self.assertNotEqual(file_sha256(PACKAGE / "assets/source-contact-frame.png"),
                            recipe["parent_assets_sha256"]["assets/source-contact-frame.png"])
        for item in recipe["reused"]:
            self.assertEqual(file_sha256(PACKAGE / item["path"]), item["sha256"])
            self.assertEqual(file_sha256(ROOT / item["from"]), item["sha256"])
        catalog = {row["key"]: row for row in read(ROOT / "docs/renderers/web/assets/shared/symbols/manifest.json")["assets"]}
        for symbol in recipe["symbols"]:
            self.assertEqual(file_sha256(PACKAGE / symbol["path"]), catalog[symbol["shared_symbol_key"]]["sha256"])
        admission = read(PACKAGE / "source_manifest.json")["symbol_asset_admission"]["locales"]["en"]
        self.assertTrue(all(row["max_mean_channel_error"] <= 0.02 for row in admission))
        for img in BeautifulSoup(markdown(), "html.parser").find_all("img"):
            data = (PACKAGE / "web/en" / img["src"]).read_bytes()
            self.assertEqual(hashlib.sha256(data).hexdigest(), file_sha256(PACKAGE / img["src"]), img["src"])

    def test_content_is_rebuilt_from_transcription(self):
        builder = load("jhp2000a_m000427_build_content", PACKAGE / "build_content.py")
        built = json.loads(json.dumps(builder.build(), ensure_ascii=False))
        self.assertEqual(built, read(PACKAGE / "source/en/content.json"))

    def test_cold_replay_matches_stored_release(self):
        try:
            subprocess.run([resolve_pandoc_binary(None), "--version"], check=True, capture_output=True)
        except (OSError, RuntimeError, subprocess.CalledProcessError):
            self.skipTest("Pandoc unavailable")
        manifest = read(PACKAGE / "source_manifest.json")
        if not all((PACKAGE / row["path"]).is_file() for row in manifest["inputs"]):
            self.skipTest("authoritative PDF identity not present (pointer pending)")
        rebuild = load("jhp2000a_m000427_rebuild", PACKAGE / "rebuild.py")
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "replay"
            rebuild.rebuild(output)
            for name in (MARKDOWN, "_static/source_geometry.css", "_static/web_manual.css"):
                self.assertEqual((output / name).read_bytes(), (PACKAGE / "web/en" / name).read_bytes(), name)
            self.assertTrue(cold_replay_ir_matches(read(output / "manual.ir.json"),
                                                   read(PACKAGE / "web/en/manual.ir.json"), manifest))

    def test_changed_source_input_is_rejected(self):
        module = load("jhp2000a_m000427_rebuild_copy", PACKAGE / "rebuild.py")
        with tempfile.TemporaryDirectory() as temp:
            source = Path(temp) / "source"
            shutil.copytree(PACKAGE, source, ignore=shutil.ignore_patterns("web", "__pycache__", "*.pdf"))
            path = source / "source/en/content.json"
            path.write_text(path.read_text(encoding="utf-8").replace("2048 Wh", "2049 Wh"), encoding="utf-8")
            module.SOURCE_ROOT = source
            with self.assertRaisesRegex(ValueError, "input missing or changed"):
                module.rebuild(Path(temp) / "out")


if __name__ == "__main__":
    unittest.main()
