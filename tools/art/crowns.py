"""Draws the crowns and seals of the pages for finishing the Bible into assets/finished, as block print and as pixel art.
Run: .tools/art/bin/python -B tools/art/crowns.py"""
import math, os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import Ink, Dot
from pixel import H, ZOOM, DOTS

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'assets', 'finished'); PARTS = 6
X = Y = 60; R = 40
def twigs(p, cs=('clay', 'brown', 'clay')):
    """Three twisted twigs, as in the icon of the app."""
    for ph, col in zip((0, 2.1, 4.2), cs):
        for lo, hi in ((0, math.pi + .06), (math.pi, 2 * math.pi + .06)):
            p.brush([(X + (R + 4 * math.sin(4 * t + ph)) * math.cos(t), Y + (R + 4 * math.sin(4 * t + ph)) * math.sin(t), 4) for t in np.linspace(lo, hi, 22)], col)
def thorns(p, part, n=24):
    for i in range(part, n, PARTS):
        t = 2 * math.pi * (i + .4) / n; q = 1 if i % 3 else -.8; x, y = X + R * math.cos(t), Y + R * math.sin(t); d = t + (.5 if i % 2 else -.45)
        p.brush([(x, y, 3.6), (x + q * 13 * math.cos(d), y + q * 13 * math.sin(d), .5)], 'clay')
def golden(p):
    s = 2.9; at = lambda a, b: (X + a * s, 26 + b * s)
    p.blob([at(-13, 2), at(0, -1.4), at(13, 2), at(13, 5.4), at(0, 2.2), at(-13, 5.4)], 'ochre')
    p.cut([at(-13, 2), at(-17, 17), at(-9.4, 10), at(-8.4, 20), at(-3.8, 11), at(0, 23.6), at(3.8, 11), at(8.4, 20), at(9.4, 10), at(17, 17), at(13, 2), at(6, .3), at(0, -.2), at(-6, .3)], 'gold')
    p.brush([(*at(-12.6, 3.2), 4), (*at(0, 1), 4.4), (*at(12.6, 3.2), 4)], 'ochre'); p.brush([(*at(-13, 6.4), 1), (*at(0, 4.4), 1.4), (*at(13, 6.4), 1)], 'cream')
    for a, b, c in ((-17, 18, 'red'), (-8.4, 21, 'blue'), (0, 24.6, 'red'), (8.4, 21, 'blue'), (17, 18, 'red')): p.oval(*at(a, b), 3.7, 3.7, c, n=9)
    for a, b, c in ((-9, 2.3, 'red'), (-4.6, 1.6, 'blue'), (0, 1.3, 'red'), (4.6, 1.6, 'blue'), (9, 2.3, 'red')): p.oval(*at(a, b), 2.5, 2.5, c, n=8)
def seal(c, inner, mark):
    def draw(p):
        pts = [(X + (47 + 3.4 * math.sin(5 * t + 1) + 2 * math.sin(9 * t)) * math.cos(t), Y + (47 + 3.4 * math.sin(5 * t + 1) + 2 * math.sin(9 * t)) * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 28, False)]
        p.blob(pts, c); p.oval(X, Y, 37, 37, inner, n=26); p.oval(X, Y, 33, 33, c, n=26)
        p.brush([(X, Y - 23, 6.4), (X, Y, 6), (X, Y + 24, 6.4)], mark); p.brush([(X - 15, Y + 8, 6), (X, Y + 7.4, 6), (X + 15, Y + 8, 6)], mark)
    return draw
DRAWINGS = {'ring': twigs, 'crown': golden, 'seal-brown': seal('clay', 'brown', 'cream'), 'seal-gold': seal('ochre', 'gold', 'dark'), **{f'thorns{i}': (lambda p, i=i: thorns(p, i)) for i in range(PARTS)}}

def rays(style, turn=0):
    """Beams of light that fade to the outside. Pixel art has four pictures that follow each other."""
    n = 540 if style == 'story' else 120; y, x = (np.mgrid[0:n, 0:n] - (n - 1) / 2) / (n / 2); d, a = np.hypot(x, y), np.arctan2(y, x) + turn
    if style == 'story': beam = np.clip((np.sin(12 * a) + .1) * 6, 0, 1); k = np.clip(beam * np.clip(1 - d, 0, 1) * 235 + np.random.default_rng(1).uniform(-3, 3, d.shape) * (beam > 0), 0, 255); im = np.dstack([np.full_like(k, c) for c in (255, 217, 104)] + [k]); return Image.fromarray(im.astype(np.uint8))
    k = (np.sin(10 * a) > .15) & (np.clip(1.05 - d, 0, 1) * .75 > DOTS[:n, :n]); return Image.fromarray((np.dstack([k * 255, k * 217, k * 104, k * 150])).astype(np.uint8)).resize((480, 480), Image.NEAREST)

def flash():
    """A round light for pixel art, its edge fades in dots."""
    y, x = (np.mgrid[0:120, 0:120] - 59.5) / 60; k = np.clip((1 - np.hypot(x, y)) * 2.6, 0, 1) > DOTS[:120, :120]; return Image.fromarray(np.dstack([k * 255, k * 243, k * 184, k * 255]).astype(np.uint8)).resize((480, 480), Image.NEAREST)

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); size = 0
    for name, draw in DRAWINGS.items():
        p = Ink('#000000'); draw(p); a = p.flat(); a = a.crop((0, a.height - 1080, 1080, a.height)).resize((540, 540), Image.LANCZOS)
        d = Dot(); d.p.a[:] = -1; d.sky = d.p.a.copy(); draw(d); drawn = d.p.a >= 0; d.p.a[~drawn] = 0
        b = np.dstack([np.asarray(d.p.image()), np.kron(drawn, np.ones((ZOOM, ZOOM), np.uint8)) * 255]).astype(np.uint8); b[b[..., 3] == 0] = 0; b = Image.fromarray(b[(H - 120) * ZOOM:]).resize((480, 480), Image.NEAREST)
        for style, im in (('story', a), ('pixel', b)): f = f'{OUT}/{style}-{name}.webp'; im.save(f, lossless=True, method=6, quality=90); size += os.path.getsize(f)
    for f, im in [('pixel-flash', flash()), ('story-rays', rays('story'))] + [(f'pixel-rays{i}', rays('pixel', i * math.pi / 20)) for i in range(4)]: im.save(f'{OUT}/{f}.webp', lossless=True, method=6, quality=90); size += os.path.getsize(f'{OUT}/{f}.webp')
    print(len(DRAWINGS) * 2 + 6, 'files,', round(size / 1000), 'KB')
