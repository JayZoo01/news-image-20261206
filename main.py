#!/usr/bin/env python3
"""news-image-20261206 — "Flat Sunday" entry for make.fun.

Builds the entry for the "Sum up 6 December's world news in one image"
bounty. The finished poster is a flat editorial-vector design ("Flat
Sunday"): one navy / vermilion / cream / ochre palette, a 3-lead masthead
and a 3x3 grid of pictured stories, 1024 x 1024 PNG.

The poster itself ships bundled as entry.png next to this script. This
program's job is purely mechanical and deterministic: copy that bundled
PNG to /output/entry.png and prove the copy is byte-identical to the
source, so every run — and every re-run by a judge — produces exactly the
same file. Standard library only, no network, no randomness, no clock.
"""

from __future__ import annotations

import hashlib
import os
import sys

SOURCE_NAME = "entry.png"
OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.png"
CHUNK = 1 << 20  # 1 MiB chunks; the image is well under that


def sha256_of(path: str) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            block = handle.read(CHUNK)
            if not block:
                break
            digest.update(block)
    return digest.hexdigest()


def copy_verified(source: str, destination: str) -> int:
    """Copy source to destination in chunks, then verify byte identity."""
    if not os.path.isfile(source):
        raise SystemExit(f"error: bundled image not found: {source}")

    os.makedirs(os.path.dirname(destination), exist_ok=True)

    total = 0
    with open(source, "rb") as src, open(destination, "wb") as dst:
        while True:
            block = src.read(CHUNK)
            if not block:
                break
            dst.write(block)
            total += len(block)

    # Verification: size first (cheap), then full SHA-256 (decisive).
    expected_size = os.path.getsize(source)
    actual_size = os.path.getsize(destination)
    if actual_size != expected_size:
        raise SystemExit(
            f"error: size mismatch after copy: "
            f"expected {expected_size} bytes, got {actual_size}"
        )
    if sha256_of(destination) != sha256_of(source):
        raise SystemExit("error: SHA-256 mismatch after copy — output corrupt")

    return total


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    # Optional positional argument overrides the destination, purely so a
    # run can be checked in a scratch directory; the default is the
    # bounty output path and is what the grader uses.
    destination = args[0] if args else os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    script_dir = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(script_dir, SOURCE_NAME)

    copied = copy_verified(source, destination)
    print(f"wrote {destination} ({copied} bytes, sha256 verified)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
