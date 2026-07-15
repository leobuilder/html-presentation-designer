#!/usr/bin/env python3
"""Extract reviewable text and embedded media references from common presentation inputs."""
from __future__ import annotations

import argparse
import json
import re
import shutil
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

P_NS = "{http://schemas.openxmlformats.org/presentationml/2006/main}"
A_NS = "{http://schemas.openxmlformats.org/drawingml/2006/main}"


def extract_pptx(path: Path, media_dir: Path) -> dict:
    slides = []
    with zipfile.ZipFile(path) as archive:
        slide_names = sorted(
            (name for name in archive.namelist() if re.fullmatch(r"ppt/slides/slide\d+\.xml", name)),
            key=lambda name: int(re.search(r"slide(\d+)", name).group(1)),
        )
        for name in slide_names:
            root = ET.fromstring(archive.read(name))
            text = [node.text for node in root.iter(f"{A_NS}t") if node.text]
            slides.append({"source": name, "text": "\n".join(text)})
        for name in archive.namelist():
            if name.startswith("ppt/media/") and not name.endswith("/"):
                media_dir.mkdir(parents=True, exist_ok=True)
                target = media_dir / Path(name).name
                with archive.open(name) as src, target.open("wb") as dst:
                    shutil.copyfileobj(src, dst)
    return {"kind": "pptx", "source": str(path), "slides": slides, "media_directory": str(media_dir)}


def extract_pdf(path: Path) -> dict:
    from pypdf import PdfReader
    reader = PdfReader(str(path))
    return {"kind": "pdf", "source": str(path), "pages": [{"number": i + 1, "text": page.extract_text() or ""} for i, page in enumerate(reader.pages)]}


def extract_text(path: Path) -> dict:
    return {"kind": "text", "source": str(path), "text": path.read_text(errors="replace")}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--output", type=Path, default=Path("presentation-content.json"))
    args = parser.parse_args()
    source = args.input.expanduser().resolve()
    if source.is_dir():
        files = [item for item in sorted(source.rglob("*")) if item.is_file()]
        data = {"kind": "directory", "source": str(source), "files": [str(item.relative_to(source)) for item in files]}
    elif source.suffix.lower() == ".pptx":
        data = extract_pptx(source, args.output.with_suffix("").with_name(args.output.stem + "-media"))
    elif source.suffix.lower() == ".pdf":
        data = extract_pdf(source)
    else:
        data = extract_text(source)
    args.output.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print(f"Wrote {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
