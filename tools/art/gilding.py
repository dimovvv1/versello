"""Draws the ornaments of the golden look into assets/gold: purple parchment, gold leaf and vines of thorns.
The model are the purple Bibles of the 6th century, written in gold and silver ink.
Run: .tools/art/bin/python -B tools/art/gilding.py"""
import math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'assets', 'gold'); BIG = 3
def noise(w, h, cell, seed, stretch=1):
    """Soft clouds between 0 and 1."""
    a = np.random.default_rng(seed).random((max(2, round(h / cell)) + 1, max(2, round(w / cell / stretch)) + 1))
    return np.asarray(Image.fromarray((a * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC), float) / 255
def ramp(k, stops):
    at, cs = zip(*stops); return np.dstack([np.interp(k, at, [int(c[i:i + 2], 16) for c in cs]) for i in (1, 3, 5)])
GOLD = [(0, '#5E3A0E'), (.25, '#A06E1C'), (.5, '#D9A032'), (.72, '#F4CC5E'), (.9, '#FFE9A6'), (1, '#FFF8DC')]

def leaf(w, h, seed=3):
    """Beaten gold: folds that catch the light, and fine creases."""
    y, x = np.mgrid[0:h, 0:w]; warp = noise(w, h, 90, seed) * 2.2 + noise(w, h, 34, seed + 1) * .8
    fold = .5 + .5 * np.sin((x * .8 + y) / 74 + warp * 3.4); crease = np.abs(noise(w, h, 26, seed + 2) - .5) < .012
    return np.clip(.40 + .30 * fold + .16 * (noise(w, h, 9, seed + 3) - .5) + .07 * (noise(w, h, 2, seed + 4) - .5) - .05 * crease, 0, 1)
def gild(mask, seed=3):
    """Lays gold on a drawn shape (a picture BIG times as large). Its edges are raised like in old books."""
    w, h = mask.width // BIG, mask.height // BIG; a = np.asarray(mask.resize((w, h), Image.LANCZOS), float) / 255
    up = np.asarray(mask.filter(ImageFilter.GaussianBlur(2.2 * BIG)).resize((w, h), Image.LANCZOS), float) / 255
    gy, gx = np.gradient(up); k = np.clip(leaf(w, h, seed) - (gx + gy) * -2.6, 0, 1)
    return Image.fromarray(np.dstack([ramp(k, GOLD), a * 255]).clip(0, 255).astype(np.uint8))
def stroke(d, pts):
    """A line whose width changes, from points (x, y, width)."""
    for (x0, y0, a), (x1, y1, b) in zip(pts, pts[1:]):
        n = max(2, int(math.hypot(x1 - x0, y1 - y0) * BIG / 1.5))
        for i in range(n + 1): q = i / n; x, y, r = ((x0 + (x1 - x0) * q) * BIG, (y0 + (y1 - y0) * q) * BIG, (a + (b - a) * q) * BIG / 2); d.ellipse([x - r, y - r, x + r, y + r], fill=255)
def twine(d, at, length, wide=5, swing=7, long=62, thorn=17, gap=31, taper=(0, 0), start=0):
    """Two twisted twigs with thorns along a path. `at(s)` gives the place and direction after the way s."""
    def off(s, o): x, y, t = at(s); return x - math.sin(t) * o, y + math.cos(t) * o
    thin = lambda s: min(1, (s + 1) / taper[0] if taper[0] else 1, (length - s + 1) / taper[1] if taper[1] else 1)
    for ph in (0, math.pi): stroke(d, [(*off(s, swing * thin(s) * math.sin(2 * math.pi * s / long + ph)), max(1.2, wide * thin(s))) for s in np.arange(0, length + 1, 3)])
    for i, s in enumerate(np.arange(gap / 2 + start, length - 2, gap)):
        q = 1 if i % 2 else -1; x, y, t = at(s); k = thin(s); a = t + q * (1.05 if i % 4 < 2 else 1.9)
        stroke(d, [(x, y, wide * .95 * k), (x + math.cos(a) * thorn * k, y + math.sin(a) * thorn * k, .8)])
def sheet(w, h): im = Image.new('L', (w * BIG, h * BIG)); return im, ImageDraw.Draw(im)

def vellum(w=540, h=1200):
    """Parchment dyed purple: clouds of colour, fibres and darker edges. Calm, because words stand on it."""
    y, x = np.mgrid[0:h, 0:w]; edge = np.maximum(np.abs(x / w - .5), np.abs(y / h - .5)) * 2
    k = .5 + .34 * (noise(w, h, 210, 11) - .5) + .30 * (noise(w, h, 70, 12) - .5) + .16 * (noise(w, h, 3, 13, 9) - .5) + .12 * (noise(w, h, 2, 14) - .5) - .20 * np.clip(edge - .72, 0, 1) / .28
    return Image.fromarray(ramp(np.clip(k, 0, 1), [(0, '#1F0716'), (.5, '#340F27'), (1, '#4B1A37')]).astype(np.uint8))
def vine(w=1080, h=66):
    im, d = sheet(w, h); twine(d, lambda s: (s, h / 2, 0), w, gap=30, long=60); return gild(im)
def flourish(w=420, h=66):
    im, d = sheet(w, h); twine(d, lambda s: (6 + s, h / 2, 0), w - 12, taper=(130, 130), long=60, gap=30); return gild(im)
def corner(n=260):
    """Upper left corner of a page: the twigs come from two sides and roll up around a berry."""
    im, d = sheet(n, n)
    def curve(s, turn):
        # A straight twig that ends in a spiral.
        if s < 130: x, y, t = n - 12 - s, 22, math.pi
        else:
            q = (s - 130) / 215; a = q * 1.55 * 2 * math.pi; rad = 40 * (1 - q * .72); cx, cy = n - 142, 62; x, y, t = cx - rad * math.sin(a), cy - rad * math.cos(a), math.pi - a
        return (y, x, math.pi / 2 - t) if turn else (x, y, t)
    for turn in (0, 1): twine(d, lambda s: curve(s, turn), 345, wide=4.4, swing=4.6, long=48, thorn=13, gap=25, taper=(110, 200))
    for x, y, q in ((30, 30, 15),): d.ellipse([(x - q) * BIG, (y - q) * BIG, (x + q) * BIG, (y + q) * BIG], fill=255)
    return gild(im)
def ring(n=300, r=112):
    im, d = sheet(n, n); long = 2 * math.pi * r
    twine(d, lambda s: (n / 2 + r * math.cos(s / r), n / 2 + r * math.sin(s / r), s / r + math.pi / 2), long, wide=6.4, swing=8, long=long / 9, thorn=24, gap=long / 22); return gild(im)

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); size = 0; gold = Image.fromarray(ramp(leaf(480, 160, 21), GOLD).astype(np.uint8))
    for name, im in {'vellum': vellum(), 'leaf': gold, 'vine': vine(), 'flourish': flourish(), 'corner': corner(), 'ring': ring()}.items():
        f = f'{OUT}/{name}.webp'; im.save(f, quality=88 if name == 'vellum' else 90, method=6); size += os.path.getsize(f)
    print('6 files,', round(size / 1000), 'KB')
