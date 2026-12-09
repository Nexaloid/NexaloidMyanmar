#!/usr/bin/env python3
"""Fetch Khmer Wikipedia article extracts as the corpus for this repository.

The Wikipedia API rate-limits a long random-article walk; the tool backs off on 429
and records the SHA-256 of the download. The tracked gold is a frozen subset with
khmercut's silver segmentation, so refetching does not change the evaluation split.

    $env:HTTPS_PROXY = "http://127.0.0.1:7890"
    python tools/fetch_corpus.py --pages 300
"""

from __future__ import annotations

import argparse
import hashlib
import json
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

import _paths

API = "https://my.wikipedia.org/w/api.php"
USER_AGENT = {"User-Agent": "NexaloidMyanmar/0.1 (corpus fetch)"}


def fetch_page(url: str) -> dict:
    for attempt in range(6):
        try:
            request = urllib.request.Request(url, headers=USER_AGENT)
            with urllib.request.urlopen(request, timeout=90) as response:
                return json.load(response)
        except urllib.error.HTTPError as error:
            if error.code == 429:
                wait = int(error.headers.get("Retry-After") or 0) or 10 * (attempt + 1)
                print(f"429, sleeping {wait}s")
                time.sleep(wait)
                continue
            raise
        except urllib.error.URLError:
            time.sleep(3 * (attempt + 1))
    raise SystemExit("Wikipedia API stayed rate-limited")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--pages", type=int, default=300)
    parser.add_argument("--out", type=Path, default=_paths.TAG_ROOT / "raw" / "pages.jsonl")
    args = parser.parse_args()
    args.out.parent.mkdir(parents=True, exist_ok=True)

    pages: dict[int, dict] = {}
    calls = 0
    while len(pages) < args.pages and calls < 80:
        params = {
            "action": "query",
            "generator": "random",
            "grnnamespace": "0",
            "grnlimit": "20",
            "prop": "extracts",
            "explaintext": "1",
            "exlimit": "max",
            "format": "json",
            "formatversion": "2",
        }
        payload = fetch_page(f"{API}?{urllib.parse.urlencode(params)}")
        for page in payload.get("query", {}).get("pages", []):
            text = page.get("extract") or ""
            if page.get("pageid") and text:
                pages.setdefault(int(page["pageid"]), {"pageid": page["pageid"], "title": page.get("title", ""), "text": text})
        calls += 1
        print(f"calls={calls} pages={len(pages)}")
        time.sleep(1.0)

    with args.out.open("w", encoding="utf-8", newline="\n") as handle:
        for page in pages.values():
            handle.write(json.dumps(page, ensure_ascii=False, separators=(",", ":")) + "\n")
    digest = hashlib.sha256(args.out.read_bytes()).hexdigest()
    print(f"wrote {args.out} ({len(pages)} pages, sha256 {digest})")
    print("record this digest in data/languages/km/sources.json before publishing")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
