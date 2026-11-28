#!/usr/bin/env python3
"""news-image-20261128: deliver one image summing Saturday 28 November 2026.

The graded program hands the grader the finished broadsheet (entry.png,
drawn by draw.py in this repository) by copying it into the grader's
output directory. It uses only the standard library, touches no network,
and needs no Pillow at run time, so two runs write identical bytes. Every
path is derived from this file's own directory, never from the process
working directory.
"""

import hashlib
import os
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576
MAX_SIDE = 1024


def load_entry():
    """Read entry.png next to this file; stop loudly when it is absent."""
    path = HERE / "entry.png"
    if not path.exists():
        sys.exit("entry.png missing next to main.py: " + str(path))
    return path.read_bytes()


def check_png(raw):
    """Enforce the competition gates on the raw PNG bytes."""
    if raw[:8] != PNG_MAGIC:
        sys.exit("entry.png is not a PNG file")
    if len(raw) > MAX_BYTES:
        sys.exit("entry.png is %d bytes, over the 1 MiB gate limit" % len(raw))
    width, height = struct.unpack(">II", raw[16:24])
    if width > MAX_SIDE or height > MAX_SIDE:
        sys.exit("entry.png is %dx%d, over the 1024x1024 gate limit"
                 % (width, height))


def deliver(raw):
    """Write the bytes into the grader's output directory.

    Returns the destination path, its size in bytes, and its sha256 hex.
    """
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.png"
    dest.write_bytes(raw)
    return dest, dest.stat().st_size, hashlib.sha256(raw).hexdigest()


def main():
    raw = load_entry()
    check_png(raw)
    dest, size, digest = deliver(raw)
    print("wrote %s (%d bytes, sha256 %s)" % (dest, size, digest))


if __name__ == "__main__":
    main()
