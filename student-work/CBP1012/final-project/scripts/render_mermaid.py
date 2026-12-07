"""
Render all Mermaid pattern files in docs/mermaid/*.mmd to crisp PNGs
in docs/diagrams/*.png.

    python scripts/render_mermaid.py

Uses local `mmdc` (@mermaid-js/mermaid-cli) when installed; otherwise renders
via Kroki (https://kroki.io/mermaid/png) with no local Chromium required.
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "docs" / "mermaid"
OUT = ROOT / "docs" / "diagrams"
OUT.mkdir(parents=True, exist_ok=True)


def render_via_mmdc(mmd: Path, png: Path) -> bool:
    mmdc = shutil.which("mmdc") or shutil.which("mmdc.cmd")
    if not mmdc:
        return False
    cmd = [mmdc, "-i", str(mmd), "-o", str(png), "-b", "white", "-s", "2", "-w", "1800"]
    subprocess.run(cmd, check=True)
    return True


def render_via_kroki(mmd: Path, png: Path) -> None:
    code = mmd.read_text(encoding="utf-8")
    payload = json.dumps({
        "diagram_source": code,
        "diagram_type": "mermaid",
        "output_format": "png",
    }).encode("utf-8")
    req = urllib.request.Request(
        "https://kroki.io/",
        data=payload,
        headers={
            "Content-Type": "application/json",
            "User-Agent": "DRV-Mermaid-Renderer/1.0",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=45) as resp:
            data = resp.read()
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"Kroki HTTP {e.code} for {mmd.name}: {body}") from e
    if not data.startswith(b"\x89PNG"):
        raise RuntimeError(f"Expected PNG from Kroki for {mmd.name}, got {len(data)} bytes")
    png.write_bytes(data)


def main() -> int:
    files = sorted(SRC.glob("*.mmd"))
    if not files:
        print(f"No .mmd files found in {SRC}")
        return 1
    for mmd in files:
        png = OUT / f"{mmd.stem}.png"
        if render_via_mmdc(mmd, png):
            method = "mmdc"
        else:
            render_via_kroki(mmd, png)
            method = "kroki.io"
        print(f"{png.name}  ({png.stat().st_size:,} bytes, via {method})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
