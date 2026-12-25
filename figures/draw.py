"""Recreate the pictures. Python 3, NumPy and Pillow, after count.py has written values.json. No Lean dependency."""
from functools import lru_cache
import json
import math
import os
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from count import last_middle, weights

HERE = Path(__file__).resolve().parent
W, H = 1152, 744
BG, PANEL, INK, SOFT, GRID = "#0e1728", "#152238", "#f0f5ff", "#adbed7", "#2a3c56"
GREEN, ORANGE, BLUE = "#1fa88f", "#d0812a", "#5b8def"
DATA = json.loads((HERE / "values.json").read_text("utf-8"))
LIMIT = DATA["limit"]
VALUES = [(math.log10(X), s / X ** (2 / 3)) for X, s in DATA["values"]]
SPAN = 4                                                  # the left picture shows both coordinates from 0 to 4


@lru_cache(None)
def font(size, bold):
    for name in (os.getenv("FONT_BOLD" if bold else "FONT_REGULAR"),
                 "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf",
                 "segoeuib.ttf" if bold else "segoeui.ttf"):
        if name:
            try:
                return ImageFont.truetype(name, size)
            except OSError:
                pass
    raise RuntimeError("Set FONT_REGULAR and FONT_BOLD to TrueType font paths.")


class Canvas:
    k = 2                                      # draw at double size, then reduce

    def __init__(self, title, subtitle):
        self.im = Image.new("RGB", (self.k * W, self.k * H), BG)
        self.d = ImageDraw.Draw(self.im)
        self.label(46, 51, title, 34, INK, True)
        self.label(47, 99, subtitle, 20, SOFT)
        k = self.k
        self.d.rounded_rectangle((k * 28, k * 134, k * (W - 28), k * (H - 22)), radius=k * 18, fill=PANEL, outline=GRID, width=k * 2)

    def label(self, x, y, msg, size, color=INK, bold=False, anchor="lm"):
        self.d.text((self.k * x, self.k * y), msg, font=font(self.k * size, bold), anchor=anchor, fill=color)

    def line(self, points, color, width):
        self.d.line([(self.k * x, self.k * y) for x, y in points], fill=color, width=round(self.k * width), joint="curve")

    def dot(self, x, y, r, color, outline=PANEL):
        k = self.k
        self.d.ellipse((k * (x - r), k * (y - r), k * (x + r), k * (y + r)), fill=color, outline=outline, width=k * 2)

    def ring(self, x, y, r, color, width=2):
        k = self.k
        self.d.ellipse((k * (x - r), k * (y - r), k * (x + r), k * (y + r)), outline=color, width=k * width)

    def done(self):
        return self.im.resize((W, H), Image.LANCZOS)


def curve(u):
    """The largest third number for the first number u, both divided by the cube root of X."""
    return (math.sqrt(u * u + 8 / u) - u) / 2


@lru_cache(None)
def progressions():
    """All (first, middle, last) prime powers with first <= last, even gap and product up to 10^10, inside the picture."""
    X = 10 ** 10
    w = weights(10 ** 6)
    out = []
    for a in range(2, round(X ** (1 / 3)) + 1):
        if w[a]:
            c = np.arange(a, min(last_middle(a, X), 5 * 2155) + 1, 2)
            c = c[(w[c] > 0) & (w[2 * c - a] > 0)]
            out.append(np.stack([np.full(len(c), a), c, 2 * c - a], 1))
    return np.concatenate(out).astype(np.int64)


def value(q):
    """The ratio at X = 10^q, straight lines between the computed values."""
    return float(np.interp(q, *zip(*VALUES)))


def power(c, x, y, before, exponent, after, size, color, bold=True):
    """Text with an exponent, starting at x."""
    big, tiny = font(c.k * size, bold), font(round(c.k * size * .62), bold)
    c.label(x, y, before, size, color, bold)
    x += big.getlength(before) / c.k
    c.d.text((c.k * x + 1, c.k * (y - size * .42)), exponent, font=tiny, anchor="lm", fill=color)
    x += tiny.getlength(exponent) / c.k + 2
    c.label(x, y, after, size, color, bold)


def frame(q, whole=False):
    """X = 10^q. Left: the progressions with product up to X. Right: the weighted count divided by X^(2/3)."""
    c = Canvas("Three primes with equal gaps and a bounded product",
               "Each dot is one progression, such as 3, 5, 7. Together they follow one exact law.")
    X = 10 ** q
    n = X ** (1 / 3)
    left, right, up, down = 92, 512, 196, 616
    px = lambda u: left + u / SPAN * (right - left)
    py = lambda v: down - v / SPAN * (down - up)
    us = [curve(SPAN) + (SPAN - curve(SPAN)) * i / 200 for i in range(201)]
    edge = [(px(u), py(curve(u))) for u in us]
    region = [(px(0), py(0)), (px(0), py(SPAN)), (px(us[0]), py(SPAN))] + edge + [(px(SPAN), py(0))]
    c.d.polygon([(c.k * x, c.k * y) for x, y in region], fill="#1b2d4b")
    p = progressions()
    p = p[(p.astype(float).prod(1) <= X * (1 + 1e-9)) & (p[:, 2] <= SPAN * n)]
    r = max(.75, min(4, 26 / n ** .55))
    for a, _, b in p.tolist():
        for u, v in {(a, b), (b, a)}:
            x, y = c.k * px(u / n), c.k * py(v / n)
            c.d.ellipse((x - c.k * r, y - c.k * r, x + c.k * r, y + c.k * r), fill="#57d3bb" if n < 300 else GREEN)
    c.line(edge, BLUE, 3)
    c.line([(left, up), (left, down), (right, down)], "#8ea3c2", 2)
    c.label((left + right) / 2, down + 28, "first number", 18, SOFT, anchor="mm")
    c.label(left, up - 22, "third number", 18, SOFT)
    c.label(px(1.55), py(2.15), "product = X", 18, "#9db9f5")
    l2, r2, lo, hi, q0, q1 = 640, 1070, 0, 3, 2, 14
    xpos = lambda z: l2 + (z - q0) / (q1 - q0) * (r2 - l2)
    ypos = lambda v: down - (v - lo) / (hi - lo) * (down - up - 90)
    for v in range(0, 4):
        c.line([(l2, ypos(v)), (r2, ypos(v))], GRID, 1)
        c.label(l2 - 12, ypos(v), str(v), 18, SOFT, anchor="rm")
    for z in range(2, 15, 4):
        power(c, xpos(z) - 14, down + 28, "10", str(z), "", 18, SOFT, False)
    c.label((l2 + r2) / 2, down + 60, "X", 18, SOFT, anchor="mm")
    x = l2
    while x < r2:
        c.line([(x, ypos(LIMIT)), (min(x + 9, r2), ypos(LIMIT))], ORANGE, 2.5)
        x += 16
    c.label(r2, ypos(LIMIT) - 20, f"limit {LIMIT:.4f} …", 18, ORANGE, True, anchor="rm")
    stop = 14 if whole else q
    pts = [(xpos(z), ypos(v)) for z, v in VALUES if z <= stop + 1e-9] + ([] if whole else [(xpos(q), ypos(value(q)))])
    if len(pts) > 1:
        c.line(pts, GREEN, 4)
    c.dot(xpos(stop), ypos(value(stop)), 8, GREEN)
    power(c, l2, up - 16, "weighted count / X", "2/3", "", 20, SOFT, False)
    c.label(r2, up - 16, f"{value(stop):.3f}", 32, GREEN, True, anchor="rm")
    if whole:
        power(c, r2 - 80, up + 20, "at X = 10", "14", "", 15, SOFT, False)
    if abs(q - round(q)) < .02:
        power(c, left + 268, up - 20, "X = 10", str(round(q)), "", 24, INK)
    else:
        power(c, left + 268, up - 20, "X = 10", f"{q:.1f}", "", 24, INK)
    return c.done()


if __name__ == "__main__":
    frame(8, whole=True).save(HERE / "progressions.png")
    count = 84
    steps = [2 + 6 * i / (count - 1) for i in range(count)]
    frames = [frame(q) for q in steps] + [frame(8, whole=True)]
    palette = frames[-1].quantize(128, dither=Image.Dither.NONE)
    frames = [f.quantize(palette=palette, dither=Image.Dither.NONE) for f in frames]
    frames[0].save(HERE / "progressions.gif", save_all=True, append_images=frames[1:],
                   duration=[80] * (count - 1) + [900, 3200], loop=0, optimize=False)
