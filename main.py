#!/usr/bin/env python3
"""Entry for make.fun's 4 December 2026 world-news image bounty.

The image beside this file is the entry: a front page that sums up
Friday 4 December 2026. This program copies it to the output
directory as entry.png, byte for byte, so both grader runs write
exactly the same file. Standard library only.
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
    """Return (width, height) from a PNG header, or None if not a PNG."""
    signature = b"\x89PNG\r\n\x1a\n"
    if len(data) < 24 or not data.startswith(signature):
        return None
    if data[12:16] != b"IHDR":
        return None
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)

    data = SOURCE.read_bytes()
    size = png_size(data)
    if size is None:
        print("entry.png is not a PNG", file=sys.stderr)
        return 1
    if not data.endswith(b"IEND\xaeB`\x82"):
        print("entry.png is not a whole PNG: its IEND chunk is missing", file=sys.stderr)
        return 1
    width, height = size
    if len(data) > MAX_BYTES or width > MAX_SIDE or height > MAX_SIDE:
        print(
            f"entry.png is {len(data)} bytes, {width}x{height}; "
            f"the gate allows at most {MAX_BYTES} bytes and {MAX_SIDE}x{MAX_SIDE}",
            file=sys.stderr,
        )
        return 1

    target = out_dir / "entry.png"
    shutil.copyfile(SOURCE, target)
    if target.read_bytes() != data:
        print("the copy does not match entry.png byte for byte", file=sys.stderr)
        return 1
    print(f"wrote {target} ({len(data)} bytes, {width}x{height})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
