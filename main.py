#!/usr/bin/env python3
"""news-image-20261206 — "The World in One Day", Saturday 6 December 2026.

The entry image is an illustrated newspaper front page summing up the
world news of 6 December 2026: eighteen dated, sourced stories — three
feature panels (the resumed MH370 deep-sea search, the US F-16 crash and
burning tankers near the Strait of Hormuz, the Fujian highway tunnel
fire that killed 26), nine pictured story cards, a pinned world map and
a ruled "also on 6 December" list — under a dated masthead with the
day's numbers and a region strip.

The artwork ships in this repository as entry.png; this program copies
it, byte for byte, to the output location the harness names. It uses
only the Python standard library, needs no network, and two runs write
identical bytes.
"""

import os
import shutil
import sys

IMAGE_NAME = "entry.png"


def source_path():
    """The image sits beside this program in the repository."""
    here = os.path.dirname(os.path.abspath(__file__))
    bot_dir = os.environ.get("MAKEFUN_BOT_DIR")
    if bot_dir:
        candidate = os.path.join(bot_dir, IMAGE_NAME)
        if os.path.isfile(candidate):
            return candidate
    return os.path.join(here, IMAGE_NAME)


def output_path():
    """MAKEFUN_OUTPUT_DIR wins; otherwise the harness default /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, IMAGE_NAME)


def main():
    src = source_path()
    dst = output_path()
    if not os.path.isfile(src):
        print("entry image not found: %s" % src, file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    print("written: %s (%d bytes)" % (dst, size))
    return 0


if __name__ == "__main__":
    sys.exit(main())
