#!/usr/bin/env python3
"""Draw the Cutest Puppy — entirely with code (PIL primitives).

A soft, warm cartoon puppy: huge glossy eyes, floppy chocolate ears,
a golden patch over one eye, a pink bow, blushing cheeks and a little
tongue, sitting on a peachy background with floating hearts. Everything
is drawn at 2x supersampling and downscaled to 1024x1024 with Lanczos
for smooth, anti-aliased edges.

Run:  python3 draw_puppy.py   -> writes puppy.png next to this file.
"""
import math

from PIL import Image, ImageDraw, ImageFilter

SS = 2                       # supersampling factor
SIZE = 1024 * SS             # working canvas is 2048x2048

# ---- palette -----------------------------------------------------------
TOP = (255, 232, 214)        # peach gradient, top
BOTTOM = (255, 218, 196)     # peach gradient, bottom
HALO = (255, 244, 230)       # glow behind the puppy
FUR = (255, 243, 224)        # cream fur
FUR_SHADE = (245, 222, 190)
GOLD = (214, 164, 110)       # golden eye patch
EAR_BROWN = (146, 94, 58)    # floppy ears
EAR_INNER = (120, 72, 44)
LINE = (122, 74, 44)         # warm brown outline
IRIS = (46, 30, 22)          # eyes
NOSE_PINK = (226, 105, 130)
TONGUE_PINK = (244, 143, 160)
BLUSH_PINK = (255, 150, 160)
BOW_PINK = (244, 114, 148)
BOW_DARK = (214, 82, 118)
HEART_RED = (238, 90, 110)

canvas = Image.new("RGB", (SIZE, SIZE), TOP)
pen = ImageDraw.Draw(canvas)


def sx(frac):
    """Horizontal coordinate from a 0..1 fraction of the canvas."""
    return SIZE * frac


def sy(frac):
    """Vertical coordinate from a 0..1 fraction of the canvas."""
    return SIZE * frac


def oval(cx, cy, rx, ry, fill=None, outline=None, width=1):
    pen.ellipse([cx - rx, cy - ry, cx + rx, cy + ry],
                fill=fill, outline=outline, width=width)


def draw_heart(cx, cy, r, fill):
    """A heart built from two circles and a triangle."""
    pen.ellipse([cx - r, cy - r * 0.9, cx, cy + r * 0.1], fill=fill)
    pen.ellipse([cx, cy - r * 0.9, cx + r, cy + r * 0.1], fill=fill)
    pen.polygon([(cx - r, cy - r * 0.1), (cx + r, cy - r * 0.1),
                 (cx, cy + r * 1.1)], fill=fill)


def draw_paw(cx, cy, r, fill):
    """A four-toe paw print."""
    pen.ellipse([cx - r * 0.30, cy - r * 0.95, cx + r * 0.30, cy - r * 0.25], fill=fill)
    pen.ellipse([cx - r * 0.95, cy - r * 0.55, cx - r * 0.35, cy + r * 0.05], fill=fill)
    pen.ellipse([cx + r * 0.35, cy - r * 0.55, cx + r * 0.95, cy + r * 0.05], fill=fill)
    pen.ellipse([cx - r * 0.62, cy - r * 0.05, cx + r * 0.62, cy + r * 0.75], fill=fill)


# ---- background: warm vertical gradient --------------------------------
for row in range(SIZE):
    t = row / SIZE
    colour = tuple(int(TOP[i] + (BOTTOM[i] - TOP[i]) * t) for i in range(3))
    pen.line([(0, row), (SIZE, row)], fill=colour)

# ---- soft halo glow behind the puppy -----------------------------------
halo = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
halo_pen = ImageDraw.Draw(halo)
halo_pen.ellipse([sx(-0.15), sy(-0.10), sx(1.15), sy(1.05)], fill=HALO + (255,))
halo = halo.filter(ImageFilter.GaussianBlur(120 * SS))
canvas.paste(halo, (0, 0), halo)
pen = ImageDraw.Draw(canvas)

# ---- floating hearts, paw prints and sparkles --------------------------
PASTEL = (255, 190, 175)
draw_heart(sx(0.10), sy(0.16), 26 * SS, PASTEL)
draw_heart(sx(0.90), sy(0.22), 20 * SS, PASTEL)
draw_heart(sx(0.86), sy(0.86), 24 * SS, PASTEL)
draw_paw(sx(0.14), sy(0.72), 22 * SS, (255, 205, 190))
draw_paw(sx(0.88), sy(0.60), 18 * SS, (255, 205, 190))
for fx, fy, fr in [(0.20, 0.30, 7), (0.80, 0.38, 6), (0.68, 0.10, 5),
                   (0.30, 0.88, 6), (0.94, 0.78, 5), (0.06, 0.45, 5)]:
    cx, cy = int(sx(fx)), int(sy(fy))
    r = fr * SS
    pen.polygon([(cx, cy - r), (cx + r * 0.35, cy - r * 0.35),
                 (cx + r, cy), (cx + r * 0.35, cy + r * 0.35),
                 (cx, cy + r), (cx - r * 0.35, cy + r * 0.35),
                 (cx - r, cy), (cx - r * 0.35, cy - r * 0.35)],
                fill=(255, 255, 255))

# ---- ground shadow ------------------------------------------------------
shadow = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
shadow_pen = ImageDraw.Draw(shadow)
shadow_pen.ellipse([sx(0.28), sy(0.845), sx(0.72), sy(0.905)],
                   fill=(180, 110, 80, 70))
shadow = shadow.filter(ImageFilter.GaussianBlur(14 * SS))
canvas.paste(shadow, (0, 0), shadow)
pen = ImageDraw.Draw(canvas)

# ---- sitting body (small, mostly hidden behind the big head) -----------
BODY_X, BODY_Y = sx(0.50), sy(0.76)
oval(BODY_X, BODY_Y, sx(0.155), sy(0.115), fill=FUR, outline=LINE, width=4 * SS)
oval(BODY_X, sy(0.79), sx(0.095), sy(0.07), fill=(255, 250, 240))  # belly
for side in (-1, 1):
    paw_x = BODY_X + side * sx(0.075)
    oval(paw_x, sy(0.845), sx(0.048), sy(0.032),
         fill=FUR, outline=LINE, width=3 * SS)
    for k in (-1, 0):  # toe lines
        toe_x = paw_x + k * sx(0.016)
        pen.line([(toe_x, sy(0.845)), (toe_x, sy(0.868))],
                 fill=LINE, width=2 * SS)
    oval(BODY_X + side * sx(0.165), sy(0.845), sx(0.045), sy(0.026),
         fill=FUR, outline=LINE, width=3 * SS)  # back paws peeking out

# ---- floppy ears (behind the head) --------------------------------------
# Left ear: a big rounded flap hanging down the left side of the head.
pen.polygon([(sx(0.315), sy(0.300)), (sx(0.235), sy(0.330)),
             (sx(0.215), sy(0.520)), (sx(0.260), sy(0.640)),
             (sx(0.330), sy(0.600)), (sx(0.345), sy(0.430))],
            fill=EAR_BROWN, outline=LINE)
pen.polygon([(sx(0.300), sy(0.330)), (sx(0.258), sy(0.360)),
             (sx(0.250), sy(0.500)), (sx(0.275), sy(0.580)),
             (sx(0.305), sy(0.560)), (sx(0.315), sy(0.430))],
            fill=EAR_INNER)
# Right ear, mirrored.
pen.polygon([(sx(0.685), sy(0.300)), (sx(0.765), sy(0.330)),
             (sx(0.785), sy(0.520)), (sx(0.740), sy(0.640)),
             (sx(0.670), sy(0.600)), (sx(0.655), sy(0.430))],
            fill=EAR_BROWN, outline=LINE)
pen.polygon([(sx(0.700), sy(0.330)), (sx(0.742), sy(0.360)),
             (sx(0.750), sy(0.500)), (sx(0.725), sy(0.580)),
             (sx(0.695), sy(0.560)), (sx(0.685), sy(0.430))],
            fill=EAR_INNER)

# ---- head ---------------------------------------------------------------
HEAD_X, HEAD_Y = sx(0.50), sy(0.47)
oval(HEAD_X, HEAD_Y, sx(0.205), sy(0.185), fill=FUR, outline=LINE, width=5 * SS)
# Golden patch around the left eye — the puppy's signature mark.
oval(sx(0.415), sy(0.450), sx(0.062), sy(0.066), fill=GOLD)

# ---- muzzle -------------------------------------------------------------
oval(HEAD_X, sy(0.565), sx(0.085), sy(0.062),
     fill=(255, 250, 240), outline=LINE, width=3 * SS)


def draw_eye(cx, cy, r):
    """One huge glossy eye with a highlight, a sparkle and a glint."""
    oval(cx, cy, r, r * 1.12, fill=IRIS)
    oval(cx - r * 0.38, cy - r * 0.42, r * 0.34, r * 0.34, fill=(255, 255, 255))
    oval(cx + r * 0.42, cy + r * 0.38, r * 0.16, r * 0.16, fill=(255, 255, 255))
    oval(cx, cy + r * 0.62, r * 0.20, r * 0.12, fill=(150, 100, 70))


draw_eye(sx(0.415), sy(0.450), 30 * SS)
draw_eye(sx(0.585), sy(0.450), 30 * SS)

# Happy raised eyebrows.
pen.arc([sx(0.375), sy(0.385), sx(0.455), sy(0.425)], start=200, end=340,
        fill=LINE, width=4 * SS)
pen.arc([sx(0.545), sy(0.385), sx(0.625), sy(0.425)], start=200, end=340,
        fill=LINE, width=4 * SS)
# One eyelash on each outer corner.
for (lx, ly, deg) in [(sx(0.388), sy(0.425), -35), (sx(0.612), sy(0.425), -145)]:
    rad = math.radians(deg)
    pen.line([(lx, ly), (lx + math.cos(rad) * 14 * SS,
                         ly + math.sin(rad) * 14 * SS)],
             fill=LINE, width=3 * SS)

# ---- blush (soft, on a blurred overlay) ---------------------------------
blush = Image.new("RGBA", (SIZE, SIZE), (0, 0, 0, 0))
blush_pen = ImageDraw.Draw(blush)
for side in (-1, 1):
    blush_pen.ellipse([HEAD_X + side * sx(0.135) - sx(0.038), sy(0.513),
                       HEAD_X + side * sx(0.135) + sx(0.038), sy(0.557)],
                      fill=BLUSH_PINK + (150,))
blush = blush.filter(ImageFilter.GaussianBlur(8 * SS))
canvas.paste(blush, (0, 0), blush)
pen = ImageDraw.Draw(canvas)

# ---- nose, mouth and tongue ---------------------------------------------
pen.polygon([(HEAD_X - sx(0.026), sy(0.545)), (HEAD_X + sx(0.026), sy(0.545)),
             (HEAD_X, sy(0.575))], fill=NOSE_PINK, outline=LINE)
oval(HEAD_X, sy(0.556), sx(0.026), sy(0.013), fill=NOSE_PINK)
oval(HEAD_X - sx(0.008), sy(0.551), sx(0.006), sy(0.004), fill=(255, 255, 255))
# Little "w" mouth.
pen.arc([HEAD_X - sx(0.030), sy(0.572), HEAD_X, sy(0.600)], start=0, end=180,
        fill=LINE, width=3 * SS)
pen.arc([HEAD_X, sy(0.572), HEAD_X + sx(0.030), sy(0.600)], start=0, end=180,
        fill=LINE, width=3 * SS)
# Tongue peeking out, lolling to one side.
pen.rounded_rectangle([HEAD_X + sx(0.004), sy(0.588),
                       HEAD_X + sx(0.040), sy(0.628)],
                      radius=16 * SS, fill=TONGUE_PINK, outline=LINE, width=3 * SS)
pen.line([(HEAD_X + sx(0.022), sy(0.600)), (HEAD_X + sx(0.022), sy(0.620))],
         fill=(200, 90, 110), width=2 * SS)

# ---- pink bow on the right ear -------------------------------------------
BOW_X, BOW_Y = sx(0.700), sy(0.335)
pen.polygon([(BOW_X, BOW_Y), (BOW_X - sx(0.055), BOW_Y - sy(0.030)),
             (BOW_X - sx(0.055), BOW_Y + sy(0.030))], fill=BOW_PINK, outline=BOW_DARK)
pen.polygon([(BOW_X, BOW_Y), (BOW_X + sx(0.055), BOW_Y - sy(0.030)),
             (BOW_X + sx(0.055), BOW_Y + sy(0.030))], fill=BOW_PINK, outline=BOW_DARK)
oval(BOW_X, BOW_Y, sx(0.014), sy(0.014), fill=BOW_DARK, outline=BOW_DARK)
pen.polygon([(BOW_X - sx(0.008), BOW_Y + sy(0.012)),
             (BOW_X - sx(0.028), BOW_Y + sy(0.048)),
             (BOW_X - sx(0.002), BOW_Y + sy(0.042))], fill=BOW_PINK, outline=BOW_DARK)
pen.polygon([(BOW_X + sx(0.008), BOW_Y + sy(0.012)),
             (BOW_X + sx(0.028), BOW_Y + sy(0.048)),
             (BOW_X + sx(0.002), BOW_Y + sy(0.042))], fill=BOW_PINK, outline=BOW_DARK)

# ---- big heart floating by the puppy's cheek ------------------------------
draw_heart(sx(0.795), sy(0.520), 30 * SS, HEART_RED)
oval(sx(0.782), sy(0.505), 7 * SS, 7 * SS, fill=(255, 255, 255))

# ---- downscale and save ---------------------------------------------------
canvas = canvas.resize((1024, 1024), Image.LANCZOS)
canvas.save("puppy.png", optimize=True)
print("saved puppy.png")
