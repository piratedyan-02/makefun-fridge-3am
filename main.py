#!/usr/bin/env python3
"""Write the fridge-at-3-a.m. illustration to /output/entry.png.

Entry for the make.fun bounty "One Image: The Fridge at 3 A.M."
($2, https://make.fun/bounty/u-nenkmaulana98-ops-one-image-the-fridge-at-3-a-m-fff7da1d),
by @piratedyan-02.

Deterministic, no network: copies the bundled entry.jpg byte-for-byte
to /output/entry.png (the gate accepts JPEG bytes at that path).
The image is 1024x1024 and 267073 bytes, inside the gate (whole PNG
or JPEG, at most 1 MiB, at most 1024x1024). It shows leftover
spaghetti holding a secret meeting around a bottle-cap table, a milk
carton standing guard with a toothpick spear, and a guilty slice of
chocolate cake tiptoeing away leaving crumbs.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.jpg")
DST = os.environ.get("OUTPUT_PATH", "/output/entry.png")


def main() -> int:
    if not os.path.exists(SRC):
        print("entry.jpg missing", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    print(f"wrote {DST} ({os.path.getsize(DST)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
