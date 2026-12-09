"""Path resolution for the Khmer repository."""

from __future__ import annotations

import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TAG = "my"
CORE = Path(os.environ.get("NEXALOID_CORE_DIR") or ROOT.parent / "Nexaloid")
TAG_ROOT = ROOT / "data" / "languages" / TAG
GOLD_DIR = TAG_ROOT / "gold"
DERIVED = TAG_ROOT / "derived"
PACK_DIR = ROOT / "releases" / f"pack-{TAG}"


def core_library() -> Path:
    if os.name == "nt":
        return CORE / "core" / "zig-out" / "bin" / "nexaloid.dll"
    return CORE / "core" / "zig-out" / "lib" / "libnexaloid.so"
