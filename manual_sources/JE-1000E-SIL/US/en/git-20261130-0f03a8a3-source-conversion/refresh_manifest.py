"""Refresh the input inventories of this package.

Run from the repository root after ``collect_assets.py`` and ``build_content.py``:

    python manual_sources/JE-1000E-SIL/US/en/git-20261130-0f03a8a3-source-conversion/refresh_manifest.py
    python manual_sources/JE-1000E-SIL/US/en/git-20261130-0f03a8a3-source-conversion/refresh_manifest.py frozen

The default mode rewrites ``source_manifest.json:inputs`` over the source
pointer, README, scripts, ``source/`` and ``assets/``; ``rebuild.py`` checks
every listed hash. ``frozen`` writes ``frozen_source_manifest.json`` over
every package file except itself, after the stored ``web/en`` render exists.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sys

PACKAGE = Path(__file__).resolve().parent
FILES = ("16-0102-000422_Jackery_FridgeGuard_EN.pdf.source-pointer.json", "README.md", "build_content.py",
         "collect_assets.py", "rebuild.py", "refresh_manifest.py", "validate_source.py")


def entry(path: Path) -> dict:
    data = path.read_bytes()
    return {"path": path.relative_to(PACKAGE).as_posix(), "size": len(data),
            "sha256": hashlib.sha256(data).hexdigest()}


def skipped(path: Path) -> bool:
    return "__pycache__" in path.parts or path.suffix == ".pdf"


def main(mode: str = "") -> None:
    path = PACKAGE / "source_manifest.json"
    manifest = json.loads(path.read_text(encoding="utf-8"))
    if mode == "frozen":
        frozen = PACKAGE / "frozen_source_manifest.json"
        found = [p for p in PACKAGE.rglob("*") if p.is_file() and p != frozen and not skipped(p)]
        manifest["inputs"] = [entry(p) for p in sorted(found, key=lambda p: p.relative_to(PACKAGE).as_posix())]
        frozen.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(json.dumps({"mode": mode, "inputs": len(manifest["inputs"])}))
        return
    if mode:
        raise SystemExit("usage: refresh_manifest.py [frozen]")
    found = [PACKAGE / name for name in FILES]
    for folder in ("source", "assets"):
        found += [p for p in (PACKAGE / folder).rglob("*") if p.is_file() and not skipped(p)]
    manifest["inputs"] = [entry(p) for p in sorted(found, key=lambda p: p.relative_to(PACKAGE).as_posix())]
    path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"inputs": len(manifest["inputs"])}))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "")
