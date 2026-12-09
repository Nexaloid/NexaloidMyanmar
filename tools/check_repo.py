#!/usr/bin/env python3
"""Cheap repository invariants: no native library or corpus needed."""

from __future__ import annotations

import json
import sys

import _paths


def main() -> int:
    failures = []
    try:
        json.loads((_paths.TAG_ROOT / "sources.json").read_text(encoding="utf-8"))
    except Exception as exc:  # noqa: BLE001
        failures.append(f"sources.json: {exc}")

    for name, expected in (("dev", 116), ("test", 54)):
        path = _paths.GOLD_DIR / f"{name}.jsonl"
        if not path.is_file():
            failures.append(f"missing gold {path}")
            continue
        rows = [line for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
        if len(rows) != expected:
            failures.append(f"{path}: {len(rows)} sentences, expected {expected}")

    lexicon = _paths.DERIVED / "my_lexicon.tsv"
    if not lexicon.is_file():
        failures.append(f"missing lexicon {lexicon}")
    elif sum(1 for _ in lexicon.open(encoding="utf-8")) < 500:
        failures.append(f"{lexicon}: fewer than 500 entries")

    ignore = (_paths.ROOT / ".gitignore").read_text(encoding="utf-8")
    for pattern in ("data/languages/my/raw/", "releases/pack-my/"):
        if pattern not in ignore:
            failures.append(f".gitignore does not exclude {pattern}")

    manifest = _paths.PACK_DIR / "pack.json"
    if manifest.is_file():
        data = json.loads(manifest.read_text(encoding="utf-8"))
        if data.get("tag") != "my":
            failures.append(f"{manifest}: tag is {data.get('tag')!r}")

    for failure in failures:
        print(f"FAIL {failure}")
    print(f"repo invariants {'PASS' if not failures else 'FAIL'}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
