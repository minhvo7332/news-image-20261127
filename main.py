#!/usr/bin/env python3
"""Ship the 27 November 2026 front page.

entry.png (1024 by 1024) is baked into this repo: draw_image.py painted
it from reporting dated Friday 27 November 2026. This script only copies
those exact bytes into the output directory and checks the copy by digest.
Standard library only; no network, no randomness, no arguments. The copy
is left readable by every user (mode 0644), as the grader collects the
output as another user.
"""

import hashlib
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
NAME = "entry.png"


def main():
    src = HERE / NAME
    outdir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    outdir.mkdir(parents=True, exist_ok=True)
    dst = outdir / NAME
    data = src.read_bytes()
    dst.write_bytes(data)
    os.chmod(dst, 0o644)
    want = hashlib.sha256(data).hexdigest()
    got = hashlib.sha256(dst.read_bytes()).hexdigest()
    if got != want:
        sys.exit("entry.png copy failed digest check")
    print(NAME, dst, got)


if __name__ == "__main__":
    main()
