"""JS-40A JP/ja Web release revision 2: the English manufacturer panel is removed."""
from __future__ import annotations

import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

from tools.web.external_source_store import resolve_source_identity
from tools.web.frozen_ai_web import replay_package
from tools.web.language_release_evidence import _file_inventory, require_publishable_manual_ir

ROOT = Path(__file__).resolve().parents[1]
JA = ROOT / "manual_sources/JS-40A/JP/ja"
RELEASE = JA / "git-20261112-1a96bf34-m000464-release"
REVISION = JA / "git-20261201-1a96bf34-m000464-release-r2"
MARKDOWN = "manual_js40a_jp_ja.md"
AUTHORITY_SHA256 = "1a96bf348255cc47caf18b3df296ced0ccbc28269b1863c442e9e98d8d631b4c"
JP_PDF_SHA256 = "b713db49c5d8a6300177a6eb70d2ee7adbe1fd214bf307cd7c4a1d806dc5aa2d"
GENERATED = {"README.md", "derive_release.py", "source_manifest.json", "source/approval.json",
             "web/ja/manual.ir.json", "web/ja/" + MARKDOWN}


def read(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


class Js40aJpWebRevisionTests(unittest.TestCase):
    def test_manifest_binds_inventory_route_and_authority(self):
        manifest = read(REVISION / "source_manifest.json")
        actual = list(_file_inventory(REVISION, excluded_roots=(REVISION / "source_manifest.json",)))
        self.assertEqual(manifest["inputs"], actual)
        self.assertEqual(manifest["target"]["technical_version"], REVISION.name)
        self.assertEqual(manifest["original_source"]["sha256"], AUTHORITY_SHA256)
        self.assertEqual(resolve_source_identity(REVISION / "source/original.pdf"),
                         resolve_source_identity(RELEASE / "source/original.pdf"))
        self.assertEqual((manifest["route"], manifest["manual"], manifest["legacy_default"],
                          manifest["legacy_route"], manifest["legacy_aliases"]),
                         ("JS-40A/JP/ja/md", MARKDOWN, True, "JS-40A/JP/md", ["manual_js40a_jp_ja"]))

    def test_decision_is_recorded_and_awaits_visual_acceptance(self):
        approval = read(REVISION / "source/approval.json")
        self.assertEqual(approval["operator_quote"], "3 删")
        self.assertEqual(approval["source_sha256"], AUTHORITY_SHA256)
        self.assertEqual(approval["comparison_pdf"]["sha256"], JP_PDF_SHA256)
        status = {"pending": "operator-approved-content-pending-visual-acceptance",
                  "accepted": "operator-approved-git-only-release"}[approval["visual_acceptance"]["status"]]
        ir = read(REVISION / "web/ja/manual.ir.json")
        self.assertEqual(ir["metadata"]["publication_status"], status)
        self.assertEqual(read(REVISION / "source_manifest.json")["publication_status"], status)
        self.assertEqual(ir["metadata"]["operator_source_acceptance"], approval)
        require_publishable_manual_ir(REVISION / "web/ja")

    def test_only_the_manufacturer_panel_differs_from_the_release(self):
        before = (RELEASE / "web/ja" / MARKDOWN).read_text(encoding="utf-8").splitlines()
        after = (REVISION / "web/ja" / MARKDOWN).read_text(encoding="utf-8").splitlines()
        index = next(i for i, line in enumerate(before) if "Manufacturer/Factory" in line)
        self.assertIn("Shenzhen Hello Tech Energy Co.,Ltd.", before[index])
        self.assertEqual(before[index + 1], "")
        self.assertEqual(before[:index] + before[index + 2:], after)
        self.assertNotIn("Manufacturer", "\n".join(after))
        self.assertNotIn("Shenzhen", "\n".join(after))
        self.assertIn("# 株式会社Jackery Japan", after)
        self.assertIn('data-reference-id="contact-qr"', after[-1])
        removals = read(REVISION / "web/ja/manual.ir.json")["metadata"]["source_block_removals"]
        self.assertEqual([(r["block_id"], r["authority_physical_page"]) for r in removals],
                         [("contact:block-0007", 28)])

    def test_every_other_file_is_the_published_bytes(self):
        for path in sorted(RELEASE.rglob("*")):
            relative = path.relative_to(RELEASE).as_posix()
            if path.is_file() and relative not in GENERATED:
                with self.subTest(path=relative):
                    self.assertEqual((REVISION / relative).read_bytes(), path.read_bytes())
        base = read(RELEASE / "web/ja/manual.ir.json")
        kept = read(REVISION / "web/ja/manual.ir.json")
        base_hashes = [b["content_sha256"] for p in base["pages"] for b in p["blocks"]
                       if b["block_id"] != "contact:block-0007"]
        self.assertEqual([b["content_sha256"] for p in kept["pages"] for b in p["blocks"]], base_hashes)
        self.assertEqual(kept["metadata"]["block_count"], base["metadata"]["block_count"] - 1)
        self.assertEqual(kept["metadata"]["component_inventory"], base["metadata"]["component_inventory"])

    def test_cold_replay_matches_stored_markdown(self):
        with tempfile.TemporaryDirectory() as temp:
            web = Path(temp) / "ja"
            shutil.copytree(REVISION / "web/ja", web)
            (web / MARKDOWN).unlink()
            replay_package(web)
            self.assertEqual((web / MARKDOWN).read_bytes(), (REVISION / "web/ja" / MARKDOWN).read_bytes())

    def test_cold_derivation_is_byte_identical(self):
        with tempfile.TemporaryDirectory() as temp:
            out = Path(temp) / "cold"
            subprocess.run([sys.executable, str(REVISION / "derive_release.py"), "--output", str(out)],
                           check=True, cwd=ROOT)
            files = sorted(p.relative_to(out).as_posix() for p in out.rglob("*") if p.is_file())
            self.assertEqual(files, sorted(p.relative_to(REVISION).as_posix()
                                           for p in REVISION.rglob("*") if p.is_file()))
            for relative in files:
                with self.subTest(path=relative):
                    self.assertEqual((out / relative).read_bytes(), (REVISION / relative).read_bytes())


if __name__ == "__main__":
    unittest.main()
