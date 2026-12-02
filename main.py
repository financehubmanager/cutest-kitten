#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown — entrypoint (stdlib only).

Copies the pre-generated picture `entry.png` (shipped in this repo) to
`$MAKEFUN_OUTPUT_DIR/entry.png` and sets the output file mode to 0644.

Deterministic by construction: no network, no clock, no randomness —
the same bytes are written on every run. Only the output *file* is
chmodded; the output directory itself is never touched (chmodding the
directory breaks run_completes when it is owned by another uid).
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    os.chmod(dst, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
