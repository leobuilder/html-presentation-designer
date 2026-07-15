#!/usr/bin/env python3
"""Remove remote Google Fonts links from a copied deck for an honest offline fallback.

This script intentionally does not download fonts: font files require their own
license notices. Vendor confirmed-licensed font files separately when exact
typography is required.
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

GOOGLE_FONT_LINK = re.compile(
    r"\s*<link[^>]+href=[\"']https://fonts\.(?:googleapis|gstatic)\.com[^>]*>\s*",
    re.IGNORECASE,
)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("html", type=Path)
    args = parser.parse_args()
    path = args.html.resolve()
    original = path.read_text()
    updated, count = GOOGLE_FONT_LINK.subn("\n", original)
    path.write_text(updated)
    print(f"Removed {count} remote Google Fonts link(s) from {path}.")
    print("The deck now uses its CSS fallback fonts. Vendor licensed local fonts for an exact typographic match.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
