"""Derive the JE-1000F US Web artwork from the frozen PDF and reused files.

Run from the repository root:

    python manual_sources/JE-1000F/US/en/git-20261130-951ba3e4-full-source-conversion/derive_assets.py

``source/asset_recipe.json`` is the reviewed recipe (method of the JHP-1000A
US full-source-alignment release, same document family). Panels are renders
of the source rectangle at ``panel_scale`` (3x; source frames and small glyphs
at their row ``scale``), with panel backgrounds, leader lines, labels and
phone frames kept. Where a panel also holds body copy, the recipe's ``strip``
rectangles remove only the vector paths they fully cover (the copy and its
text box) before rendering; that copy is native Web text. Two LCD icons with
no existing file within the fixed 2% comparison keep the original PDF vector
paths through the shared ``native_symbol_svg`` selector; the 888V 88Hz
readout is clip paths over filled rectangles, so its recipe row names
``selection`` and keeps only the glyph paths through ``native_art_svg``.
Every other LCD icon and every button is an existing file, copied after a hash
check. Safety symbols are byte copies of existing shared catalog variants
checked with the fixed symbol admission against this PDF; a printed row whose
caption belongs to an operator-confirmed canonical group is admitted through
that group (``tools.web.symbol_asset_admission``). No catalog file is added.
The symbol admission rows of ``source_manifest.json`` are written from the
same recipe and the reviewed transcription.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import shutil
import sys

import fitz

PACKAGE = Path(__file__).resolve().parent
ROOT = next(parent for parent in PACKAGE.parents if (parent / "build.py").is_file())
sys.path.insert(0, str(ROOT))

from tools.asset_pipeline.native_svg import native_art_svg, native_symbol_svg  # noqa: E402
from tools.web.shared_symbol_assets import canonical_groups  # noqa: E402
from tools.web.symbol_asset_admission import SCHEMA, _canonical_release, compare_symbol  # noqa: E402

SHARED_SYMBOLS = ROOT / "docs/renderers/web/assets/shared/symbols"


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def read(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def native_svg(page: fitz.Page, bbox: list[float]) -> tuple[bytes, list[int]]:
    box = fitz.Rect(bbox)
    indices = [i for i, d in enumerate(page.get_drawings()) if box.contains(d["rect"])]
    return native_symbol_svg(page, indices, bbox), indices


def caption_pixels(page: fitz.Page, bbox: list[float]) -> str:
    pixels = page.get_pixmap(matrix=fitz.Matrix(4, 4), clip=fitz.Rect(bbox), alpha=False)
    return sha256(pixels.tobytes("png"))


def render_panel(doc: fitz.Document, panel: dict, scale: fitz.Matrix) -> fitz.Pixmap:
    if not panel.get("strip"):
        return doc[panel["physical_page"] - 1].get_pixmap(matrix=scale, clip=fitz.Rect(panel["bbox"]), alpha=False)
    with fitz.open() as single:
        single.insert_pdf(doc, from_page=panel["physical_page"] - 1, to_page=panel["physical_page"] - 1)
        page = single[0]
        for rect in panel["strip"]:
            page.add_redact_annot(fitz.Rect(rect), fill=False)
        page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE, text=fitz.PDF_REDACT_TEXT_NONE,
                              graphics=fitz.PDF_REDACT_LINE_ART_REMOVE_IF_COVERED)
        return page.get_pixmap(matrix=scale, clip=fitz.Rect(panel["bbox"]), alpha=False)


def admit(data: bytes, suffix: str, native: bytes, meaning: str, key: str, groups: dict) -> dict:
    """Fixed 2% comparison, else the operator-confirmed canonical group of the printed caption."""
    try:
        return compare_symbol(data, suffix, native)
    except ValueError:
        released = _canonical_release(groups, {"shared_symbol_key": key}, meaning, "en", data, suffix, native)
        if not released:
            raise
        return released


def derive() -> dict:
    recipe = read(PACKAGE / "source/asset_recipe.json")
    manifest = read(PACKAGE / "source_manifest.json")
    pdf = PACKAGE / manifest["original_source"]["filename"]
    if sha256(pdf.read_bytes()) != recipe["source_sha256"]:
        raise ValueError("authoritative PDF identity changed")
    lines = {line["id"]: line["text"] for page in read(PACKAGE / "source/transcription.json")["pages"]
             for line in page["lines"]}
    assets = PACKAGE / "assets"
    if assets.exists():
        shutil.rmtree(assets)
    assets.mkdir()
    groups = canonical_groups()
    with fitz.open(pdf) as doc:
        for panel in recipe["panels"]:
            factor = panel.get("scale", recipe["panel_scale"])
            render_panel(doc, panel, fitz.Matrix(factor, factor)).save(PACKAGE / panel["path"])
        for icon in recipe["native_icons"]:
            page = doc[icon["physical_page"] - 1]
            if icon.get("selection"):
                svg, indices = native_art_svg(page, icon["drawing_indices"], icon["glyph_bbox"]), icon["drawing_indices"]
            else:
                svg, indices = native_svg(page, icon["glyph_bbox"])
            if indices != icon["drawing_indices"]:
                raise ValueError("native icon drawing selection changed: " + icon["path"])
            (PACKAGE / icon["path"]).write_bytes(svg)
        rows = []
        for symbol in recipe["symbols"]:
            page = doc[symbol["physical_page"] - 1]
            native, indices = native_svg(page, symbol["glyph_bbox"])
            data = (SHARED_SYMBOLS / symbol["shared_path"]).read_bytes()
            meaning = lines[symbol["caption_id"]]
            check = admit(data, Path(symbol["shared_path"]).suffix, native, meaning, symbol["shared_symbol_key"], groups)
            (PACKAGE / symbol["path"]).write_bytes(data)
            glyph, caption = fitz.Rect(symbol["glyph_bbox"]), fitz.Rect(symbol["caption_bbox"])
            band = glyph | caption
            rows.append({
                "asset_ref": symbol["path"], "asset_sha256": sha256(data),
                "physical_page": symbol["physical_page"], "drawing_indices": indices,
                "glyph_bbox": symbol["glyph_bbox"], "caption_bbox": symbol["caption_bbox"],
                "row_bbox": [band.x0 - 1, band.y0 - 1, band.x1 + 1, band.y1 + 1],
                "caption_text": meaning,
                "caption_sha256": caption_pixels(page, symbol["caption_bbox"]),
                "shared_symbol_key": symbol["shared_symbol_key"], **check,
            })
    for item in recipe["reused"]:
        data = (ROOT / item["from"]).read_bytes()
        if sha256(data) != item["sha256"]:
            raise ValueError("reused asset changed: " + item["from"])
        (PACKAGE / item["path"]).write_bytes(data)
    return {"schema_version": SCHEMA, "locales": {"en": rows}}


def main() -> None:
    admission = derive()
    path = PACKAGE / "source_manifest.json"
    manifest = read(path)
    manifest["symbol_asset_admission"] = admission
    path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"assets": sorted(p.relative_to(PACKAGE).as_posix()
                                       for p in (PACKAGE / "assets").rglob("*") if p.is_file())}, indent=1))


if __name__ == "__main__":
    main()
