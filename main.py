"""Entry program for news-image-20261204 (@zorogoblok).

Copies the pre-rendered entry.png (a stadium-scoreboard summary of the
world news of Friday 4 December 2026) into $MAKEFUN_OUTPUT_DIR.
Standard library only: no network, no third-party modules, deterministic.
"""
import os
import struct
import sys

MAX_BYTES = 1048576
MAX_DIM = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def read_png(path):
    with open(path, "rb") as fh:
        data = fh.read()
    if len(data) > MAX_BYTES:
        raise SystemExit("entry.png exceeds 1 MiB: %d bytes" % len(data))
    if data[:8] != PNG_MAGIC:
        raise SystemExit("entry.png is not a PNG")
    if len(data) < 33 or data[12:16] != b"IHDR":
        raise SystemExit("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_DIM or height > MAX_DIM:
        raise SystemExit("entry.png too large: %dx%d" % (width, height))
    return data


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        raise SystemExit("MAKEFUN_OUTPUT_DIR is not set")
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    data = read_png(src)
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    with open(dst, "wb") as fh:
        fh.write(data)
    # verify the copy is byte-identical to the source before reporting
    with open(dst, "rb") as fh:
        written = fh.read()
    if written != data:
        raise SystemExit("entry.png copy mismatch")
    print("wrote %s (%d bytes)" % (dst, len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
