"""Check transcription coverage, reverse text provenance, artwork and frozen parity.

Run from the repository root against a rebuilt MyST root or its Sphinx HTML:

    python <package>/validate_source.py --output <rebuild dir | html dir>

Forward: every body line of ``source/transcription.json`` (physical pages 2
and 4-24) occurs in the page text; printed artwork labels occur in the page
text or in an image's alt text. Reverse: every visible text block of the page
occurs in the transcription, so no copy is invented. On a MyST root the
frozen ``web/en`` must equal the replay byte for byte.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import unicodedata

from bs4 import BeautifulSoup

PACKAGE = Path(__file__).resolve().parent
MARKDOWN = "manual_je1000esil_us"
BLOCKS = ["p", "li", "td", "th", "h1", "h2", "h3", "h4", "figcaption", "dt", "dd"]
# Text the shared components draw themselves rather than copy from the source.
COMPONENT_TEXT = {"", "+"}
# Printed labels that exist only inside reused artwork bytes (hash-checked below).
ARTWORK_ONLY = {"fig.solar.dc": "DC8020 inside solar_art.png", "fig.car.dc": "DC8020 inside car_art.png",
                "fig.app.badges": "store badges inside app_store_badges.png",
                "fig.lcd.icons": "LCD readouts inside lcd_icon_*.png", "fig.sym.li": "Li-ion inside symbol-6.svg"}


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def norm(value: str) -> str:
    return re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFKC", value).casefold())


def page_soup(output: Path) -> tuple[BeautifulSoup, bool]:
    html = output / (MARKDOWN + ".html")
    if html.is_file():
        soup = BeautifulSoup(html.read_text(encoding="utf-8"), "html.parser")
        main = soup.select_one("[role=main]") or soup
        return main, True
    return BeautifulSoup((output / (MARKDOWN + ".md")).read_text(encoding="utf-8"), "html.parser"), False


def validate(output: Path) -> dict:
    lines = [(page["physical_page"], line) for page in json.loads(
        (PACKAGE / "source/transcription.json").read_text(encoding="utf-8"))["pages"]
        if page["web"] for line in page["lines"]]
    main, is_html = page_soup(output)
    for link in main.select("a.headerlink"):
        link.decompose()
    corpus = norm(main.get_text(" "))
    exact = {norm(e.get_text(" ")) for e in main.find_all(True)}
    if not is_html:  # MyST headings are plain "#" lines before Sphinx renders them
        exact |= {norm(line) for line in main.get_text("\n").splitlines() if line.startswith("#")}
    alts = norm(" ".join(img.get("alt", "") for img in main.find_all("img")))
    failures: list = []
    covered = artwork = 0
    for page, line in lines:
        token = norm(line["text"].replace("^1", "1"))
        if line.get("kind") == "artwork-label":
            if line["id"] in ARTWORK_ONLY:
                artwork += 1
            elif any(norm(part) in corpus or norm(part) in alts
                   for part in re.split(r"[;/]| \(", line["text"]) if norm(part)):
                artwork += 1
            else:
                failures.append(("artwork label missing", page, line["id"]))
            continue
        if line["id"].endswith((".h", ".label", ".th1", ".th2")) or len(token) < 12:
            if token in exact:
                covered += 1
            else:
                failures.append(("short line or heading not an exact element", page, line["id"], line["text"]))
        elif token in corpus:
            covered += 1
        else:
            failures.append(("line missing", page, line["id"], line["text"][:80]))
    source = "".join(norm(line["text"].replace("^1", "1")) for _, line in lines)
    blocks = 0
    for element in main.find_all(BLOCKS):
        if element.find(BLOCKS):
            continue  # judge the innermost text blocks only
        value = norm(element.get_text(" "))
        if value in COMPONENT_TEXT or value.isdigit():
            continue
        blocks += 1
        if value not in source:
            failures.append(("text not in transcription", element.name, element.get_text(" ", strip=True)[:100]))
    for img in main.find_all("img"):
        if not (output / img["src"]).is_file():
            failures.append(("image missing", img["src"]))
    for asset in (PACKAGE / "assets").iterdir():
        candidate = output / "assets" / asset.name
        if not candidate.is_file() or digest(candidate) != digest(asset):
            failures.append(("artwork changed", asset.name))
    if not is_html:
        frozen = PACKAGE / "web/en"
        if frozen.is_dir():
            for path in frozen.rglob("*"):
                if path.is_file() and digest(path) != digest(output / path.relative_to(frozen)):
                    failures.append(("frozen replay differs", path.relative_to(frozen).as_posix()))
    if failures:
        raise ValueError(f"source validation failed ({len(failures)}): {failures[:20]}")
    body = sum(1 for _, line in lines if line.get("kind") != "artwork-label")
    return {"body_lines": body, "covered_body_lines": covered, "artwork_labels": artwork,
            "reverse_checked_blocks": blocks, "assets": len(list((PACKAGE / "assets").iterdir())),
            "mode": "html" if is_html else "markdown", "failures": []}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    print(json.dumps(validate(parser.parse_args().output), indent=2))
