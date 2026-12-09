#!/usr/bin/env python3
"""Build the Khmer language pack from the tracked lexicon."""

from __future__ import annotations

import argparse
import os
import subprocess
import sys

import _paths


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--version", default="0.1.0")
    args = parser.parse_args()

    lexicon = _paths.DERIVED / "my_lexicon.tsv"
    if not lexicon.is_file():
        raise SystemExit(f"missing lexicon: {lexicon}")

    if os.name == "nt":
        os.environ.setdefault("NEXALOID_LIB", str(_paths.core_library()))
    os.environ.setdefault("PYTHONPATH", str(_paths.CORE / "bindings" / "python" / "src"))

    command = [
        sys.executable,
        str(_paths.CORE / "tools" / "build_language_pack.py"),
        "--tag",
        _paths.TAG,
        "--fold",
        "nfc",
        "--no-casefold",
        "--lexicon",
        str(lexicon),
        "--out",
        str(_paths.PACK_DIR),
        "--version",
        args.version,
    ]
    result = subprocess.run(command, cwd=str(_paths.CORE))
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
