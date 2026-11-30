"""Refresh the input inventories of this package.

``derive_release.py`` runs this; it can also be run on its own from the repository root:

    python manual_sources/JHP-2000A/US/en/git-20261130-ca2e2a73-m000427-release/refresh_manifest.py
    python manual_sources/JHP-2000A/US/en/git-20261130-ca2e2a73-m000427-release/refresh_manifest.py frozen

The default mode rewrites ``source_manifest.json:inputs`` over the authoritative PDF
identity, README, scripts, ``source/`` and ``assets/``. The PDF is never committed:
its ``*.source-pointer.json`` is listed when present, otherwise (local intake only)
the raw PDF placed beside this file. ``rebuild.py`` checks every listed hash, and
the IR it writes embeds the manifest, so run this before ``rebuild.py``.
The stored ``web/en`` render and ``evidence/`` are outputs, not inputs.
``frozen`` writes ``frozen_source_manifest.json`` over every file of the
package except itself and the raw PDF; run it last.
"""
from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sys

PACKAGE = Path(__file__).resolve().parent
PDF = "JHP-2000A-US-en-16-0102-000427.pdf"
FILES = ("README.md", "build_content.py", "derive_release.py", "rebuild.py", "refresh_manifest.py",
         "source_layout_jhp2000a.py")


def source_identity_file() -> Path:
    pointer = PACKAGE / (PDF + ".source-pointer.json")
    return pointer if pointer.is_file() else PACKAGE / PDF


def entry(path: Path) -> dict:
    data = path.read_bytes()
    return {"path": path.relative_to(PACKAGE).as_posix(), "size": len(data),
            "sha256": hashlib.sha256(data).hexdigest()}


def main(mode: str = "") -> None:
    path = PACKAGE / "source_manifest.json"
    manifest = json.loads(path.read_text(encoding="utf-8"))
    if mode == "frozen":
        frozen = PACKAGE / "frozen_source_manifest.json"
        found = [p for p in PACKAGE.rglob("*") if p.is_file() and p not in (frozen, PACKAGE / PDF)
                 and "__pycache__" not in p.parts]
        manifest["inputs"] = [entry(p) for p in sorted(found, key=lambda p: p.relative_to(PACKAGE).as_posix())]
        frozen.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(json.dumps({"mode": mode, "inputs": len(manifest["inputs"])}))
        return
    if mode:
        raise SystemExit("usage: refresh_manifest.py [frozen]")
    found = [source_identity_file(), *(PACKAGE / name for name in FILES)]
    for folder in ("source", "assets"):
        found += [p for p in (PACKAGE / folder).rglob("*") if p.is_file() and "__pycache__" not in p.parts]
    manifest["inputs"] = [entry(p) for p in sorted(found, key=lambda p: p.relative_to(PACKAGE).as_posix())]
    path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"inputs": len(manifest["inputs"])}))


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "")
