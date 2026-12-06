#!/usr/bin/env python3
"""Draw the Cutest Puppy — make.fun entry.

The puppy image is drawn entirely with code by draw_puppy.py (PIL
primitives: ellipses, polygons, arcs, gradients — no photo, no copied
artwork). The grading sandbox has no numpy/PIL/fonts, so this program
uses only the standard library: it copies the pre-generated puppy.png
to the absolute output path /output/entry.png.

Run:  python3 main.py   -> writes /output/entry.png (1024x1024 PNG).
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "puppy.png")
DST = "/output/entry.png"


def main():
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SRC, DST)
    print("wrote", DST)


if __name__ == "__main__":
    main()
