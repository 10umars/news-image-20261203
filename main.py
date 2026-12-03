#!/usr/bin/env python3
"""Hand in the news-image-20261203 entry.

The whole entry is one picture: ``entry.png`` beside this file, a front-page
poster that sums up the world news of Thursday, 3 December 2026. The grader
runs this program in a sandbox with no network and expects the picture to
appear at ``/output/entry.png``; locally, ``MAKEFUN_OUTPUT_DIR`` names the
output directory instead (it defaults to ``/output``).

So the program does exactly one thing: copy the picture, byte for byte, to
``<output dir>/entry.png``, creating the directory first if it is missing.
Copying (rather than redrawing) keeps the two grading runs byte-identical.
"""

import os
import shutil
import sys
from pathlib import Path

# The picture this program hands in, sitting beside main.py in the repo.
SOURCE = Path(__file__).resolve().parent / "entry.png"

# Where the grader looks for the handed-in picture.
DEFAULT_OUTPUT_DIR = "/output"

# The eight bytes every PNG file starts with. The hand-in is checked against
# them so a truncated or wrong file fails loudly here instead of at the gate.
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def output_path() -> Path:
    """Return the path the picture must be copied to."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or DEFAULT_OUTPUT_DIR
    return Path(out_dir) / "entry.png"


def check_source() -> int:
    """Return the source picture's size, refusing anything that is not a PNG."""
    data = SOURCE.read_bytes()
    if not data.startswith(PNG_SIGNATURE):
        raise SystemExit(f"error: {SOURCE} is not a PNG file")
    return len(data)


def main() -> int:
    size = check_source()
    dest = output_path()
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, dest)
    print(f"handed in {dest} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
