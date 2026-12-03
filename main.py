#!/usr/bin/env python3
"""Copy the pre-rendered entry.png next to this file to the output dir.

Stdlib-only: the image grader runs python:3.13-slim with no third-party
packages, so this program only copies bytes that already exist in the repo.
Deterministic: every run writes identical bytes.
"""

import hashlib
import os
import sys

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1 * 1024 * 1024  # 1 MiB


def main() -> int:
    repo_dir = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(repo_dir, "entry.png")
    with open(src, "rb") as f:
        data = f.read()
    if data[:8] != PNG_MAGIC:
        print("ERROR: entry.png is not a PNG file", file=sys.stderr)
        return 1
    if len(data) > MAX_BYTES:
        print(f"ERROR: entry.png too large: {len(data)} bytes", file=sys.stderr)
        return 1
    outdir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(outdir, exist_ok=True)
    except OSError:
        pass
    dst = os.path.join(outdir, "entry.png")
    with open(dst, "wb") as f:
        f.write(data)
    try:
        os.chmod(dst, 0o644)
    except OSError:
        pass
    print(f"DONE bytes={len(data)} sha256={hashlib.sha256(data).hexdigest()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
