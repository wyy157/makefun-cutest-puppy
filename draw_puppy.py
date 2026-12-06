#!/usr/bin/env python3
"""Draw the Cutest Puppy — entirely with code (PIL primitives).

A soft, warm cartoon puppy: huge glossy eyes, floppy chocolate ears,
a pink bow, tiny paws and a little tongue, on a peachy background with
floating hearts. Rendered at 2x supersampling, then downscaled to
1024x1024 for smooth, anti-aliased edges.

Run:  python3 draw_puppy.py   -> writes puppy.png next to this file.
"""
import math
from PIL import Image, ImageDraw, ImageFilter

S = 2            # supersampling factor
W = H = 1024 * S

# ---- palette ---------------------------------------------------------
BG_TOP = (255, 232, 214)
BG_BOT = (255, 218, 196)
GLOW = (255, 244, 230)
CREAM = (255, 243, 224)   # puppy fur
CREAM_DARK = (245, 222, 190)
PATCH = (214, 164, 110)   # light golden patch
EAR = (146, 94, 58)       # chocolate ears
EAR_IN = (120, 72, 44)
OUTLINE = (122, 74, 44)   # warm brown outline
EYE = (46, 30, 22)
NOSE = (226, 105, 130)
TONGUE = (244, 143, 160)
BLUSH = (255, 150, 160)
BOW = (244, 114, 148)
BOW_DARK = (214, 82, 118)
HEART = (238, 90, 110)
PAW = (255, 243, 224)

img = Image.new("RGB", (W, H), BG_TOP)
d = ImageDraw.Draw(img)

# ---- background: vertical gradient ----------------------------------
for y in range(H):
    t = y / H
    c = tuple(int(BG_TOP[i] + (BG_BOT[i] - BG_TOP[i]) * t) for i in range(3))
    d.line([(0, y), (W, y)], fill=c)

# ---- soft glow behind the puppy (bigger than the canvas so its edge
#      fades off-screen instead of leaving a visible ring) --------------
glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse([W * -0.15, H * -0.10, W * 1.15, H * 1.05], fill=GLOW + (255,))
glow = glow.filter(ImageFilter.GaussianBlur(120 * S))
img.paste(glow, (0, 0), glow)
d = ImageDraw.Draw(img)

# ---- floating hearts + paw prints (background, low-key) --------------
def heart(draw, cx, cy, r, fill):
    """A heart from two circles + a triangle."""
    draw.ellipse([cx - r, cy - r * 0.9, cx, cy + r * 0.1], fill=fill)
    draw.ellipse([cx, cy - r * 0.9, cx + r, cy + r * 0.1], fill=fill)
    draw.polygon([(cx - r, cy - r * 0.1), (cx + r, cy - r * 0.1),
                  (cx, cy + r * 1.1)], fill=fill)

def paw(draw, cx, cy, r, fill):
    draw.ellipse([cx - r * 0.30, cy - r * 0.95, cx + r * 0.30, cy - r * 0.25], fill=fill)
    draw.ellipse([cx - r * 0.95, cy - r * 0.55, cx - r * 0.35, cy + r * 0.05], fill=fill)
    draw.ellipse([cx + r * 0.35, cy - r * 0.55, cx + r * 0.95, cy + r * 0.05], fill=fill)
    draw.ellipse([cx - r * 0.62, cy - r * 0.05, cx + r * 0.62, cy + r * 0.75], fill=fill)

soft = (255, 190, 175)
heart(d, W * 0.10, H * 0.16, 26 * S, soft)
heart(d, W * 0.90, H * 0.22, 20 * S, soft)
heart(d, W * 0.86, H * 0.86, 24 * S, soft)
paw(d, W * 0.14, H * 0.72, 22 * S, (255, 205, 190))
paw(d, W * 0.88, H * 0.60, 18 * S, (255, 205, 190))
# sparkles
for (x, y, r) in [(0.20, 0.30, 7), (0.80, 0.38, 6), (0.68, 0.10, 5),
                  (0.30, 0.88, 6), (0.94, 0.78, 5), (0.06, 0.45, 5)]:
    cx, cy = int(W * x), int(H * y)
    d.polygon([(cx, cy - r * S), (cx + r * 0.35 * S, cy - r * 0.35 * S),
               (cx + r * S, cy), (cx + r * 0.35 * S, cy + r * 0.35 * S),
               (cx, cy + r * S), (cx - r * 0.35 * S, cy + r * 0.35 * S),
               (cx - r * S, cy), (cx - r * 0.35 * S, cy - r * 0.35 * S)],
              fill=(255, 255, 255))

# ---- ground shadow ----------------------------------------------------
shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
sd = ImageDraw.Draw(shadow)
sd.ellipse([W * 0.28, H * 0.845, W * 0.72, H * 0.905], fill=(180, 110, 80, 70))
shadow = shadow.filter(ImageFilter.GaussianBlur(14 * S))
img.paste(shadow, (0, 0), shadow)
d = ImageDraw.Draw(img)

# ---- helpers ----------------------------------------------------------
def ell(cx, cy, rx, ry, fill=None, outline=None, width=1):
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry],
              fill=fill, outline=outline, width=width)

def rpoly(points, fill=None, outline=None):
    d.polygon(points, fill=fill, outline=outline)

# ---- body (sitting pup, small, mostly hidden behind big head) --------
body_cx, body_cy = W * 0.50, H * 0.76
# body blob
ell(body_cx, body_cy, W * 0.155, H * 0.115, fill=CREAM, outline=OUTLINE, width=4 * S)
# belly patch
ell(body_cx, body_cy + H * 0.03, W * 0.095, H * 0.07, fill=(255, 250, 240))
# front paws
for sgn in (-1, 1):
    px = body_cx + sgn * W * 0.075
    ell(px, H * 0.845, W * 0.048, H * 0.032, fill=PAW, outline=OUTLINE, width=3 * S)
    # toe lines
    for k in (-1, 0):
        tx = px + k * W * 0.016
        d.line([(tx, H * 0.845), (tx, H * 0.868)], fill=OUTLINE, width=2 * S)
# back paws peeking out at the sides
for sgn in (-1, 1):
    ell(body_cx + sgn * W * 0.165, H * 0.845, W * 0.045, H * 0.026,
        fill=CREAM, outline=OUTLINE, width=3 * S)

# ---- ears (floppy, behind the head) ----------------------------------
# left ear: big rounded flap hanging down the left side of the head
d.polygon([(W * 0.315, H * 0.300), (W * 0.235, H * 0.330), (W * 0.215, H * 0.520),
           (W * 0.260, H * 0.640), (W * 0.330, H * 0.600), (W * 0.345, H * 0.430)],
          fill=EAR, outline=OUTLINE)
d.polygon([(W * 0.300, H * 0.330), (W * 0.258, H * 0.360), (W * 0.250, H * 0.500),
           (W * 0.275, H * 0.580), (W * 0.305, H * 0.560), (W * 0.315, H * 0.430)],
          fill=EAR_IN)
# right ear
d.polygon([(W * 0.685, H * 0.300), (W * 0.765, H * 0.330), (W * 0.785, H * 0.520),
           (W * 0.740, H * 0.640), (W * 0.670, H * 0.600), (W * 0.655, H * 0.430)],
          fill=EAR, outline=OUTLINE)
d.polygon([(W * 0.700, H * 0.330), (W * 0.742, H * 0.360), (W * 0.750, H * 0.500),
           (W * 0.725, H * 0.580), (W * 0.695, H * 0.560), (W * 0.685, H * 0.430)],
          fill=EAR_IN)

# ---- head --------------------------------------------------------------
head_cx, head_cy = W * 0.50, H * 0.47
ell(head_cx, head_cy, W * 0.205, H * 0.185, fill=CREAM, outline=OUTLINE, width=5 * S)
# golden patch around the left eye (classic puppy eye-patch)
ell(W * 0.415, H * 0.450, W * 0.062, H * 0.066, fill=PATCH)

# ---- muzzle ------------------------------------------------------------
ell(head_cx, H * 0.565, W * 0.085, H * 0.062, fill=(255, 250, 240),
    outline=OUTLINE, width=3 * S)

# ---- eyes: huge, glossy ------------------------------------------------
def eye(cx, cy, r):
    ell(cx, cy, r, r * 1.12, fill=EYE)
    # big glossy highlight
    ell(cx - r * 0.38, cy - r * 0.42, r * 0.34, r * 0.34, fill=(255, 255, 255))
    # small secondary sparkle
    ell(cx + r * 0.42, cy + r * 0.38, r * 0.16, r * 0.16, fill=(255, 255, 255))
    # tiny brown glint at the bottom
    ell(cx, cy + r * 0.62, r * 0.20, r * 0.12, fill=(150, 100, 70))

eye(W * 0.415, H * 0.450, 30 * S)
eye(W * 0.585, H * 0.450, 30 * S)
# happy eyebrows (raised arcs)
d.arc([W * 0.375, H * 0.385, W * 0.455, H * 0.425], start=200, end=340,
      fill=OUTLINE, width=4 * S)
d.arc([W * 0.545, H * 0.385, W * 0.625, H * 0.425], start=200, end=340,
      fill=OUTLINE, width=4 * S)
# eyelashes on the outer corners
for (x0, y0, ang) in [(W * 0.388, H * 0.425, -35), (W * 0.612, H * 0.425, -145)]:
    rad = math.radians(ang)
    x1 = x0 + math.cos(rad) * 14 * S
    y1 = y0 + math.sin(rad) * 14 * S
    d.line([(x0, y0), (x1, y1)], fill=OUTLINE, width=3 * S)

# ---- blush (soft, on an overlay) ---------------------------------------
blush = Image.new("RGBA", (W, H), (0, 0, 0, 0))
bd = ImageDraw.Draw(blush)
for sgn in (-1, 1):
    bd.ellipse([head_cx + sgn * W * 0.135 - W * 0.038, H * 0.535 - H * 0.022,
                head_cx + sgn * W * 0.135 + W * 0.038, H * 0.535 + H * 0.022],
               fill=BLUSH + (150,))
blush = blush.filter(ImageFilter.GaussianBlur(8 * S))
img.paste(blush, (0, 0), blush)
d = ImageDraw.Draw(img)

# ---- nose + mouth + tongue ---------------------------------------------
# nose: small rounded triangle, pink
d.polygon([(head_cx - W * 0.026, H * 0.545), (head_cx + W * 0.026, H * 0.545),
           (head_cx, H * 0.575)], fill=NOSE, outline=OUTLINE)
ell(head_cx, H * 0.556, W * 0.026, H * 0.013, fill=NOSE)
ell(head_cx - W * 0.008, H * 0.551, W * 0.006, H * 0.004, fill=(255, 255, 255))
# mouth: little "w"
d.arc([head_cx - W * 0.030, H * 0.572, head_cx, H * 0.600], start=0, end=180,
      fill=OUTLINE, width=3 * S)
d.arc([head_cx, H * 0.572, head_cx + W * 0.030, H * 0.600], start=0, end=180,
      fill=OUTLINE, width=3 * S)
# tongue peeking out, lolling to the side
d.rounded_rectangle([head_cx + W * 0.004, H * 0.588, head_cx + W * 0.040, H * 0.628],
                    radius=16 * S, fill=TONGUE, outline=OUTLINE, width=3 * S)
d.line([(head_cx + W * 0.022, H * 0.600), (head_cx + W * 0.022, H * 0.620)],
       fill=(200, 90, 110), width=2 * S)

# ---- pink bow on the right ear ------------------------------------------
bx, by = W * 0.700, H * 0.335
d.polygon([(bx, by), (bx - W * 0.055, by - H * 0.030), (bx - W * 0.055, by + H * 0.030)],
          fill=BOW, outline=BOW_DARK)
d.polygon([(bx, by), (bx + W * 0.055, by - H * 0.030), (bx + W * 0.055, by + H * 0.030)],
          fill=BOW, outline=BOW_DARK)
ell(bx, by, W * 0.014, H * 0.014, fill=BOW_DARK, outline=BOW_DARK)
# bow tails
d.polygon([(bx - W * 0.008, by + H * 0.012), (bx - W * 0.028, by + H * 0.048),
           (bx - W * 0.002, by + H * 0.042)], fill=BOW, outline=BOW_DARK)
d.polygon([(bx + W * 0.008, by + H * 0.012), (bx + W * 0.028, by + H * 0.048),
           (bx + W * 0.002, by + H * 0.042)], fill=BOW, outline=BOW_DARK)

# ---- big heart floating by the puppy's cheek ----------------------------
heart(d, W * 0.795, H * 0.520, 30 * S, HEART)
ell(W * 0.782, H * 0.505, 7 * S, 7 * S, fill=(255, 255, 255))

# ---- downscale + save ----------------------------------------------------
img = img.resize((1024, 1024), Image.LANCZOS)
img.save("puppy.png", optimize=True)
print("saved puppy.png")
