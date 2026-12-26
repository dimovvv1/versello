"""App icons in the style of the Bible stories. Measures: the visible icon is 120 x 120, y goes up; Android needs 30 more on every side.
Run: .tools/art/bin/python -B tools/art/icons.py          draws all suggestions into design/icons
     .tools/art/bin/python -B tools/art/icons.py crownring     also puts that one into the app"""
import math, os, sys
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shapes import spline
from story import Print, U, W, H, rgb

class Icon(Print):
    BEND, HOLES = .55, .8
    def xy(self, pts): return [((x + 30) * 2 / 3 * U, H - (y + 30) * 2 / 3 * U) for x, y in pts]
    def land(self, tops, c, plain=False): self.cut(spline([(-36, tops[0][1])] + tops + [(156, tops[-1][1])]) + [(156, -36), (-36, -36)], c, plain)
    def wave(self, y, amp, long, ph, c, crest=None, thick=2):
        top = [(x, y + amp * math.sin(x / long + ph)) for x in range(-36, 158, 5)]
        self.cut(spline(top) + [(158, -36), (-36, -36)], c)
        if crest: self.brush([(x, v - 1, thick + thick * .5 * math.sin(x / long + ph)) for x, v in top], crest)
    def rays(self, x, y, r0, r1, n, c, w=2.4, a0=0, a1=2 * math.pi):
        for i in range(n):
            a = a0 + (a1 - a0) * i / n; r = r1 * (1 if i % 2 else .82)
            self.brush([(x + r0 * math.cos(a), y + r0 * math.sin(a), w * .4), (x + (r0 + r) / 2 * math.cos(a), y + (r0 + r) / 2 * math.sin(a), w), (x + r * math.cos(a), y + r * math.sin(a), w * .3)], c)
    def square(self): return self.finish().crop((0, 1080, 1080, 2160))     # with the edge for Android

def hull(p, x, y, s, c='brown', line='sand'):
    T = lambda pts: [(x + a * s, y + b * s, *(w * s for w in k)) for a, b, *k in pts]
    p.blob(T([(-46, 16), (-39, -4), (-22, -15), (22, -15), (39, -4), (47, 18), (30, 9), (0, 6), (-29, 9)]), c)
    p.brush(T([(-38, 6, .6), (0, -1.6, 2), (39, 7, .6)]), line); p.brush(T([(-33, -4, .5), (0, -9, 1.6), (33, -3.4, .5)]), 'dark')
def rainbow(p, x, y, r, w, colours=('red', 'ochre', 'gold', 'moss', 'sky')):
    for i, c in enumerate(colours): p.brush([(x + (r - w * .96 * i) * math.cos(a * math.pi / 12), y + (r - w * .96 * i) * math.sin(a * math.pi / 12), w) for a in range(-1, 14)], c)
def house(p, x, y, s):
    T = lambda pts: [(x + a * s, y + b * s, *(w * s for w in k)) for a, b, *k in pts]
    p.cut(T([(-21, 0), (21, -.6), (20, 18), (-20, 18.6)]), 'clay'); p.cut(T([(-28, 17), (0, 32), (28, 16.6)]), 'red'); p.brush(T([(-20, 20, .5), (0, 21.4, 1.4), (20, 19.6, .5)]), 'cream')
    for q in (-13, -2.6, 8): p.cut(T([(q, 5), (q + 6, 5), (q + 5.8, 14), (q + .2, 14)]), 'ink'); p.cut(T([(q + 1.2, 6), (q + 3, 6), (q + 3, 13), (q + 1.2, 13)]), 'gold')
def dove(p, x, y, s, c='cream', branch=True):
    T = lambda pts: [(x + a * s, y + b * s, *(w * s for w in k)) for a, b, *k in pts]
    p.blob(T([(-30, -14), (-14, -13), (4, -10), (16, 0), (24, 9), (31, 9), (33, 3), (26, -9), (12, -20), (-6, -21), (-20, -17)]), c)
    p.blob(T([(2, -10), (-14, 2), (-20, 20), (-15, 35), (-4, 26), (8, 14), (15, 0)]), c); p.blob(T([(10, -8), (4, 8), (10, 24), (20, 36), (24, 22), (20, 4)]), c)
    for q in (((-11, 24, .3), (-7, 10, 1.6), (2, -4, .4)), ((-15, 14, .3), (-10, 3, 1.4), (-2, -6, .4)), ((17, 25, .3), (15, 10, 1.5), (13, -2, .4))): p.brush(T(q), 'sand')
    p.oval(x + 27 * s, y + 5.4 * s, 1.5 * s, 1.5 * s, 'ink', n=7); p.cut(T([(31.6, 7.4), (39, 3.4), (32, 1.4)]), 'ochre')
    if branch:
        p.brush(T([(36, 5, 1.4), (40, -4, 1.8), (41, -14, .8)]), 'moss')
        for a, b, q in ((38, -1, 1), (40, -5, -1), (41, -9, 1), (41, -13, -1)): p.blob(T([(a, b), (a + q * 4, b + 3), (a + q * 9, b + 1), (a + q * 4, b - 2)]), 'moss')

def ark(p):
    rainbow(p, 60, 43, 49, 6.4); house(p, 60, 50, .92); hull(p, 60, 41, .92)
    p.wave(32, 3, 10, .4, 'blue', 'cream', 2.6); p.wave(15, 3, 9, 3, 'deep', 'sky', 2)
def book(p):
    rainbow(p, 60, 56, 40, 5); house(p, 60, 63, .6); hull(p, 60, 57, .66)
    top = [(x, 50 + 2.4 * math.sin(x / 7)) for x in range(12, 110, 6)]; p.cut(spline(top) + [(108, 34), (60, 28), (12, 34)], 'blue'); p.brush([(x, y, 2.6) for x, y in top], 'sky')
    p.cut(spline([(4, 22), (32, 19), (60, 9), (88, 19), (116, 22)]) + [(112, 14), (60, 1), (8, 14)], 'red')
    for q in (1, -1):
        X = lambda x: 60 + q * x
        p.cut([(X(a), b) for a, b in spline([(0, 36), (14, 42), (32, 42), (52, 38)])] + [(X(56), 20), (X(30), 20), (X(12), 17), (X(0), 10)], 'cream')
        for i in range(3): p.brush([(X(8), 32 - i * 5.4, .8), (X(26), 35.6 - i * 5.2, 2), (X(46), 33 - i * 4.6, .8)], 'clay')
    p.brush([(60, 36, 1.4), (60, 22, 2.2), (60, 9, 1.2)], 'sand')
def bush(p):
    p.land([(0, 26), (40, 30), (84, 25), (120, 29)], 'dark')
    for k, c in ((1, 'red'), (.77, 'ochre'), (.53, 'gold')):
        p.cut(spline([(60 + (x - 48) * k * 1.34, 22 + (y - 19) * k * 1.52) for x, y in ((24, 19), (18, 32), (24, 47), (28, 38), (32, 60), (38, 48), (46, 73), (52, 54), (60, 66), (63, 48), (72, 56), (73, 42), (79, 43), (76, 28), (70, 19))], 7, True), c)
    for s in ([(60, 14, 7), (59, 35, 5.6), (53, 52, 4), (54, 74, 1.4)], [(60, 28, 4.6), (43, 42, 3.4), (37, 60, 1.2)], [(60, 34, 4.6), (76, 46, 3.4), (79, 66, 1.2)], [(53, 52, 3), (43, 62, 2), (42, 70, .8)], [(58, 41, 3.2), (66, 58, 2.4), (65, 74, .9)]): p.brush(s, 'ink')
    for i, (x, y) in enumerate(((36, 62), (41, 72), (55, 78), (66, 78), (79, 69), (83, 58), (46, 56), (69, 62), (30, 52), (88, 48))):
        t = i * 1.1; a, b = math.cos(t), math.sin(t); p.blob([(x - 4.4 * a, y - 4.4 * b), (x - 2 * b, y + 2 * a), (x + 4.4 * a, y + 4.4 * b), (x + 2 * b, y - 2 * a)], 'green')
def whale(p):
    p.blob([(8, 52), (13, 76), (33, 91), (62, 89), (84, 74), (96, 58), (104, 62), (110, 82), (118, 78), (115, 56), (102, 40), (82, 27), (54, 20), (26, 23), (12, 36)], 'blue')
    p.blob([(12, 44), (38, 44), (66, 39), (88, 34), (74, 26), (52, 21), (28, 24), (15, 33)], 'cream')
    for i in range(6): p.brush([(22 + i * 10, 43, .5), (25 + i * 10, 34, 1.7), (32 + i * 9, 24 + i * .5, .5)], 'blue')
    p.brush([(10, 48, .6), (22, 46, 2), (35, 50, 2), (39, 54, .6)], 'ink'); p.oval(27, 62, 4.6, 4.6, 'cream'); p.oval(27.6, 61.6, 2.5, 2.7, 'ink', n=8)
    p.oval(64, 63, 19, 18, 'ink'); p.oval(64, 63, 16.6, 15.6, 'red')
    p.blob([(55, 51), (54, 61), (57, 68), (64, 68), (67, 61), (75, 56), (77, 51)], 'cream'); p.oval(62, 72, 3.8, 4.2, 'clay'); p.blob([(58, 71), (58, 77), (62, 79), (66.6, 76), (62, 75)], 'dark'); p.blob([(62, 70), (66, 70.6), (65.4, 65), (62.6, 65.6)], 'dark'); p.brush([(59, 64, 3.8), (67, 61, 3.2), (72, 67, 2.2)], 'cream'); p.brush([(72, 67, 2), (73, 71, 1.4)], 'clay')
def boat(p):
    p.wave(50, 7, 13, 2.8, 'blue', 'sky', 2.4); p.brush([(55, 34, 3.4), (52, 70, 3), (50, 104, 2)], 'dark')
    p.cut(spline([(56, 52), (32, 58), (22, 92), (50, 87), (82, 95), (78, 64)], 9, True), 'red'); p.brush([(30, 66, .6), (54, 63, 2.4), (77, 71, .6)], 'cream'); p.brush([(27, 79, .6), (52, 75, 2.4), (79, 83, .6)], 'cream')
    p.blob([(12, 60), (24, 36), (46, 25), (78, 27), (98, 42), (109, 66), (88, 50), (56, 43), (31, 47)], 'brown'); p.brush([(20, 49, .6), (48, 36, 2.2), (80, 38, 2.2), (102, 55, .6)], 'sand')
    p.wave(28, 6.4, 13, 1, 'deep', 'cream', 2.8); p.wave(10, 4, 11, 4, 'blue', 'sky', 2)
def star(p):
    for a, b, s in ((24, 88, 1.3), (96, 92, 1.5), (100, 68, 1), (18, 62, 1), (34, 104, 1), (84, 108, 1)): p.oval(a, b, s, s, 'sand', n=6)
    p.land([(0, 25), (60, 29), (120, 24)], 'dark')
    p.cut([(30, 18), (90, 18), (88, 50), (32, 50)], 'brown'); p.cut([(37, 18), (83, 18), (82, 47), (38, 47)], 'ochre'); p.cut([(46, 18), (74, 18), (68, 44), (52, 44)], 'gold')
    p.cut([(20, 47), (60, 70), (100, 47)], 'red'); p.brush([(31, 51, .8), (60, 66, 2.2), (89, 51, .8)], 'cream')
    for x, c, h, q in ((45, 'blue', 'sky', 1), (75, 'red', 'cream', -1)):
        p.blob([(x - 7, 17), (x - 5.6, 29), (x, 35), (x + 5.6, 29), (x + 7, 17)], c); p.oval(x + q * 1.6, 36.6, 4, 4.8, h); p.oval(x + q * 2.6, 36, 2.6, 3.2, 'clay'); p.brush([(x, 27, 3), (x + q * 7.4, 25.4, 2.2)], c)
    p.cut([(51, 27.6), (69.4, 27.6), (66, 18), (54.4, 18)], 'brown'); p.brush([(50, 28, 1.6), (60, 30.4, 3), (71, 28, 1.6)], 'cream'); p.oval(56.4, 31.8, 2.7, 2.5, 'clay'); p.oval(63, 30.8, 4.8, 2.3, 'cream')
    for i in range(8):
        a = i * math.pi / 4; l = 20 if i % 2 == 0 else 11; u = 3.2; p.cut([(60 + l * math.cos(a), 87 + l * math.sin(a)), (60 + u * math.cos(a + 1.57), 87 + u * math.sin(a + 1.57)), (60 - u * math.cos(a + 1.57), 87 - u * math.sin(a + 1.57))], 'gold')
    p.oval(60, 87, 5.6, 5.6, 'cream')
def lamp(p):
    p.rays(76, 73, 25, 40, 17, 'ochre', 3, -.55, 2 * math.pi - 1.3)
    p.cut([(32, 14), (76, 14), (66, 26), (42, 26)], 'red'); p.blob([(14, 37), (26, 25), (50, 21), (72, 28), (94, 41), (91, 48), (74, 46), (54, 52), (28, 50)], 'red')
    p.brush([(24, 47, 4.6), (11, 49, 4.6), (7, 38, 4.6), (19, 31, 4.2)], 'red'); [p.brush([(29 + i * 10, 38 - i % 2 * .6, .6), (32 + i * 10, 33, 1.8), (35 + i * 10, 38, .6)], 'cream') for i in range(5)]; p.oval(46, 50.6, 8, 2.2, 'ink')
    for i in range(5): p.oval(31 + i * 8.4, 42.6 - abs(i - 2) * .5, 1.3, 1.3, 'cream', n=7)
    for k, c in ((1, 'ochre'), (.68, 'gold'), (.38, 'cream')): p.blob([(86 - 8 * k, 47), (86 - 12 * k, 47 + 16 * k), (86 - 5 * k, 47 + 31 * k), (86 - 1 * k, 47 + 52 * k), (86 + 8 * k, 47 + 29 * k), (86 + 11 * k, 47 + 14 * k), (86 + 7 * k, 47)], c)
def sea(p):
    p.cut([(-36, -36), (156, -36), (156, 48), (-36, 48)], 'sand'); p.cut([(40, 46), (50, 70), (70, 70), (80, 46)], 'gold')
    for side in (0, 1):
        X = (lambda x: x) if not side else (lambda x: 120 - x)
        p.cut([(X(a), b) for a, b in spline([(-36, -36), (18, -36), (29, 8), (39, 46), (45, 78), (37, 95), (20, 102), (0, 98), (-18, 103), (-36, 100)])], 'blue')
        p.cut([(X(a), b) for a, b in spline([(4, -36), (18, -36), (29, 8), (39, 46), (45, 78), (38, 90), (32, 68), (22, 30)])], 'sky')
        for j in range(4): p.brush([(X(0 - j * 12), -20, .8), (X(13 - j * 12), 24, 2.4), (X(21 - j * 12), 62, 2.8), (X(19 - j * 12), 88, .6)], ('sky', 'deep')[j % 2])
        p.brush([(X(45), 74, 1.8), (X(43), 88, 5), (X(34), 98, 7), (X(20), 102, 6), (X(6), 99, 5), (X(-8), 100, 6), (X(-26), 103, 5), (X(-38), 101, 4)], 'cream')
        for a, b in ((49, 69), (50, 78), (47, 87)): p.oval(X(a), b, 1.8, 1.8, 'cream', n=7)
    p.man(60, 10, 'red', 1.75, 'up')
def dovewater(p):
    p.wave(28, 3.4, 11, .6, 'blue', 'cream', 2.6); p.wave(11, 3, 9, 3, 'deep', 'sky', 2); dove(p, 54, 68, 1.12)
def tomb(p):
    p.rays(52, 44, 40, 64, 15, 'ochre', 3.4, -.1, math.pi + .3)
    p.blob([(-40, -10), (-30, 40), (0, 74), (40, 88), (76, 78), (104, 48), (126, 16), (150, -10)], 'stone')
    for x, y, l in ((8, 64, 14), (66, 76, 13), (94, 47, 13), (2, 40, 10), (20, 76, 10)): p.brush([(x, y, .6), (x + l * .5, y - 1, 2), (x + l, y - 5, .6)], 'slate')
    p.cut([(20, 6)] + spline([(22, 38), (30, 59), (47, 68), (64, 59), (72, 38)], 8) + [(74, 6)], 'ink'); p.cut([(27, 6)] + spline([(29, 38), (35, 54), (47, 61), (59, 54), (65, 38)], 8) + [(67, 6)], 'gold')
    p.cut([(33, 24), (67, 24), (67, 32), (33, 32)], 'stone'); p.brush([(35, 33, 3), (47, 34.4, 5), (64, 33, 3)], 'cream'); p.blob([(57, 33), (64, 33), (63.4, 16), (58, 18)], 'cream')
    p.oval(93, 34, 24, 24, 'slate', n=11); p.oval(92, 34.6, 20, 20, 'stone', n=11)
    for a, b, l in ((81, 44, 14), (86, 27, 16), (96, 37, 9)): p.brush([(a, b, .6), (a + l * .5, b + 1.4, 1.8), (a + l, b, .6)], 'slate')
    p.land([(0, 15), (50, 12), (120, 16)], 'green'); p.cut([(26, 13), (68, 13), (92, -36), (0, -36)], 'gold')

ICONS = dict(ark=(ark, '#cfdcd6'), book=(book, '#17223f'), bush=(bush, '#6a2622'), whale=(whale, '#12363f'), boat=(boat, '#ecdfc0'), star=(star, '#1b2747'),
             lamp=(lamp, '#2b1d18'), sea=(sea, '#17404a'), dove=(dovewater, '#c8412b'), tomb=(tomb, '#f3d2c1'))
def cross(p, x, y, h, c='cream', w=11, arm=None, shade='sand'):
    """Two brush strokes, (x, y) is the foot."""
    a = arm or h * .31; t = y + h * .68
    p.brush([(x, y, w * 1.1), (x - .7, y + h * .5, w), (x + .4, y + h, w * 1.06)], c); p.brush([(x - a, t + .8, w * 1.04), (x, t - .4, w), (x + a, t + .6, w * .98)], c)
    if shade: p.brush([(x + w * .24, y + 4, .5), (x + w * .16, y + h * .4, 1.7), (x + w * .24, t - w * .7, .5)], shade); p.brush([(x - a + 3, t - w * .22, .5), (x - a * .5, t - w * .26, 1.5), (x - w * .6, t - w * .24, .5)], shade)
def c_hill(p):
    p.land([(0, 26), (30, 20), (90, 22), (120, 28)], 'wine'); p.land([(0, 8), (28, 22), (60, 37), (92, 22), (120, 8)], 'ink')
    for x in (24, 96): cross(p, x, 17, 48, 'dark', 6, 13, None)
    cross(p, 60, 32, 74, 'cream', 10)
    for x, y, l in ((36, 12, 18), (62, 24, 18), (20, 4, 16), (74, 8, 18)): p.brush([(x, y, .6), (x + l / 2, y + 2, 1.8), (x + l, y, .6)], 'brown')
def c_rays(p):
    p.rays(60, 68, 27, 58, 22, 'gold', 4.4); p.land([(0, 14), (60, 22), (120, 14)], 'wine'); cross(p, 60, 16, 88, 'cream', 13)
def c_book(p):
    p.rays(60, 66, 36, 52, 13, 'ochre', 3, -.1, math.pi + .35); cross(p, 60, 34, 70, 'cream', 10.5)
    p.cut(spline([(4, 24), (32, 21), (60, 11), (88, 21), (116, 24)]) + [(112, 16), (60, 3), (8, 16)], 'red')
    for q in (1, -1):
        X = lambda x: 60 + q * x
        p.cut([(X(a), b) for a, b in spline([(0, 38), (14, 44), (32, 44), (52, 40)])] + [(X(56), 22), (X(30), 22), (X(12), 19), (X(0), 12)], 'cream')
        for i in range(3): p.brush([(X(8), 34 - i * 5.4, .8), (X(26), 37.6 - i * 5.2, 2), (X(46), 35 - i * 4.6, .8)], 'clay')
    p.brush([(60, 38, 1.4), (60, 24, 2.2), (60, 11, 1.2)], 'sand')
def c_boat(p):
    p.wave(46, 6, 13, 2.8, 'blue', 'sky', 2.4); cross(p, 60, 36, 74, 'dark', 6.4, 27, None)
    p.cut(spline([(36, 84), (60, 80), (85, 85), (80, 66), (84, 52), (60, 48), (35, 53), (40, 68)], 9, True), 'red'); cross(p, 60, 53, 27, 'cream', 5, 8, None)
    p.blob([(12, 58), (24, 35), (46, 24), (78, 26), (98, 41), (109, 64), (88, 48), (56, 42), (31, 45)], 'brown'); p.brush([(20, 47, .6), (48, 35, 2.2), (80, 37, 2.2), (102, 53, .6)], 'sand')
    p.wave(27, 6, 13, 1, 'deep', 'cream', 2.8); p.wave(10, 4, 11, 4, 'blue', 'sky', 2)
def c_vine(p):
    p.land([(0, 16), (60, 22), (120, 16)], 'dark'); cross(p, 60, 14, 92, 'clay', 12, 32, 'dark')
    p.brush([(47, 12, 3.4), (50, 30, 3.2), (68, 42, 3), (69, 54, 3), (51, 64, 2.8), (52, 78, 2.6), (68, 86, 2.4), (62, 100, 1.4)], 'green'); p.brush([(52, 76, 2.6), (40, 82, 2.2), (28, 77, 1.2)], 'green'); p.brush([(66, 84, 2.6), (80, 73, 2.2), (92, 80, 1.2)], 'green')
    for x, y, t in ((44, 27, 2.6), (75, 38, .3), (76, 55, .9), (43, 62, 2.9), (44, 90, 2.2), (75, 94, .8), (27, 84, 1.9), (88, 88, 1.2), (57, 104, 1.8)):
        a, b = math.cos(t), math.sin(t); p.blob([(x - 6 * a, y - 6 * b), (x - 5 * b, y + 5 * a), (x + 8 * a, y + 8 * b), (x + 5 * b, y - 5 * a)], 'moss'); p.brush([(x - 4 * a, y - 4 * b, .5), (x, y, 1.2), (x + 5 * a, y + 5 * b, .4)], 'leaf')
    for x, y in ((33, 66), (88, 62)):
        for i, (a, b) in enumerate(((-5, 0), (0, 1), (5, 0), (-2.6, -5), (2.6, -5), (0, -10))): p.oval(x + a, y + b, 3.4, 3.4, '#6d3b78' if i % 2 else '#8a4f96', n=8)
def c_cloth(p):
    p.land([(0, 22), (50, 28), (120, 20)], 'green'); cross(p, 60, 18, 88, 'brown', 11, 33, 'dark')
    p.cut(spline([(29, 82), (44, 76), (60, 71), (76, 76), (92, 82), (95, 76), (92, 44), (86, 40), (81, 46), (79, 66), (60, 60), (41, 66), (40, 36), (34, 30), (28, 37), (26, 74)], 9, True), 'cream')
    for q in (((32, 74, .6), (34, 54, 1.8), (33, 38, .6)), ((87, 74, .6), (88, 60, 1.8), (87, 48, .6)), ((44, 72, .6), (60, 66, 1.8), (76, 72, .6))): p.brush(list(q), 'sand')
    for x, h in ((14, 34), (26, 24), (94, 26), (107, 33)):
        p.brush([(x, 8, 1.6), (x + .6, h, 1.4)], 'leaf'); p.brush([(x, 12, .8), (x - 4, 19, 2.6), (x - 6, 25, .4)], 'leaf')
        for a in (-.8, 0, .8): p.brush([(x + .6, h, 1), (x + .6 + 3.6 * math.sin(a), h + 4.4, 3.4), (x + .6 + 8 * math.sin(a), h + 9 * math.cos(a), .6)], 'cream')
        p.oval(x + .6, h + 4.4, 1.2, 1.6, 'ochre', n=7)
def c_sea(p):
    p.rays(60, 80, 14, 30, 14, 'gold', 2.6); p.cut([(-36, -36), (156, -36), (156, 44), (-36, 44)], 'sand'); cross(p, 60, 38, 66, 'cream', 8.6, 18)
    for y, w in ((30, 13), (18, 18), (6, 23)): p.brush([(60 - w, y, .6), (60, y + 1.6, 2), (60 + w, y, .6)], 'clay')
    for side in (0, 1):
        X = (lambda x: x) if not side else (lambda x: 120 - x)
        p.cut([(X(a), b) for a, b in spline([(-36, -36), (8, -36), (18, 4), (29, 40), (35, 66), (28, 82), (12, 88), (-6, 84), (-22, 89), (-36, 86)])], 'blue')
        p.cut([(X(a), b) for a, b in spline([(-6, -36), (8, -36), (18, 4), (29, 40), (35, 66), (29, 78), (22, 56), (12, 24)])], 'sky')
        for j in range(3): p.brush([(X(-10 - j * 12), -20, .8), (X(3 - j * 12), 20, 2.4), (X(11 - j * 12), 54, 2.8), (X(10 - j * 12), 76, .6)], ('sky', 'deep')[j % 2])
        p.brush([(X(35), 62, 1.8), (X(33), 75, 5), (X(25), 84, 7), (X(12), 88, 6), (X(-2), 85, 5), (X(-14), 86, 6), (X(-28), 89, 5), (X(-38), 87, 4)], 'cream')
def c_dove(p):
    p.land([(0, 18), (50, 24), (120, 16)], 'deep'); cross(p, 46, 14, 94, 'cream', 11, 27); dove(p, 77, 39, .66, 'gold')
def c_stories(p):
    """One cross out of four stories: star, fire, harvest and sea."""
    b = 15; whole = [(60 - b, 8), (60 + b, 8), (60 + b, 54), (108, 54), (108, 84), (60 + b, 84), (60 + b, 113), (60 - b, 113), (60 - b, 84), (12, 84), (12, 54), (60 - b, 54)]
    p.cut([(x + (2.6 if x > 60 else -2.6), y + (2.6 if y > 70 else -2.6)) for x, y in whole], 'cream')
    p.cut([(46, 86), (74, 86), (74, 112), (46, 112)], 'deep'); p.cut([(13, 55), (43, 55), (43, 83), (13, 83)], 'wine'); p.cut([(77, 55), (107, 55), (107, 83), (77, 83)], 'green'); p.cut([(46, 9), (74, 9), (74, 52), (46, 52)], 'sky'); p.cut([(46, 55), (74, 55), (74, 83), (46, 83)], 'red')
    for i in range(8): a = i * math.pi / 4; l = 11 if i % 2 == 0 else 6; p.cut([(60 + l * math.cos(a), 99 + l * math.sin(a)), (60 - 2 * math.sin(a), 99 + 2 * math.cos(a)), (60 + 2 * math.sin(a), 99 - 2 * math.cos(a))], 'gold')
    for k, c in ((1, 'red'), (.7, 'ochre'), (.42, 'gold')): p.cut(spline([(28 + (x - 28) * k, 57 + (y - 57) * k) for x, y in ((18, 57), (16, 66), (21, 73), (23, 68), (28, 81), (33, 68), (36, 74), (40, 65), (38, 57))], 7, True), c)
    for i in (-1, 0, 1):
        p.brush([(92 + i * 2, 57, 1.6), (92 + i * 6, 68, 1.4), (92 + i * 8, 76, 1)], 'gold')
        for j in range(3): p.oval(92 + i * 7.6 + (1.4 if j % 2 else -1.4), 70 + j * 3.4, 1.5, 2.3, 'gold', n=6)
    p.cut([(46, 9), (74, 9), (74, 27), (68, 30), (60, 27), (52, 30), (46, 27)], 'blue'); p.brush([(46, 19, 1.4), (53, 21, 2), (60, 18, 1.6), (67, 21, 2), (74, 19, 1.4)], 'cream'); p.blob([(48, 36), (53, 29), (67, 29), (72, 36), (60, 33)], 'brown'); p.brush([(60, 32, 1.4), (60, 50, 1.2)], 'dark'); p.cut([(62, 36), (71, 38), (62, 49)], 'cream')
    p.blob([(60, 59), (49, 70), (50, 78), (56, 79.6), (60, 75), (64, 79.6), (70, 78), (71, 70)], 'cream')
def c_crown(p):
    p.land([(0, 12), (60, 18), (120, 12)], 'dark'); cross(p, 60, 10, 98, 'cream', 14, 35)
    for ph, c in ((0, 'brown'), (2.1, 'dark'), (4.2, 'brown')): p.brush([(60 + (22 + 2.6 * math.sin(3 * a + ph)) * math.cos(a), 74 + (17 + 2.2 * math.sin(3 * a + ph)) * math.sin(a), 2.8) for a in np.linspace(0, 6.4, 26)], c)
    for i in range(14):
        a = i * 2 * math.pi / 14 + .2; q = 1 if i % 3 else -.8; x, y = 60 + 22 * math.cos(a), 74 + 17 * math.sin(a); p.brush([(x, y, 2.4), (x + q * 9 * math.cos(a + .5), y + q * 9 * math.sin(a + .5), .3)], 'dark')

CROSSES = dict(hill=(c_hill, '#43264a'), rays=(c_rays, '#c8412b'), crossbook=(c_book, '#17223f'), crossboat=(c_boat, '#ecdfc0'), vine=(c_vine, '#f0c766'), cloth=(c_cloth, '#7fa3b8'),
               path=(c_sea, '#17404a'), crossdove=(c_dove, '#c8412b'), stories=(c_stories, '#dd9a2b'), crown=(c_crown, '#6a2622'))
def crown(p, x, y, rx, ry, a='brown', b='dark', thorn='dark', w=2.8, n=15, turn=0, long=9, part=(0, 2 * math.pi)):
    """Three twisted twigs with thorns. `part` draws only a piece of the ring, `turn` tilts it."""
    c, s = math.cos(turn), math.sin(turn); at = lambda u, v: (x + u * c - v * s, y + u * s + v * c); full = part[1] - part[0] > 6.2; k = rx / 22
    for ph, col in ((0, a), (2.1, b), (4.2, a)):
        for lo, hi in ((part[0], (part[0] + part[1]) / 2 + .06), ((part[0] + part[1]) / 2, part[1] + .06)) if full else (part,):      # a closed ring in two strokes, so no seam shows
            p.brush([(*at((rx + 2.6 * k * math.sin(4 * t + ph)) * math.cos(t), (ry + 2.4 * k * math.sin(4 * t + ph)) * math.sin(t)), w * k) for t in np.linspace(lo, hi, 20)], col)
    for i in range(n):
        t = part[0] + (part[1] - part[0]) * (i + .4) / n; q = 1 if i % 3 else -.85; u, v = rx * math.cos(t), ry * math.sin(t); d = t + (.5 if i % 2 else -.45)
        p.brush([(*at(u, v), w * .95 * k), (*at(u + q * long * k * math.cos(d), v + q * long * k * math.sin(d)), .3)], thorn)
def v_big(p): p.land([(0, 8), (60, 14), (120, 8)], 'dark'); cross(p, 60, 4, 108, 'cream', 16, 40); crown(p, 60, 77, 29, 23)
def v_gold(p): p.land([(0, 12), (60, 18), (120, 12)], 'deep'); cross(p, 60, 10, 98, 'cream', 14, 35); crown(p, 60, 76, 25, 20, 'ochre', 'gold', 'gold')
def v_black(p): cross(p, 60, 10, 100, 'cream', 14, 36); crown(p, 60, 78, 26, 20, 'red', '#8e2a1e', 'red')
def v_close(p):
    p.brush([(59, -34, 27), (60, 60, 26), (61, 154, 27)], 'cream'); p.brush([(-34, 67, 26), (60, 66, 25), (154, 67, 26)], 'cream')
    p.brush([(67, -20, .8), (66, 16, 2.6), (67, 40, .8)], 'sand'); p.brush([(4, 58, .8), (18, 57, 2.4), (32, 58, .8)], 'sand'); crown(p, 60, 66, 38, 34, n=17, w=2.6)
def v_ring(p): crown(p, 60, 60, 43, 42, n=21, w=2.1, long=7); cross(p, 60, 30, 62, 'cream', 9.5, 19)
def v_hung(p): p.land([(0, 12), (60, 18), (120, 12)], 'leaf'); cross(p, 56, 10, 98, 'cream', 13, 38); crown(p, 84, 61, 17, 21, turn=.22, n=13, w=3.2, part=(-4.0, 1.0)); crown(p, 84, 61, 17, 21, turn=.22, n=3, w=3.2, part=(1.0, 2.3))
def v_redcross(p): p.land([(0, 12), (60, 18), (120, 12)], 'dark'); cross(p, 60, 10, 98, 'red', 14, 35, 'wine'); crown(p, 60, 76, 25, 20)
def v_rays(p): p.rays(60, 73, 34, 60, 22, 'gold', 4); p.land([(0, 10), (60, 17), (120, 10)], 'dark'); cross(p, 60, 10, 98, 'cream', 13.4, 33); crown(p, 60, 75, 24, 19)
def v_bloom(p):
    p.land([(0, 12), (60, 18), (120, 12)], 'green'); cross(p, 60, 10, 98, 'cream', 14, 35); crown(p, 60, 76, 26, 21)
    for t in (.5, 1.25, 2.3, 3.3, 4.1, 5.6):
        x, y = 60 + 28 * math.cos(t), 76 + 23 * math.sin(t); a, b = math.cos(t + .9), math.sin(t + .9); p.blob([(x, y), (x + 5 * a - 3 * b, y + 5 * b + 3 * a), (x + 11 * a, y + 11 * b), (x + 5 * a + 3 * b, y + 5 * b - 3 * a)], 'moss')
    for t in (.1, 1.75, 2.8, 3.75, 4.9):
        x, y = 60 + 27 * math.cos(t), 76 + 22 * math.sin(t)
        for i in range(5): q = i * 2 * math.pi / 5 + t; p.oval(x + 3.8 * math.cos(q), y + 3.8 * math.sin(q), 3, 3, '#e58a86', n=8)
        p.oval(x, y, 1.9, 1.9, 'gold', n=7)
def v_book(p):
    cross(p, 60, 34, 76, 'cream', 11, 27); crown(p, 60, 84, 20, 16)
    p.cut(spline([(4, 24), (32, 21), (60, 11), (88, 21), (116, 24)]) + [(112, 16), (60, 3), (8, 16)], 'red')
    for q in (1, -1):
        X = lambda x: 60 + q * x
        p.cut([(X(a), b) for a, b in spline([(0, 38), (14, 44), (32, 44), (52, 40)])] + [(X(56), 22), (X(30), 22), (X(12), 19), (X(0), 12)], 'cream')
        for i in range(3): p.brush([(X(8), 34 - i * 5.4, .8), (X(26), 37.6 - i * 5.2, 2), (X(46), 35 - i * 4.6, .8)], 'clay')
    p.brush([(60, 38, 1.4), (60, 24, 2.2), (60, 11, 1.2)], 'sand')
def v_hill(p):
    p.land([(0, 26), (30, 20), (90, 22), (120, 28)], 'wine'); p.land([(0, 6), (28, 18), (60, 32), (92, 18), (120, 6)], 'ink')
    for x in (20, 100): cross(p, x, 13, 44, 'dark', 6, 12, None)
    cross(p, 60, 26, 84, 'cream', 11.6, 28); crown(p, 60, 82, 20, 16, 'ochre', 'gold', 'gold')
def v_around(p):
    p.land([(0, 12), (60, 18), (120, 12)], 'ink'); crown(p, 60, 54, 31, 13, part=(0, math.pi), n=8); cross(p, 60, 10, 100, 'cream', 14, 35)
    crown(p, 60, 54, 31, 13, part=(math.pi - .15, 2 * math.pi + .15), n=10)

CROWNS = dict(crownbig=(v_big, '#6a2622'), crowngold=(v_gold, '#17223f'), crownblack=(v_black, '#000000'), crownclose=(v_close, '#c8412b'), crownring=(v_ring, '#dd9a2b'), crownhung=(v_hung, '#6c8a4e'),
              crownred=(v_redcross, '#f1e8d6'), crownrays=(v_rays, '#c8412b'), crownbloom=(v_bloom, '#7fa3b8'), crownbook=(v_book, '#6a2622'), crownhill=(v_hill, '#43264a'), crownaround=(v_around, '#2f5a45'))
ALL = {**ICONS, **CROSSES, **CROWNS}
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'); OUT = os.path.join(ROOT, 'design', 'icons')
def draw(name): art, sky = ALL[name]; p = Icon(sky); art(p); return p.square()
def seen(full, size): return full.crop((180, 180, 900, 900)).resize((size, size), Image.LANCZOS)
def shaped(im, r):
    m = Image.new('L', (im.width * 4,) * 2); ImageDraw.Draw(m).rounded_rectangle((0, 0, m.width - 1, m.width - 1), r * m.width, fill=255); im = im.convert('RGBA'); im.putalpha(m.resize(im.size, Image.LANCZOS)); return im
if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True); from PIL import ImageFont
    font = ImageFont.truetype(f'{ROOT}/node_modules/@expo-google-fonts/lora/600SemiBold/Lora_600SemiBold.ttf', 26)
    for file, first, icons in (('overview', 1, ICONS), ('overview-crosses', 1 + len(ICONS), CROSSES), ('overview-crowns', 0, CROWNS)):
        sheet = Image.new('RGB', (4 * 330 + 30, 3 * 440 - 10), '#ffffff'); d = ImageDraw.Draw(sheet)
        for i, name in enumerate(icons):
            label = str(i + first) if first else '20' + 'ABCDEFGHIJKL'[i]; full = draw(name); x, y = 30 + i % 4 * 330, 30 + i // 4 * 440
            big = shaped(seen(full, 300), .23); sheet.paste(big, (x, y), big); d.text((x + 2, y + 318), label, font=font, fill='#777777')
            for j, (back, r) in enumerate((('#e9e9ec', .5), ('#111111', .5), ('#111111', .23))):
                d.rounded_rectangle((x + 50 + j * 86, y + 312, x + 130 + j * 86, y + 392), 14, fill=back); s = shaped(seen(full, 60), r); sheet.paste(s, (x + 60 + j * 86, y + 322), s)
        sheet.save(f'{OUT}/{file}.png')
    if len(sys.argv) > 1:
        name = sys.argv[1]; full, sky, A = draw(name), ALL[name][1], f'{ROOT}/assets'
        seen(full, 1024).save(f'{A}/icon.png'); shaped(seen(full, 96), .23).save(f'{A}/favicon.png'); full.resize((1024, 1024), Image.LANCZOS).save(f'{A}/android-icon-foreground.png')
        # Android's one-colour icons use only the shape: what differs from the sky, light things stronger. It must stay inside the inner circle.
        a = np.asarray(full.resize((432, 432), Image.LANCZOS)).astype(float); far = np.abs(a - np.array(rgb(sky))).sum(-1); light = a.max(-1) / 255; y, x = np.mgrid[0:432, 0:432]
        strength = np.clip(light * 1.1, .25, 1) if max(rgb(sky)) < 128 else 1; alpha = np.clip((far - 60) / 60, 0, 1) * strength * (np.hypot(x - 216, y - 216) < 142); out = np.full((432, 432, 4), 255, np.uint8); out[..., 3] = alpha * 255
        Image.fromarray(out).save(f'{A}/android-icon-monochrome.png'); print('app icon:', name, sky)
