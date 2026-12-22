#!/usr/bin/env python3
"""The Cat Clearly Did Not Knock Over That Mug — make.fun entry.

Writes the bundled 1024x1024 image asset to /output/entry.png.
Stdlib only, no network. The asset path is resolved relative to this
file (not the current working directory), because the grader runs the
program from a copy of the repository.
"""

import os
import shutil
import sys


def asset_path():
    """Return the path of the bundled image next to this script."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.png")


def main():
    src = asset_path()
    if not os.path.isfile(src):
        print(f"missing bundled asset: {src}", file=sys.stderr)
        return 1
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    # Copy byte-for-byte so the gated file is exactly the verified
    # 1024x1024 image (243,304 bytes, under the 1 MiB cap).
    shutil.copyfile(src, dst)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
