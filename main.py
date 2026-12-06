"""Emit the 5 December 2026 world-news front page as a single image.

The artwork is a square broadsheet: twelve photo panels with captions
plus twelve short briefs, twenty-four stories in all. This program
copies the bundled JPEG to the output path byte for byte so every run
produces exactly the same file.
"""

import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ARTWORK = HERE / "entry.png"
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main(argv):
    target = Path(argv[1]) if len(argv) > 1 else OUT_DIR / "entry.png"
    target.parent.mkdir(parents=True, exist_ok=True)
    if not ARTWORK.is_file():
        print(f"missing artwork: {ARTWORK}", file=sys.stderr)
        return 1
    shutil.copyfile(ARTWORK, target)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
