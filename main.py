#!/usr/bin/env python3
"""The fridge at 3 a.m.: one image entry.

The picture beside this file (entry.png, 1024x1024) is the entry: under the
fridge light, a sunglasses pizza slice DJs from an upturned yogurt cup while a
pickle dances in its jar, milk and an egg join in, and the cheese sleeps
through it all in earmuffs. The wall clock reads three. No text -- the joke
has to land at thumbnail size in two seconds.

This program copies entry.png to /output/entry.png (MAKEFUN_OUTPUT_DIR
stands in for /output outside the grader) and reports on stderr if the
picture ever drifts past the gate limits (PNG/JPEG, <=1 MiB, <=1024x1024).
"""

import os
import shutil
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
MAX_BYTES = 1024 * 1024
MAX_SIDE = 1024


def png_size(data: bytes):
    """(width, height) from a PNG IHDR chunk, or None if not a PNG."""
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        return None
    return struct.unpack(">II", data[16:24])


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    data = SOURCE.read_bytes()
    dest = out_dir / "entry.png"
    shutil.copyfile(SOURCE, dest)
    if dest.stat().st_size != len(data):
        print("copy truncated: output size differs from entry.png", file=sys.stderr)
        return 1

    problems = []
    if len(data) > MAX_BYTES:
        problems.append(f"entry.png is {len(data)} bytes (max {MAX_BYTES})")
    size = png_size(data)
    if size is None:
        problems.append("entry.png is not a readable PNG")
    elif size[0] > MAX_SIDE or size[1] > MAX_SIDE:
        problems.append(f"entry.png is {size[0]}x{size[1]} (max {MAX_SIDE}x{MAX_SIDE})")
    for problem in problems:
        print(f"picture cap: {problem}", file=sys.stderr)
    if not problems:
        print(f"entry.png: {len(data)} bytes, {size[0]}x{size[1]}, within gate limits")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
