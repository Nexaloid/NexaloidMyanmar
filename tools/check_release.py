#!/usr/bin/env python3
"""Run the core language pack quality gate against the silver test split."""

from __future__ import annotations

import argparse
import os
import subprocess
import sys

import _paths


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--threshold", type=float, default=0.6)
    parser.add_argument("--max-merge-ratio", type=float, default=0.03)
    args = parser.parse_args()

    if not (_paths.PACK_DIR / "pack.json").is_file():
        raise SystemExit(f"pack not built: {_paths.PACK_DIR}")

    if os.name == "nt":
        os.environ.setdefault("NEXALOID_LIB", str(_paths.core_library()))
    os.environ.setdefault("PYTHONPATH", str(_paths.CORE / "bindings" / "python" / "src"))

    command = [
        sys.executable,
        str(_paths.CORE / "tools" / "check_language_pack_quality.py"),
        "--tag",
        _paths.TAG,
        "--pack",
        str(_paths.PACK_DIR),
        "--gold",
        str(_paths.GOLD_DIR / "test.jsonl"),
        "--sources",
        str(_paths.TAG_ROOT / "sources.json"),
        "--threshold",
        str(args.threshold),
        "--max-merge-ratio",
        str(args.max_merge_ratio),
    ]
    result = subprocess.run(command, cwd=str(_paths.CORE))
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
