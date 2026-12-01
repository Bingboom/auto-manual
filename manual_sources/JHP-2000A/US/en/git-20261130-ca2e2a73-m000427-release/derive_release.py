"""Derive the JHP-2000A US English release for source PDF 16-0102-000427.

Run from the repository root (re-runnable; it rewrites only this package):

    python manual_sources/JHP-2000A/US/en/git-20261130-ca2e2a73-m000427-release/derive_release.py

Base: the immutable layout candidate ``git-20261110-5b60448e-layout-fixes``
(itself derived from the published ``git-20261103-...-full-source-alignment-release``).
The new authoritative PDF (sha256 ca2e2a73...) has outlined text; every changed
line below was read on 300/1200 dpi renders of it. A page-by-page comparison
against 16-0102-000349 found exactly these content changes:

* physical p6  WHAT'S IN THE BOX: four cards; new card 3 「USB-C Cable」, Documents becomes card 4;
* physical p13 ENERGY SAVING MODE: new WARNING box after the NOTE;
* physical p14 AC AND DC OUTPUT RESUME FUNCTION moves from p15 to p14 (wording unchanged);
* physical p15 UPS: new WARNING box before the CAUTION box; CAUTION gains a fourth bullet;
* physical p24 contact QR now encodes 160102000427 (was 160102000349).

Physical p2 of 16-0102-000427 is a raster whose bottom is cut after 「…any update, revision, or」;
the preface keeps the published wording (see ``source_concerns``), as the operator decided on 2026-12-01.

Steps: transcription (parent + changes), assets (parent byte copies, the same-family
JHP-1000B USB-C cable card reused byte-identical, the contact panel re-rendered from
the new PDF with the parent recipe row), symbol admission recomputed against the new
PDF, geometry key shift, ``build_content.py``, manifest, approval, ``rebuild.py`` into
``web/en`` and the frozen manifest. The PDF itself is never committed: place it beside
this file (local intake) or add its ``.source-pointer.json``.
"""
from __future__ import annotations

import copy
import hashlib
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

import fitz

PACKAGE = Path(__file__).resolve().parent
ROOT = next(parent for parent in PACKAGE.parents if (parent / "build.py").is_file())
sys.path.insert(0, str(ROOT))

from tools.asset_pipeline.native_svg import native_symbol_svg  # noqa: E402
from tools.web.external_source_store import resolve_source_identity  # noqa: E402
from tools.web.symbol_asset_admission import SCHEMA, compare_symbol  # noqa: E402

PARENT = PACKAGE.parent / "git-20261110-5b60448e-layout-fixes"
PUBLISHED = PACKAGE.parent / "git-20261103-5b60448e-full-source-alignment-release"
PDF = "JHP-2000A-US-en-16-0102-000427.pdf"
PDF_SHA256 = "ca2e2a73ec9a7edefb22f131c192ab9f631b37cf2a8c7caac75dc1a96a84e3c6"
PDF_SIZE = 3172367
OLD_SHA256 = "5b60448e69a76d5a8386227bc800ffc83309c837dfc32f5b3fb1f0901bd3d738"
SHARED_SYMBOLS = ROOT / "docs/renderers/web/assets/shared/symbols"
USB_C_CARD = {
    "path": "assets/inbox-usb-c-cable.png",
    "from": "manual_sources/JHP-1000B/US/en/git-20261103-e546301b-full-source-alignment-release/assets/inbox-usb-c-cable.png",
    "sha256": "7df89f2c1f7b55199479e778c50eeb840390e6e216b749162902ac126a5911ae",
    "physical_page": 6,
    "same_drawing": "16-0102-000427 p6 card 3 art [88.52, 374.36, 117.8, 410.84] pt and this JHP-1000B card: aspect "
                    "0.803 vs 0.806; after scaling, every ink pixel of each lies within 3 px (600 dpi) of the other's ink",
}
CONTACT = "assets/source-contact-frame.png"
INHERITED_DOCS = ("source/discovery.md", "source/differences.md", "source/differences-audit.json",
                  "source/asset_decisions.json")
OPERATOR_QUOTE = "按最新 PDF 更新这几本网页"
ACCEPTANCE_QUOTE = "1 通过 2 可以 3 保留 4 保留 5 接受 授权合入"
DECISIONS = [
    {"item": "visual acceptance of the 1280/390 renders", "decision": "passed"},
    {"item": "Feishu source pointer for 16-0102-000427 committed to the repository", "decision": "approved"},
    {"item": "source typos, incl. ups.caut4 「outlet.Do」 and 「device’s」", "decision": "keep as printed"},
    {"item": "p2 preface text cut off in the 16-0102-000427 raster", "decision": "keep the published wording"},
    {"item": "merge", "decision": "authorized; the coordinator records the MA row"},
]

# (page, insert-after id or None for append, [(id, text, extra)]) in printed order.
ADDED_LINES = [
    (6, "box.c2", [("box.c3", "USB-C Cable", {})]),
    (13, "opr.eco.note", [
        ("opr.eco.warn.l", "WARNING", {}),
        ("opr.eco.warn", "When Energy Saving Mode is enabled, the product automatically turns off the AC output if the "
                         "connected device’s power consumption remains low for the configured period. When powering "
                         "devices that require continuous power, such as refrigerators, routers, security cameras, or "
                         "aquarium air pumps, we recommend turning off Energy Saving Mode to prevent unexpected power "
                         "loss from interrupting their operation.", {}),
    ]),
    (15, "ups.p2", [
        ("ups.warn.l", "WARNING", {}),
        ("ups.warn1", "Do not use this product for applications such as data servers or medical devices, where a "
                      "malfunction could endanger life or cause significant property damage.", {}),
        ("ups.warn2", "For the following equipment, a loss of power supply during use could cause serious harm to "
                      "personal safety or property:", {}),
        ("ups.warn.l1", "Medical devices and other equipment closely related to life safety.", {}),
        ("ups.warn.l2", "Critical equipment such as social infrastructure and public services.", {}),
        ("ups.warn.l3", "Business-critical enterprise equipment, etc.", {}),
        ("ups.warn3", "Individuals who wear a cardiac pacemaker (pacemaker implant recipients) must not use this "
                      "product.", {}),
    ]),
    (15, "ups.caut3", [
        ("ups.caut4", "The UPS function works only when a single unit is connected directly to a wall outlet.Do not "
                      "connect multiple portable power stations in series (cascade connection). In a cascaded setup, "
                      "the UPS function will not operate: the unit may fail to switch over during a power outage, "
                      "causing connected devices to shut down.", {}),
    ]),
]
RENAMED_LINES = {(6, "box.c3"): "box.c4"}  # Documents: card 3 -> card 4
MOVED_LINES = {"res.": (15, 14)}  # the resume table now prints on physical p14

CHANGES = [
    {"physical_page": 6, "area": "WHAT'S IN THE BOX",
     "change": "Four cards instead of three: new card 3 「USB-C Cable」 (art reused byte-identical from the same-family "
               "JHP-1000B US card); 「Documents」 becomes card 4. The print sets 「USB-C Cable」 in a heavier weight than "
               "the other card labels; the shared Inbox component keeps one label style."},
    {"physical_page": 13, "area": "ENERGY SAVING MODE",
     "change": "New WARNING box after the NOTE (shared warning callout). Printed with a typographic apostrophe "
               "「device’s」."},
    {"physical_page": 14, "area": "AC AND DC OUTPUT RESUME FUNCTION",
     "change": "Moved from physical p15 to p14; wording and table unchanged."},
    {"physical_page": 15, "area": "UNINTERRUPTIBLE POWER SUPPLY (UPS)",
     "change": "New WARNING box (data servers / medical devices; three-item list; pacemaker) printed between the "
               "Bypass Mode paragraph and the CAUTION box; CAUTION gains a fourth bullet on single-unit / cascade "
               "connection, kept as printed including the missing space in 「outlet.Do」."},
    {"physical_page": 24, "area": "Contact panel",
     "change": "The QR code now encodes 「160102000427」 (16-0102-000349 encoded 「160102000349」); the contact panel is "
               "re-rendered from the new PDF with the unchanged recipe rectangle and text strips."},
]


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def read(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def write(path: Path, value: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def local_pdf() -> Path:
    path = PACKAGE / PDF
    if not path.is_file() or sha256(path.read_bytes()) != PDF_SHA256:
        raise SystemExit(f"place the authoritative PDF (sha256 {PDF_SHA256}) at {path} (never commit it)")
    return path


def transcription() -> dict:
    source = read(PARENT / "source/transcription.json")
    if source["source_sha256"] != OLD_SHA256:
        raise ValueError("unexpected parent transcription")
    data = copy.deepcopy(source)
    data["source_sha256"] = PDF_SHA256
    data["method"] = ("16-0102-000427 has outlined text (no text layer). Unchanged lines are the parent transcription of "
                      "16-0102-000349, confirmed against 16-0102-000427 by a tolerant 300 dpi pixel comparison of every "
                      "page and an independent Tesseract word comparison; changed and added lines were read on 300/1200 "
                      "dpi renders. Parent method: " + source["method"])
    pages = {page["physical_page"]: page for page in data["pages"]}
    for (page, old), new in RENAMED_LINES.items():
        (line,) = [line for line in pages[page]["lines"] if line["id"] == old]
        line["id"] = new
    for prefix, (old, new) in MOVED_LINES.items():
        moved = [line for line in pages[old]["lines"] if line["id"].startswith(prefix)]
        pages[old]["lines"] = [line for line in pages[old]["lines"] if not line["id"].startswith(prefix)]
        pages[new]["lines"].extend(moved)
    for page, after, rows in ADDED_LINES:
        lines = pages[page]["lines"]
        index = next(i for i, line in enumerate(lines) if line["id"] == after) + 1
        lines[index:index] = [{"id": key, "text": value, **extra} for key, value, extra in rows]
    ids = [line["id"] for page in data["pages"] for line in page["lines"]]
    if len(ids) != len(set(ids)):
        raise ValueError("duplicate transcription line id")
    return data


def render_panel(doc: fitz.Document, panel: dict, scale: float) -> fitz.Pixmap:
    """The parent ``derive_assets.render_panel`` operation, unchanged."""
    matrix = fitz.Matrix(panel.get("render_scale", scale), panel.get("render_scale", scale))
    with fitz.open() as single:
        single.insert_pdf(doc, from_page=panel["physical_page"] - 1, to_page=panel["physical_page"] - 1)
        page = single[0]
        for rect in panel.get("strip", []):
            page.add_redact_annot(fitz.Rect(rect), fill=False)
        page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, text=fitz.PDF_REDACT_TEXT_REMOVE,
                              graphics=fitz.PDF_REDACT_LINE_ART_REMOVE_IF_COVERED)
        return page.get_pixmap(matrix=matrix, clip=fitz.Rect(panel["bbox"]), alpha=False)


def assets(doc: fitz.Document, lines: dict[str, str]) -> dict:
    parent_recipe = read(PARENT / "source/asset_recipe.json")
    target = PACKAGE / "assets"
    if target.exists():
        shutil.rmtree(target)
    shutil.copytree(PARENT / "assets", target)
    parent_hashes = {p.relative_to(PARENT).as_posix(): sha256(p.read_bytes())
                     for p in sorted((PARENT / "assets").rglob("*")) if p.is_file()}
    data = (ROOT / USB_C_CARD["from"]).read_bytes()
    if sha256(data) != USB_C_CARD["sha256"]:
        raise ValueError("reused USB-C card changed")
    (PACKAGE / USB_C_CARD["path"]).write_bytes(data)
    (contact,) = [row for row in parent_recipe["panels"] if row["path"] == CONTACT]
    render_panel(doc, contact, parent_recipe["panel_scale"]).save(PACKAGE / CONTACT)
    rows = []
    for symbol in parent_recipe["symbols"]:
        page = doc[symbol["physical_page"] - 1]
        box = fitz.Rect(symbol["glyph_bbox"])
        indices = [i for i, d in enumerate(page.get_drawings()) if box.contains(d["rect"])]
        native = native_symbol_svg(page, indices, symbol["glyph_bbox"])
        shared = (SHARED_SYMBOLS / symbol["shared_path"]).read_bytes()
        if shared != (PACKAGE / symbol["path"]).read_bytes():
            raise ValueError("symbol asset differs from its shared catalog file: " + symbol["path"])
        check = compare_symbol(shared, Path(symbol["shared_path"]).suffix, native)
        caption = page.get_pixmap(matrix=fitz.Matrix(4, 4), clip=fitz.Rect(symbol["caption_bbox"]), alpha=False)
        band = box | fitz.Rect(symbol["caption_bbox"])
        rows.append({
            "asset_ref": symbol["path"], "asset_sha256": sha256(shared),
            "physical_page": symbol["physical_page"], "drawing_indices": indices,
            "glyph_bbox": symbol["glyph_bbox"], "caption_bbox": symbol["caption_bbox"],
            "row_bbox": [band.x0 - 1, band.y0 - 1, band.x1 + 1, band.y1 + 1],
            "caption_text": lines[symbol["caption_id"]], "caption_sha256": sha256(caption.tobytes("png")),
            "shared_symbol_key": symbol["shared_symbol_key"], **check,
        })
    recipe = {
        "schema_version": parent_recipe["schema_version"], "source_sha256": PDF_SHA256,
        "panel_scale": parent_recipe["panel_scale"],
        "derivation": ("Parent assets are byte copies of " + PARENT.name + " (drawn from 16-0102-000349 "
                       + OLD_SHA256 + "; their parent recipe rows are kept under panels). 16-0102-000427 "
                       "prints the same drawings, only rescaled/repositioned on p6/p13-15, so they are not re-cropped. "
                       "One panel is re-rendered from 16-0102-000427 and one card is reused from JHP-1000B."),
        "parent_package": "manual_sources/JHP-2000A/US/en/" + PARENT.name,
        "parent_assets_sha256": parent_hashes,
        "panels": parent_recipe["panels"], "native_icons": parent_recipe["native_icons"],
        "rerendered": [{**contact, "source_sha256": PDF_SHA256,
                        "reason": "16-0102-000427 p24 QR encodes 160102000427; frame, glyphs and divider unchanged"}],
        "reused": [*parent_recipe["reused"], USB_C_CARD],
        "symbols": parent_recipe["symbols"],
    }
    write(PACKAGE / "source/asset_recipe.json", recipe)
    return {"schema_version": SCHEMA, "locales": {"en": rows}}


def geometry() -> None:
    css = (PARENT / "source/geometry.css").read_text(encoding="utf-8")
    if css.count('"operations-22-') != 8 or '"operations-23-' in css:
        raise ValueError("unexpected parent LED geometry keys")
    (PACKAGE / "source/geometry.css").write_text(css.replace('"operations-22-', '"operations-23-'), encoding="utf-8")


def manifest(admission: dict) -> dict:
    parent = read(PARENT / "source_manifest.json")
    m = copy.deepcopy(parent)
    m["target"]["technical_version"] = PACKAGE.name
    m["original_source"] = {
        "filename": PDF, "operator_filename": "16-0102-000427_Jackery_HomePower_2000_Plus_EN.pdf",
        "sha256": PDF_SHA256, "size": PDF_SIZE, "page_count": 24, "printed_version": "V2",
        "text_layer": False,
        "pdf_title": "16-0102-000427 Jackery HomePower 2000 Plus EN",
    }
    m["base_record"] = {
        "base": "WGVwb2HctauRi7sEiKqcIzTRn1c", "table": "tbljbjaXaTD6V9PO (说明书转网页)",
        "record_id": "reczz28SlRGJgwo3", "material_number": "16-0102-000427", "customer_model": "JHP-2000A",
        "read_only": True,
    }
    m["source_authority"] = (
        "16-0102-000427 「16-0102-000427_Jackery_HomePower_2000_Plus_EN.pdf」 (说明书转网页 record reczz28SlRGJgwo3), "
        "supersedes 16-0102-000349 for this route by operator instruction 2026-11-30. Outlined text: unchanged lines "
        "keep the reviewed 16-0102-000349 transcription after a page-by-page comparison; changed lines were read on "
        "300/1200 dpi renders. All model facts come from this PDF.")
    m["operator_instruction"] = ("2026-11-30, after the US English PDF-vs-Web audit: 「" + OPERATOR_QUOTE
                                 + "」; 2026-12-01 after the 1280/390 renders: 「" + ACCEPTANCE_QUOTE + "」.")
    m["revision_of"] = "manual_sources/JHP-2000A/US/en/" + PARENT.name
    m["published_edition"] = "manual_sources/JHP-2000A/US/en/" + PUBLISHED.name
    m["revision_scope"] = [f"p{c['physical_page']} {c['area']}: {c['change']}" for c in CHANGES]
    m["derived_from"] = {
        "package": "manual_sources/JHP-2000A/US/en/" + PARENT.name,
        "source_manifest_sha256": sha256((PARENT / "source_manifest.json").read_bytes()),
        "reason": ("Newer authoritative PDF 16-0102-000427; base is the registered layout candidate (LED step alignment "
                   "and full QR border, both operator-requested on 2026-11-10) so those fixes are not regressed."),
    }
    m["content_changes"] = CHANGES
    concerns = [c for c in parent["source_concerns"] if c.get("line_id") != "opr.eco.note"]
    concerns += [
        {"page": 2, "line_id": "pre.p3", "issue": "16-0102-000427 p2 is a 1537×558 raster covering only the top 134 pt; it "
         "is cut through the line 「Please note that no further notifications will be given in case of any update, "
         "revision, or」, so 「termination. For the latest version of the product manuals, visit support.jackery.com.」 "
         "and pre.n1 「* The images are for reference purposes only. Please refer to the actual product.」 are not visible",
         "disposition": "production defect in the PDF; Web keeps the published 16-0102-000349 wording "
                        "(operator decision 2026-12-01: keep)"},
        {"page": 15, "line_id": "ups.caut4", "issue": "「…to a wall outlet.Do not connect…」 has no space after the full stop",
         "disposition": "preserved verbatim (operator decision 2026-12-01: keep as printed)"},
        {"page": 13, "line_id": "opr.eco.warn", "issue": "typographic apostrophe 「device’s」 while opr.eco.p1 prints a "
         "straight 「device's」", "disposition": "preserved verbatim (operator decision 2026-12-01: keep as printed)"},
    ]
    m["source_concerns"] = concerns
    m["included_physical_pages"] = [2, *range(4, 25)]
    m["complete_source_review"] = (
        "Every page of 16-0102-000427 compared with 16-0102-000349: 300 dpi renders with a ±2 px tolerant pixel diff "
        "(pp1, 3, 4, 7-12, 16-23 show no content difference; the old file's missing ①/※/： glyphs now render and match "
        "the transcription), global Tesseract word diff against the transcription, and visual 300/1200 dpi reads of "
        "pp2, 6, 13, 14, 15, 24. QR codes decoded with OpenCV.")
    m["publication_status"] = "operator-authorized-git-only-release"
    m["publication_eligible"] = True
    m["symbol_asset_admission"] = admission
    m.pop("transcription_cross_check", None)
    m["transcription_cross_check"] = read(PACKAGE / "source/transcription.json")["method"]
    m["inputs"] = []
    return m


def approval(inputs: list[dict]) -> dict:
    return {
        "target": read(PACKAGE / "source_manifest.json")["target"],
        "source_sha256": PDF_SHA256,
        "operator_quote": OPERATOR_QUOTE,
        "acceptance_quote": ACCEPTANCE_QUOTE,
        "authority_date": "2026-12-01",
        "authority_context": ("2026-11-30, after the PDF-vs-Web audit of the US English Web manuals: 「"
                              + OPERATOR_QUOTE + "」. 2026-12-01, after reviewing this package's 1280/390 renders and "
                              "the open questions, relayed by the coordinator: 「" + ACCEPTANCE_QUOTE + "」."),
        "decisions": DECISIONS,
        "merge_authority": "Operator-authorized merge; the MA row is recorded by the coordinator.",
        "reviewed_candidate": {"base": "manual_sources/JHP-2000A/US/en/" + PARENT.name,
                               "content_changes": [c["physical_page"] for c in CHANGES]},
        "acceptance_basis": ("Operator visual acceptance of the 1280/390 renders (2026-12-01) on top of the agent "
                             "page-by-page source comparison and local validation."),
        "verified_inputs": inputs,
    }


def load(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def refresh(mode: str = "") -> None:
    subprocess.run([sys.executable, str(PACKAGE / "refresh_manifest.py"), *([mode] if mode else [])], check=True)


def main() -> None:
    pdf = local_pdf()
    if resolve_source_identity(pdf)[1] != PDF_SHA256:
        raise ValueError("authoritative PDF identity changed")
    (PACKAGE / "source").mkdir(exist_ok=True)
    for name in INHERITED_DOCS:
        shutil.copyfile(PARENT / name, PACKAGE / name)
    data = transcription()
    write(PACKAGE / "source/transcription.json", data)
    lines = {line["id"]: line["text"] for page in data["pages"] for line in page["lines"]}
    with fitz.open(pdf) as doc:
        if doc.page_count != 24:
            raise ValueError("unexpected page count")
        admission = assets(doc, lines)
    geometry()
    approval_path = PACKAGE / "source/approval.json"
    approval_path.unlink(missing_ok=True)
    write(PACKAGE / "source_manifest.json", manifest(admission))
    builder = load("jhp2000a_m000427_build_content", PACKAGE / "build_content.py")
    builder.main()  # writes source/en/content.json and the shared-component exception into the manifest
    refresh()
    reviewed = [row for row in read(PACKAGE / "source_manifest.json")["inputs"]
                if not row["path"].startswith("web/") and row["path"] != "source/approval.json"]
    write(approval_path, approval(reviewed))
    refresh()
    rebuild = load("jhp2000a_m000427_rebuild", PACKAGE / "rebuild.py")
    with tempfile.TemporaryDirectory() as temp:
        output = Path(temp) / "en"
        rebuild.rebuild(output)
        web = PACKAGE / "web/en"
        if web.exists():
            shutil.rmtree(web)
        shutil.copytree(output, web, ignore=shutil.ignore_patterns("_build", "__pycache__"))
    refresh("frozen")


if __name__ == "__main__":
    main()
