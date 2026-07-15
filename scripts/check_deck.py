#!/usr/bin/env python3
"""Perform lightweight offline checks on a generated HTML deck."""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ASSET_REF = re.compile(r'''<(?:script|img|link)\b[^>]*?(?:src|href)=["']([^"'#?]+)["']''', re.I)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path, help="Deck HTML file or deck directory")
    parser.add_argument("--offline", action="store_true", help="fail when HTML retains remote src or href dependencies")
    args = parser.parse_args()
    target = args.path.resolve()
    html_files = [target] if target.is_file() else sorted(target.rglob("*.html"))
    if not html_files:
        print("No HTML files found.", file=sys.stderr)
        return 2
    failures = []
    for html in html_files:
        text = html.read_text(errors="replace")
        if "TODO" in text or "Image Placeholder" in text:
            failures.append(f"{html}: contains unresolved placeholder text")
        for src in ASSET_REF.findall(text):
            if re.match(r"https?:", src):
                if args.offline:
                    failures.append(f"{html}: remote dependency prevents offline delivery: {src}")
                continue
            if re.match(r"data:|mailto:|tel:", src):
                continue
            candidate = (html.parent / src).resolve()
            if not candidate.exists():
                failures.append(f"{html}: missing local asset {src}")
    if failures:
        print("Deck check failed:", *failures, sep="\n- ", file=sys.stderr)
        return 1
    print(f"Deck check passed ({len(html_files)} HTML file(s)).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
