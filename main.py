#!/usr/bin/env python3
"""news-image-20261129 V2 -- one-image front page of Sunday 29 Nov 2026.

Copies the pre-rendered front page (entry.png, 1024x1024 RGB) into the
grader output directory. Stdlib only, no network, deterministic: the
same entry.png bytes are written on every run.

The front page itself -- masthead, lead story (Spain election, PP and Vox
win an absolute majority), schematic world map with hotspots, UTC
timeline, numbers strip and a 44-story grid, 45 dated stories in total --
was rendered when the entry was built and is shipped as entry.png next
to this script. This script only verifies and copies it, so it runs in
any minimal Python image with no Pillow and no system fonts.

Usage:  python3 main.py
Output: $MAKEFUN_OUTPUT_DIR/entry.png  (default: /output/entry.png)
"""
import hashlib
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def digest_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not SOURCE.is_file():
        print(f"error: source image missing: {SOURCE}", file=sys.stderr)
        return 1
    with open(SOURCE, "rb") as fh:
        if fh.read(len(PNG_SIGNATURE)) != PNG_SIGNATURE:
            print(f"error: source image is not a PNG: {SOURCE}",
                  file=sys.stderr)
            return 1
        header = fh.read(25)
        if len(header) < 25 or header[4:8] != b"IHDR":
            print("error: source image has no PNG IHDR chunk",
                  file=sys.stderr)
            return 1
        width = int.from_bytes(header[8:12], "big")
        height = int.from_bytes(header[12:16], "big")
        if (width, height) != (1024, 1024):
            print(f"error: source image is {width}x{height}, want 1024x1024",
                  file=sys.stderr)
            return 1
    dest = Path(out_dir) / "entry.png"
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, dest)
    want = digest_of(SOURCE)
    got = digest_of(dest)
    if got != want:
        print(f"error: copy mismatch: {got} != {want}", file=sys.stderr)
        return 1
    size = dest.stat().st_size
    if size > 1048576:
        print(f"error: entry.png exceeds 1 MiB: {size} bytes",
              file=sys.stderr)
        return 1
    print(f"entry.png written to {dest} (sha256 {got}, {size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
