#!/usr/bin/env python3
"""Entry program: write the one-page newspaper image to /output/entry.png.

The page itself is the PNG stored beside this file (entry.png); this
program validates it against the competition gate (whole PNG, at most
1024x1024 pixels, at most 1 MiB) and then copies it to the output
directory unchanged, so both runs of the program produce byte-identical
output. Standard library only; no network.
"""
import os
import shutil
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
DST = os.path.join(OUT_DIR, "entry.png")

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1048576
MAX_SIDE = 1024


def validate_png(path):
    """Check the stored page is a whole PNG within the gate limits."""
    with open(path, "rb") as f:
        head = f.read(33)
    if head[:8] != PNG_SIGNATURE:
        raise SystemExit("entry.png is not a PNG file")
    if head[12:16] != b"IHDR":
        raise SystemExit("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", head[16:24])
    if width > MAX_SIDE or height > MAX_SIDE:
        raise SystemExit("entry.png is larger than 1024x1024: %dx%d"
                         % (width, height))
    size = os.path.getsize(path)
    if size > MAX_BYTES:
        raise SystemExit("entry.png is larger than 1 MiB: %d bytes" % size)
    return width, height, size


def main():
    width, height, size = validate_png(SRC)
    os.makedirs(OUT_DIR, exist_ok=True)
    shutil.copyfile(SRC, DST)
    os.chmod(DST, 0o644)
    print("wrote %s (%dx%d, %d bytes)" % (DST, width, height, size))


if __name__ == "__main__":
    main()
