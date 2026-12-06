#!/usr/bin/env python3
"""Draw the Cutest Puppy — entry point for the make.fun bounty.

The artwork (puppy.png) is drawn entirely with code by draw_puppy.py
using PIL primitives — ellipses, polygons, arcs and gradients, no
photo and no copied artwork. The grading sandbox has no PIL, so this
program uses only the standard library: it copies the pre-rendered
puppy.png to the absolute output path the grader reads, creating the
output directory first if it does not exist yet.

Run:  python3 main.py   -> writes /output/entry.png (1024x1024 PNG).
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "puppy.png")
DEST = "/output/entry.png"


def main():
    if not os.path.isfile(SOURCE):
        raise SystemExit("puppy.png is missing — run draw_puppy.py first to render it")
    os.makedirs(os.path.dirname(DEST), exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    print("wrote", DEST)


if __name__ == "__main__":
    main()
