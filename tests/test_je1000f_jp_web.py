"""JE-1000F JP Git-only conversion: source identity, verbatim copy, artwork and replay."""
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
PACKAGE = ROOT / "manual_sources/JE-1000F/JP/ja/git-20261201-f6570286-full-source-conversion"
SOURCE_SHA = "f6570286d5467dfe9e58faefe2e05be88e19bfd236e92731259570440b95daa2"
MARKDOWN = "manual_je1000f_jp.md"
CHAPTERS = ["安全上のご注意", "使用上のご注意", "免責事項", "同梱品", "各部の名称", "液晶画面", "使い方", "UPS 機能",
            "充電方法", "トラブルシューティング", "主な仕様", "基本情報", "入力ポート", "出カポート", "温度範囲",
            "保証について", "Jackeryアプリ ユーザーマニュアル"]
# Copy the operator's JP audit (2026-12-01) asked to follow this PDF, by transcription id (physical pages 10-26).
AUDIT_ITEMS = {
    "lcd.d4.t": "計画充電モード",
    "lcd.d6.t": "TOUモード",
    "lcd.d15.b1": "バッテリー節約モードが有効になると、充電および放電の制限が適用され",
    "lcd.d16.t": "充電速度制限",
    "dc.c.i1": "USB-PD Power Source 3 (PS3)",
    "dc.c.i2": "IEC/EN/UL 62368-1",
    "chg.emg.h": "緊急急速充電モード：",
    "chg.sol.c.i1": "同じ型番のJackery製ソーラーパネルを使用し、接続する枚数も揃えてください",
    "chg.sol.voc": "DC入力電圧範囲（16V～60V）",
    "war.lead2": "本保証書は",
    "appm.s3.h": "3. デバイスのバインドを解除するには",
    "appm.s4.h": "4. Wi-Fi・Bluetoothの設定",
    "ups.p4": "最大出力は 1500W に制限され",
    "eco.th1": "出力ポートタイプ",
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


class Je1000fJpWebTests(unittest.TestCase):
    def test_identity_route_and_status(self):
        manifest = read(PACKAGE / "source_manifest.json")
        self.assertEqual(manifest["target"]["model"], "JE-1000F")
        self.assertEqual((manifest["target"]["region"], manifest["target"]["languages"]), ("JP", ["ja"]))
        self.assertEqual(manifest["target"]["technical_version"], PACKAGE.name)
        self.assertEqual(manifest["route"], "JE-1000F/JP/ja/md")
        self.assertEqual(manifest["manual_filename"], MARKDOWN)
        self.assertIs(manifest["legacy_default"], True)
        self.assertEqual(manifest["legacy_route"], "JE-1000F/JP/md")
        self.assertEqual(manifest["legacy_aliases"], ["manual_je1000f_jp"])
        self.assertEqual(manifest["base_record"]["record_id"], "reczz28SfbsHcVX8")
        self.assertEqual(manifest["base_record"]["material_number"], "16-0102-000373")
        self.assertEqual(manifest["original_source"]["sha256"], SOURCE_SHA)
        pointer = read(PACKAGE / (manifest["original_source"]["filename"] + ".source-pointer.json"))
        self.assertEqual((pointer["sha256"], pointer["feishu"]["record_id"]), (SOURCE_SHA, "reczz28SfbsHcVX8"))
        self.assertTrue((PACKAGE / "web/ja" / MARKDOWN).is_file())
        ir = read(PACKAGE / "web/ja/manual.ir.json")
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
            self.assertFalse(row["path"].endswith(".pdf"), "the authoritative PDF is never a pinned input")
            self.assertEqual(file_sha256(PACKAGE / row["path"]), row["sha256"], row["path"])
        listed = {row["path"] for row in manifest["inputs"]}
        for folder in ("source", "assets"):
            for path in (PACKAGE / folder).rglob("*"):
                if path.is_file():
                    self.assertIn(path.relative_to(PACKAGE).as_posix(), listed)

    def test_every_web_line_is_text_in_the_page(self):
        markdown = (PACKAGE / "web/ja" / MARKDOWN).read_text(encoding="utf-8")
        page = visible_text(markdown)
        soup = BeautifulSoup(markdown, "html.parser")
        alts = squash(" ".join(img.get("alt", "") for img in soup.find_all("img")))
        missing = []
        for line in web_lines():
            text = squash(line["text"]).replace("[12H]", "").replace("[+]", "+")
            if text not in page and text not in alts:
                missing.append(line["id"])
        self.assertEqual(missing, [])
        self.assertEqual(len(web_lines()), 575)
        for line in web_lines():
            if line["id"].startswith(("fig.", "ov.")):
                self.assertIn(squash(line["text"]), alts, line["id"])

    def test_audit_items_follow_the_pdf(self):
        rows = {line["id"]: line["text"] for line in web_lines()}
        page = visible_text((PACKAGE / "web/ja" / MARKDOWN).read_text(encoding="utf-8"))
        for key, fragment in AUDIT_ITEMS.items():
            self.assertIn(fragment, rows[key])
            self.assertIn(squash(fragment), page, key)

    def test_chapters_and_print_only_pages_excluded(self):
        markdown = (PACKAGE / "web/ja" / MARKDOWN).read_text(encoding="utf-8")
        headings = [squash(BeautifulSoup(line, "html.parser").get_text())
                    for line in markdown.splitlines() if line.startswith("## ")]
        self.assertEqual([h.lstrip("#") for h in headings], [squash(c) for c in CHAPTERS])
        for print_only in ("国内専用/For use only in Japan", "目次", "写真はイメージです", "アプリケーションによるスマ"):
            self.assertNotIn(print_only, markdown)

    def test_model_facts_come_from_this_source(self):
        markdown = (PACKAGE / "web/ja" / MARKDOWN).read_text(encoding="utf-8")
        for fact in ("JE-1000F / JE-1000F-SG", "1024Wh (20Ah/51.2V DC)", "約 314 x 201 x 233.5 mm",
                     "定格1500W，瞬間最大3000W", "最大約1450W", "USB-C 30Wポート", "050-3198-9007"):
            self.assertIn(fact, markdown)
        for foreign in ("JE-1000G", "JE-1000G-WH", "AC1出力ボタン", "AC2", "2×USB-Cポート", "236 mm", "持ち手"):
            self.assertNotIn(foreign, markdown)

    def test_every_symbol_passes_admission(self):
        catalog = read(ROOT / "docs/renderers/web/assets/shared/symbols/manifest.json")
        canonicals = {g["canonical"]: g for g in catalog["canonical_groups"] if g["status"] == "operator-confirmed"}
        rows = read(PACKAGE / "source_manifest.json")["symbol_asset_admission"]["locales"]["ja"]
        self.assertEqual(len(rows), 10)
        for row in rows:
            group = canonicals[row["shared_symbol_key"]]
            self.assertEqual(row["canonical_group"], group["id"])
            if row["max_mean_channel_error"] > 0.02:
                self.assertIn(row["caption_text"], group["captions"]["ja"])

    def test_assets_reuse_and_decisions(self):
        recipe = read(PACKAGE / "source/asset_recipe.json")
        catalog = read(ROOT / "docs/renderers/web/assets/shared/symbols/manifest.json")
        keys = {row["key"]: row for row in catalog["assets"]}
        for symbol in recipe["symbols"]:
            shared = keys[symbol["shared_symbol_key"]]
            self.assertEqual(shared["path"], symbol["shared_path"])
            self.assertEqual(file_sha256(PACKAGE / symbol["path"]), shared["sha256"])
        for item in [*recipe["reused"], *recipe["compared_reuse"]]:
            self.assertEqual(file_sha256(PACKAGE / item["path"]), item["sha256"])
            self.assertEqual(file_sha256(ROOT / item["from"]), item["sha256"])
        markdown = (PACKAGE / "web/ja" / MARKDOWN).read_text(encoding="utf-8")
        for img in BeautifulSoup(markdown, "html.parser").find_all("img"):
            self.assertTrue((PACKAGE / "web/ja" / img["src"]).is_file(), img["src"])
        decisions = {row["final_path"] for row in read(PACKAGE / "source/asset_decisions.json")}
        actual = {p.relative_to(PACKAGE).as_posix() for p in (PACKAGE / "assets").iterdir()}
        self.assertEqual(decisions, actual)

    def test_content_is_rebuilt_from_transcription(self):
        builder = load("je1000f_jp_build_content", PACKAGE / "build_content.py")
        built = json.loads(json.dumps(builder.build(), ensure_ascii=False))
        self.assertEqual(built, read(PACKAGE / "source/ja/content.json"))

    def test_cold_replay_matches_stored_candidate(self):
        if not source_available():
            self.skipTest("authoritative PDF and its external-source pointer are not present")
        try:
            subprocess.run([resolve_pandoc_binary(None), "--version"], check=True, capture_output=True)
        except (OSError, RuntimeError, subprocess.CalledProcessError):
            self.skipTest("Pandoc unavailable")
        rebuild = load("je1000f_jp_rebuild", PACKAGE / "rebuild.py")
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "replay"
            rebuild.rebuild(output)
            for name in (MARKDOWN, "_static/source_geometry.css"):
                self.assertEqual((output / name).read_bytes(), (PACKAGE / "web/ja" / name).read_bytes(), name)
            self.assertTrue(cold_replay_ir_matches(read(output / "manual.ir.json"),
                                                   read(PACKAGE / "web/ja/manual.ir.json"),
                                                   read(PACKAGE / "source_manifest.json")), "manual.ir.json")

    def test_changed_source_input_is_rejected(self):
        module = load("je1000f_jp_rebuild_copy", PACKAGE / "rebuild.py")
        with tempfile.TemporaryDirectory() as temp:
            source = Path(temp) / "source"
            shutil.copytree(PACKAGE, source, ignore=shutil.ignore_patterns("web", "evidence", "__pycache__", "*.pdf"))
            path = source / "source/ja/content.json"
            path.write_text(path.read_text(encoding="utf-8").replace("1024Wh", "1025Wh"), encoding="utf-8")
            module.SOURCE_ROOT = source
            with self.assertRaisesRegex(ValueError, "input missing or changed"):
                module.rebuild(Path(temp) / "out")


if __name__ == "__main__":
    unittest.main()
