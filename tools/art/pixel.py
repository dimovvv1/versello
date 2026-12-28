"""Pixel art: 120 x 240 large pixels, 32 colours for all pictures together. x goes right, y goes up from the lower edge."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
from shapes import spline

W, H, ZOOM = 120, 240, 9
P = dict(k='#000000', n0='#11142b', n1='#1c2350', n2='#2c3a78', b1='#2f5fa8', b2='#4f93cf', b3='#9cd0e8',
         t0='#0d2f3a', t1='#17525a', t2='#2f8580', t3='#79c2a5', g0='#1c3a2a', g1='#2f6137', g2='#5a9440', g3='#a4c95a',
         r0='#3a1420', r1='#6e1f2b', r2='#b5382f', r3='#e86f3d', y1='#f2a83b', y2='#ffd968', y3='#fff3b8',
         e0='#2a1a1c', e1='#4f3024', e2='#87532f', e3='#bd8147', e4='#e3b77a', e5='#f5dfb0', s0='#39364a', s1='#6b6880', s2='#a9a9b8', w='#fffdf2')
assert len(P) == 32
N = list(P); I = {n: i for i, n in enumerate(N)}
# One step darker, for the pictures of the day at night
DIM = dict(b1='n2', b2='b1', b3='b2', t1='t0', t2='t1', t3='t2', g1='g0', g2='g1', g3='g2', r2='r1', r3='r2', y3='y2', e2='e1', e3='e2', e4='e3', e5='e4', s1='s0', s2='s1', w='e5')
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16
YY, XX = np.mgrid[0:H, 0:W]; YY = H - 1 - YY          # YY is the height above the lower edge
DOTS = np.tile(BAYER, (H // 4, W // 4))

class Pixel:
    def __init__(self): self.a = np.zeros((H, W), int); self.sky_mask = None
    # masks
    def mask(self, pts):
        im = Image.new('1', (W, H)); ImageDraw.Draw(im).polygon([(round(x), H - 1 - round(y)) for x, y in pts], fill=1); return np.array(im)
    def blob(self, pts): return self.mask(spline(pts, 8, True))
    def oval(self, x, y, rx, ry): return ((XX - x) / (rx + .35)) ** 2 + ((YY - y) / (ry + .35)) ** 2 <= 1
    def box(self, x0, y0, x1, y1): return (XX >= x0) & (XX <= x1) & (YY >= y0) & (YY <= y1)
    def line(self, pts, w=1):
        im = Image.new('1', (W, H)); ImageDraw.Draw(im).line([(round(x), H - 1 - round(y)) for x, y in pts], fill=1, width=w); return np.array(im)
    def under(self, f): return YY <= np.round(np.array([f(x) for x in range(W)]))[None, :]
    # paint
    def fill(self, m, c): self.a[m] = I[c]
    def px(self, x, y, c):
        if 0 <= x < W and 0 <= y < H: self.a[H - 1 - int(y), int(x)] = I[c]
    def solid(self, m, dark, mid, light, edge=None, k=2):
        """Light falls from the upper left, the far side lies in shadow, dots lead from one to the other."""
        def moved(dx, dy): return np.roll(np.roll(m, dy, 0), dx, 1)
        if edge:
            around = np.zeros_like(m); around[:, 1:] |= m[:, :-1]; around[:, :-1] |= m[:, 1:]; around[1:] |= m[:-1]; around[:-1] |= m[1:]      # not around the border
            self.fill(around & ~m, edge)
        self.fill(m, mid)
        chk = (XX + YY) % 2 == 0
        self.fill(m & ~moved(-k - 1, -k - 1) & chk, dark); self.fill(m & ~moved(-k, -k), dark)
        self.fill(m & ~moved(k, k) & chk, light); self.fill(m & ~moved(1, 1), light)
    def sky(self, *steps):
        """(colour, height where it begins), from the ground up. Dots mix the 10 rows below each border."""
        self.fill(np.ones((H, W), bool), steps[0][0])
        for c, y in steps[1:]: self.fill((YY - y + 10) / 10 > DOTS, c)
        self.sky_mask = self.a.copy()
    def ground(self, f, dark, mid, light, seed=1, tufts=None, n=60):
        m = self.under(f); self.fill(m, mid); top = np.array([round(f(x)) for x in range(W)])[None, :]
        self.fill(m & (YY >= top), light); self.fill(m & ((top - YY) / 26 > DOTS + .25), dark)
        r = random.Random(seed)
        for _ in range(n):
            x = r.randrange(W); y = r.uniform(0, top[0, x] - 3)
            for d in range(r.choice((2, 3, 4))): self.px(x + d, y, dark if r.random() < .6 else light)
            if tufts and r.random() < .35: self.px(x, y + 1, tufts); self.px(x + 2, y + 1, tufts)
    def water(self, y, dark, mid, light, foam, seed=1, amp=1.5, long=9):
        f = lambda x: y + amp * math.sin(x / long + seed)
        m = self.under(f); self.fill(m, mid); top = np.array([round(f(x)) for x in range(W)])[None, :]
        self.fill(m & ((top - YY) / 22 > DOTS + .2), dark); self.fill(m & (YY == top), foam); self.fill(m & (YY == top - 1), light)
        r = random.Random(seed)
        for _ in range(int(y * 1.3)):
            x = r.randrange(W); d = r.randrange(3, 9); yy = r.uniform(1, y - 4)
            for i in range(d): self.px(x + i, yy + (1 if 1 < i < d - 2 else 0), light if yy > y * .35 else mid)
    def stars(self, seed, n=46, low=70, high=235, big=4):
        before = self.a.copy(); r = random.Random(seed)
        for i in range(n):
            x, y = r.randrange(3, 117), r.uniform(low, high); words = 76 < y < 205 and 7 < x < 113     # calm behind the words
            if words and i % 5: continue
            self.px(x, y, 's0' if words else r.choice(('s2', 's1', 's1', 'b2')))
            if i < big and not words:
                self.px(x, y, 'w')
                for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)): self.px(x + a, y + b, 's1')
        if self.sky_mask is not None: new = self.a != before; self.sky_mask[new] = self.a[new]        # stars belong to the sky
    def cloud(self, x, y, c, shade, s=1):
        m = self.oval(x, y, 9 * s, 2.6 * s) | self.oval(x - 3 * s, y + 2 * s, 4.5 * s, 3 * s) | self.oval(x + 3 * s, y + 1.4 * s, 4 * s, 2.4 * s)
        m &= YY >= y - 1; self.fill(m, c); self.fill(m & (YY <= y), shade)
    def art(self, x, y, rows, colours, flip=False):
        """A figure written as text, (x, y) is its lower left corner. A dot stays clear."""
        for j, row in enumerate(reversed(rows)):
            for i, c in enumerate(reversed(row) if flip else row):
                if c in colours: self.px(x + i, y + j, colours[c])
    def image(self, night=False, black=False, sky=()):
        a = self.a.copy()
        if night: a = np.array([I[DIM.get(n, n)] for n in N])[a]
        table = np.array([[int(P[n][i:i + 2], 16) for i in (1, 3, 5)] for n in N], np.uint8)
        return Image.fromarray(table[a]).resize((W * ZOOM, H * ZOOM), Image.NEAREST)

# --- figures -----------------------------------------------------------------
SHEEP = '''
......wwwww.wwww........
....wwWWWWWwWWWWww......
...wWWWWWWWWWWWWWWw.kk..
..wWWWWWWWWWWWWWWWWkkkkk
..wWWWWwWWWWWwWWWWkkKkkkk
.wWWWWWWWWWWWWWWWWkkkkoek
.wWWwWWWWWwWWWWWWwkkkkkkk
.wWWWWWWWWWWWWWwWWwkkkkk.
.wsWWWWwWWWWWWWWWWsw.kkk.
.wsWWWWWWWWwWWWWWWsw.....
..wssWWWWWWWWWWWssw......
...wsssWWsssWWsssw.......
....wwssssssssssw........
......kk.kk..kk.kk.......
......kk.kk..kk.kk.......
......kk.kk..kk.kk.......
......kk.kk..kk.kk.......'''.strip('\n').split('\n')
PERSON = '''
....hhhh....
...hHHHHh...
...hffffh...
...hfkfkh...
...hbffbh...
...hbbbbh...
..rRhbbhRr..
.rRRRhhRRRr.
.rRRRRRRRRr.
rRRrRRRRrRRr
rRRrRRRRrRRr
rRr.RRRR.rRr
rRr.cccc.rRr
fff.RRRR.fff
....RRRr....
...rRRRRr...
...rRrRRr...
...rRrRRRr..
..rRRrRRRr..
..rRRrRRrr..
..rRrRRRrr..
..rRrRRRrrr.
..rrrrrrrr..
...ff..ff...'''.strip('\n').split('\n')
RAISED = '''
ff..........ff
fr..........rf
rRr..hhhh..rRr
rRr.hHHHHh.rRr
.rRrhffffhrRr.
.rRRhfkfkhRRr.
..rRhbffbhRr..
..rRRbbbbRRr..
...rRRbbRRr...
...rRRRRRRr...
....RRRRRR....
....rRRRRr....
....cccccc....
....RRRRRr....
....RrRRRr....
...rRrRRRr....
...rRrRRRRr...
...rRRrRRRr...
..rRRRrRRrr...
..rRRrRRRrrr..
..rrrrrrrrrr..
....ff..ff....'''.strip('\n').split('\n')
CAMEL = '''
...................hhh......
...................hHHh.....
...................hffh..kkk
...................rbbr.kEEEk
..................rRRRRrkEkEEe
..................rRRRRrkEEEEk
..............ee..rRRRRr.eEekk
.............eEEe.yyyyyyeEEe.
...........eeEEEEeeyyyyeEEEe.
.........eeEEEEEEEEyyyyEEEe..
........eEEEEEEEEEEyyyyEEEe..
.......eEEEEEEEEEEEEEEEEEe...
......eEEEEEEEEEEEEEEEEEe....
......eEEEEEEEEEEEEEEEEe.....
......e.EEEeeeeeeeeEEEe......
......e.EEe........eEEe......
......e.EEe........eEEe......
......k.eEe........eEe.......
........eEe........eEe.......
.......eEe.........eEe.......
.......eEe.........eEe.......
.......eEe.........eEe.......
.......eee.........eee.......'''.strip('\n').split('\n')
DOVE = '''
.....ww.........
....wWWw........
....wWWWw.......
....wWWWWw..www.
w...wWWWWWwwWkWw
ww.wWWWWWWWWWWWoo
wWWWWWWWWWWWWw..g
.wsWWWWWWWWWw..gg
..wssWWWWWsw..g..
....wsssssw......'''.strip('\n').split('\n')
SHEEP_C = dict(w='e5', W='w', s='s2', k='e0', K='s0', o='w', e='k')
def people(robe='b'):
    r = dict(b=('n2', 'b1'), r=('r1', 'r2'), e=('e2', 'e3'), g=('g0', 'g1'), w=('s2', 'w'), t=('t1', 't2'))[robe]
    return dict(h='e4', H='e5', f='e3', k='e0', b='e1', r=r[0], R=r[1], c='y1')
CAMEL_C = dict(people('r'), e='e2', E='e3', k='e0', y='r3')
DOVE_C = dict(w='s2', W='w', s='s2', k='e0', o='y1', g='g2')

# --- the pictures ------------------------------------------------------------
def day(p, night, black):
    """The sky of a picture that is bright by day."""
    if black: p.fill(YY >= 0, 'k')
    elif night: p.sky(('n2', 0), ('n1', 78), ('n0', 150))
    if black or night: p.stars(5, 30, 84)
    return not (night or black)

def ark(p, night, black):
    if day(p, night, black):
        p.sky(('e5', 0), ('b3', 84)); p.cloud(24, 208, 'w', 'e5'); p.cloud(101, 90, 'w', 'e5', 1.1)
    d = np.hypot(XX - 50, YY - 22)
    for i, c in enumerate(('r2', 'r3', 'y2', 'g2', 'b2', 'n2')): p.fill((d <= 50 - 2 * i) & (d > 48 - 2 * i) & (YY < 73), c)
    p.solid(p.mask([(32, 40), (74, 40), (72, 56), (34, 56)]), 'e2', 'e3', 'e4', 'e0')
    for x in (38, 47, 56, 65): p.fill(p.box(x, 46, x + 3, 51), 'e0'); p.px(x, 51, 'y1'); p.px(x + 1, 47, 'y2')
    p.solid(p.mask([(28, 55), (53, 65), (78, 55)]), 'r1', 'r2', 'r3', 'e0')
    for gx, s in ((82, 1), (89, 1)):                                    # two giraffes looking out
        p.fill(p.box(gx, 40, gx + 2, 58), 'y1'); p.fill(p.box(gx, 58, gx + 5, 61), 'y1'); p.fill(p.box(gx, 62, gx, 63), 'e2'); p.px(gx + 3, 60, 'e0')
        for y in (43, 47, 51, 55): p.px(gx + y % 3, y, 'e2'); p.px(gx + (y + 1) % 3, y + 1, 'e2')
    hull = p.mask(spline([(8, 45), (14, 30), (26, 20), (76, 20), (90, 30), (97, 46), (84, 42), (52, 40), (22, 42)], 8, True))
    p.solid(hull, 'e1', 'e2', 'e3', 'e0', 3)
    for y in (24, 29, 34, 39): p.fill(hull & (YY == y), 'e1')
    for x, y in ((24, 31), (44, 36), (60, 26), (70, 36), (36, 26), (80, 31)): p.fill(hull & p.box(x, y, x, y + 2), 'e1')
    p.art(4, 57, DOVE, DOVE_C)
    p.water(27, 'n2', 'b1', 'b2', 'w', 2, 2, 7); p.water(14, 'n1', 'n2', 'b1', 'b3', 5, 1.6, 6)

def bush(p, night, black):
    if black: p.fill(YY >= 0, 'k')
    else: p.sky(('r1', 0), ('r0', 76), ('e0', 150))
    p.stars(8, 26, 90)
    p.fill(p.mask([(0, 20), (0, 44), (14, 56), (26, 50), (44, 70), (58, 60), (76, 66), (92, 48), (106, 52), (120, 40), (120, 20)]), 'e0')
    p.ground(lambda x: 23 + 2 * math.sin(x / 15), 'e1', 'e2', 'e3', 4)
    glow = np.hypot((XX - 50) / 34, (YY - 22) / 9)
    p.fill((glow < 1) & (YY < 24) & (1.25 - glow > DOTS), 'y1')
    def flame(k, c):
        pts = []
        for i, (x, h) in enumerate(((22, 38), (28, 30), (33, 54), (39, 42), (46, 70), (53, 48), (59, 62), (65, 40), (72, 50), (77, 32))): pts.append((50 + (x - 50) * k, 22 + (h - 22) * k))
        p.fill(p.mask([(50 - 24 * k, 21)] + pts + [(50 + 24 * k, 21)]), c)
    flame(1, 'r2'); flame(.86, 'r3'); flame(.68, 'y1'); flame(.46, 'y2')
    for pts in ([(50, 18), (50, 34), (44, 46), (45, 56)], [(50, 26), (38, 36), (34, 46)], [(50, 30), (60, 38), (62, 50)], [(44, 46), (38, 50)], [(60, 38), (68, 41)], [(50, 36), (54, 48)]): p.fill(p.line(pts, 2), 'e1')
    r = random.Random(3)
    for _ in range(46):
        a, d = r.uniform(.1, 3.04), r.uniform(11, 27); x, y = 50 + d * math.cos(a), 26 + d * math.sin(a) * 1.05
        p.px(x, y, 'g3'); p.px(x + 1, y, 'g2'); p.px(x + 1, y - 1, 'g1')
    for x, y in ((30, 72), (66, 68), (38, 77), (58, 75), (74, 60)): p.px(x, y, 'r3')
    for x in (12, 19): p.solid(p.oval(x, 9, 2, 4), 'e1', 'e4', 'e5', 'e0', 1); p.fill(p.line([(x - 2, 10), (x + 2, 10)]), 'r2')
    p.art(84, 14, PERSON, people('b'))

def sea(p, night, black):
    if black: p.fill(YY >= 0, 'k')
    else: p.sky(('t2', 0), ('t1', 72), ('t0', 120))
    p.fill(YY < 40, 'e4'); p.ground(lambda x: 36, 'e3', 'e4', 'e5', 3)
    p.fill(p.mask([(48, 36), (50, 50), (64, 50), (66, 36)]), 'y3')          # light at the end of the way
    for side in (0, 1):
        X = (lambda x: x) if not side else (lambda x: 114 - x)
        for k, (cd, cm, cl) in enumerate((('t1', 't2', 't3'), ('n2', 'b1', 'b2'))):
            o = -13 * k
            m = p.mask([(X(x + o), y) for x, y in ((-30, 0), (32, 0), (42, 34), (47, 52), (45, 62), (38, 67), (28, 69), (-30, 69 + 2 * k))])
            p.solid(m, cd, cm, cl, None, 3)
            r = random.Random(k + 5)
            for j in range(9):
                pts = [(X(x + o), y) for x, y in ((28 - j * 5, 0), (37 - j * 5, 34), (41 - j * 5, 52), (38 - j * 5, 63))]
                p.fill(p.line(spline(pts, 8)) & m & (DOTS > .3), cl if j % 2 else cd)
            for x, y in ((46, 56), (45, 62), (40, 67), (34, 69), (27, 70), (20, 69), (12, 71), (4, 70)):
                p.fill(p.oval(X(x + o), y, 2.6, 2.2), 'b3'); p.fill(p.oval(X(x + o), y + 1, 1.8, 1.4), 'w')
    p.fill(p.oval(16, 40, 5, 3), 'y1'); p.fill(p.mask([(20, 40), (25, 44), (25, 36)]), 'y1'); p.px(13, 41, 'e0')      # a fish watching
    for x, y, c in ((53, 38, 'r2'), (57, 40, 'b1'), (60, 37, 'g1'), (55, 33, 'e2'), (62, 32, 'r1')): p.fill(p.box(x, y, x + 1, y + 4), c); p.px(x, y + 5, 'e2'); p.px(x + 1, y + 5, 'e2')
    p.fill(p.line([(65, 4), (65, 38)], 1), 'e1'); p.art(50, 6, RAISED, people('r'))

def tent(p, night, black):
    if black: p.fill(YY >= 0, 'k')
    else: p.sky(('n2', 0), ('n1', 74), ('n0', 140))
    p.stars(21, 150, 46, 238, 14)
    p.fill(p.under(lambda x: 34 + 7 * math.sin(x / 19 + 1)), 'n1' if not black else 'n0')
    p.ground(lambda x: 27 + 4 * math.sin(x / 24 + 4), 'e1', 'e2', 'e3', 9)
    m = p.mask([(8, 18), (14, 40), (30, 53), (36, 50), (42, 54), (62, 42), (72, 18)])
    p.solid(m, 'e1', 'e3', 'e4', 'e0', 3)
    for a, b in (((30, 53), (20, 18)), ((36, 50), (50, 18)), ((42, 54), (62, 18))): p.fill(p.line([a, b], 3) & m, 'r1')
    p.fill(p.mask([(27, 18), (35, 42), (45, 18)]), 'e0'); p.fill(p.mask([(30, 18), (35, 36), (41, 18)]), 'y1'); p.fill(p.mask([(33, 18), (35, 29), (38, 18)]), 'y2')
    for a, b in (((30, 54), (30, 58)), ((42, 55), (42, 59))): p.fill(p.line([a, b]), 'e3')
    for a, b in (((13, 38), (2, 17)), ((64, 40), (80, 17))): p.fill(p.line([a, b]), 'e4')
    p.art(81, 13, RAISED, people('b'))
    for x, h, c in ((58, 4, 'r3'), (60, 7, 'y1'), (62, 5, 'y2'), (64, 3, 'r3')): p.fill(p.box(x, 9, x + 1, 9 + h), c)
    p.fill(p.box(55, 7, 67, 8), 'e0')

def flock(p, night, black):
    if day(p, night, black):
        p.sky(('e5', 0), ('b3', 92)); p.cloud(92, 208, 'w', 'e5', 1.2); p.cloud(100, 78, 'w', 'e4', 1.2)
    p.ground(lambda x: 47 + 5 * math.sin(x / 21), 'g1', 'g2', 'g3', 2, None, 20)
    for x, y in ((8, 47), (16, 49), (24, 50)): p.solid(p.oval(x, y + 6, 4, 7), 'g0', 'g1', 'g2', None); p.fill(p.box(x, y - 3, x, y), 'e1')
    p.ground(lambda x: 35 + 3 * math.sin(x / 17 + 2), 'g1', 'g2', 'g3', 6, 'y2', 70)
    p.fill(p.mask([(120, 24), (84, 20), (60, 14), (40, 12), (0, 6), (0, 0), (120, 0)]), 'b1')
    p.fill(p.line([(120, 24), (84, 20), (60, 14), (40, 12), (0, 6)]), 'b3')
    for x, y in ((90, 14), (70, 8), (30, 5), (100, 8), (50, 7), (108, 17)): p.fill(p.box(x, y, x + 7, y), 'b2'); p.fill(p.box(x + 2, y + 1, x + 5, y + 1), 'b3')
    p.art(5, 25, SHEEP, SHEEP_C); p.art(66, 32, SHEEP, SHEEP_C, True); p.art(50, 14, SHEEP, SHEEP_C)
    p.art(37, 30, PERSON, people('e')); p.fill(p.line([(50, 29), (50, 57)]), 'e1')
    for x, y in ((50, 58), (51, 59), (52, 59), (53, 58), (53, 57)): p.px(x, y, 'e1')

def whale(p, night, black):
    if black: p.fill(YY >= 0, 'k')
    else: p.sky(('n1', 0), ('t0', 60), ('t1', 214))
    for x, y in ((92, 74), (95, 82), (91, 95), (96, 112), (93, 134), (97, 160)): p.fill(p.oval(x, y, 1.6, 1.6) & ~p.oval(x, y, .5, .5), 't2')
    body = p.blob([(6, 40), (10, 56), (26, 67), (50, 68), (72, 58), (86, 42), (97, 46), (108, 58), (110, 50), (104, 38), (92, 30), (74, 22), (48, 16), (22, 18), (9, 28)])
    p.solid(body, 'n2', 'b1', 'b2', 'n0', 4)
    belly = body & p.blob([(4, 34), (30, 35), (58, 31), (84, 33), (74, 18), (48, 10), (20, 12), (6, 22)])
    p.fill(belly, 's2')
    for i in range(8): p.fill(p.line(spline([(10 + i * 8, 34), (13 + i * 8, 25), (20 + i * 8, 15)], 6)) & belly, 's1')
    p.fill(p.line(spline([(5, 37), (18, 36), (30, 39)], 8), 1), 'n0')
    p.solid(p.oval(22, 47, 3, 3), 'e5', 'w', 'w', 'n0', 1); p.fill(p.oval(22, 47, 2, 2), 'k'); p.px(21, 48, 'w')
    p.solid(p.blob([(40, 30), (52, 28), (62, 12), (50, 14)]), 'n1', 'n2', 'b1', 'n0')
    room = p.oval(55, 47, 14, 13); p.fill(p.oval(55, 47, 15, 14), 'n0'); p.fill(room, 'r1'); p.fill(room & (YY < 40), 'r0')
    p.fill(room & (np.hypot(XX - 55, YY - 44) / 15 < .9 - DOTS * .4), 'r2')
    p.art(49, 38, ['...hhh......', '..hHHHh.....', '..hfffh.....', '..hkfkh.ff..', '..hbbbhrf...', '.rRbbRRRr...', 'rRRRRRRr....', 'rRRRRr......', 'rRRRRRr.....', 'rRRRRRRrrr..', 'rRRRRRRRRRff', 'rrrrrrrrrrff'], people('e'))
    for x, h, c in ((6, 20, 'g1'), (12, 14, 'g2'), (72, 12, 'g2'), (80, 18, 'g1'), (92, 15, 'g2'), (112, 22, 'g1')):
        for y in range(h): p.fill(p.box(x + round(1.6 * math.sin(y / 3 + x)), y, x + 2 + round(1.6 * math.sin(y / 3 + x)), y), c)
    p.ground(lambda x: 6 + 2 * math.sin(x / 11), 'n2', 't1', 't2', 4, None, 12)

def boat(p, night, black):
    if black: p.fill(YY >= 0, 'k')
    else: p.sky(('s1', 0), ('s0', 74), ('n0', 150))
    r = random.Random(2)
    for _ in range(80):
        x, y = r.randrange(120), r.uniform(20, 235)
        for i in range(3): p.px(x - i // 2, y - i, 's1' if y < 75 else 's0' if not black and y > 140 else 'n2')
    for x, y in ((14, 72), (40, 76), (70, 73), (102, 77)): p.cloud(x, y, 's0', 's0', 1.7)
    p.fill(p.line([(104, 72), (99, 62), (104, 60), (98, 46)], 1), 'y3')
    p.water(37, 'n1', 'n2', 'b1', 'b3', 3, 6, 11)
    sail = p.mask(spline([(48, 40), (37, 50), (33, 66), (49, 63), (62, 66), (60, 50)], 6, True))
    p.solid(sail, 'r1', 'r2', 'r3', 'e0', 2); p.fill(p.line([(47, 30), (43, 72)], 2), 'e2'); p.fill(p.line([(30, 65), (64, 69)], 2), 'e2')
    p.art(66, 32, RAISED, people('w'))
    hull = p.blob([(12, 41), (22, 24), (40, 17), (70, 20), (86, 30), (94, 46), (78, 37), (50, 32), (28, 34)])
    p.solid(hull, 'e1', 'e2', 'e3', 'e0', 2)
    for d in (4, 9): p.fill(hull & np.roll(~hull, d, 0) & ~np.roll(~hull, d - 1, 0), 'e1')
    for x in (24, 32, 55): p.fill(p.oval(x, 36 if x < 50 else 35, 2, 3), 'e3'); p.fill(p.oval(x, 39 if x < 50 else 38, 2, 1.4), {24: 'g2', 32: 'b1', 55: 'y1'}[x])
    p.water(19, 'n0', 'n2', 'b1', 'w', 1, 5, 9); p.water(7, 'n0', 'n1', 'n2', 'b2', 4, 3, 8)

def star(p, night, black):
    if black: p.fill(YY >= 0, 'k')
    else: p.sky(('n2', 0), ('n1', 80), ('n0', 150))
    p.stars(12, 70, 60, 238, 6)
    p.ground(lambda x: 33 + 3 * math.sin(x / 13 + 1), 'n0', 'n1', 'n2', 3, None, 14)
    for x, w, h, c in ((2, 13, 40, 0), (12, 11, 47, 1), (22, 12, 41, 0), (80, 14, 42, 1), (92, 12, 49, 0), (103, 14, 43, 1)):
        c = (('n0', 's0', 's1'), ('n0', 'n2', 's0'))[c]
        p.solid(p.box(x, 24, x + w, h), *c, 'n0', 2)
        for i in range(0, w - 2, 4): p.fill(p.box(x + i, h + 1, x + i + 1, h + 2), c[1])
        p.fill(p.box(x + 3, h - 8, x + 4, h - 6), 'y1'); p.fill(p.box(x + 8, h - 13, x + 9, h - 11), 'y1')
    p.ground(lambda x: 26 + 2 * math.sin(x / 13 + 3), 'e0', 'e1', 'e2', 5, None, 50)
    p.fill(p.mask([(57, 60), (52, 20), (62, 20)]) & (DOTS > .45), 'y1')                       # the beam
    p.solid(p.mask([(36, 38), (57, 49), (78, 38)]), 'e2', 'e3', 'e4', 'e0', 2); p.fill(p.box(40, 14, 74, 37), 'e0')
    p.fill(p.box(43, 14, 71, 36), 'e1'); p.fill((np.hypot((XX - 57) / 15, (YY - 20) / 17) < 1.2 - DOTS * .7) & p.box(43, 14, 71, 36), 'y1'); p.fill((np.hypot(XX - 57, YY - 23) < 6), 'y2')
    p.fill(p.box(39, 13, 42, 38), 'e2'); p.fill(p.box(72, 13, 75, 38), 'e2')
    p.fill(p.mask([(51, 21), (63, 21), (60, 14), (54, 14)]), 'e2'); p.fill(p.box(52, 21, 62, 22), 'y3'); p.fill(p.oval(55, 23, 2, 1.6), 'e4'); p.fill(p.box(57, 22, 61, 23), 'w')
    kneel = ['..HHH...', '.HfffH..', '.Hfkfh..', '.HfffH..', '.RRRRRff', 'RRRRRf..', 'RRRRRr..', 'RRRRRRr.', 'rRRRRRRr', 'rrrrrrrr']
    p.art(44, 13, kneel, dict(people('b'), H='b2', h='b2')); p.art(63, 13, kneel, people('r'), True)
    p.art(3, 5, CAMEL, CAMEL_C)
    for a in range(8):
        n = (13, 5)[a % 2]; dx, dy = round(math.cos(a * math.pi / 4)), round(math.sin(a * math.pi / 4))
        for i in range(n): p.px(57 + dx * i, 64 + dy * i, 'y2' if i > n * .5 else 'w')
    p.fill(p.oval(57, 64, 3, 3), 'y3'); p.fill(p.oval(57, 64, 1.5, 1.5), 'w')

def wheat(p, night, black):
    if day(p, night, black):
        p.sky(('y3', 0), ('e5', 100)); p.cloud(30, 209, 'w', 'y3', 1.1); p.cloud(20, 80, 'w', 'e5')
    p.ground(lambda x: 50 + 4 * math.sin(x / 27 + 2), 'e3', 'y1', 'y2', 7, None, 90)
    p.fill(p.box(92, 52, 93, 58), 'e1'); p.solid(p.oval(93, 62, 9, 7), 'g0', 'g1', 'g2', None, 3)
    p.ground(lambda x: 38 + 2 * math.sin(x / 14), 'e2', 'e3', 'e4', 8, None, 70)
    p.art(72, 25, PERSON, people('t'), True)
    for x, y in ((14, 18), (50, 14)):
        for i in range(-9, 10):
            top = y + 34 - abs(i) * .5 + (i * 7 % 5); p.fill(p.line([(x + i * .8, y), (x + i * .25, y + 13), (x + i * 1.25, top - 4)], 1), ('y1', 'e4', 'y2')[i % 3])
            ex = x + i * 1.25
            for j in range(6): p.px(ex + j % 2, top - 4 + j, 'y2' if j % 2 else 'e3'); p.px(ex + 1 - j % 2, top - 4 + j, 'y1')
        p.fill(p.box(x - 4, y + 11, x + 4, y + 13), 'r2'); p.fill(p.box(x - 4, y + 11, x + 4, y + 11), 'r1')
    r = random.Random(4)
    for i in range(44):
        x, h = r.randrange(120), r.randrange(8, 17); p.fill(p.box(x, 0, x, h), r.choice(('e3', 'y1', 'e2')))
        for j in range(5): p.px(x + (1 if j % 2 else -1), h - j, 'y2'); p.px(x, h - j + 1, 'y1')
    for x, y in ((30, 66), (70, 70), (78, 65)):
        for a, b in ((0, 1), (1, 2), (2, 1), (3, 0), (4, 1), (5, 2), (6, 1)): p.px(x + a, y + b, 'e1' if not night and not black else 'e3')

def tomb(p, night, black):
    if day(p, night, black):
        p.sky(('y3', 0), ('e5', 78), ('e5', 160)); p.cloud(88, 209, 'w', 'y3'); p.cloud(98, 76, 'w', 'e5', 1.2)
    p.fill(p.under(lambda x: 38 + 6 * math.sin(x / 12 + 1)), 't3')
    for x in (100, 108, 115): p.solid(p.blob([(x - 3, 38), (x - 2, 52), (x, 62), (x + 2, 52), (x + 3, 38)]), 'g0', 'g1', 'g2')
    rock = p.blob([(-6, 10), (-6, 50), (8, 62), (28, 69), (50, 66), (68, 60), (84, 44), (94, 24), (96, 12)]); p.solid(rock, 's1', 's2', 'e5', 's0', 5)
    r = random.Random(6)
    for _ in range(15):
        x, y = r.randrange(0, 88), r.randrange(20, 64); p.fill(p.line([(x, y), (x + r.randrange(3, 9), y - r.randrange(1, 5))]) & rock, 's1')
    for x, y in ((14, 63), (32, 68), (52, 64), (70, 57)): p.solid(p.oval(x, y, 5, 2.4), 'g0', 'g1', 'g2')
    p.fill(p.box(20, 15, 48, 34) | p.oval(34, 34, 14, 14), 's0'); door = p.box(22, 15, 46, 34) | p.oval(34, 34, 12, 12); p.fill(door, 'e2')
    p.fill(door & (np.hypot(XX - 34, YY - 28) / 24 < 1.15 - DOTS * .7), 'y1'); p.fill(door & (np.hypot(XX - 34, YY - 28) / 20 < 1.0 - DOTS * .6), 'y3')
    p.fill(p.box(26, 18, 44, 21), 's2'); p.fill(p.box(26, 21, 44, 21), 'w'); p.fill(p.box(31, 22, 37, 23), 'w'); p.fill(p.box(40, 14, 42, 21), 'w')
    p.solid(p.oval(66, 29, 15, 15), 's0', 's1', 's2', 'e0', 4); p.fill(p.oval(66, 29, 10, 10) & ~p.oval(66, 29, 9, 9) & (DOTS > .3), 's0')
    p.ground(lambda x: 15 + 1.5 * math.sin(x / 10), 'g1', 'g2', 'g3', 5, 'w', 50)
    p.fill(p.mask([(24, 16), (46, 16), (58, 0), (8, 0)]) & (DOTS > .35), 'y2')
    for x, h in ((6, 17), (11, 22), (17, 14), (88, 20), (94, 15)):
        p.fill(p.box(x, 4, x, h), 'g1'); p.fill(p.line([(x, 7), (x - 3, 12)]) | p.line([(x, 8), (x + 3, 13)]), 'g1')
        for a, b in ((-2, 3), (2, 3), (0, 4), (-1, 2), (0, 2), (1, 2), (-2, 2), (2, 2), (0, 3), (0, 1)): p.px(x + a, h + b, 'w')
        p.px(x, h + 2, 'y1')

def cross(p, night, black):
    if black: p.fill(YY >= 0, 'k')
    else: p.sky(('r2', 0), ('r1', 54), ('n1', 80), ('n0', 150))
    if not black:
        for x, y, s in ((20, 47, 1.6), (90, 43, 1.8)): p.cloud(x, y, 'r3', 'r2', s)
    p.fill(p.under(lambda x: 24 + 5 * math.sin(x / 9)), 'r0')
    p.ground(lambda x: 13 + 21 * math.exp(-((x - 55) / 34) ** 2), 'k', 'e0', 'e1', 3, None, 40)
    def one(x, y, h, w, *c): m = p.box(x - 1, y, x + 1, y + h) | p.box(x - w, y + round(h * .66), x + w, y + round(h * .66) + 2); p.solid(m, *c, 'e0', 1)
    one(26, 21, 27, 8, 'e0', 'e1', 'e2'); one(86, 20, 27, 8, 'e0', 'e1', 'e2')
    m = p.box(53, 32, 56, 71) | p.box(41, 56, 68, 59); p.solid(m, 'e3', 'e5', 'w', 'e0', 1)
    for x, y, c in ((44, 24, 'b1'), (64, 24, 'r2'), (70, 21, 'g1')):
        p.fill(p.mask([(x, y), (x + 5, y), (x + 4, y + 7), (x + 1, y + 7)]), c); p.fill(p.box(x + 1, y + 7, x + 3, y + 9), 'e4')

def lamp(p, night, black):
    if black: p.fill(YY >= 0, 'k')
    else: p.sky(('e1', 0), ('e0', 92))
    if not black:
        for y in range(40, 240, 12):
            for x in range(-(y // 12 % 2) * 12, 120, 24): p.fill(p.box(x, y, x + 22, y + 10) & (p.line([(x, y), (x + 22, y)]) | p.line([(x, y), (x, y + 10)])), 'e1')
    glow = np.hypot(XX - 51, YY - 52); p.fill(glow / 38 < .95 - DOTS * .75, 'r1'); p.fill(glow / 26 < .9 - DOTS * .7, 'r2' if not black else 'r1')
    p.fill(YY < 26, 'e2'); p.fill(YY == 26, 'e4'); p.fill(YY == 25, 'e3')
    for y, s in ((18, 1), (10, 5), (3, 9)): p.fill(p.box(0, y, 119, y), 'e1'); p.fill(p.box(20 * s % 90, y, 20 * s % 90, y + 6), 'e1')
    for x, y in ((15, 21), (60, 14), (88, 6), (30, 6)): p.fill(p.box(x, y, x + 9, y), 'e3')
    # clay lamp
    p.solid(p.box(17, 23, 41, 25) | p.box(23, 25, 35, 28), 'e1', 'e3', 'e4', 'e0', 1)
    body = p.blob([(10, 33), (16, 27), (30, 26), (42, 29), (54, 36), (53, 40), (44, 39), (32, 42), (18, 41)]); p.solid(body, 'e2', 'r3', 'e4', 'e0', 3)
    p.fill(p.oval(10, 35, 6, 5) & ~p.oval(10, 35, 3.4, 2.6), 'r2'); p.fill(p.box(20, 34, 38, 34) & (XX % 3 > 0), 'e1'); p.fill(p.oval(27, 41, 4, 1), 'e0')
    for k, c in ((1, 'r3'), (.76, 'y1'), (.52, 'y2'), (.3, 'w')):
        p.fill(p.blob([(52 - 4 * k, 41), (52 - 6 * k, 41 + 9 * k), (52 - 1 * k, 41 + 18 * k), (52 + 1.5 * k, 41 + 27 * k), (52 + 4 * k, 41 + 15 * k), (52 + 6 * k, 41 + 8 * k), (52 + 4 * k, 41)]), c)
    # open scroll
    p.solid(p.mask([(42, 4), (90, 6), (94, 24), (50, 22)]), 'e4', 'e5', 'w', 'e0', 2)
    r = random.Random(9)
    for i, y in enumerate((20, 17, 14, 11, 8)):
        x = 53 - i * 1.6
        while x < 86 - i:
            n = r.randrange(2, 7); p.fill(p.box(round(x), y, round(x) + n, y), 'r2' if i == 0 and x < 58 else 'e1'); x += n + 2
    for a, b in (((42, 2), (50, 24)), ((90, 4), (95, 26))): p.fill(p.line([a, b], 5), 'e3'); p.fill(p.line([a, b], 1), 'e4'); [p.solid(p.oval(*q, 2.4, 2), 'e1', 'e2', 'y1', 'e0', 1) for q in (a, b)]

PICTURES = dict(ark=ark, bush=bush, sea=sea, tent=tent, flock=flock, whale=whale, boat=boat, star=star, wheat=wheat, tomb=tomb, cross=cross, lamp=lamp)
def cut(p, drawn):
    """Only what was drawn, without the sky and only as high as figures reach. For widgets with a clear background."""
    a = np.dstack([np.asarray(p.image()), np.kron(drawn, np.ones((ZOOM, ZOOM), np.uint8)) * 255]).astype(np.uint8); a[a[..., 3] == 0] = 0; return Image.fromarray(a[(H - 73) * ZOOM:])
def draw(name, night, black, clear=False):
    p = Pixel(); PICTURES[name](p, night, black); drawn = p.a != p.sky_mask if clear else None
    if DAY[name] and (night or black):                  # colours of the land one step darker, the sky is already dark
        dim = np.array([I[DIM.get(n, n)] for n in N]); land = YY < 72; p.a[land] = dim[p.a[land]]
    return p.image() if not clear else cut(p, drawn)
DAY = {n: n in ('ark', 'flock', 'wheat', 'tomb') for n in PICTURES}
