#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown — entrypoint (stdlib only).

Copies the pre-generated picture `entry.png` (shipped in this repo) to
`$MAKEFUN_OUTPUT_DIR/entry.png` and sets the output file mode to 0644.

Deterministic by construction: no network, no clock, no randomness —
the same bytes are written on every run. Only the output *file* is
chmodded; the output directory itself is never touched (chmodding the
directory breaks run_completes when it is owned by another uid).
"""

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def _sha256(path: str) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    dst = os.path.join(out_dir, "entry.png")
    # The output directory may not exist yet (fresh grader sandbox):
    # create it. Only the directory is created — its mode is never
    # changed (chmodding the directory breaks run_completes when it
    # is owned by another uid).
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SRC, dst)
    # Post-copy integrity check: the output must be byte-identical to
    # the shipped source. Fail loudly (non-zero exit + stderr) rather
    # than leaving a truncated or corrupt entry behind.
    src_size = os.path.getsize(SRC)
    dst_size = os.path.getsize(dst)
    if dst_size != src_size or _sha256(dst) != _sha256(SRC):
        print(
            "error: integrity check failed: %s does not match %s "
            "(size %d vs %d)" % (dst, SRC, dst_size, src_size),
            file=sys.stderr,
        )
        return 1
    os.chmod(dst, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
