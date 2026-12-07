"""make.fun bounty news-image-20261206 — Sunday 6 December 2026.

The entry is one image summing up the day's world news. This program
writes it to /output/entry.png by copying the bundled PNG, so two runs
produce identical bytes. Standard library only; no network access.
"""
import os
import shutil
import sys

ENTRY_IMAGE = "entry.png"
OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.png"


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    # The grader runs this in a sandbox with a writable /output and a
    # read-only repo at /bot; main.py sits at the repo root, next to the
    # bundled entry.png it copies.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    dst = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    shutil.copyfile(os.path.join(here, ENTRY_IMAGE), dst)
    print(f"Wrote {dst} ({os.path.getsize(dst)} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
