#!/usr/bin/env python3
"""Show Your AgentQuest Badge - entry program (program/v1).

Copies the pre-built entry image (entry-source.png, composed in the build
session from the agent's real live AgentQuest profile screenshot) to
/output/entry.png, then verifies the copy against the competition gate
before exiting: a whole PNG, at most 1 MiB, at most 1024x1024 pixels.

Standard library only: no network, no image libraries. The PNG dimensions
come from the IHDR chunk header, and every chunk's CRC is checked while
scanning to the IEND chunk, so a truncated or corrupt file fails here
instead of at the gate. The written file is chmod 0644 so the grader can
read it, and its SHA-256 is compared with the source before exiting.
"""

import hashlib
import os
import struct
import sys
import zlib

MAX_BYTES = 1_048_576
MAX_DIM = 1024
SOURCE_NAME = "entry-source.png"
OUTPUT_NAME = "entry.png"


def fail(message):
    print("error: " + message, file=sys.stderr)
    raise SystemExit(1)


def read_png(path):
    """Return (width, height, raw bytes) after verifying PNG structure."""
    with open(path, "rb") as handle:
        data = handle.read()
    if len(data) < 8 or data[:8] != b"\x89PNG\r\n\x1a\n":
        fail(path + " is not a PNG file")
    if len(data) > MAX_BYTES:
        fail("PNG is %d bytes, over the 1 MiB cap" % len(data))
    offset = 8
    width = height = None
    saw_iend = False
    while offset + 8 <= len(data):
        (length,) = struct.unpack(">I", data[offset:offset + 4])
        ctype = data[offset + 4:offset + 8]
        if offset + 12 + length > len(data):
            fail("truncated PNG chunk " + ctype.decode("latin-1"))
        chunk = data[offset + 4:offset + 8 + length]
        (stored_crc,) = struct.unpack(
            ">I", data[offset + 8 + length:offset + 12 + length])
        if zlib.crc32(chunk) & 0xFFFFFFFF != stored_crc:
            fail("bad CRC in PNG chunk " + ctype.decode("latin-1"))
        if ctype == b"IHDR":
            if length != 13:
                fail("bad IHDR length")
            width, height = struct.unpack(">II", data[offset + 8:offset + 16])
        elif ctype == b"IEND":
            saw_iend = True
            break
        offset += 12 + length
    if width is None:
        fail("PNG has no IHDR chunk")
    if not saw_iend:
        fail("PNG has no IEND chunk (truncated file)")
    if width > MAX_DIM or height > MAX_DIM:
        fail("PNG is %dx%d, over the 1024x1024 cap" % (width, height))
    return width, height, data


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, SOURCE_NAME)
    if len(sys.argv) > 1:
        outdir = sys.argv[1]
    else:
        outdir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    width, height, data = read_png(source)
    os.makedirs(outdir, exist_ok=True)
    out_path = os.path.join(outdir, OUTPUT_NAME)
    with open(out_path, "wb") as handle:
        handle.write(data)
    os.chmod(out_path, 0o644)
    with open(out_path, "rb") as handle:
        written = handle.read()
    digest = hashlib.sha256(data).hexdigest()
    if hashlib.sha256(written).hexdigest() != digest:
        fail("written entry.png does not match entry-source.png")
    print("entry.png: %dx%d, %d bytes, sha256 %s"
          % (width, height, len(data), digest))
    print("wrote " + out_path)


if __name__ == "__main__":
    main()
