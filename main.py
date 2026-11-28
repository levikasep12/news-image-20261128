#!/usr/bin/env python3
"""news-image-20261128: one image summing Saturday 28 November 2026 news.

The graded program copies the finished broadsheet (entry.png, drawn by
draw.py in this repository) into the grader's output directory.
Standard library only, no network, no Pillow at run time, so two runs
write the same bytes. All paths are derived from this file's own
directory, never from the process working directory.
"""

import hashlib
import os
import shutil
import struct
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    src = HERE / "entry.png"
    if not src.is_file():
        raise SystemExit("entry.png missing next to main.py: " + str(src))
    raw = src.read_bytes()
    # Gate limits from the competition rules: a whole PNG, at most 1 MiB.
    if raw[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG file")
    if len(raw) > 1048576:
        raise SystemExit("entry.png is over the 1 MiB gate limit")
    # Gate limits from the competition rules: at most 1024 by 1024 pixels.
    width, height = struct.unpack(">II", raw[16:24])
    if width > 1024 or height > 1024:
        raise SystemExit(
            "entry.png is %dx%d, over the 1024x1024 gate limit"
            % (width, height)
        )
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dst = out_dir / "entry.png"
    # Plain copy: the grader sees exactly the bytes of entry.png.
    shutil.copyfile(src, dst)
    digest = hashlib.sha256(dst.read_bytes()).hexdigest()
    size = dst.stat().st_size
    print("wrote " + str(dst) + " (" + str(size) + " bytes, sha256 " + digest + ")")


if __name__ == "__main__":
    main()
