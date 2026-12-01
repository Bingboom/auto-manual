"""Collect this package's artwork: reuse admitted bytes first, crop only proven gaps.

Run from the repository root:

    python manual_sources/JE-1000E-SIL/US/en/git-20261130-0f03a8a3-source-conversion/collect_assets.py \
        [--pdf <path to 16-0102-000422_Jackery_FridgeGuard_EN.pdf>]

``source/asset_decisions.json`` is the input. Reused rows copy repository
bytes unchanged (their SHA-256 is checked before and after the copy). The
three ``pdf-raster-crop`` rows cut complete native panels from the embedded
300 dpi page raster of the authoritative PDF; ``--pdf`` is needed only to
regenerate them, and the result must equal the pinned SHA-256.
"""
from __future__ import annotations

import argparse
import hashlib
from io import BytesIO
import json
from pathlib import Path
import shutil

PACKAGE = Path(__file__).resolve().parent
ROOT = next(parent for parent in PACKAGE.parents if (parent / "build.py").is_file())


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def crop(pdf: Path, row: dict) -> bytes:
    import fitz
    from PIL import Image

    with fitz.open(pdf) as doc:
        page = doc[row["physical_page"] - 1]
        (image,) = page.get_images()
        pix = fitz.Pixmap(doc, image[0])
        if pix.n > 3:
            pix = fitz.Pixmap(fitz.csRGB, pix)
        raster = Image.open(BytesIO(pix.tobytes("png"))).convert("RGB")
    out = BytesIO()
    raster.crop(tuple(row["crop_px"])).save(out, format="PNG", optimize=True)
    return out.getvalue()


def main(pdf: Path | None) -> None:
    decisions = json.loads((PACKAGE / "source/asset_decisions.json").read_text(encoding="utf-8"))
    if pdf is not None and sha256(pdf) != decisions["source_pdf_sha256"]:
        raise SystemExit("--pdf is not the authoritative source PDF")
    (PACKAGE / "assets").mkdir(exist_ok=True)
    for row in decisions["assets"]:
        target = PACKAGE / row["asset_ref"]
        if row["decision"] == "pdf-raster-crop":
            if pdf is not None:
                target.write_bytes(crop(pdf, row))
            elif not target.is_file():
                raise SystemExit(f"{row['asset_ref']}: pass --pdf to regenerate this crop")
        else:
            source = ROOT / row["from"]
            if sha256(source) != row["sha256"]:
                raise SystemExit(f"{row['from']}: reused bytes changed")
            shutil.copyfile(source, target)
        if sha256(target) != row["sha256"]:
            raise SystemExit(f"{row['asset_ref']}: SHA-256 differs from the recorded decision")
    extra = {p.name for p in (PACKAGE / "assets").iterdir()} - {Path(r["asset_ref"]).name for r in decisions["assets"]}
    if extra:
        raise SystemExit("unrecorded assets: " + ", ".join(sorted(extra)))
    print(json.dumps({"assets": len(decisions["assets"])}))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--pdf", type=Path)
    main(parser.parse_args().pdf)
