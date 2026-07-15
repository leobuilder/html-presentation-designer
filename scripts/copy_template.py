#!/usr/bin/env python3
"""Copy one bundled template into a new, editable deck directory."""
from __future__ import annotations

import argparse
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "assets" / "template-index.json"
TEMPLATES = ROOT / "assets" / "templates"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("slug", help="Template slug from references/template-catalog.md")
    parser.add_argument("output", type=Path, help="New directory for the editable deck")
    args = parser.parse_args()

    source = TEMPLATES / args.slug
    if not source.is_dir():
        known = sorted(item.name for item in TEMPLATES.iterdir() if item.is_dir())
        print(f"Unknown template '{args.slug}'. Available: {', '.join(known)}", file=sys.stderr)
        return 2
    if args.output.exists() and any(args.output.iterdir()):
        print(f"Refusing to overwrite non-empty directory: {args.output}", file=sys.stderr)
        return 3

    shutil.copytree(source, args.output, dirs_exist_ok=True)
    metadata = json.loads((source / "template.json").read_text())
    (args.output / ".html-presentation-template.json").write_text(
        json.dumps({"template": metadata, "source": "html-presentation-designer"}, ensure_ascii=False, indent=2) + "\n"
    )
    print(f"Copied {metadata.get('name', args.slug)} to {args.output}")
    print("Read design.md before replacing content. Preserve the template's visual system.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
