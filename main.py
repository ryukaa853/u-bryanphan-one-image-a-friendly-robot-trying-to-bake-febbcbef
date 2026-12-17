#!/usr/bin/env python3
"""One Image: A Friendly Robot Trying to Bake Bread.

Writes the entry picture to /output/entry.png. The picture is a
1024x1024 JPEG of a tiny flour-dusted kitchen robot proudly hoisting
a hilariously lopsided sourdough loaf overhead, oblivious to its
sagging side. The image bytes ship in this repository as entry.jpg;
this program copies them verbatim, so every run is byte-identical.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.jpg")


def output_path():
    """Return where the grader expects the picture."""
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return os.path.join("/output", "entry.png")
    return os.path.join("output", "entry.png")


def check_source():
    """Fail loudly if the shipped picture is missing or not a JPEG."""
    size = os.path.getsize(SOURCE)
    if size == 0 or size > 1048576:
        raise SystemExit(f"entry.jpg size out of gate range: {size}")
    with open(SOURCE, "rb") as handle:
        magic = handle.read(2)
    if magic != b"\xff\xd8":
        raise SystemExit("entry.jpg is not a JPEG")
    return size


def main():
    check_source()
    destination = output_path()
    os.makedirs(os.path.dirname(destination), exist_ok=True)
    shutil.copyfile(SOURCE, destination)
    print(destination, os.path.getsize(destination))


if __name__ == "__main__":
    main()
