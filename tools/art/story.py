"""Pictures like old block prints: flat inks, uneven strokes, rough edges, small gaps in the ink. Same measures as pixel.py: 120 wide, y goes up."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
from shapes import spline

U = 18; W, H = 120 * U, 240 * U               # drawn at double size, halved at the end
C = dict(cream='#f1e8d6', ink='#1f1c1a', red='#c8412b', blue='#27466b', deep='#16293f', green='#2f5a45', moss='#6c8a4e', ochre='#dd9a2b', gold='#f0c766',
         clay='#a5613a', brown='#6b4029', dark='#3a241c', sand='#d9bf94', stone='#9a968c', slate='#565a5f', sky='#7fa3b8', wine='#4b1d20', leaf='#1e3a30')
def rgb(c): c = C.get(c, c); return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))

def noise(cells, seed):
    """Soft random hills between 0 and 1, `cells` across the width."""
    r = np.random.default_rng(seed); out = np.zeros((H, W), np.float32); total = 0
    for k in range(3):
        n = cells * 2 ** k; im = Image.fromarray(r.random((n * 2 + 1, n + 1)).astype(np.float32))
        out += np.asarray(im.resize((W, H), Image.BICUBIC)) / 2 ** k; total += 1 / 2 ** k
    return out / total
BEND_X, BEND_Y, GAPS = noise(34, 1), noise(34, 2), noise(150, 3)
ROWS, COLS = np.mgrid[0:H, 0:W]

class Print:
    BEND, HOLES = .7, .775          # how far edges wander, how much ink holds
    def __init__(self, sky, dim=1.0):
        self.sky, self.dim, self.r = sky, dim, random.Random(4)
        self.im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); self.d = ImageDraw.Draw(self.im)
    def xy(self, pts): return [(x * U, H - y * U) for x, y in pts]
    def colour(self, c, plain=False): k = 1 if plain else self.dim; return tuple(int(v * k) for v in rgb(c)) + (255,)
    def cut(self, pts, c, plain=False): self.d.polygon(self.xy(pts), fill=self.colour(c, plain))
    def blob(self, pts, c, plain=False): self.cut(spline(pts, closed=True), c, plain)
    def oval(self, x, y, rx, ry, c, plain=False, n=9):
        self.blob([(x + rx * self.r.uniform(.93, 1.06) * math.cos(a * 2 * math.pi / n), y + ry * self.r.uniform(.93, 1.06) * math.sin(a * 2 * math.pi / n)) for a in range(n)], c, plain)
    def brush(self, pts, c, plain=False):
        """A stroke with changing width: points are (x, y, width)."""
        s = spline(pts); L, R = [], []
        for i, (x, y, w) in enumerate(s):
            x0, y0, _ = s[max(0, i - 1)]; x1, y1, _ = s[min(len(s) - 1, i + 1)]; l = math.hypot(x1 - x0, y1 - y0) or 1
            nx, ny = -(y1 - y0) / l * max(w, .15) / 2, (x1 - x0) / l * max(w, .15) / 2; a, b = self.r.uniform(.93, 1.07), self.r.uniform(.93, 1.07)
            L.append((x + nx * a, y + ny * a)); R.append((x - nx * b, y - ny * b))
        self.cut(L + R[::-1], c, plain)
    def land(self, tops, c, plain=False): self.cut(spline([(-8, tops[0][1])] + tops + [(128, tops[-1][1])]) + [(128, -4), (-8, -4)], c, plain)
    def wave(self, y, amp, long, ph, c, crest=None):
        top = [(x, y + amp * math.sin(x / long + ph) + self.r.uniform(-.4, .4)) for x in range(-8, 130, 5)]
        self.cut(spline(top) + [(130, -4), (-8, -4)], c)
        if crest: self.brush([(x, v - 1, 1.1 + .7 * math.sin(x / long + ph)) for x, v in top], crest)
    def ripples(self, c, n, low, high, seed=1):
        r = random.Random(seed)
        for i in range(n):
            x, y = (i * 37 + r.uniform(-6, 6)) % 122 - 4, low + (high - low) * (i + r.random()) / n
            l = r.uniform(7, 13); self.brush([(x, y, .3), (x + l * .3, y + 1.4, 1.1), (x + l * .7, y - .1, 1.2), (x + l, y + 1.2, .3)], c)
    def stars(self, seed, n, low=76, high=236, c='sand'):
        r = random.Random(seed)
        for i in range(n):
            s, x, y = r.uniform(.3, .62), r.uniform(3, 117), r.uniform(low, high); words = 74 < y < 205 and 7 < x < 113     # calm behind the words
            if not words: self.oval(x, y, s, s, c, True, 6)
            elif i % 6 == 0: self.oval(x, y, .3, .3, 'slate', True, 6)
    def man(self, x, y, robe, s=1.0, arms='down', face='clay', cloth='cream', staff=False):
        T = lambda pts: [(x + a * s, y + b * s, *(k * s for k in w)) for a, b, *w in pts]
        if staff: self.brush(T([(9, 0, .9), (9, 14, 1), (8.6, 27, .9)] + ([(10, 30, .9), (12.4, 29.4, .8), (12.4, 27, .4)] if staff == 'crook' else [])), 'dark')
        self.blob(T([(-3.4, 18), (0, 19.6), (3.4, 18), (4.4, 10), (6, 0), (0, -.8), (-6, 0), (-4.4, 10)]), robe)
        if arms == 'up':
            for q in (-1, 1): self.brush(T([(q * 2.6, 16.6, 3.2), (q * 6.4, 19, 2.8), (q * 7.4, 26, 1.9)]), robe); self.oval(x + q * 7.5 * s, y + 27.4 * s, 1.1 * s, 1.3 * s, face)
        else:
            self.brush(T([(2.6, 16.6, 3), (5.6, 12, 2.7), (8.6, 12.4, 1.8)]), robe); self.oval(x + 9 * s, y + 12.6 * s, 1.1 * s, 1.1 * s, face)
        self.blob(T([(-3.2, 17.6), (-3.4, 23), (0, 26.4), (3.4, 23), (3.2, 17.6), (0, 19)]), cloth); self.oval(x + .5 * s, y + 21.8 * s, 1.9 * s, 2.3 * s, face)
        self.blob(T([(-1.2, 21), (.5, 20.4), (2.3, 21), (1.6, 17.6), (.4, 16.8), (-.6, 18)]), 'dark'); self.brush(T([(-3.2, 23.6, .6), (0, 24.6, .7), (3.2, 23.6, .6)]), 'red' if robe != 'red' else 'ochre')
        self.brush(T([(-4, 10.4, .9), (0, 9.6, 1), (4, 10.4, .9)]), 'ochre' if robe != 'ochre' else 'red')
        self.brush(T([(-1.4, 8, .2), (-1.8, 4, .6), (-2.2, .8, .2)]), 'ink'); self.brush(T([(1.6, 8, .2), (2, 4, .6), (2.6, .8, .2)]), 'ink')
    def sheep(self, x, y, s, flip=1, seed=1):
        r = random.Random(seed); T = lambda a, b: (x + flip * a * s, y + b * s)
        for lx in (-6.4, -3.4, 3.6, 6.6): k = r.uniform(-.6, .6); self.cut([T(lx - .9, 5), T(lx + 1, 5), T(lx + .7 + k, -4.6), T(lx - .8 + k, -4.4)], 'ink')
        self.blob([T((11.4 + (.6 if i % 2 else -.6)) * math.cos(i * math.pi / 9), 8 + (7.4 + (.5 if i % 2 else -.5)) * math.sin(i * math.pi / 9)) for i in range(18)], 'cream')
        self.blob([T(9, 13), T(13, 14.4), T(16.4, 11), T(17.4, 7), T(15, 5), T(12, 7), T(9.6, 9.6)], 'ink'); self.blob([T(9.8, 12.8), T(7, 12.2), T(6.2, 10.2), T(8.6, 10.2)], 'ink'); self.oval(*T(13.6, 10.8), .45, .45, 'cream', n=6)
        for a, b in ((-5, 9), (0, 11), (3, 6), (-3, 5)): self.brush([(*T(a - 1.4, b), .2), (*T(a, b - .9), .6), (*T(a + 1.4, b), .2)], 'sand')
    def flat(self):
        """The picture without sky and without gaps in the ink, the app lays both over it. Colours at the edges stay clean."""
        a = self.bent().astype(np.uint16); k = a[..., 3:] // 255; s = lambda q: q[::2, ::2] + q[1::2, ::2] + q[::2, 1::2] + q[1::2, 1::2]
        n = s(k); c = s(a[..., :3] * k) // np.maximum(n, 1); return Image.fromarray(np.concatenate([c, np.minimum(n * 64, 255)], 2).astype(np.uint8))
    def bent(self):
        a = np.asarray(self.im); reach = U * self.BEND
        y = np.clip(ROWS + ((BEND_Y - .5) * 2 * reach).astype(int), 0, H - 1); x = np.clip(COLS + ((BEND_X - .5) * 2 * reach).astype(int), 0, W - 1)
        return a[y, x]
    def finish(self):
        a = self.bent(); ink = (a[..., 3] > 0) & (GAPS < self.HOLES)
        out = np.where(ink[..., None], a[..., :3], np.array(rgb(self.sky), np.uint8)).astype(np.uint8)
        return Image.fromarray(out).resize((W // 2, H // 2), Image.BOX)

def ark(p, dark):
    for i, c in enumerate(('red', 'ochre', 'gold', 'moss', 'sky')): p.brush([(50 + (47 - 3.4 * i) * math.cos(a * math.pi / 10), 24 + (47 - 3.4 * i) * math.sin(a * math.pi / 10), 3.5) for a in range(11)], c)
    for x, h in ((80, 62), (88, 57)):
        p.brush([(x - 2, 38, 3.6), (x, 50, 2.8), (x + .6, h, 2.6)], 'ochre'); p.blob([(x - 1, h + 1.8), (x + 2, h + 2.4), (x + 6.4, h - .6), (x + 5.6, h - 2.4), (x + 1, h - 2)], 'ochre')
        p.brush([(x + .4, h + 1, .6), (x + .2, h + 4.4, .8)], 'dark'); p.oval(x + 2.4, h + .6, .5, .5, 'ink', n=6)
        for k in range(4): p.oval(x - 1.4 + k % 2 * 1.4, 42 + k * (h - 46) / 3.4, .8, 1, 'brown', n=6)
    p.cut([(32, 38), (72, 37), (70, 54), (34, 55)], 'clay'); p.cut([(25, 53), (51, 66), (79, 52.6)], 'red'); p.brush([(33, 56.4, .4), (52, 57.6, .9), (70, 55.6, .4)], 'cream')
    for x in (38, 48, 58): p.cut([(x, 44), (x + 5, 44), (x + 4.8, 51), (x + .2, 51)], 'ink'); p.cut([(x + 1, 45), (x + 2.2, 45), (x + 2.2, 50), (x + 1, 50)], 'gold')
    p.blob([(5, 46), (12, 28), (28, 16), (74, 16), (91, 28), (99, 48), (84, 41), (52, 38), (22, 41)], 'brown')
    for y in (35, 30, 25): p.brush([(13 + (35 - y) * .3, y + 2, .3), (50, y - .6, .9), (90 - (35 - y) * .2, y + 2.4, .3)], 'dark' if y % 2 else 'sand')
    p.wave(25, 2, 8, .5, 'blue', 'cream'); p.wave(13, 2, 7, 3, 'deep', 'sky'); p.ripples('sky', 7, 14, 21, 2); p.ripples('blue', 6, 1, 9, 5)
    p.blob([(8, 63), (13, 64), (17, 62), (20, 64), (23, 63), (21, 60), (16, 57), (9, 59), (3, 56)], 'cream'); p.blob([(12, 63), (8, 72), (13, 71), (18, 62)], 'cream'); p.cut([(22.6, 63.4), (25.6, 62), (22.6, 61.8)], 'ochre'); p.brush([(25, 62, .4), (28, 60, .7), (30, 61, .3)], 'green')
    p.oval(20.6, 62.6, .4, .4, 'ink', n=6)

def bush(p, dark):
    p.land([(0, 40), (16, 55), (30, 46), (50, 66), (70, 54), (88, 62), (104, 44), (120, 50)], '#3a1616'); p.land([(0, 22), (40, 25), (80, 21), (120, 25)], 'dark')
    for k, c in ((1, 'red'), (.78, 'ochre'), (.54, 'gold')):
        p.cut(spline([(48 + (x - 48) * k, 19 + (y - 19) * k) for x, y in ((26, 19), (18, 32), (24, 46), (27, 38), (31, 58), (37, 48), (45, 73), (51, 54), (60, 66), (62, 48), (72, 56), (73, 42), (80, 44), (76, 28), (68, 19))], 7, True), c)
    for s in ([(48, 14, 4), (47, 27, 3), (42, 38, 2), (43, 52, .8)], [(48, 23, 2.4), (36, 32, 1.8), (32, 43, .7)], [(48, 26, 2.4), (59, 34, 1.8), (60, 47, .7)], [(42, 38, 1.6), (35, 44, 1), (34, 49, .4)], [(59, 34, 1.6), (67, 38, .6)], [(47, 30, 1.8), (52, 41, 1.2), (51, 51, .5)]): p.brush(s, 'ink')
    r = random.Random(3)
    for _ in range(24):
        a, d = r.uniform(.25, 2.9), r.uniform(13, 27); x, y = 48 + d * math.cos(a), 25 + d * math.sin(a); t = r.uniform(0, 3.1); p.blob([(x - 1.7 * math.cos(t), y - 1.7 * math.sin(t)), (x - .7 * math.sin(t), y + .7 * math.cos(t)), (x + 1.7 * math.cos(t), y + 1.7 * math.sin(t)), (x + .7 * math.sin(t), y - .7 * math.cos(t))], 'green')
    for x, y in ((30, 68), (58, 72), (38, 74), (70, 63)): p.oval(x, y, .6, .9, 'ochre', n=6)
    for x in (10, 17): p.oval(x, 9, 2.4, 4.6, 'sand'); p.brush([(x - 2, 10.6, .6), (x, 12, .8), (x + 2, 10.6, .6)], 'red')
    p.man(86, 10, 'blue', 1, staff=True)

def sea(p, dark):
    p.cut([(-5, -4), (125, -4), (125, 32), (-5, 32)], 'sand'); p.cut([(46, 30), (52, 48), (64, 48), (70, 30)], 'gold')
    for i in range(6): p.brush([(40 + i * 7, 2 + i % 3 * 5, .3), (45 + i * 7, 3 + i % 3 * 5, .8), (50 + i * 7, 2 + i % 3 * 5, .3)], 'clay')
    for side in (0, 1):
        X = (lambda x: x) if not side else (lambda x: 116 - x)
        p.cut([(X(a), b) for a, b in spline([(-12, -4), (30, -4), (38, 16), (44, 36), (47, 52), (42, 63), (32, 68), (16, 66), (4, 69), (-12, 67)])], 'blue')
        p.cut([(X(a), b) for a, b in spline([(22, -4), (30, -4), (38, 16), (44, 36), (47, 52), (43, 61), (40, 48), (34, 26)])], 'sky')
        for j in range(5): p.brush([(X(20 - j * 7), 0, .4), (X(29 - j * 7), 24, 1.2), (X(34 - j * 7), 44, 1.4), (X(32 - j * 7), 60, .3)], ('sky', 'deep')[j % 2])
        p.brush([(X(47), 50, .8), (X(46), 58, 2.6), (X(41), 65, 3.6), (X(32), 68, 3), (X(23), 66, 2.6), (X(14), 67, 3), (X(4), 69, 2.6), (X(-8), 67, 2)], 'cream')
        for a, b in ((49, 47), (50, 52), (48, 57), (44, 64)): p.oval(X(a), b, .9, .9, 'cream', n=7)
    p.blob([(10, 40), (15, 43), (20, 40), (24, 43), (24, 36), (20, 39), (15, 36)], 'ochre'); p.oval(13.4, 40.6, .5, .5, 'ink', n=6)
    for x, y, c in ((53, 35, 'red'), (57, 37, 'blue'), (61, 34, 'green'), (55, 31, 'brown')): p.blob([(x - 1.3, y), (x - .8, y + 5), (x + .8, y + 5), (x + 1.4, y)], c); p.oval(x, y + 6, .9, 1, 'dark', n=6)
    p.man(57, 4, 'red', .92, 'up'); p.brush([(66, 2, .9), (65, 20, 1), (63.6, 38, .8)], 'dark')

def tent(p, dark):
    p.stars(21, 150, 44, 238); p.land([(0, 34), (30, 40), (64, 33), (92, 41), (120, 35)], 'deep'); p.land([(0, 24), (34, 28), (74, 22), (120, 28)], 'brown')
    for x, y in ((8, 8), (30, 5), (58, 7), (84, 4), (100, 12)): p.brush([(x, y, .3), (x + 7, y + 1.4, 1), (x + 15, y, .3)], 'clay')
    out = spline([(6, 15), (13, 37), (28, 53), (36, 49), (44, 55), (62, 40), (72, 14)], 9); p.cut(out, 'sand')
    for a in (((28, 53, 2), (20, 36, 4), (17, 15, 5)), ((44, 55, 2), (54, 36, 4), (60, 14, 5)), ((36, 49, .6), (30, 34, 2.4), (28, 15, 3)), ((36, 49, .6), (44, 34, 2.4), (49, 15, 3))): p.brush(list(a), 'red' if a[0][2] == 2 else 'brown')
    p.cut([(29, 14), (37, 41), (48, 14)], 'ink'); p.cut([(32, 14), (37, 34), (44, 14)], 'ochre'); p.cut([(35, 14), (37.4, 26), (41, 14)], 'gold')
    for x, y in ((28, 53), (44, 55)): p.brush([(x, y - 1, 1), (x + .4, y + 5, .7)], 'sand')
    p.brush([(11, 34, .5), (2, 13, .6)], 'cream'); p.brush([(66, 34, .5), (77, 12, .6)], 'cream')
    p.man(87, 9, 'red', 1.02, 'up')

def flock(p, dark):
    p.land([(0, 48), (26, 54), (60, 45), (96, 52), (120, 46)], 'moss')
    for x, y, s in ((8, 52, 1), (16, 55, 1.2), (24, 54, .9)): p.blob([(x - 2.6 * s, y), (x - 2 * s, y + 9 * s), (x, y + 16 * s), (x + 2 * s, y + 9 * s), (x + 2.6 * s, y)], 'leaf')
    p.land([(0, 36), (36, 32), (76, 40), (120, 34)], 'green')
    for i in range(16): x, y = (i * 41) % 112, 15 + (i * 29) % 19; p.brush([(x, y, .3), (x + .8, y + 3, .7)], 'moss'); p.brush([(x + 1.8, y, .3), (x + 3.4, y + 2.4, .6)], 'moss')
    p.cut(spline([(-5, 6), (20, 8), (48, 7), (78, 15), (125, 21)]) + [(125, -4), (-5, -4)], 'blue'); p.brush([(-5, 6, 1), (20, 8, 1.2), (48, 7, .8), (78, 15, 1.4), (125, 21, 1)], 'cream')
    for x, y in ((8, 2), (34, 3), (62, 5), (82, 9), (100, 12)): p.brush([(x, y, .3), (x + 5, y + 1.2, 1), (x + 11, y, .3)], 'sky')
    p.sheep(17, 28, 1, 1, 4); p.sheep(80, 36, .9, -1, 8); p.man(48, 29, 'clay', 1.15, staff='crook'); p.sheep(58, 15.6, 1.12, 1, 15)

def whale(p, dark):
    for x, y, s in ((91, 74, 1.6), (95, 84, 1), (92, 96, 1.8), (97, 118, 1.1), (93, 146, 1.4)): p.brush([(x + s * math.cos(a), y + s * math.sin(a), .5) for a in np.linspace(0, 6.3, 9)], 'sky')
    p.blob([(5, 40), (9, 57), (26, 69), (50, 69), (72, 59), (86, 43), (95, 45), (104, 61), (111, 56), (106, 41), (93, 30), (74, 21), (48, 14), (22, 16), (8, 27)], 'blue')
    p.blob([(8, 33), (30, 33), (58, 29), (78, 25), (66, 18), (46, 14.6), (24, 17), (11, 25)], 'cream')
    for i in range(8): p.brush([(13 + i * 7.6, 32, .3), (16 + i * 7.6, 25, .9), (22 + i * 7.4, 17 + i * .3, .3)], 'blue')
    p.brush([(6, 36, .4), (18, 35, 1), (28, 38, 1), (31, 41, .3)], 'ink'); p.oval(21, 47, 2.6, 2.6, 'cream'); p.oval(21.4, 46.8, 1.3, 1.4, 'ink', n=7); p.brush([(16, 51, .3), (21, 52, 1), (26, 49.6, .3)], 'ink')
    for i in range(5): p.brush([(34 + i * 9, 64.6 - i * i * .55, .2), (38 + i * 9, 64 - i * i * .75, .9), (42 + i * 9, 61.6 - i * i * .85, .2)], 'sky')
    p.oval(55, 46, 13.6, 12.6, 'ink'); p.oval(55, 46, 12.2, 11.2, 'red')
    p.blob([(49, 38), (48, 45), (50, 50), (55, 50), (57, 45), (63, 41), (64, 37.6)], 'cream'); p.oval(54, 53, 2.6, 3, 'clay'); p.blob([(51, 52), (51, 56), (54, 57.4), (57, 55.6), (54, 55)], 'dark'); p.blob([(54, 51.6), (57, 52), (56.6, 48.6), (54.6, 49)], 'dark')
    p.brush([(52, 48, 2.6), (57, 45.6, 2.2), (61, 49.6, 1.4)], 'cream'); p.brush([(61, 49.4, 1.3), (62, 52, 1)], 'clay')
    p.blob([(38, 27), (50, 27), (60, 8), (48, 10)], 'deep'); p.brush([(44, 24, .3), (50, 17, .8), (55, 10.6, .2)], 'sky')
    for x, h, c in ((5, 22, 'green'), (13, 15, 'moss'), (74, 13, 'green'), (84, 19, 'moss'), (96, 15, 'green'), (113, 25, 'moss')): p.brush([(x, 0, 2), (x + 2, h * .3, 2.6), (x - 1.4, h * .65, 2.2), (x + 1, h, .3)], c)
    p.land([(0, 6), (30, 4), (64, 7), (96, 4), (120, 6)], 'leaf')

def boat(p, dark):
    for i, (x, y) in enumerate(((10, 70), (34, 75), (58, 69), (88, 74), (108, 67))): p.brush([(x - 13, y - 1, .6), (x - 5, y + 2, 4), (x + 5, y + 1, 4.4), (x + 14, y - 1, .6)], 'slate')
    for i in range(20): x, y = (i * 47) % 118, 46 + (i * 31) % 22; p.brush([(x, y, .2), (x - 1.6, y - 4, .6), (x - 3, y - 8, .2)], 'sky')
    p.cut([(105, 71), (97, 58), (102, 58.6), (96, 45), (108, 62), (103, 61.4), (108, 71)], 'gold'); p.wave(38, 6, 11, 2.6, 'blue', 'sky')
    p.brush([(47, 26, 2), (44, 50, 1.8), (41, 73, 1.2)], 'dark'); p.cut(spline([(47, 39), (35, 46), (29, 66), (46, 63), (63, 68), (60, 50)], 9, True), 'red')
    for q in (((36, 47, .3), (48, 46, 1), (59, 50, .3)), ((33, 56, .3), (47, 54, 1), (61, 59, .3))): p.brush(list(q), 'cream')
    p.man(73, 29, 'cream', 1, 'up', cloth='sand')
    for x, y, c in ((21, 32, 'moss'), (30, 29, 'ochre'), (57, 27, 'sky')): p.oval(x, y + 3, 3.6, 5, c); p.oval(x + .6, y + 9, 1.9, 2.2, 'clay'); p.blob([(x - 1.6, y + 9), (x - 1.4, y + 12), (x + 1.4, y + 12.4), (x + 2.8, y + 10.6), (x, y + 10.6)], 'dark')
    p.blob([(9, 42), (19, 24), (40, 15), (70, 17), (88, 28), (97, 48), (80, 36), (50, 30), (27, 33)], 'brown'); p.brush([(15, 35, .4), (32, 26, 1.1), (60, 25, 1.1), (90, 38, .4)], 'sand'); p.brush([(20, 28, .3), (40, 20, 1), (66, 20.6, 1), (86, 31, .3)], 'dark')
    p.wave(18, 4.6, 9, 1, 'deep', 'cream'); p.wave(7, 2.6, 8, 4, 'blue', 'sky'); p.ripples('sky', 5, 9, 14, 7)

def star(p, dark):
    p.stars(12, 60, 60, 238); p.land([(0, 30), (30, 33), (90, 30), (120, 33)], 'deep')
    for x, w, h, c in ((0, 13, 39, 'slate'), (11, 12, 47, 'sky'), (22, 13, 40, 'slate'), (80, 14, 42, 'sky'), (93, 12, 50, 'slate'), (104, 18, 43, 'sky')):
        p.cut([(x, 22), (x + w, 22), (x + w - .4, h), (x + .3, h + .6)], c)
        for a, b in ((3, 8), (8, 14)): p.cut([(x + a, h - b), (x + a + 2, h - b), (x + a + 2, h - b + 3.6), (x + a, h - b + 3.6)], 'gold')
    p.oval(17, 47, 5.8, 4.4, 'sky'); p.land([(0, 23), (40, 26), (84, 22), (120, 26)], 'dark')
    p.cut([(36, 12), (78, 12), (77, 38), (37, 38)], 'brown'); p.cut([(41, 12), (73, 12), (72, 36), (42, 36)], 'ochre'); p.cut([(47, 12), (67, 12), (62, 33), (52, 33)], 'gold'); p.cut([(31, 36), (57, 51), (83, 36)], 'red'); p.brush([(38, 39, .4), (57, 48.6, 1), (76, 39, .4)], 'cream')
    for x, c, q in ((47, 'blue', 1), (67, 'red', -1)):
        p.blob([(x - 4.6, 12), (x - 3.6, 20), (x, 24), (x + 3.6, 20), (x + 4.6, 12)], c); p.oval(x + q * 1.2, 25, 2.5, 3, 'sky' if q == 1 else 'cream'); p.oval(x + q * 1.8, 24.6, 1.6, 2, 'clay'); p.brush([(x, 18, 1.8), (x + q * 5, 17, 1.4)], c)
    p.cut([(51, 18.6), (63.4, 18.6), (61, 12), (53.4, 12)], 'brown'); p.brush([(50.6, 19, 1), (57, 20.4, 1.8), (64, 19, 1)], 'cream'); p.oval(54.6, 21.2, 1.7, 1.5, 'clay'); p.oval(59, 20.6, 3.2, 1.5, 'cream')
    p.cut([(55.6, 58), (58.4, 58), (57, 40)], 'gold', True)
    for i in range(8): a = i * math.pi / 4; l = 14 if i % 2 == 0 else 7; p.cut([(57 + l * math.cos(a), 62 + min(l, 11 if i == 2 else l) * math.sin(a)), (57 + 2 * math.cos(a + 1.57), 62 + 2 * math.sin(a + 1.57)), (57 - 2 * math.cos(a + 1.57), 62 - 2 * math.sin(a + 1.57))], 'gold', True)
    p.oval(57, 62, 3.6, 3.6, 'cream', True)
    p.sheep(15, 9, .84, 1, 4); p.sheep(91, 8, .8, -1, 9)

def wheat(p, dark):
    p.land([(0, 46), (36, 52), (80, 46), (120, 51)], 'ochre'); p.blob([(84, 58), (87, 67), (94, 70), (101, 66), (103, 58), (94, 54)], 'green'); p.brush([(94, 48, 1.8), (94, 58, 1.4)], 'dark')
    p.land([(0, 36), (50, 40), (120, 35)], 'clay')
    for i in range(12): p.brush([(i * 11 - 4, 24 + i * 5 % 10, .3), (i * 11 + 1, 25 + i * 5 % 10, 1), (i * 11 + 7, 24 + i * 5 % 10, .3)], 'brown')
    p.man(76, 25, 'green', 1.05)
    for x, y in ((15, 14), (50, 9)):
        for i in range(-6, 7):
            top = y + 41 - abs(i) * 1.1 + i * 7 % 4; ex = x + i * 2; p.brush([(x + i * 1.2, y, .9), (x + i * .4, y + 15, .9), (ex * .5 + x * .5 + i * .2, y + 25, .9), (ex, top - 6, .7)], ('gold', 'sand', 'gold')[i % 3])
            for j in range(4): p.oval(ex + (-.8 if j % 2 else .8), top - 7 + j * 2.1, 1, 1.5, ('gold', 'cream')[i % 2], n=6)
            p.brush([(ex, top, .5), (ex + i * .1, top + 4, .2)], 'gold')
        p.brush([(x - 5.6, y + 14, 2), (x, y + 12.8, 3), (x + 5.6, y + 14, 2)], 'red')
    for i in range(27):
        x = i * 4.7 - 1 + i * 7 % 3; h = 11 + i * 13 % 9; p.brush([(x, -2, .9), (x + .6, h * .6, .8), (x + 1.4, h, .5)], 'brown')
        for j in range(3): p.oval(x + 1.2 + (-.8 if j % 2 else .8), h - 2 + j * 2, .9, 1.4, 'gold', n=6)
    for x, y in ((32, 64), (66, 70), (74, 65)): p.brush([(x - 3.4, y + 1, .2), (x - 1.6, y + 1.8, .8), (x, y, .5), (x + 1.6, y + 1.8, .8), (x + 3.4, y + 1, .2)], 'cream' if dark else 'ink')

def tomb(p, dark):
    p.land([(0, 38), (60, 42), (92, 36), (120, 40)], 'moss')
    for x in (101, 109, 116): p.blob([(x - 3, 37), (x - 2.4, 51), (x, 64), (x + 2.4, 51), (x + 3, 37)], 'leaf')
    p.blob([(-8, 6), (-7, 50), (8, 63), (28, 70), (50, 67), (70, 59), (85, 43), (95, 22), (97, 6)], 'stone')
    for x, y, l in ((6, 54, 9), (54, 60, 10), (70, 50, 8), (3, 40, 8), (80, 34, 7), (52, 50, 7), (22, 62, 8)): p.brush([(x, y, .3), (x + l * .5, y - .6, 1), (x + l, y - 3, .3)], 'slate')
    for x, y in ((12, 65), (32, 69.6), (54, 66)): p.blob([(x - 6, y - 1), (x - 2, y + 2), (x + 4, y + 1.4), (x + 7, y - 2)], 'green')
    p.cut([(17, 12)] + spline([(18, 32), (23, 45), (33, 50), (43, 45), (48, 32)], 8) + [(49, 12)], 'ink'); p.cut([(21, 12)] + spline([(22, 32), (26, 42), (33, 46), (40, 42), (44, 32)], 8) + [(45, 12)], 'gold')
    p.cut([(25, 17), (45, 17), (45, 21.6), (25, 21.6)], 'stone'); p.brush([(26, 22, 1.6), (34, 23, 2.8), (43, 22, 1.8)], 'cream'); p.blob([(39, 22), (43, 22), (42.6, 13), (39.6, 14)], 'cream')
    p.oval(68, 27, 16, 16, 'slate', n=11); p.oval(67.4, 27.4, 13.6, 13.6, 'stone', n=11)
    for a, b, l in ((60, 33, 9), (64, 22, 10), (70, 32, 6), (58, 25, 5)): p.brush([(a, b, .3), (a + l * .5, b + 1, 1), (a + l, b, .3)], 'slate')
    p.land([(0, 14), (50, 12), (120, 16)], 'green'); p.cut([(21, 13), (46, 13), (56, -3), (6, -3)], 'gold')
    for x, h in ((7, 20), (13, 15), (84, 17), (92, 22), (70, 11)):
        p.brush([(x, 1, .9), (x + .4, h, .7)], 'leaf'); p.brush([(x, 4, .4), (x - 2.4, 8, 1.4), (x - 3.6, 12, .2)], 'leaf'); p.brush([(x, 4, .4), (x + 2.6, 9, 1.4), (x + 3.6, 13, .2)], 'leaf')
        for a in (-.8, 0, .8): p.brush([(x + .4, h, .5), (x + .4 + 2 * math.sin(a), h + 2.4, 1.8), (x + .4 + 4.4 * math.sin(a), h + 4.6 * math.cos(a), .3)], 'cream')
        p.oval(x + .4, h + 2.4, .6, .8, 'ochre', n=6)

def cross(p, dark):
    p.land([(0, 26), (24, 22), (60, 30), (96, 22), (120, 28)], '#2f1730'); p.land([(0, 12), (26, 21), (54, 34), (82, 21), (120, 11)], 'ink')
    for x, y, l in ((12, 8, 12), (40, 20, 11), (62, 14, 13), (28, 4, 12), (76, 6, 14), (52, 26, 7)): p.brush([(x, y, .3), (x + l * .5, y + 1.3, .9), (x + l, y, .3)], 'brown')
    for x, y in ((24, 17), (85, 17)): p.brush([(x, y, 2.6), (x + .4, y + 17, 2.4), (x, y + 32, 2.4)], 'dark'); p.brush([(x - 9, y + 23, 2.2), (x, y + 22.4, 2.5), (x + 9, y + 23.2, 2.2)], 'dark')
    p.brush([(54.4, 30, 4.2), (54, 50, 3.8), (54.6, 72, 4)], 'cream'); p.brush([(39, 58.4, 3.6), (54, 57.4, 3.9), (69.6, 58.6, 3.5)], 'cream')
    p.brush([(55.4, 32, .2), (55, 50, .6), (55.4, 69, .2)], 'sand')
    for x, y, c in ((42, 26.6, 'blue'), (67, 25.6, 'red'), (74, 22.6, 'green')): p.blob([(x - 3, y), (x - 2.4, y + 6), (x, y + 9), (x + 2.4, y + 6), (x + 3.2, y)], c); p.oval(x, y + 10, 1.7, 2, 'sand', n=7)

def lamp(p, dark):
    r = random.Random(5)
    for ring, n in ((14, 13), (20, 17), (26, 21)):
        for i in range(n):
            a = i * 2 * math.pi / n + ring; x, y = 52 + ring * math.cos(a), 53 + ring * math.sin(a)
            if y < 77: p.brush([(x, y, .3), (x + 1.8 * math.cos(a), y + 1.8 * math.sin(a), 1), (x + 3.6 * math.cos(a), y + 3.6 * math.sin(a), .3)], ('ochre', 'red', 'brown')[(14, 20, 26).index(ring)])
    p.cut([(-5, -4), (125, -4), (125, 25), (-5, 26)], 'brown')
    for y in (20, 12, 4): p.brush([(-4, y, .5), (40, y + .8, 1), (80, y - .4, .8), (124, y + .4, .5)], 'dark')
    p.cut([(17, 23), (41, 23), (36, 29), (22, 29)], 'red'); p.blob([(8, 35), (15, 28), (30, 26), (43, 30), (56, 37), (54, 41), (44, 39.6), (32, 43), (16, 42)], 'red')
    p.brush([(14, 40, 2.4), (6, 41, 2.4), (4, 35, 2.4), (11, 32, 2.2)], 'red'); p.brush([(17, 35, .4), (30, 33, 1.2), (45, 36, .4)], 'cream'); p.oval(27, 42, 5, 1.4, 'ink')
    for i in range(6): p.oval(17 + i * 4, 37.6 - abs(i - 2.5) * .3, .6, .6, 'cream', n=6)
    for k, c in ((1, 'ochre'), (.66, 'gold'), (.36, 'cream')): p.blob([(52 - 4.4 * k, 41), (52 - 6 * k, 41 + 9 * k), (52 - 1.6 * k, 41 + 18 * k), (52 + .6 * k, 41 + 30 * k), (52 + 4.4 * k, 41 + 16 * k), (52 + 6 * k, 41 + 8 * k), (52 + 4 * k, 41)], c)
    p.cut([(41, 3), (90, 5), (96, 23), (51, 22)], 'cream')
    for i, y in enumerate((18.6, 15, 11.4, 7.8)):
        x = 54 - i * 1.9
        while x < 87 - i * 1.4: n = r.uniform(3, 8); n = min(n, 89.6 - i * 1.4 - x); p.brush([(x, y, .5), (x + n * .5, y + .3, .9), (x + n, y, .5)], 'red' if i == 0 and x < 58 else 'ink'); x += n + 1.8
    for a, b in (((41, 1), (51, 24)), ((89, 3), (97, 26))): p.brush([(*a, 5), ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, 4.6), (*b, 5)], 'sand'); p.oval(*a, 1.6, 1.6, 'red', n=7); p.oval(*b, 1.6, 1.6, 'red', n=7)

SKY = dict(ark=('#cfdcd6', '#1d3440'), bush=(None, '#6a2622'), sea=(None, '#17404a'), tent=(None, '#17223f'), flock=('#ecdfc0', '#22352d'), whale=(None, '#12363f'), boat=(None, '#2c3a45'),
           star=(None, '#1b2747'), wheat=('#f3dfb4', '#3a291c'), tomb=('#f3d2c1', '#2c2742'), cross=(None, '#43264a'), lamp=(None, '#2b1d18'))
PICTURES = dict(ark=ark, bush=bush, sea=sea, tent=tent, flock=flock, whale=whale, boat=boat, star=star, wheat=wheat, tomb=tomb, cross=cross, lamp=lamp)
DAY = {n: s[0] is not None for n, s in SKY.items()}
def paint(name, night, black):
    dark = night or black or not DAY[name]; p = Print('#000000' if black else SKY[name][dark], .8 if dark and DAY[name] else .92 if black else 1)
    if dark and DAY[name]: p.stars(7, 34)
    PICTURES[name](p, dark); return p
def grain():
    """The gaps in the ink, the same for all pictures. The app gives them the colour of the sky."""
    a = Image.fromarray(((GAPS >= Print.HOLES) * 255).astype(np.uint8)).resize((W // 2, H // 2), Image.BOX); white = Image.new('L', a.size, 255); return Image.merge('RGBA', [white] * 3 + [a])
