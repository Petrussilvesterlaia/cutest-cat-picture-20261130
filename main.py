#!/usr/bin/env python3
"""Cutest Cat Picture Showdown — entry program.

Writes the entry image to /output/entry.png, byte for byte, every run.

The picture itself (a fluffy orange kitten peeking out of a cardboard box
in warm golden-hour light) was generated once, reviewed by eye, and is
shipped in this repository as entry.png next to this file. This program
does no generation, no network access and no randomness: it only copies
those exact bytes to the output path the grader reads, so the two graded
runs produce an identical file.
"""

import hashlib
import os
import sys

ASSET_NAME = "entry.png"
OUTPUT_PATH = "/output/entry.png"


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, ASSET_NAME)

    with open(source, "rb") as handle:
        data = handle.read()

    if not data:
        print("error: entry image is empty", file=sys.stderr)
        return 1

    output_dir = os.path.dirname(OUTPUT_PATH)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)

    with open(OUTPUT_PATH, "wb") as handle:
        handle.write(data)

    digest = hashlib.sha256(data).hexdigest()
    print("wrote %s (%d bytes, sha256 %s)" % (OUTPUT_PATH, len(data), digest))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
