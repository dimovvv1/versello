"""One set of commands for both kinds of pictures: a scene is written once and drawn as block print (Print) and as pixel art (Dot).
Measures: 120 wide, y goes up from the ground. Figures stay below 73, important things left of 96 (buttons cover the rest)."""
import math, random
import numpy as np
from PIL import Image, ImageDraw
from shapes import spline
import pixel, story
from pixel import Pixel, XX, YY, DOTS, W, H

# Sky: (print by day or None, print at night, pixel steps by day, pixel steps at night)
SKIES = dict(
    night=(None, '#17223f', None, (('n2', 0), ('n1', 74), ('n0', 140))), teal=(None, '#17404a', None, (('t2', 0), ('t1', 72), ('t0', 120))),
    red=(None, '#6a2622', None, (('r1', 0), ('r0', 76), ('e0', 150))), purple=(None, '#43264a', None, (('r1', 0), ('n1', 72), ('n0', 150))),
    brown=(None, '#2b1d18', None, (('e1', 0), ('e0', 92))), green=(None, '#1d3a2e', None, (('g1', 0), ('g0', 74), ('t0', 150))),
    storm=(None, '#2c3a45', None, (('s1', 0), ('s0', 74), ('n0', 150))), dusk=(None, '#5b2b3a', None, (('r2', 0), ('r1', 60), ('r0', 90), ('n0', 170))),
    blue=(None, '#1c3f63', None, (('b1', 0), ('n2', 74), ('n1', 150))),
    cream=('#ecdfc0', '#2b3140', (('e5', 0), ('y3', 92)), None), mint=('#cfdcd6', '#1d3440', (('e5', 0), ('b3', 84)), None),
    peach=('#f3d2c1', '#3a2438', (('y3', 0), ('e5', 78)), None), wheat=('#f3dfb4', '#3a291c', (('y3', 0), ('e5', 100)), None), air=('#c6dbe2', '#1b3047', (('b3', 0),), None))
DARK_STEPS = (('n2', 0), ('n1', 78), ('n0', 150))
RAMP = dict(cream=('e5', 'w', 'w'), ink=('k', 'e0', 'e1'), red=('r1', 'r2', 'r3'), blue=('n2', 'b1', 'b2'), deep=('n1', 'n2', 'b1'), green=('g0', 'g1', 'g2'), moss=('g1', 'g2', 'g3'), ochre=('e3', 'y1', 'y2'),
            gold=('y1', 'y2', 'y3'), clay=('e2', 'e3', 'e4'), brown=('e1', 'e2', 'e3'), dark=('e0', 'e1', 'e2'), sand=('e3', 'e4', 'e5'), stone=('s1', 's2', 'e5'), slate=('s0', 's1', 's2'), sky=('b1', 'b2', 'b3'),
            wine=('r0', 'r1', 'r2'), leaf=('g0', 'g0', 'g1'), teal=('t1', 't2', 't3'), night=('n0', 'n1', 'n2'), rose=('r2', 'r3', 'e4'))
story.C.update(teal='#3d8478', night='#111a33', rose='#dd7f62')
SKIN = ('clay', 'e3')

class Ink(story.Print):
    pix = False
    def glow(self, x, y, r, c='gold', n=18):
        for ring, m in ((r, n), (r * 1.35, n + 5)):
            for i in range(m):
                a = i * 2 * math.pi / m + ring; l = r * .14; q = lambda d: (x + (ring + d) * math.cos(a), y + (ring + d) * math.sin(a))
                if 1 < q(l)[1] < 73: self.brush([(*q(0), .3), (*q(l / 2), 1), (*q(l), .3)], c)
    def water(self, y, c='blue', crest='sky', amp=1.6): self.wave(y, amp, 8, y, c, crest); self.ripples(crest, max(3, int(y / 3)), 1, max(2, y - 5), int(y))
    def cloud(self, x, y, c='cream', s=1): self.blob([(x - 11 * s, y), (x - 8 * s, y + 3 * s), (x - 3 * s, y + 5.6 * s), (x + 3 * s, y + 4 * s), (x + 8 * s, y + 3.4 * s), (x + 11 * s, y), (x, y - 1 * s)], c)
    def who(self, x, y, robe='red', pose='stand', head='cloth', s=1, f=1, hair='cream'):
        T = lambda pts: [(x + f * a * s, y + b * s, *(k * s for k in w)) for a, b, *w in pts]; o = lambda a, b, rx, ry, c: self.oval(x + f * a * s, y + b * s, rx * s, ry * s, c)
        trim = 'ochre' if robe not in ('ochre', 'gold') else 'red'; low = pose in ('kneel', 'sit', 'pray')
        d = -7 if low else 0                                        # how much lower shoulders and head are
        if low: self.blob(T([(-3.4, 11), (0, 12.6), (3.6, 11), (5, 6), (8.6, 3), (9, -.4), (-6, -.6), (-6.4, 3)]), robe)
        else: self.blob(T([(-3.4, 18), (0, 19.6), (3.4, 18), (4.4, 10), (6, 0), (0, -.8), (-6, 0), (-4.4, 10)]), robe)
        arm = lambda *q: (self.brush(T([(a, b + d, w) for a, b, w in q]), robe), o(q[-1][0] * 1.02, q[-1][1] + d + .6, 1.1, 1.2, 'clay'))
        if pose == 'up': arm((-2.6, 16.6, 3.2), (-6.4, 19, 2.8), (-7.4, 26, 1.9)); arm((2.6, 16.6, 3.2), (6.4, 19, 2.8), (7.4, 26, 1.9))
        elif pose == 'pray': arm((2, 15.6, 3), (6, 14, 2.6), (8, 19, 1.7))
        elif pose == 'point': arm((2.6, 16.4, 3), (7, 17.4, 2.6), (12, 19, 1.7))
        else: arm((2.6, 16.6, 3), (5.6, 12, 2.7), (8.6, 12.4, 1.8))
        c = {'cloth': hair, 'veil': hair, 'bald': 'dark', 'crown': 'dark', 'helmet': 'slate', 'mitre': 'cream', 'hair': 'dark', 'halo': 'dark'}[head]
        if head == 'halo': o(0, 22.4 + d, 5, 5, 'gold')
        self.blob(T([(a, b + d) for a, b in ([(-3.2, 17.6), (-3.4, 23), (0, 26.4), (3.4, 23), (3.2, 17.6), (0, 19)] if head != 'veil' else [(-4.6, 13), (-3.8, 23), (0, 26.4), (3.6, 23), (3.6, 15), (0, 18)])]), c)
        o(.6, 21.8 + d, 1.9, 2.3, 'clay')
        if head not in ('veil', 'helmet', 'hair'): self.blob(T([(a, b + d) for a, b in ((-1.2, 21), (.5, 20.4), (2.3, 21), (1.6, 17.6), (.4, 16.8), (-.6, 18))]), 'dark')
        if head == 'cloth': self.brush(T([(-3.2, 23.6 + d, .6), (0, 24.6 + d, .7), (3.2, 23.6 + d, .6)]), 'red' if robe != 'red' else 'ochre')
        if head == 'crown': self.cut(T([(a, b + d) for a, b in ((-3.2, 24), (-3.6, 28.4), (-1.6, 26.4), (0, 29), (1.6, 26.4), (3.6, 28.4), (3.2, 24))]), 'gold')
        if head == 'mitre': self.cut(T([(a, b + d) for a, b in ((-3.2, 23.6), (-3, 27.4), (0, 29), (3, 27.4), (3.2, 23.6))]), 'cream'); self.brush(T([(-2, 24.8 + d, .9), (2.4, 24.8 + d, .9)]), 'gold')
        if head == 'helmet': self.brush(T([(-3.4, 23 + d, 1.2), (-1, 28 + d, 2), (3, 27 + d, 1)]), 'red')
        self.brush(T([(-4, 10.4 + d * .7, .9), (0, 9.6 + d * .7, 1), (4, 10.4 + d * .7, .9)]), trim)
        if not low: self.brush(T([(-1.4, 8, .2), (-1.8, 4, .6), (-2.2, .8, .2)]), 'ink')

KNEEL = '''
..hhhh......
.hHHHHh.....
.hffffh..ff.
.hfkfkh.rf..
.hbffbhrRr..
.hbbbbrRr...
.rRbbRRr....
rRRRRRr.....
rRRRRRr.....
rRRccRRr....
rRRRRRRRr...
rRRRRRRRRr..
rRrRRRRRRRr.
rrrrrrrrrrrr'''.strip('\n').split('\n')
SMALL = '''
..hhh..
.hHHHh.
.hfkfh.
.hbbbh.
.rRbRr.
rRRRRRr
rRRRRRr
rRcccRr
f.RRR.f
..RRR..
.rRRRr.
.rRrRr.
.rrrrr.'''.strip('\n').split('\n')
SMALLUP = '''
f.hhh.f
rhHHHhr
RhfkfhR
rRbbbRr
.RRbRR.
.rRRRr.
.rRRRr.
..ccc..
..RRR..
.rRRRr.
.rRrRr.
.rRrRr.
.rrrrr.'''.strip('\n').split('\n')
POINT = [r if not 6 <= i <= 9 else r[:10] + {6: '..', 7: 'Rr', 8: 'RRff', 9: 'rr'}[i] for i, r in enumerate(pixel.PERSON)]
POINT = [r.ljust(14, '.') for r in POINT]

class Dot:
    """Draws with the commands of Print on 120 x 240 pixels. Big shapes get an edge, light from the left and dotted shadow."""
    pix = True
    def __init__(self): self.p = Pixel(); self.r = random.Random(4); self.sky = self.p.a
    def solid(self, m, c):
        ramp = RAMP.get(c)
        if not m.any(): return
        ys, xs = np.nonzero(m); w, h = xs.max() - xs.min() + 1, ys.max() - ys.min() + 1
        if min(w, h) >= 9 and m.sum() > 70: self.p.solid(m, *ramp, 'e0' if c not in ('ink', 'dark', 'gold', 'night') else None, 1 if min(w, h) < 16 else 2)
        elif min(w, h) >= 4 and m.sum() > 16:
            self.p.fill(m, ramp[1]); under = np.roll(m, -1, 0) & np.roll(m, -1, 1); self.p.fill(m & ~under, ramp[0]); self.p.fill(m & ~np.roll(m, 1, 0) & (XX % 2 == 0), ramp[2])
        else: self.p.fill(m, ramp[1])
    def cut(self, pts, c, plain=False): self.solid(self.p.mask([q[:2] for q in pts]), c)
    def blob(self, pts, c, plain=False): self.cut(spline(pts, 8, True), c)
    def oval(self, x, y, rx, ry, c, plain=False, n=9):
        if max(rx, ry) < .8: self.p.px(round(x), round(y), RAMP[c][1])
        else: self.solid(self.p.oval(round(x), round(y), rx - .2, ry - .2), c)
    def brush(self, pts, c, plain=False):
        s = spline(pts, 8); wide = max(q[2] for q in pts); m = self.p.line([q[:2] for q in s], 2 if 1.5 < wide else 1)
        if wide > 1.7:
            for x, y, w in s:
                if w > 1.5: m |= self.p.oval(x, y, w / 2 - .5, w / 2 - .5)
        self.solid(m, c) if wide > 3.4 else self.p.fill(m, RAMP[c][1])
    def land(self, tops, c, plain=False):
        s = spline([(-8, tops[0][1])] + tops + [(128, tops[-1][1])], 8); xs, ys = [q[0] for q in s], [q[1] for q in s]
        self.p.ground(lambda x: float(np.interp(x, xs, ys)), *RAMP[c], seed=int(tops[0][1] * 7), n=34)
    def wave(self, y, amp, long, ph, c, crest=None): self.p.water(y, *RAMP[c], RAMP[crest or c][2], ph, amp, long)
    def water(self, y, c='blue', crest='sky', amp=1.6): self.p.water(y, *RAMP[c], 'b3' if crest == 'sky' else 'w', int(y), amp, 8)
    def ripples(self, c, n, low, high, seed=1):
        r = random.Random(seed)
        for i in range(n): x, y = r.randrange(118), round(r.uniform(low, high)); self.p.fill(self.p.box(x, y, x + r.randrange(3, 8), y), RAMP[c][1])
    def stars(self, seed, n, low=76, high=236, c='sand'): self.p.stars(seed, n // 2 + 6, low, high)
    def cloud(self, x, y, c='cream', s=1): self.p.cloud(round(x), round(y), RAMP[c][1], RAMP[c][0], s)
    def glow(self, x, y, r, c='gold', n=0):
        d = np.hypot(XX - x, YY - y) / r; low = (YY < 74) & (self.p.a == self.sky); dark, mid, _ = RAMP[c]          # behind everything already drawn
        self.p.fill((d < 1.45 - DOTS * .8) & low, {'gold': 'e3', 'cream': 's2', 'sky': 'n2'}.get(c, dark)); self.p.fill((d < 1.05 - DOTS * .55) & low, mid if c != 'gold' else 'y1')
    def sheep(self, x, y, s=1, flip=1, seed=1):
        if s < .6: self.oval(x, y + 3, 4, 2.6, 'cream'); self.p.fill(self.p.box(x + (3 if flip > 0 else -5), y + 3, x + (5 if flip > 0 else -3), y + 5), 'e0'); [self.p.px(x + a, y - d, 'e0') for a in (-2, 2) for d in (0, 1)]
        else: self.p.art(round(x) - 12, round(y) - 4, pixel.SHEEP, pixel.SHEEP_C, flip < 0)
    def who(self, x, y, robe='red', pose='stand', head='cloth', s=1, f=1, hair='cream'):
        d, m, l = RAMP[robe]; hc = RAMP[hair]; small = s < .78
        c = dict(h='e4', H='e5', f='e3', k='e0', b='e1', r=d, R=m if robe != 'cream' else 'w', c='y1' if robe not in ('gold', 'ochre') else 'r2')
        if robe == 'cream': c['r'] = 's2'
        if head in ('hair', 'bald', 'crown', 'halo'): c.update(h='e0', H='e1')
        if head == 'helmet': c.update(h='s1', H='s2', b='e3')
        if head == 'mitre': c.update(h='s2', H='w')
        if head in ('veil', 'hair'): c.update(b='e3')
        if head == 'veil': c.update(h=hc[0] if hair != 'cream' else 'e4', H=hc[1] if hair != 'cream' else 'e5')
        if small: rows = SMALLUP if pose == 'up' else SMALL
        else: rows = {'up': pixel.RAISED, 'kneel': KNEEL, 'sit': KNEEL, 'pray': KNEEL, 'point': POINT}.get(pose, pixel.PERSON)
        if small and pose in ('kneel', 'sit', 'pray'): rows = rows[:8] + rows[-2:]
        rows = [r.ljust(max(map(len, rows)), '.') for r in rows]
        if s > 1.12: n, m = round(len(rows) * s), round(len(rows[0]) * s); rows = [''.join(rows[int((j + .5) / s)][min(len(rows[0]) - 1, int((i + .5) / s))] for i in range(m)) for j in range(min(n, int(len(rows) * s)))]
        big = max(1, s if s > 1.12 else 1); wide = max(map(len, rows)); x0 = round(x) - (round(6 * big) if not small and pose != 'up' else wide // 2)
        if f < 0: x0 = round(x) - (wide - round(6 * big) if not small and pose != 'up' else wide // 2)
        top = round(y) + len(rows); cx = x0 + (wide // 2 if small or pose == 'up' else round((3.4 if pose in ('kneel', 'sit', 'pray') else 5.4) * big - .4) if f > 0 else wide - 2 - round((3.4 if pose in ('kneel', 'sit', 'pray') else 5.4) * big - .4))
        if head == 'halo': self.p.fill(self.p.oval(cx + .5, top - 3, 6 if not small else 4, 6 if not small else 4), 'y2')
        self.p.art(x0, round(y), rows, c, f < 0); u = 1 if small else round(2 * big)
        if head == 'crown':
            self.p.fill(self.p.box(cx - u, top - 1, cx + u + (not small), top), 'y1')
            for q in (-u, 0, u + (not small)): self.p.px(cx + q, top + 1, 'y2')
        if head == 'mitre': self.p.fill(self.p.box(cx - u, top - 1, cx + u + 1, top + 2), 'w'); self.p.fill(self.p.box(cx - u, top - 1, cx + u + 1, top - 1), 'y1')
        if head == 'helmet': self.p.fill(self.p.box(cx - u, top, cx + u + 1, top + 1), 'r2')

def at(x, y, s=1, f=1): return lambda *pts: [(x + f * a * s, y + b * s, *(k * s for k in w)) for a, b, *w in pts]
def box(p, x, y, w, h, c): p.cut([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], c)
def bar(p, a, b, w, c): p.brush([(*a, w), ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, w), (*b, w)], c)

# --- things ------------------------------------------------------------------
def flame(p, x, y, s=1, cs=('red', 'ochre', 'gold')):
    for k, c in zip((1, .7, .42), cs): k *= s; p.blob([(x - 5 * k, y), (x - 6.4 * k, y + 8 * k), (x - 2.4 * k, y + 13 * k), (x - .4 * k, y + 23 * k), (x + 3.4 * k, y + 14 * k), (x + 6.2 * k, y + 8 * k), (x + 5 * k, y)], c)
def sun(p, x, y, r, c='gold', rays=True, ray='ochre'):
    if rays:
        for i in range(16): a = i * math.pi / 8 + .1; l = 1.6 if i % 2 else 1.42; p.brush([(x + r * 1.2 * math.cos(a), y + r * 1.2 * math.sin(a), 1.4), (x + r * l * math.cos(a), y + r * l * math.sin(a), .5)], ray)
    p.oval(x, y, r, r, c, n=13)
def moon(p, x, y, r, c='gold'): p.blob([(x + r * math.cos(a), y + r * math.sin(a)) for a in np.linspace(.9, 5.4, 9)] + [(x - r * .1, y - r * .45), (x - r * .25, y + r * .25)], c)
def star(p, x, y, r=5, c='gold', n=8):
    pts = []
    for i in range(n * 2): a = i * math.pi / n + math.pi / 2; k = r if i % 4 == 0 else r * .62 if i % 2 == 0 else r * .26; pts.append((x + k * math.cos(a), y + k * math.sin(a)))
    p.cut(pts, c, True)
def tree(p, x, y, s=1, kind='round', c='green', trunk='dark'):
    t = at(x, y, s)
    if kind == 'cypress': p.blob(t((-3, 0), (-2.6, 12), (0, 25), (2.6, 12), (3, 0)), c); return
    if kind == 'palm':
        p.brush(t((0, 0, 2.6), (1, 12, 2.1), (-.4, 25, 1.8)), 'brown')
        for a, b in ((-12, 21), (-9, 29), (0, 34), (9, 30), (12, 21)): p.brush(t((-.4, 25, 1.6), (a * .6, (b + 27) / 2 + 2, 3), (a, b - 2, .4)), c)
        for q in (-2, 1.4): p.oval(*t((q, 23.4))[0], 1.2 * s, 1.4 * s, 'ochre', n=6)
        return
    p.brush(t((0, 0, 3.4), (.6, 7, 2.6), (0, 14, 2)), trunk); p.brush(t((0, 9, 1.8), (-5, 15, 1.3), (-7, 19, .5)), trunk); p.brush(t((0, 10, 1.8), (5, 15, 1.3), (8, 20, .5)), trunk)
    if kind == 'bare': p.brush(t((0, 13, 1.8), (-1, 20, 1.2), (-3, 26, .4)), trunk); p.brush(t((0, 16, 1.4), (3, 22, 1), (3.6, 27, .3)), trunk); p.brush(t((-5, 15, 1), (-9, 15.6, .8), (-12, 18, .3)), trunk); p.brush(t((5, 15, 1), (10, 15, .8), (12.6, 17, .3)), trunk); return
    p.blob(t((-13, 17), (-10, 25), (-4, 30), (4, 30), (11, 25), (13.4, 18), (8, 13.4), (0, 15), (-8, 13)), c)
    for a, b in ((-6, 22), (2, 25), (6, 19), (-2, 18)): p.brush(t((a - 2, b, .3), (a, b + 1.2, .9), (a + 2, b, .3)), 'moss' if c != 'moss' else 'green')
def fruit(p, x, y, s=1, c='red'):
    for a, b in ((-8, 19), (-3, 24), (3, 20), (8, 23), (5, 27), (-7, 25), (0, 16.6)): p.oval(x + a * s, y + b * s, 1.3 * s, 1.4 * s, c, n=7)
def mount(p, x, y, w, h, c='slate', snow=None):
    p.cut([(x - w, y), (x - w * .55, y + h * .52), (x - w * .3, y + h * .6), (x - w * .06, y + h), (x + w * .1, y + h * .96), (x + w * .36, y + h * .55), (x + w * .6, y + h * .4), (x + w, y)], c)
    if snow: p.cut([(x - w * .2, y + h * .76), (x - w * .06, y + h), (x + w * .1, y + h * .96), (x + w * .24, y + h * .73), (x + w * .1, y + h * .8), (x, y + h * .7), (x - w * .1, y + h * .8)], snow)
def house(p, x, y, w, h, c='sand', lit='gold', dome=False, door=True):
    if dome: p.oval(x + w / 2, y + h, w * .42, w * .34, c)
    box(p, x, y, w, h, c)
    if door: p.cut([(x + w * .38, y), (x + w * .38, y + h * .36), (x + w * .5, y + h * .44), (x + w * .64, y + h * .36), (x + w * .64, y)], 'dark')
    for a in (.16, .7): box(p, x + w * a, y + h * .62, max(1.6, w * .14), max(2.2, h * .16), lit)
def city(p, y, x0=0, x1=120, top=26, cs=('sand', 'clay', 'stone'), seed=1, lit='dark'):
    r = random.Random(seed); x = x0; i = 0
    while x < x1 - 5:
        w = min(r.uniform(9, 14), x1 - x); house(p, x, y, w, top * r.uniform(.55, 1), cs[i % len(cs)], lit, i % 3 == 1, False); x += w - .5; i += 1
def wall(p, x, y, w, h, c='sand', teeth=True, gate=None, line='brown'):
    if teeth:
        n = max(2, int(w / 7))
        for i in range(n): box(p, x + i * w / n, y + h - .6, w / n * .56, 3.6, c)
    box(p, x, y, w, h, c)
    for j in range(1, int(h / 5) + 1):
        yy = y + j * 5 - 1.4
        if yy < y + h - 1: p.brush([(x + 1, yy, .3), (x + w / 2, yy + .3, .7), (x + w - 1, yy, .3)], line)
        for k in range(int(w / 9)): xx = x + 4 + k * 9 + j % 2 * 4; xx < x + w - 1 and p.brush([(xx, yy - 3.6, .6), (xx, yy, .6)], line)
    if gate: gw, gh = gate; m = x + w / 2; p.cut([(m - gw, y), (m - gw, y + gh * .7), (m - gw * .6, y + gh * .95), (m, y + gh), (m + gw * .6, y + gh * .95), (m + gw, y + gh * .7), (m + gw, y)], 'ink')
def temple(p, x, y, s=1, c='cream', roof='gold', door='ink'):
    t = at(x, y, s); p.cut(t((-28, 0), (28, 0), (26, 4), (-26, 4)), 'stone'); p.cut(t((-22, 4), (22, 4), (22, 32), (-22, 32)), c); p.cut(t((-25, 32), (25, 32), (25, 37), (-25, 37)), roof)
    for a in (-18, -10, 10, 18): p.cut(t((a - 2, 4), (a + 2, 4), (a + 1.7, 30), (a - 1.7, 30)), 'sand'); p.cut(t((a - 2.8, 29), (a + 2.8, 29), (a + 2.8, 32), (a - 2.8, 32)), roof)
    p.cut(t((-5, 4), (5, 4), (5, 25), (-5, 25)), door)
def altar(p, x, y, s=1, fire=True, c='stone'):
    if fire: flame(p, x, y + 11 * s, .9 * s)
    t = at(x, y, s); p.cut(t((-11, 0), (11, 0), (10, 12), (-10, 12)), c)
    for a, b, l in ((-9, 4, 8), (1, 5, 8), (-6, 8.4, 7), (3, 9, 6), (-2, 1.6, 6)): p.brush(t((a, b, .4), (a + l / 2, b + .4, .9), (a + l, b, .4)), 'slate')
def lines(p, x, y, w, rows, gap=3.2, c='ink', first='red', slant=0):
    r = random.Random(int(x + y))
    for i in range(rows):
        a, end = x + slant * i, x + w + slant * i
        while a < end - 1.6: n = min(r.uniform(2.6, 7), end - a); p.brush([(a, y - i * gap, .5), (a + n / 2, y - i * gap + .2, .9), (a + n, y - i * gap, .5)], first if i == 0 and a < x + 4 else c); a += n + 1.8
def scroll(p, x, y, w=40, h=22, rows=5, rod='brown'):
    box(p, x, y, w, h, 'cream'); lines(p, x + 4, y + h - 4, w - 8, rows, (h - 6) / max(rows, 1))
    for a in (x, x + w): bar(p, (a, y - 1.6), (a, y + h + 1.6), 4.4, 'sand'); [p.oval(a, b, 1.7, 1.7, rod, n=7) for b in (y - 3, y + h + 3)]
def letter(p, x, y, w=30, h=20, rows=4, seal=True):
    box(p, x, y, w, h, 'cream'); p.cut([(x + w - 6, y + h), (x + w, y + h), (x + w, y + h - 6)], 'sand'); lines(p, x + 3, y + h - 4, w - 8, rows, (h - 5) / max(rows, 1))
    if seal: p.oval(x + w - 5, y + 3.6, 2.6, 2.6, 'red', n=8)
def quill(p, x, y, s=1, c='cream'): t = at(x, y, s); p.blob(t((2, 6), (3, 15), (9, 24), (12, 26), (11, 17), (6, 8)), c); p.brush(t((0, 0, .8), (5, 12, .8), (11, 25, .4)), 'dark')
def jar(p, x, y, s=1, c='clay', band='red'):
    t = at(x, y, s); p.blob(t((-3, 0), (-6.4, 6), (-6, 12), (-2.6, 16), (2.6, 16), (6, 12), (6.4, 6), (3, 0)), c); p.cut(t((-2.6, 15), (2.6, 15), (3.4, 20), (-3.4, 20)), c)
    p.brush(t((3, 18.6, 1), (7, 16, 1.1), (5.8, 11.6, .9)), c); p.brush(t((-6, 9, .6), (0, 8.2, 1.4), (6, 9, .6)), band)
def cup(p, x, y, s=1, c='gold'): t = at(x, y, s); p.blob(t((-7, 20), (-6.4, 13), (-2, 9.6), (2, 9.6), (6.4, 13), (7, 20)), c); p.oval(x, y + 20 * s, 6.6 * s, 1.5 * s, 'wine'); p.brush(t((0, 9, 2), (0, 4, 1.8), (0, 1, 2)), c); p.blob(t((-5, 0), (0, 2.4), (5, 0)), c)
def bread(p, x, y, s=1): p.blob(at(x, y, s)((-8, 0), (-8, 4), (-3, 7), (3, 7), (8, 4), (8, 0)), 'clay'); [p.brush(at(x, y, s)((a, 2.6, .4), (a + 1.6, 5.2, 1)), 'sand') for a in (-5, -1, 3)]
def basket(p, x, y, s=1, c='ochre'):
    t = at(x, y, s); p.cut(t((-9, 9), (9, 9), (6.6, 0), (-6.6, 0)), c)
    for b in (2.4, 5, 7.4): p.brush(t((-7.4, b, .5), (0, b - .4, .8), (7.4, b, .5)), 'brown')
def sword(p, x, y, s=1, a=90, c='stone'):
    q = math.radians(a - 90); t = lambda *P: [(x + (u * math.cos(q) - v * math.sin(q)) * s, y + (u * math.sin(q) + v * math.cos(q)) * s, *(k * s for k in w)) for u, v, *w in P]
    p.cut(t((-2, 9), (2, 9), (1.8, 38), (0, 43), (-1.8, 38)), c); p.brush(t((-6, 8.6, 2), (0, 8, 2.2), (6, 8.6, 2)), 'gold'); p.brush(t((0, 7, 2.2), (0, 1, 2.2)), 'brown'); p.oval(*t((0, 0))[0], 1.7 * s, 1.7 * s, 'gold', n=7)
def shield(p, x, y, r, c='red', rim='gold'): p.oval(x, y, r, r, rim, n=12); p.oval(x, y, r * .78, r * .78, c, n=11); p.oval(x, y, r * .24, r * .24, rim, n=8)
def harp(p, x, y, s=1, c='ochre'):
    t = at(x, y, s)
    for i in range(6): p.brush(t((-5 + i * 2.8, 6 - i * .3, .6), (-6 + i * 3.6, 27 - abs(i - 1) * 1.2, .6)), 'cream')
    p.brush(t((-7, 4, 3), (0, 1.4, 4), (9, 4, 3)), c); p.brush(t((-7, 4, 3), (-11, 16, 2.6), (-9, 29, 2.4)), c); p.brush(t((-9, 29, 2.4), (0, 27, 2.6), (8, 24, 2.4), (14, 27, 1.6)), c); p.brush(t((9, 4, 2.6), (13, 14, 2.2), (13, 26, 2)), c)
def horn(p, x, y, s=1, f=1, c='ochre'): t = at(x, y, s, f); p.brush(t((0, 0, 1.2), (8, 0, 2), (15, 3, 3.4), (20, 10, 5.4)), c); p.oval(*t((21, 11.6))[0], 3 * s, 2 * s, 'dark'); p.brush(t((6, -1, 1), (6.4, 1.4, 1)), 'red')
def trumpet(p, x, y, s=1, f=1, c='gold'): t = at(x, y, s, f); p.brush(t((0, 0, 1.2), (12, 5, 1.7), (22, 9.4, 2.4)), c); p.cut(t((21, 11.4), (22, 7.4), (31, 7.4), (28, 17.4)), c)
def crown(p, x, y, s=1, c='gold'):
    t = at(x, y, s); p.cut(t((-13, 0), (13, 0), (15, 17), (7.4, 8.6), (0, 20), (-7.4, 8.6), (-15, 17)), c); p.brush(t((-12.6, 2.4, 2), (0, 1.8, 2.4), (12.6, 2.4, 2)), 'ochre')
    for a, b, k in ((-15, 18, 'red'), (0, 21, 'blue'), (15, 18, 'red'), (-7, 2.2, 'red'), (0, 1.8, 'blue'), (7, 2.2, 'red')): p.oval(*t((a, b))[0], 1.7 * s, 1.7 * s, k, n=7)
def anchor(p, x, y, s=1, c='stone'):
    t = at(x, y, s); p.brush(t((0, 2, 3.4), (0, 20, 3), (0, 34, 3)), c); p.brush(t((-9, 29, 2.6), (0, 28.6, 3), (9, 29, 2.6)), c); p.brush(t((-16, 13, 1), (-12, 5, 3), (0, 1, 4), (12, 5, 3), (16, 13, 1)), c)
    for q in (-1, 1): p.cut(t((q * 19, 10), (q * 16, 18), (q * 11, 11)), c)
    p.oval(*t((0, 38))[0], 4.4 * s, 4.4 * s, c); p.oval(*t((0, 38))[0], 2 * s, 2 * s, 'deep')
def heart(p, x, y, s=1, c='red'): p.blob(at(x, y, s)((0, 0), (-7, 7), (-12, 15), (-10.4, 21), (-5, 22.6), (0, 18), (5, 22.6), (10.4, 21), (12, 15), (7, 7)), c)
def cross(p, x, y, s=1, c='cream'): t = at(x, y, s); p.brush(t((0, 0, 4), (0, 18, 3.8), (0, 38, 4)), c); p.brush(t((-13, 26.6, 3.6), (0, 26, 3.8), (13, 26.8, 3.6)), c)
def chain(p, x, y, n, dx=6, dy=0, c='slate'):
    for i in range(n): a, b = x + i * dx, y + i * dy; p.oval(a, b, 3.8, 2.7, c, n=9); p.oval(a, b, 1.9, 1.1, 'ink', n=7)
def ladder(p, a, b, w=9, c='gold', n=9):
    for q in (-w / 2, w / 2): bar(p, (a[0] + q, a[1]), (b[0] + q * .6, b[1]), 2, c)
    for i in range(n): k = (i + .6) / n; x, y = a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k; q = w / 2 * (1 - .4 * k); p.brush([(x - q, y, 1.3), (x + q, y, 1.3)], c)
def throne(p, x, y, s=1, c='gold', seat='red'): t = at(x, y, s); p.cut(t((-13, 0), (13, 0), (13, 4), (-13, 4)), 'stone'); p.blob(t((-9, 5), (-9, 30), (-5, 38), (0, 41), (5, 38), (9, 30), (9, 5)), c); p.cut(t((-6, 10), (6, 10), (6, 30), (0, 35), (-6, 30)), seat); p.cut(t((-11, 4), (11, 4), (11, 14), (7, 14), (7, 11), (-7, 11), (-7, 14), (-11, 14)), c)
def well(p, x, y, s=1): t = at(x, y, s); p.cut(t((-11, 0), (11, 0), (11, 10), (-11, 10)), 'stone'); p.oval(x, y + 10 * s, 11 * s, 2.8 * s, 'slate'); p.oval(x, y + 10 * s, 8 * s, 1.7 * s, 'deep'); [p.brush(t((a, b, .4), (a + 3, b + .3, .9), (a + 6, b, .4)), 'slate') for a, b in ((-9, 3), (0, 3), (-5, 6), (4, 6))]
def boat(p, x, y, s=1, f=1, sail='cream', c='brown', oars=False):
    t = at(x, y, s, f)
    if sail: p.brush(t((-2, 6, 2), (-3, 24, 1.8), (-4, 42, 1.2)), 'dark'); p.cut(spline(t((-1, 14), (-12, 20), (-17, 38), (-2, 36), (13, 39), (12, 23)), 9, True), sail)
    p.blob(t((-34, 17), (-26, 3), (-10, -4), (14, -3), (28, 5), (36, 20), (22, 11), (0, 8), (-20, 10)), c); p.brush(t((-29, 11, .4), (-12, 3, 1.1), (12, 3, 1.1), (30, 13, .4)), 'sand')
    if oars: [p.brush(t((a, 5, 1), (a - 8, -7, 1.3)), 'sand') for a in (-14, -2, 10)]
def lampstand(p, x, y, s=1, c='gold', n=3):
    t = at(x, y, s); p.cut(t((-8, 0), (8, 0), (4, 4), (-4, 4)), c); p.brush(t((0, 3, 2.4), (0, 16, 2), (0, 31, 2)), c)
    for i in range(1, n + 1): r = i * 6; [p.brush(t((0, 24 - r, 1.8), (q * r * .72, 25.6 - r * .8, 1.8), (q * r, 31, 1.6)), c) for q in (-1, 1)]
    for i in range(-n, n + 1): p.cut(t((i * 6 - 2, 31), (i * 6 + 2, 31), (i * 6 + 1.2, 33.4), (i * 6 - 1.2, 33.4)), c); flame(p, x + i * 6 * s, y + 33.4 * s, .3 * s, ('ochre', 'gold', 'cream'))
def oillamp(p, x, y, s=1, f=1, c='clay'): t = at(x, y, s, f); p.blob(t((-10, 7), (-7, 1), (2, -1), (9, 3), (15, 7.4), (13, 10), (6, 9), (-4, 11)), c); p.brush(t((-9, 8, 1.6), (-14, 8, 1.6), (-13, 3.4, 1.6), (-8, 3, 1.4)), c); p.oval(*t((-1, 9.8))[0], 3 * s, 1 * s, 'ink'); flame(p, x + f * 13.6 * s, y + 9.6 * s, .62 * s, ('ochre', 'gold', 'cream'))
def tablets(p, x, y, s=1, c='stone'):
    for q in (-1, 1): t = at(x + q * 8.4 * s, y, s); p.blob(t((-7.4, 0), (-7.4, 16), (-6, 23), (0, 26), (6, 23), (7.4, 16), (7.4, 0)), c); lines(p, x + (q * 8.4 - 5) * s, y + 20 * s, 10 * s, 5, 3.8 * s, 'slate', 'slate')
def lily(p, x, y, s=1, c='cream', h=14):
    p.brush([(x, y, .9), (x + .4, y + h * s, .8)], 'leaf' if p.pix else 'green'); p.brush([(x, y + 2, .5), (x - 3 * s, y + 6 * s, 1.5), (x - 4 * s, y + 9 * s, .3)], 'green')
    for a in (-.9, 0, .9): p.brush([(x + .4, y + h * s, .7), (x + .4 + 2 * s * math.sin(a), y + (h + 2.4) * s, 2), (x + .4 + 4.8 * s * math.sin(a), y + h * s + 5 * s * math.cos(a), .4)], c)
    p.oval(x + .4, y + (h + 2) * s, .7, .9, 'ochre', n=6)
def grapes(p, x, y, s=1, c='wine'):
    for j, n in enumerate((4, 5, 4, 3, 2, 1)):
        for i in range(n): p.oval(x + (i - (n - 1) / 2) * 3.8 * s, y - j * 3.4 * s, 2.1 * s, 2.1 * s, c, n=8)
    p.blob(at(x, y, s)((-7, 3), (-4, 7), (0, 5), (5, 8), (7, 3), (1, 1.4)), 'green'); p.brush(at(x, y, s)((0, 4, 1), (1, 9, .9)), 'dark')
def vine(p, x, y, w=60, h=30, bunches=4):
    p.brush([(x, y, 3), (x + 3, y + h * .5, 2.4), (x + 2, y + h, 2)], 'brown'); p.brush([(x + 2, y + h, 2), (x + w * .5, y + h + 3, 1.6), (x + w, y + h, .8)], 'brown')
    for i in range(bunches): xx = x + 12 + i * (w - 12) / bunches; p.blob([(xx - 9, y + h + 3), (xx - 5, y + h + 8), (xx, y + h + 6), (xx + 2, y + h + 1), (xx - 4, y + h - 2)], 'green' if i % 2 else 'moss'); grapes(p, xx, y + h - 6, .75, ('wine', 'red')[i % 2] if not p.pix else ('wine', 'red')[i % 2])
def wheat(p, x, y, h=20, c='gold'):
    p.brush([(x, y, .8), (x + .6, y + h * .6, .8), (x + 1.4, y + h, .5)], 'ochre'); [p.oval(x + 1.2 + (-1 if j % 2 else 1), y + h - 3 + j * 2, .95, 1.5, c, n=6) for j in range(4)]
def sheaf(p, x, y, s=1):
    for i in range(-5, 6): p.brush(at(x, y, s)((i * 1.2, 0, .9), (i * .4, 10, 1), (i * 1.7, 24 - abs(i) * .6, 1)), ('gold', 'sand', 'ochre')[i % 3]); [p.oval(x + (i * 1.7 + (.8 if j % 2 else -.8)) * s, y + (22 - abs(i) * .6 + j * 2) * s, 1 * s, 1.4 * s, 'gold', n=6) for j in range(3)]
    p.brush(at(x, y, s)((-3.6, 9.6, 1.6), (0, 8.8, 2.2), (3.6, 9.6, 1.6)), 'red')
def tent(p, x, y, s=1, c='sand', stripe='red'):
    t = at(x, y, s); p.cut(t((-17, 0), (-9, 14), (0, 23), (9, 14), (17, 0)), c); p.brush(t((0, 22.6, .8), (-8, 11, 2), (-11, 0, 2.6)), stripe); p.brush(t((0, 22.6, .8), (8, 11, 2), (11, 0, 2.6)), stripe); p.cut(t((-5, 0), (0, 16), (5, 0)), 'ink'); p.brush(t((0, 21, .9), (.4, 26, .7)), 'dark')
def rock(p, x, y, w, h, c='stone'): p.blob([(x - w, y), (x - w * .8, y + h * .6), (x - w * .2, y + h), (x + w * .4, y + h * .86), (x + w * .9, y + h * .4), (x + w, y)], c); p.brush([(x - w * .4, y + h * .5, .3), (x, y + h * .62, .9), (x + w * .3, y + h * .46, .3)], 'slate' if c != 'slate' else 'ink')
def hand(p, x, y, s=1, c='clay', sleeve='blue'):
    """An open hand from the left, palm up."""
    t = at(x, y, s); p.cut(t((-26, -3), (-6, -4), (-6, 6), (-26, 9)), sleeve); p.blob(t((-8, -3), (2, -6), (12, -4), (16, -1), (14, 3), (4, 4), (-8, 5)), c)
    for b, l in ((-3.6, 11), (-1.2, 13), (1.4, 12)): p.brush(t((10, b, 2.6), (17, b + .6, 2.4), (13 + l, b + 2.4, 1.8)), c)
    p.brush(t((2, 3, 3), (6, 8, 2.6), (10, 11, 1.8)), c)
def road(p, x, y, w=30, to=None, top=36, c='sand'): to = x if to is None else to; p.cut([(x - w / 2, y), (x + w / 2, y), (to + (x - to) * .3 + w * .16, y + (top - y) * .6), (to + 1.6, top), (to - 1.6, top), (to + (x - to) * .3 - w * .16, y + (top - y) * .6)], c)
def fire(p, x, y, s=1): flame(p, x, y + 2 * s, s); bar(p, (x - 9 * s, y), (x + 8 * s, y + 3.6 * s), 2.4 * s, 'brown'); bar(p, (x + 9 * s, y), (x - 8 * s, y + 3.6 * s), 2.4 * s, 'dark')
def wings(p, x, y, s=1, c='cream'):
    """Behind a person whose feet are at x, y."""
    for q in (-1, 1): p.blob(at(x, y, s, q)((1, 17), (6, 24), (12, 31), (16, 30), (15, 20), (11, 11), (7, 5), (3, 10)), c); [p.brush(at(x, y, s, q)((4, b, .3), (9, b + 3, .9), (13, b + 4 - i * 2, .3)), 'sand') for i, b in enumerate((19, 14, 9))]
def angel(p, x, y, s=1, robe='gold', pose='stand', f=1): wings(p, x, y, s); p.who(x, y, robe, pose, 'hair', s, f)

# --- animals -----------------------------------------------------------------
def beast(p, x, y, s=1, f=1, kind='lion', c=None):
    """Seen from the side, looking to the right."""
    c = c or dict(lion='ochre', horse='brown', donkey='slate', cow='clay', deer='clay', wolf='slate', camel='sand', goat='cream', ram='cream')[kind]; t = at(x, y, s, f); o = lambda a, b, rx, ry, k, n=8: p.oval(*t((a, b))[0], rx * s, ry * s, k, n=n)
    tall = dict(horse=3, deer=2, camel=5, donkey=.6).get(kind, 0); hoof = 'ink' if kind != 'lion' else c; back = 'dark' if c not in ('dark', 'ink') else 'ink'
    for a in (-7, 6): p.brush(t((a + 2, 9 + tall, 2.4), (a + 2.6, 4, 1.8), (a + 2.2, 0, 1.6)), back if kind != 'lion' else 'clay')
    if kind == 'lion': p.brush(t((-10, 13, 1.6), (-16, 14, 1.4), (-17, 21, 1.2)), c); o(-17, 22.4, 1.8, 2, 'brown')
    elif kind in ('horse', 'donkey'): p.brush(t((-10, 15 + tall, 1.4), (-14, 13 + tall, 2), (-14.6, 5 + tall, .8)), 'ink')
    else: p.brush(t((-10, 14 + tall, .9), (-12.4, 9 + tall, .8)), back)
    if kind == 'camel': p.blob(t((-6, 17), (-3, 25), (2, 25), (5, 18)), c)
    p.blob(t((-11, 9 + tall), (-10.6, 15 + tall), (-4, 16.4 + tall), (4, 16 + tall), (10, 16.4 + tall), (11, 10 + tall), (5, 7 + tall), (-5, 7.4 + tall)), c)
    for a in (-8.6, 7.6): p.brush(t((a, 10 + tall, 3), (a - .4, 4.6, 2), (a, .6, 1.9)), c); p.brush(t((a - .8, .2, 1.5), (a + 1.2, .2, 1.5)), hoof)
    if kind == 'lion':
        p.blob(t(*[(13 + (7.6 if i % 2 else 6.4) * math.cos(i * math.pi / 7), 17 + (8.4 if i % 2 else 7) * math.sin(i * math.pi / 7)) for i in range(14)]), 'brown'); o(14.6, 17, 4.4, 4.8, c); o(18, 15.4, 2.2, 1.8, 'sand'); o(19.6, 16.4, .9, .8, 'ink'); o(15.6, 18.8, .6, .7, 'ink'); return
    nx, ny = (15, 22 + tall) if kind in ('horse', 'deer') else (17, 27) if kind == 'camel' else (14, 17 + tall)
    p.brush(t((8, 13 + tall, 5.6), ((8 + nx) / 2 + 1, (13 + tall + ny) / 2 - (2 if kind == 'camel' else 0), 4.4), (nx, ny, 3.8)), c); p.blob(t((nx - 2, ny + 2), (nx + 2, ny + 2.6), (nx + 7.4, ny - 1.4), (nx + 7, ny - 3.8), (nx + 2, ny - 2.8), (nx - 2, ny - 2)), c); o(nx + 2, ny + .6, .6, .7, 'ink')
    if kind in ('cow',): p.brush(t((nx, ny + 2, 1.3), (nx - 1, ny + 6, 1), (nx + 2, ny + 7, .4)), 'cream'); p.brush(t((nx + 2.4, ny + 2, 1.3), (nx + 5, ny + 5, 1), (nx + 4, ny + 7, .4)), 'cream')
    elif kind == 'deer': [p.brush(t((nx + a, ny + 2, 1), (nx + a * 2 - 2, ny + 8, .9), (nx + a * 4 - 2, ny + 13, .4)), 'brown') or p.brush(t((nx + a * 2 - 2, ny + 7, .8), (nx + a * 2 + 2, ny + 11, .3)), 'brown') for a in (-1, 1.4)]
    elif kind in ('ram', 'goat'): p.brush(t((nx, ny + 2, 1.8), (nx - 5, ny + 4, 1.8), (nx - 6, ny - 1, 1.6), (nx - 2, ny - 1, .8)) if kind == 'ram' else t((nx, ny + 2, 1.4), (nx - 3, ny + 7, .9), (nx - 6, ny + 8, .3)), 'ochre' if kind == 'ram' else 'brown')
    else: h = 6.6 if kind == 'donkey' else 3.6; [p.brush(t((nx + a, ny + 1.6, 1.5), (nx + a - 1, ny + 1.6 + h, .7)), c) for a in (-.6, 1.4)]
    if kind == 'horse': p.brush(t((nx - 1, ny + 3, 1.6), (nx - 5, ny - 2, 2.4), (6, 17 + tall, 1.4)), 'ink')
    if kind == 'donkey': o(nx + 6.6, ny - 2.6, 1.4, 1.2, 'cream')
def bird(p, x, y, s=1, f=1, c='cream', up=True):
    t = at(x, y, s, f); p.blob(t((-10, 1), (-4, 3.6), (3, 3.4), (7, 4.4), (8.4, 2), (4, -1.6), (-3, -1.4)), c); w = 1 if up else -1
    p.blob(t((-3, 2), (-7, 2 + 10 * w), (-3, 2 + 9.4 * w), (3, 2)), c); p.cut(t((8, 3.4), (11, 2), (8, 1.6)), 'ochre'); p.oval(*t((6.4, 3))[0], .5 * s, .5 * s, 'ink', n=6)
def eagle(p, x, y, s=1, c='brown'):
    t = at(x, y, s)
    for q in (-1, 1): u = at(x, y, s, q); p.blob(u((1, 5), (10, 13), (22, 16), (33, 12), (29, 7), (24, 7), (21, 2), (16, 3), (12, -2), (3, -3)), c); [p.brush(u((a, b, .3), (a + 3, b + 3.4, 1), (a + 5, b + 5.6, .3)), 'sand') for a, b in ((7, 1), (13, 3.6), (19, 5.4))]
    p.blob(t((-4, 4), (-3.4, -6), (-5, -13), (5, -13), (3.4, -6), (4, 4)), c); p.oval(x, y + 7 * s, 3.6 * s, 3.8 * s, 'cream'); p.cut(t((2.6, 8), (7, 5.6), (3, 5)), 'ochre'); p.oval(x + 1.4 * s, y + 7.8 * s, .7 * s, .7 * s, 'ink', n=6)
def fish(p, x, y, s=1, f=1, c='sky'): t = at(x, y, s, f); p.cut(t((-6, 0), (-13, 5), (-12, 0), (-13, -5)), c); p.blob(t((-8, 0), (0, 5), (8, 3), (11, 0), (8, -3), (0, -5)), c); p.oval(*t((7, 1))[0], .9 * s, .9 * s, 'ink', n=6); p.brush(t((3, 3, .5), (2, 0, .9), (3, -3, .5)), 'cream')
def snake(p, pts, c='moss', w=3): p.brush([(x, y, w * (.35 + .65 * i / max(1, len(pts) - 1))) for i, (x, y) in enumerate(pts)], c); x, y = pts[-1]; p.oval(x, y, w * .85, w * .7, c); p.oval(x + .6, y + .6, .6, .6, 'ink', n=6)
def vee(p, *at_): [p.brush([(x - 3.4, y + 1, .2), (x - 1.6, y + 1.8, .8), (x, y, .5), (x + 1.6, y + 1.8, .8), (x + 3.4, y + 1, .2)], 'slate') for x, y in at_]

# --- the catalogue -----------------------------------------------------------
BOOKS = 'Gen Exo Lev Num Deu Jos Jdg Rut 1Sa 2Sa 1Ki 2Ki 1Ch 2Ch Ezr Neh Est Job Psa Pro Ecc Sng Isa Jer Lam Eze Dan Hos Joe Amo Oba Jon Mic Nah Hab Zep Hag Zec Mal Mat Mar Luk Jhn Act Rom 1Co 2Co Gal Eph Php Col 1Th 2Th 1Ti 2Ti Tit Phm Heb Jas 1Pe 2Pe 1Jn 2Jn 3Jn Jud Rev'.split()
SCENES = {}
def scene(book, chapters='', sky='night', words=''):
    """chapters: '1-2,5' are the ones the picture tells, words: beginnings of words that call it."""
    def add(f):
        name = f'{book.lower()}-{f.__name__.strip("_").replace("_", "")}'; assert name not in SCENES, name
        told = [tuple(int(v) for v in (c.split('-') * 2)[:2]) for c in chapters.split(',') if c]; SCENES[name] = dict(draw=f, book=BOOKS.index(book) + 1, told=told, sky=sky, words=words); return f
    return add
def day_of(name): return SKIES[SCENES[name]['sky']][0] is not None
def draw_story(name, look):
    """Returns the picture on a clear background and the colour of its sky."""
    s = SCENES[name]; day, night, _, _ = SKIES[s['sky']]; p = Ink(day if look == 'day' else night, .8 if day and look != 'day' else 1)
    if look != 'day' and (day or s['sky'] in ('night', 'blue')): p.stars(7 + len(name), 40)
    s['draw'](p); return p
def draw_pixel(name, look, clear=False):
    s = SCENES[name]; _, _, day, night = SKIES[s['sky']]; p = Dot()
    if look == 'black': p.p.fill(YY >= 0, 'k')
    else: p.p.sky(*(day if look == 'day' else night or DARK_STEPS))
    if look != 'day' and (day or s['sky'] in ('night', 'blue', 'dusk', 'purple')): p.p.stars(5 + len(name), 34, 84)
    p.sky = p.p.a.copy(); s['draw'](p); drawn = p.p.a != p.sky
    if day and look != 'day': dim = np.array([pixel.I[pixel.DIM.get(n, n)] for n in pixel.N]); land = YY < 74; p.p.a[land] = dim[p.p.a[land]]
    return pixel.cut(p.p, drawn) if clear else p.p.image()
