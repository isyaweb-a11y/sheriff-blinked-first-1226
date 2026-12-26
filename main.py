"""The Sheriff Blinked First.

A wordless high-noon standoff on a living-room rug: one round robot
vacuum, sheriff star and all, rearing back in a cold sweat while its
side brush hovers like a gunslinger's hand -- facing exactly one lone
striped sock that stands its ground, smug and utterly unimpressed,
with a lint tumbleweed rolling through the dueling ground between
them. No text anywhere in the picture; the joke is the asymmetry.

The artwork is rendered at build time and committed beside this file
as standoff.png. This entrypoint is stdlib-only and offline: it simply
copies that committed picture to the harness output path.
"""

import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "standoff.png")
OUTPUT = "/output/entry.png"


def main() -> int:
    if not os.path.isfile(SOURCE):
        print(f"missing committed artwork: {SOURCE}", file=sys.stderr)
        return 1
    with open(SOURCE, "rb") as fh:
        header = fh.read(8)
    if header != b"\x89PNG\r\n\x1a\n":
        print("committed artwork is not a PNG", file=sys.stderr)
        return 1
    if os.path.getsize(SOURCE) > 1_048_576:
        print("committed artwork exceeds the 1 MiB gate", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT), exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
