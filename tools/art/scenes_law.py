"""Scenes from Genesis to Esther. Every function draws one, for both kinds of pictures (see kit.py)."""
from kit import *

def ground(p, a='brown', h=14, b=None, k=22):
    if b: p.land([(0, k), (34, k + 5), (74, k - 1), (120, k + 4)], b)
    p.land([(0, h), (40, h + 2), (84, h - 1), (120, h + 2)], a)
def pyramids(p, y=22): p.cut([(2, y), (26, y + 34), (52, y)], 'ochre'); p.cut([(26, y + 34), (52, y), (34, y)], 'clay'); p.cut([(48, y), (64, y + 22), (82, y)], 'ochre'); p.cut([(64, y + 22), (82, y), (70, y)], 'clay')
def reeds(p, *xs):
    for x, h in xs: p.brush([(x, 0, 1), (x + 1, h * .6, 1), (x + .4, h, .7)], 'green'); p.brush([(x + .5, h - 5, 2.4), (x + .4, h, 2.4)], 'brown'); p.brush([(x, 2, .6), (x + 3, h * .4, 1.3), (x + 6, h * .6, .3)], 'moss')
def arkbox(p, x, y, s=1):
    t = at(x, y, s); p.cut(t((-24, 3), (24, 3), (24, 5.4), (-24, 5.4)), 'brown'); p.cut(t((-15, 0), (15, 0), (15, 14), (-15, 14)), 'gold'); p.cut(t((-17, 13), (17, 13), (17, 17), (-17, 17)), 'ochre'); p.cut(t((-12, 3), (12, 3), (12, 11), (-12, 11)), 'ochre')
    for q in (-1, 1): p.blob(at(x, y, s, q)((14, 17), (13, 24), (10, 27), (8, 23), (9, 17)), 'gold'); p.blob(at(x, y, s, q)((11, 22), (5, 31), (0, 30), (4, 24)), 'gold')

# Genesis
@scene('Gen', '1', 'teal', 'light|beginning|creat|day|waters|heavens|earth|good')
def light(p): p.glow(48, 42, 17, 'gold', 20); sun(p, 48, 42, 13, 'gold', False); moon(p, 88, 60, 6, 'cream'); p.water(26, 'blue', 'cream', 2.4); p.water(13, 'deep', 'sky'); bird(p, 18, 58, .8); bird(p, 82, 44, .6, -1); fish(p, 24, 8, .8); fish(p, 66, 7, .7, -1, 'ochre')
@scene('Gen', '2-3', 'cream', 'garden|tree|fruit|serpent|adam|eve|woman|man|ground|image')
def eden(p): p.land([(0, 26), (50, 32), (120, 28)], 'moss'); tree(p, 50, 18, 1.55); fruit(p, 50, 18, 1.55); snake(p, [(43, 20), (55, 25), (45, 31), (56, 36), (62, 40)], 'gold', 3.4); p.land([(0, 14), (60, 20), (120, 14)], 'green'); beast(p, 88, 14, .7, -1, 'deer'); lily(p, 12, 10, 1.2); lily(p, 20, 6, 1, 'rose'); lily(p, 76, 5, 1, 'rose'); bird(p, 14, 52, .7)
@scene('Gen', '4-5', 'dusk', 'abel|cain|offering|brother|keeper|blood')
def abel(p): ground(p, 'dark', 16, 'wine', 26); altar(p, 34, 14, 1.35); p.who(66, 12, 'cream', 'pray', f=-1); p.sheep(86, 13, .9, -1)
@scene('Gen', '10-11', 'peach', 'tower|nations|language|city|scatter|name')
def babel(p):
    ground(p, 'ochre', 14, 'clay', 22)
    for i in range(6): box(p, 22 + i * 5, 14 + i * 9, 56 - i * 10, 9.4, ('sand', 'clay')[i % 2]); [p.cut([(26 + i * 5 + k * 8, 16 + i * 9), (29 + i * 5 + k * 8, 16 + i * 9), (29 + i * 5 + k * 8, 21 + i * 9), (26 + i * 5 + k * 8, 21 + i * 9)], 'dark') for k in range(6 - i)]
    p.cloud(18, 54); p.cloud(82, 62); p.who(88, 8, 'blue', 'up', s=.7); p.who(12, 8, 'red', 'stand', s=.7)
@scene('Gen', '14,17,20-21', 'night', 'covenant|abram|abraham|sarah|laugh|son|bless')
def sarah(p): p.land([(0, 26), (60, 30), (120, 26)], 'deep'); ground(p, 'brown', 16); tent(p, 34, 14, 1.9, 'clay', 'cream'); p.who(76, 12, 'red', 'stand', 'veil', f=-1, hair='sand'); p.who(88, 10, 'blue', f=-1); p.oval(68, 25, 3, 2, 'cream')
@scene('Gen', '19', 'red', 'sodom|fire|city|salt|destroy')
def sodom(p): p.land([(0, 22), (120, 26)], 'wine'); city(p, 20, 0, 62, 26, ('dark', 'slate', 'brown'), 4, 'gold'); [flame(p, x, y, s) for x, y, s in ((10, 34, 1), (28, 40, 1.2), (48, 36, .9))]; ground(p, 'dark', 14); p.who(78, 9, 'cream', 'stand', 'veil', 1.15, -1); p.who(94, 7, 'blue', s=.9)
@scene('Gen', '22', 'mint', 'ram|son|offering|provide|knife|altar|obey|isaac')
def isaac(p): mount(p, 50, 14, 62, 50, 'stone'); ground(p, 'moss', 18); altar(p, 34, 20, 1, False); p.who(56, 18, 'red', 'up'); p.who(72, 16, 'cream', 'stand', 'hair', .7); p.oval(88, 18, 9, 7, 'green'); beast(p, 84, 12, .7, -1, 'ram')
@scene('Gen', '24', 'wheat', 'rebekah|well|water|servant|camel|wife|drink')
def rebekah(p): ground(p, 'ochre', 16, 'sand', 26); tree(p, 14, 18, 1.2, 'palm'); beast(p, 40, 14, 1, 1, 'camel'); beast(p, 22, 8, .9, 1, 'camel', 'clay'); well(p, 66, 10, 1.1); p.who(86, 9, 'red', 'stand', 'veil', f=-1, hair='sky'); jar(p, 76, 5, .5)
@scene('Gen', '25-27', 'brown', 'esau|birthright|blessing|stew|jacob|twin|eat')
def stew(p): p.land([(0, 18), (120, 18)], 'dark'); fire(p, 44, 12, 1); p.blob([(28, 28), (30, 20), (44, 17), (58, 20), (60, 28), (58, 38), (30, 38)], 'slate'); p.oval(44, 38, 14, 3, 'red'); [p.brush([(x, 44, .4), (x + 2, 50, 1.2), (x - 1, 56, .4)], 'sand') for x in (36, 45, 53)]; p.who(80, 10, 'green', 'point', f=-1); p.who(14, 10, 'red', 'kneel')
@scene('Gen', '28', 'night', 'ladder|jacob|angels|heaven|dream|gate|land')
def ladder_(p): p.stars(30, 40, 50, 74); ladder(p, (38, 14), (60, 73), 16, 'gold', 11); angel(p, 34, 42, .7, 'cream'); angel(p, 68, 30, .7, 'sky'); ground(p, 'deep', 14, 'night', 22); rock(p, 74, 10, 9, 7); p.who(84, 8, 'red', 'sit', f=-1)
@scene('Gen', '29-31', 'cream', 'rachel|leah|laban|flock|labor|love|wages')
def rachel(p): ground(p, 'moss', 18, 'green', 30); well(p, 46, 14, 1.3); p.who(70, 12, 'blue', 'stand', 'veil', f=-1, hair='rose'); p.who(24, 13, 'clay', 'point'); p.sheep(84, 9, .9, -1); p.sheep(12, 7, .9, 1)
@scene('Gen', '32-36', 'dusk', 'wrestle|israel|face|brother|esau|jabbok|bless|fear')
def jabbok(p): p.land([(0, 28), (40, 36), (120, 28)], 'wine'); sun(p, 82, 36, 9, 'gold'); ground(p, 'dark', 22); angel(p, 38, 20, 1.15, 'cream', 'point'); p.who(62, 19, 'red', 'up', f=-1); p.water(10, 'deep', 'sky')
@scene('Gen', '37,39', 'wheat', 'joseph|robe|dream|brothers|coat|colors')
def coat(p):
    ground(p, 'ochre', 12, 'clay', 20); p.blob([(26, 12), (34, 52), (28, 40), (14, 34), (12, 42), (34, 62), (48, 65), (62, 62), (84, 42), (82, 34), (68, 40), (62, 52), (70, 12)], 'red')
    for i, c in enumerate(('gold', 'blue', 'cream', 'green', 'ochre', 'sky')): p.brush([(29 + i * 1, 17 + i * 6, 3.4), (48, 15.6 + i * 6, 3.4), (67 - i * 1, 17 + i * 6, 3.4)], c)
    p.brush([(48, 14, .8), (48, 62, 1)], 'dark')
@scene('Gen', '40-41', 'cream', 'pharaoh|dream|cows|famine|abundance|egypt|years')
def cows(p): pyramids(p, 28); p.land([(0, 28), (120, 30)], 'ochre'); p.land([(0, 20), (120, 22)], 'moss'); beast(p, 24, 16, 1, 1, 'cow'); beast(p, 56, 17, 1, 1, 'cow', 'cream'); beast(p, 80, 14, .9, -1, 'cow', 'slate'); p.water(12); reeds(p, (8, 22), (13, 17), (70, 16), (92, 20))
@scene('Gen', '42-45,47-48', 'peach', 'grain|egypt|brothers|bread|forgiv|famine|joseph|good')
def granary(p): p.land([(0, 22), (120, 22)], 'ochre'); [(p.oval(x, 40, 12, 14, 'clay'), box(p, x - 12, 18, 24, 22, 'clay'), box(p, x - 3, 24, 6, 9, 'dark')) for x in (18, 46)]; p.cut([(28, 10), (74, 10), (52, 26)], 'gold'); [wheat(p, x, 6, 14) for x in (6, 12, 18)]; p.who(80, 9, 'cream', 'point', 'crown', 1.1, -1); p.who(94, 6, 'red', 'kneel', f=-1)
@scene('Gen', '46,49-50', 'dusk', 'sons|tribes|lion|scepter|bless|gathered|fathers')
def judah(p): p.land([(0, 30), (60, 36), (120, 28)], 'wine'); sun(p, 14, 58, 7, 'ochre'); rock(p, 48, 14, 40, 18, 'slate'); beast(p, 50, 29, 1.35, 1, 'lion'); ground(p, 'dark', 14)

# Exodus
@scene('Exo', '2', 'mint', 'nile|basket|child|moses|daughter|reeds|river')
def basket_(p): p.land([(0, 34), (120, 38)], 'ochre'); p.who(80, 32, 'cream', 'stand', 'veil', f=-1, hair='sky'); p.who(94, 32, 'rose', 'stand', 'veil', f=-1); p.water(33); p.blob([(24, 22), (28, 13), (44, 11), (60, 13), (64, 22), (54, 24), (34, 24)], 'ochre'); [p.brush([(26, y, .4), (44, y - 2, .9), (62, y, .4)], 'brown') for y in (20, 17, 14)]; p.oval(38, 25, 3.4, 3.4, 'clay'); p.blob([(40, 22), (42, 28), (56, 27), (60, 22)], 'cream'); p.water(12, 'deep'); reeds(p, (6, 40), (12, 30), (17, 36), (72, 26), (88, 20))
@scene('Exo', '1,5-6', 'wheat', 'slave|labor|bricks|egypt|burden|pharaoh|cry')
def bricks(p): pyramids(p, 24); p.land([(0, 24), (120, 24)], 'ochre'); [box(p, 14 + i % 5 * 9 + i // 5 * 4, 8 + i // 5 * 6, 8.2, 5.2, ('clay', 'brown')[i % 2]) for i in range(12)]; p.who(72, 10, 'red', 'kneel', 'hair', f=-1); p.who(88, 8, 'cream', 'point', 'hair', f=-1)
@scene('Exo', '4,7-9', 'green', 'staff|snake|sign|plague|frog|hand|heart|hail')
def frogs(p):
    p.water(26, 'teal'); reeds(p, (8, 40), (14, 34), (88, 38), (94, 28))
    for x, y, s in ((32, 18, 1.2), (66, 14, 1), (50, 32, .7)): t = at(x, y, s); p.blob(t((-11, 0), (-9, 9), (0, 13), (9, 9), (11, 0)), 'moss'); [p.oval(*t((a, 12.4))[0], 3 * s, 3 * s, 'moss') or p.oval(*t((a, 13))[0], 1.2 * s, 1.4 * s, 'ink', n=6) for a in (-5, 5)]; p.brush(t((-5, 6, .4), (0, 4.6, 1.2), (5, 6, .4)), 'ink'); p.oval(x, y - s, 15 * s, 2.6 * s, 'green')
@scene('Exo', '10', 'storm', 'locust|darkness|east|wind|pharaoh')
def darkness(p): p.land([(0, 20), (120, 22)], 'dark'); pyramids(p, 18); p.cloud(28, 62, 'dark', 1.6); p.cloud(70, 56, 'dark', 1.8); p.land([(0, 14), (120, 12)], 'ink'); [p.brush([(x, y, .6), (x + 3, y + 1.4, 1.7), (x + 6, y + .4, .6)], 'moss') for x, y in ((10, 50), (30, 46), (48, 52), (62, 44), (84, 46), (20, 8), (44, 6), (70, 9), (88, 30))]
@scene('Exo', '11-13', 'night', 'passover|blood|door|lamb|firstborn|unleavened|memorial')
def passover(p): p.land([(0, 14), (120, 14)], 'dark'); box(p, 12, 12, 70, 54, 'sand'); [p.brush([(a, b, .4), (a + 5, b + .4, .9), (a + 10, b, .4)], 'clay') for a, b in ((16, 50), (68, 56), (16, 28), (69, 34), (30, 61))]; box(p, 32, 12, 30, 44, 'brown'); box(p, 36, 12, 22, 39, 'gold'); [p.brush(q, 'red') for q in ([(34, 20, 3), (34.4, 36, 3.6), (34, 50, 3)], [(60, 22, 3), (60, 38, 3.6), (60, 51, 3)], [(32, 54, 3), (47, 53, 3.8), (62, 54, 3)])]; p.who(47, 12, 'blue', 'stand', s=1.1); p.sheep(80, 8, .9, -1)
@scene('Exo', '16-17', 'peach', 'manna|bread|quail|grumbl|eat|wilderness|sabbath')
def manna(p): p.land([(0, 26), (120, 30)], 'ochre'); tent(p, 20, 26, 1, 'cream'); tent(p, 86, 28, .9, 'clay', 'cream'); p.land([(0, 22), (120, 20)], 'sand'); basket(p, 52, 12, 1.4); [p.oval(44 + i * 4, 25 + i % 2, 2.4, 2, 'cream', n=7) for i in range(5)]; p.who(74, 10, 'red', 'kneel', f=-1); p.who(28, 10, 'blue', 'kneel'); [p.oval(x, y, 1, .8, 'cream', n=6) for x, y in ((8, 8), (18, 5), (36, 5), (62, 6), (84, 7), (92, 12), (14, 16), (66, 18))]; bird(p, 42, 58, .6); bird(p, 60, 64, .5)
@scene('Exo', '18-19,40', 'night', 'cloud|pillar|fire|camp|glory|presence|night|lead')
def pillar(p): p.glow(48, 38, 22, 'ochre', 16); [flame(p, 48 + dx, y, s) for dx, y, s in ((0, 20, 2.2), (-5, 18, 1.3), (6, 18, 1.4))]; ground(p, 'brown', 16, 'deep', 22); [tent(p, x, 9, s, c) for x, s, c in ((16, .9, 'sand'), (82, .8, 'clay'), (34, .6, 'cream'), (66, .6, 'sand'))]
@scene('Exo', '20-24,34', 'storm', 'command|law|sinai|mountain|tablets|voice|shall not|thunder|statutes')
def sinai(p): mount(p, 50, 10, 62, 52, 'slate'); p.cloud(40, 62, 'stone', 1.4); p.cloud(66, 60, 'cream', 1.2); [p.cut([(x + 6, 58), (x, 46), (x + 4, 47), (x - 1, 36), (x + 9, 49), (x + 5, 49), (x + 10, 58)], 'gold') for x in (20, 74)]; tablets(p, 50, 16, .95); ground(p, 'dark', 14)
@scene('Exo', '25,37', 'brown', 'ark|cherubim|gold|mercy seat|testimony|meet')
def goldark(p): p.glow(48, 36, 26, 'ochre'); p.land([(0, 18), (120, 18)], 'dark'); arkbox(p, 48, 17, 1.5)
@scene('Exo', '26-31,35-36,38-39', 'cream', 'tabernacle|curtain|sanctuary|linen|craft|gold|priest|skill')
def tabernacle(p): p.land([(0, 26), (120, 28)], 'sand'); p.cut([(16, 24), (76, 24), (76, 48), (16, 48)], 'blue'); p.cut([(12, 47), (80, 47), (72, 55), (20, 55)], 'brown'); [box(p, 18 + i * 12, 24, 4, 24, ('red', 'cream')[i % 2]) for i in range(5)]; box(p, 40, 24, 12, 20, 'gold'); [box(p, 4 + i * 12, 10, 1.6, 15, 'gold') for i in range(9)]; [box(p, 5.4 + i * 12, 12, 10.6, 11, 'cream') for i in range(8) if i not in (3,)]; p.land([(0, 10), (120, 10)], 'ochre')
@scene('Exo', '32-33', 'red', 'calf|idol|molten|dance|corrupt|gods')
def calf(p): ground(p, 'dark', 14, 'wine', 26); box(p, 28, 12, 40, 14, 'stone'); beast(p, 46, 26, 1.7, 1, 'cow', 'gold'); flame(p, 14, 14, 1.1); flame(p, 84, 14, 1.1)

# Leviticus
@scene('Lev', '1-7', 'dusk', 'offering|burnt|sacrifice|altar|aroma|blood')
def burnt(p): ground(p, 'dark', 14, 'wine', 22); altar(p, 44, 14, 2); p.who(78, 11, 'cream', 'up', 'mitre'); p.sheep(12, 8, .9, 1)
@scene('Lev', '8-10,21-22', 'brown', 'priest|aaron|anoint|holy|garment|consecrat|clean')
def priest(p):
    p.land([(0, 10), (120, 10)], 'dark'); p.blob([(26, 8), (28, 40), (18, 26), (12, 32), (26, 50), (48, 56), (70, 50), (84, 32), (78, 26), (68, 40), (70, 8)], 'blue'); box(p, 35, 24, 26, 24, 'gold')
    for i in range(12): box(p, 37.4 + i % 3 * 8, 26 + i // 3 * 5.4, 5.6, 3.8, ('red', 'green', 'sky', 'ochre', 'wine', 'cream', 'blue')[i * 5 % 7])
    [p.oval(29 + i * 7.6, 9, 2, 2.4, ('gold', 'red')[i % 2], n=7) for i in range(6)]; p.brush([(36, 48, 1.4), (30, 53, 1.4)], 'gold'); p.brush([(60, 48, 1.4), (66, 53, 1.4)], 'gold'); p.oval(48, 60, 6, 6.6, 'clay'); p.blob([(42, 58), (48, 60), (54, 58), (52, 50), (48, 47), (44, 50)], 'dark'); p.cut([(41, 63), (55, 63), (56, 71), (48, 73), (40, 71)], 'cream'); box(p, 41, 63, 14, 2.4, 'gold')
@scene('Lev', '11-15', 'mint', 'clean|unclean|animal|eat|wash|water')
def animals(p): p.land([(0, 26), (120, 30)], 'moss'); beast(p, 20, 26, .8, 1, 'camel'); beast(p, 56, 27, .9, 1, 'cow'); eagle(p, 78, 60, .5); p.land([(0, 14), (120, 16)], 'green'); beast(p, 32, 10, .9, -1, 'goat'); p.sheep(64, 9, 1, 1); fish(p, 88, 6, .7)
@scene('Lev', '16-20', 'wheat', 'goat|atonement|sin|wilderness|holy|neighbor|bear')
def scapegoat(p): mount(p, 78, 16, 34, 36, 'clay'); mount(p, 24, 16, 30, 26, 'ochre'); ground(p, 'sand', 18); beast(p, 46, 12, 1.4, 1, 'goat'); p.brush([(66, 38, 1.4), (62, 35, 1.8), (66, 32, 1)], 'red'); rock(p, 14, 6, 9, 6); p.brush([(86, 12, .4), (88, 17, 1.2), (87, 21, .4)], 'moss')
@scene('Lev', '23-25', 'peach', 'feast|sabbath|harvest|jubilee|trumpet|rest|booths|land')
def booths(p):
    ground(p, 'moss', 16, 'green', 26); [box(p, x, 12, 2.4, 34, 'brown') for x in (18, 44, 70)]; p.cut([(12, 45), (78, 45), (74, 52), (16, 52)], 'green'); [p.brush([(x, 50, 2), (x - 3, 43, 1.6), (x - 2, 37, .4)], 'moss') for x in range(18, 78, 7)]; grapes(p, 32, 42, .7); [p.oval(x, 40, 2.4, 2.6, 'ochre') for x in (52, 62)]; box(p, 24, 12, 40, 9, 'clay'); bread(p, 34, 21, .8); cup(p, 52, 21, .55); horn(p, 78, 8, .8)
@scene('Lev', '24,26-27', 'brown', 'lamp|light|oil|statutes|continually|obey')
def menorah(p): p.glow(48, 48, 25, 'ochre'); p.land([(0, 12), (120, 12)], 'dark'); lampstand(p, 48, 10, 1.45)

# Numbers
@scene('Num', '1-4,26,31-36', 'cream', 'camp|tribe|clans|number|army|men|tent')
def camp(p):
    p.land([(0, 40), (120, 44)], 'ochre'); [tent(p, 10 + i % 5 * 20 + i // 5 * 9, 38 - i // 5 * 14, .7 + i // 5 * .12, ('sand', 'clay', 'cream')[i % 3], ('red', 'blue', 'green')[i % 3]) for i in range(10)]; p.land([(0, 12), (120, 12)], 'clay')
    for x, c in ((14, 'red'), (44, 'blue'), (76, 'green')): p.brush([(x, 4, 1.4), (x, 40, 1.2)], 'dark'); p.cut([(x, 40), (x + 14, 38), (x + 10, 34), (x + 14, 29), (x, 28)], c); p.oval(x + 5.4, 34, 2.4, 2.4, 'gold')
@scene('Num', '5-10', 'peach', 'trumpet|cloud|bless|face|shine|keep|journey|vow')
def trumpets(p): p.cloud(48, 60, 'cream', 2); ground(p, 'ochre', 14, 'clay', 24); p.who(38, 10, 'cream', 'point', 'mitre', 1.25, -1); p.who(60, 10, 'cream', 'point', 'mitre', 1.25); trumpet(p, 32, 35, .9, -1, 'stone'); trumpet(p, 66, 35, .9, 1, 'stone')
@scene('Num', '11-14', 'wheat', 'spies|grapes|land|milk|honey|giants|grumbl|canaan')
def spies(p): ground(p, 'moss', 14, 'green', 26); p.who(18, 10, 'red', 'stand', s=1.25); p.who(76, 10, 'blue', 'stand', s=1.25, f=-1); bar(p, (14, 40), (82, 40), 2.4, 'brown'); grapes(p, 48, 35, 1.45)
@scene('Num', '15-19', 'brown', 'staff|aaron|almond|budded|priest|levites|holy')
def staff(p): p.glow(48, 40, 24, 'ochre'); p.land([(0, 14), (120, 14)], 'dark'); p.brush([(30, 8, 3.4), (44, 36, 3.2), (58, 68, 2.8)], 'brown'); [(p.brush([(a, b, 1.2), (a + q * 6, b + 5, .9)], 'brown'), [p.oval(a + q * 7 + 2.6 * math.cos(k * 1.26), b + 6 + 2.6 * math.sin(k * 1.26), 1.9, 1.9, 'cream', n=7) for k in range(5)], p.oval(a + q * 7, b + 6, 1.1, 1.1, 'rose', n=6), p.blob([(a, b - 4), (a - q * 5, b - 1), (a - q * 9, b - 5), (a - q * 4, b - 7)], 'green')) for a, b, q in ((40, 28, -1), (46, 40, 1), (51, 52, -1), (56, 63, 1))]
@scene('Num', '20', 'cream', 'rock|water|thirst|strike|meribah')
def rockwater(p): p.land([(0, 26), (120, 24)], 'ochre'); rock(p, 40, 16, 32, 46); p.brush([(44, 40, 3), (50, 30, 6), (52, 18, 9), (60, 8, 14)], 'sky'); p.brush([(46, 36, .6), (52, 22, 1.4), (56, 10, 1)], 'cream'); p.land([(0, 12), (44, 10), (120, 14)], 'sand'); p.water(7, 'sky', 'cream'); p.who(80, 11, 'red', 'up'); bar(p, (89, 12), (87, 44), 1.6, 'dark')
@scene('Num', '21', 'red', 'snake|serpent|bronze|pole|look|live')
def bronze(p): ground(p, 'dark', 14, 'wine', 24); p.brush([(48, 8, 3), (48, 68, 2.8)], 'brown'); p.brush([(34, 60, 2.6), (62, 60, 2.6)], 'brown'); snake(p, [(42, 20), (55, 26), (41, 34), (56, 42), (41, 50), (54, 57), (46, 66), (58, 69)], 'gold', 4.4); p.who(80, 9, 'blue', 'up'); p.who(16, 9, 'cream', 'pray'); snake(p, [(24, 5), (30, 8), (36, 4), (41, 8)], 'moss', 2.4)
@scene('Num', '22-25,27-30', 'mint', 'balaam|donkey|angel|bless|curse|sword|path|star')
def balaam(p): ground(p, 'moss', 14, 'green', 24); [rock(p, x, 16, 7, 8) for x in (8, 20, 90)]; beast(p, 34, 10, 1.4, 1, 'donkey'); p.who(32, 27, 'red', 'up', s=.95); angel(p, 76, 12, 1.4, 'cream', 'point', -1); sword(p, 58, 40, .55, 120)

# Deuteronomy
@scene('Deu', '1-4,29,31', 'wheat', 'journey|wilderness|remember|today|carried|way|lead')
def journey(p): p.land([(0, 40), (60, 46), (120, 40)], 'clay'); sun(p, 76, 58, 8); p.land([(0, 28), (70, 36), (120, 28)], 'ochre'); [p.who(14 + i * 13, 27 + i * 1.2, c, 'stand', s=.6) for i, c in enumerate(('red', 'blue', 'cream', 'green', 'wine', 'clay'))]; p.land([(0, 18), (120, 16)], 'sand'); beast(p, 30, 6, 1.1, 1, 'camel'); p.who(58, 6, 'red', 'point', s=1.1); beast(p, 82, 5, .9, 1, 'donkey')
@scene('Deu', '5-11', 'brown', 'love|heart|hear|commandment|children|teach|doorpost|soul|fear')
def shema(p): p.land([(0, 14), (120, 14)], 'dark'); box(p, 10, 12, 28, 56, 'sand'); box(p, 34, 12, 5, 56, 'brown'); p.cut([(20, 34), (28, 38), (28, 52), (20, 48)], 'cream'); lines(p, 21, 48, 6, 4, 3, 'ink'); p.who(56, 12, 'blue', 'point', s=1.2, f=-1); p.who(76, 11, 'red', 'stand', 'hair', .7, -1); p.who(88, 10, 'ochre', 'stand', 'hair', .6, -1); oillamp(p, 62, 52, .8); p.glow(73, 64, 5, 'ochre', 8)
@scene('Deu', '12-26', 'peach', 'feast|land|poor|give|firstfruits|justice|harvest|blessing')
def firstfruits(p): ground(p, 'moss', 14, 'ochre', 26); basket(p, 46, 12, 2.6); [p.oval(a, b, 4.4, 4.6, c) for a, b, c in ((30, 38, 'red'), (39, 41, 'ochre'), (62, 38, 'red'), (54, 42, 'moss'))]; grapes(p, 47, 46, 1); [wheat(p, x, 34, 26) for x in (26, 66, 70)]; p.who(86, 8, 'blue', f=-1)
@scene('Deu', '27-28,30', 'storm', 'life|death|choose|curse|blessing|obey|today')
def twoways(p): mount(p, 22, 20, 30, 42, 'green'); mount(p, 78, 20, 30, 42, 'slate'); p.land([(0, 22), (120, 22)], 'brown'); p.cut([(38, -2), (62, -2), (55, 14), (76, 40), (72, 41), (50, 20), (28, 41), (24, 40), (45, 14)], 'sand'); tree(p, 14, 20, .8); fruit(p, 14, 20, .8); tree(p, 86, 20, .8, 'bare'); p.who(50, 5, 'red', 'stand', s=.9)
@scene('Deu', '32', 'mint', 'eagle|rock|wings|nest|song|faithful|carried')
def nest(p): rock(p, 34, 0, 40, 44, 'stone'); p.blob([(14, 44), (20, 37), (36, 35), (52, 37), (58, 44), (36, 41)], 'brown'); [(p.oval(x, 45, 3, 3.6, 'cream'), p.cut([(x + 2, 46), (x + 5, 47.4), (x + 2, 48)], 'ochre')) for x in (28, 36, 44)]; eagle(p, 62, 58, .95); mount(p, 90, 0, 24, 26, 'moss')
@scene('Deu', '33-34', 'dusk', 'nebo|moses|land|see|eternal|arms|blessed')
def nebo(p): p.land([(0, 34), (40, 38), (120, 32)], 'wine'); sun(p, 78, 40, 9); p.water(29, 'deep', 'sky', .6); p.land([(0, 20), (120, 24)], 'green'); p.cut([(-5, -4), (-5, 42), (12, 46), (36, 42), (50, 26), (62, 10), (70, -4)], 'dark'); p.who(26, 42, 'cream', 'point', s=1.05); city(p, 20, 78, 100, 9, ('sand', 'cream'), 3)

# Joshua
@scene('Jos', '1,3', 'mint', 'jordan|courage|strong|cross|ark|waters|priest')
def jordan(p): p.land([(0, 40), (120, 38)], 'moss'); p.cut([(-5, 4), (24, 6), (30, 38), (-5, 42)], 'blue'); p.cut([(82, 6), (125, 4), (125, 40), (76, 38)], 'blue'); p.brush([(24, 6, 2), (29, 24, 3), (30, 38, 3)], 'cream'); p.brush([(82, 6, 2), (77, 24, 3), (76, 38, 3)], 'cream'); p.cut([(24, -2), (82, -2), (76, 38), (30, 38)], 'sand'); arkbox(p, 53, 22, .9); p.who(34, 12, 'cream', 'stand', 'mitre', .95); p.who(72, 12, 'cream', 'stand', 'mitre', .95, -1); p.land([(0, 5), (120, 5)], 'ochre')
@scene('Jos', '2', 'night', 'rahab|spies|cord|scarlet|window|oath|wall')
def cord(p): p.land([(0, 12), (120, 12)], 'dark'); wall(p, 10, 8, 64, 54); box(p, 34, 36, 16, 18, 'dark'); box(p, 36, 38, 12, 14, 'gold'); p.who(42, 36, 'blue', 'stand', 'veil', .6, hair='rose'); p.brush([(42, 37, 1.6), (44, 26, 1.6), (40, 16, 1.6), (43, 8, 1.4)], 'red'); p.who(82, 7, 'green', 'up', s=.95); p.who(94, 6, 'brown', s=.9, f=-1); moon(p, 88, 60, 6)
@scene('Jos', '4-5', 'cream', 'stones|memorial|remember|children|twelve|generation')
def stones(p): p.land([(0, 28), (120, 32)], 'moss'); p.water(22); p.land([(0, 14), (60, 16), (120, 12)], 'ochre'); [p.oval(a, b, w, h, c) for a, b, w, h, c in ((26, 15, 9, 5.4, 'stone'), (44, 14, 10, 6, 'slate'), (62, 15, 9, 5.6, 'stone'), (34, 24, 9, 5.4, 'slate'), (52, 25, 10, 6, 'stone'), (42, 34, 8, 5, 'stone'), (54, 36, 6, 4, 'slate'), (47, 43, 6, 4.4, 'stone'))]; p.who(80, 8, 'red', 'point', f=-1); p.who(92, 7, 'blue', 'stand', 'hair', .65, -1)
@scene('Jos', '6-9', 'peach', 'jericho|wall|trumpet|shout|city|horns')
def jericho(p): p.land([(0, 22), (120, 24)], 'ochre'); wall(p, 4, 20, 34, 38); p.cut([(38, 20), (38, 52), (46, 44), (50, 32), (58, 26), (62, 20)], 'clay'); [p.cut([(x, y), (x + 7, y + 2), (x + 6, y + 7), (x - 1, y + 5)], 'sand') for x, y in ((44, 48), (56, 40), (64, 28), (52, 22), (70, 20))]; p.cloud(56, 22, 'cream', 1); p.land([(0, 14), (120, 14)], 'clay'); [p.who(x, 6, c, 'point', s=.9, f=-1) for x, c in ((60, 'red'), (76, 'cream'), (92, 'blue'))]; [horn(p, x, 24, .6, -1) for x in (52, 68, 84)]
@scene('Jos', '10-12', 'wheat', 'sun|moon|stand|battle|kings|fought|fear')
def sunstill(p): sun(p, 34, 52, 12); moon(p, 82, 58, 7, 'cream'); ground(p, 'clay', 14, 'ochre', 30); p.who(50, 13, 'red', 'up', 'helmet', 1.15); sword(p, 72, 10, .7, 80); shield(p, 24, 16, 8, 'blue')
@scene('Jos', '13-22', 'mint', 'inheritance|land|border|lot|tribe|territory|rest')
def mapscroll(p): p.land([(0, 12), (120, 12)], 'brown'); scroll(p, 12, 10, 70, 46, 0); p.brush([(26, 52, 1), (22, 40, 1.4), (26, 28, 1.4), (22, 14, 1)], 'blue'); p.blob([(52, 46), (55, 42), (53, 38), (50, 42)], 'sky'); p.brush([(53, 38, 1), (54, 32, 1), (53, 26, 1)], 'sky'); p.blob([(51, 26), (57, 24), (56, 14), (51, 15)], 'sky'); [p.brush(q, 'red') for q in ([(27, 42, .8), (50, 40, .8)], [(27, 32, .8), (52, 31, .8)], [(24, 22, .8), (50, 21, .8)], [(58, 40, .8), (78, 38, .8)], [(58, 28, .8), (78, 26, .8)])]; [p.oval(x, y, 1.6, 1.6, 'dark') for x, y in ((38, 36), (40, 26), (66, 33), (36, 47), (68, 20), (38, 16))]
@scene('Jos', '23-24', 'cream', 'serve|choose|house|covenant|witness|household')
def household(p): ground(p, 'moss', 14, 'green', 24); house(p, 10, 12, 44, 30, 'sand', 'dark'); p.cut([(6, 41), (58, 41), (54, 47), (10, 47)], 'clay'); tree(p, 80, 12, 1.4); p.who(44, 9, 'red', 'stand', s=.95); p.who(58, 9, 'blue', 'stand', 'veil', .9, -1); p.who(68, 7, 'ochre', 'stand', 'hair', .6, -1)

# Judges
@scene('Jdg', '1-5', 'peach', 'deborah|judge|sing|palm|barak|arise|village')
def deborah(p): ground(p, 'ochre', 14, 'moss', 28); tree(p, 40, 14, 1.65, 'palm'); p.who(56, 12, 'red', 'sit', 'veil', 1.1, hair='sky'); p.who(78, 10, 'slate', 'stand', 'helmet', f=-1); p.who(16, 10, 'green', 'stand', 'veil', hair='cream')
@scene('Jdg', '6', 'mint', 'gideon|fleece|dew|angel|valiant|threshing|sign')
def fleece(p): p.land([(0, 28), (120, 32)], 'moss'); sun(p, 80, 46, 8); p.land([(0, 22), (120, 20)], 'green'); p.blob([(18, 14), (24, 24), (36, 22), (46, 27), (58, 22), (68, 24), (70, 14), (62, 7), (52, 10), (40, 5), (28, 9)], 'cream'); [p.brush([(a, b, .4), (a + 2, b + 2, 1.2), (a + 4, b, .4)], 'sand') for a, b in ((28, 16), (38, 18), (48, 14), (58, 17), (42, 11))]; [p.oval(x, y, 1, 1.4, 'sky', n=6) for x, y in ((24, 27), (40, 30), (54, 29), (68, 28), (34, 26))]; p.who(86, 10, 'blue', 'pray', f=-1)
@scene('Jdg', '7-12', 'night', 'torch|trumpet|camp|three hundred|midian|sword|jars')
def torches(p): p.land([(0, 30), (120, 34)], 'deep'); [tent(p, x, 29, .55, 'slate', 'deep') for x in (20, 42, 64, 86)]; ground(p, 'dark', 14); [(p.who(x, 8, c, 'point', s=1.05), jar(p, x + 13, 20, .75), flame(p, x + 13, 35, .8), p.glow(x + 13, 43, 9, 'ochre', 9)) for x, c in ((12, 'red'), (40, 'blue'), (68, 'green'))]
@scene('Jdg', '13-15', 'wheat', 'samson|lion|honey|strength|riddle|strong|bees')
def honey(p): ground(p, 'ochre', 14, 'moss', 26); beast(p, 34, 12, 1.7, 1, 'lion'); p.who(82, 10, 'red', 'up', 'hair', 1.2, -1); [(p.oval(x, y, 1.5, 1.2, 'gold', n=6), p.oval(x - .6, y + 1.4, 1.2, .8, 'cream', n=6)) for x, y in ((26, 48), (38, 54), (44, 47), (18, 54), (32, 60))]
@scene('Jdg', '16-21', 'dusk', 'pillars|philistines|delilah|house|died|temple|hair')
def pillars(p): p.land([(0, 12), (120, 12)], 'dark'); p.cut([(4, 58), (92, 63), (92, 72), (4, 67)], 'stone'); [p.cut([(x, 12), (x + 11, 12), (x + 10 + q, 60), (x + 1 + q, 60)], 'sand') for x, q in ((22, -4), (64, 4))]; [box(p, x - 2, 10, 15, 4, 'stone') for x in (22, 64)]; p.who(48.5, 12, 'red', 'up', 'hair', 1.45); [p.cut([(x, y), (x + 5, y + 2), (x + 3, y + 6), (x - 1, y + 4)], 'stone') for x, y in ((14, 44), (84, 40), (46, 56), (10, 22), (86, 20))]

# Ruth
@scene('Rut', '1', 'peach', 'go|people|god|naomi|bethlehem|return|widow')
def road_(p): p.land([(0, 38), (60, 44), (120, 38)], 'moss'); city(p, 38, 60, 92, 14, ('sand', 'clay'), 2); p.land([(0, 32), (120, 36)], 'ochre'); road(p, 40, -2, 40, 76, 38); p.who(34, 12, 'slate', 'stand', 'veil', 1.1, hair='slate'); p.who(50, 12, 'red', 'stand', 'veil', 1.1, hair='rose'); tree(p, 12, 26, .9)
@scene('Rut', '2', 'wheat', 'glean|field|boaz|wings|refuge|harvest|favor')
def glean(p): p.land([(0, 40), (120, 44)], 'ochre'); p.land([(0, 28), (120, 26)], 'clay'); sheaf(p, 14, 24, 1.05); sheaf(p, 84, 24, 1.05); p.who(40, 16, 'red', 'kneel', 'veil', 1.15, hair='rose'); p.who(66, 20, 'blue', f=-1); [wheat(p, x, -2, 14 + x * 7 % 6) for x in range(2, 118, 6)]
@scene('Rut', '3-4', 'cream', 'redeem|sandal|gate|elders|wife|son|bless')
def gate(p): p.land([(0, 20), (120, 20)], 'ochre'); wall(p, 6, 16, 84, 42, 'sand', gate=(13, 32)); p.who(34, 8, 'blue', 'stand', s=1.1); p.who(56, 8, 'red', 'stand', 'veil', 1.1, -1, 'rose')

# 1 Samuel
@scene('1Sa', '1-2', 'brown', 'hannah|pray|child|vow|asked|heart|rejoic')
def hannah(p): p.land([(0, 14), (120, 14)], 'dark'); [box(p, x, 12, 8, 56, 'clay') for x in (10, 78)]; [box(p, x - 2, 64, 12, 5, 'ochre') for x in (10, 78)]; p.who(46, 11, 'blue', 'pray', 'veil', 1.6, hair='sky'); p.glow(56, 52, 9, 'gold', 12)
@scene('1Sa', '3-4', 'night', 'speak|servant|listening|samuel|voice|called|eli')
def samuel(p): p.land([(0, 14), (120, 14)], 'deep'); box(p, 14, 12, 52, 7, 'brown'); box(p, 14, 19, 50, 5, 'cream'); p.oval(20, 25, 7, 3, 'sand'); p.who(38, 20, 'cream', 'sit', 'hair', 1.1); oillamp(p, 78, 24, .9); box(p, 68, 12, 22, 11, 'brown'); p.glow(90, 38, 8, 'ochre', 10); p.glow(40, 62, 6, 'cream', 9)
@scene('1Sa', '5-9', 'cream', 'ark|cart|cows|philistines|ebenezer|king|help')
def cart(p): ground(p, 'ochre', 14, 'moss', 26); arkbox(p, 30, 24, .95); box(p, 12, 18, 38, 6, 'brown'); [(p.oval(x, 16, 7, 7, 'brown'), p.oval(x, 16, 4.4, 4.4, 'sand'), p.oval(x, 16, 1.6, 1.6, 'dark')) for x in (18, 44)]; bar(p, (50, 20), (62, 22), 1.6, 'dark'); beast(p, 72, 9, 1.1, 1, 'cow'); beast(p, 80, 14, 1, 1, 'cow', 'cream')
@scene('1Sa', '10-16', 'wheat', 'anoint|david|oil|heart|appearance|spirit|obey|king')
def anointing(p): ground(p, 'moss', 14, 'green', 24); p.who(28, 10, 'cream', 'point', s=1.4); horn(p, 58, 47, .8, -1); p.brush([(58, 46, 1.4), (57, 42, 1.2), (58, 37, 1.6)], 'gold'); p.who(56, 10, 'red', 'pray', 'hair', 1.3, -1); p.sheep(80, 9, 1, -1)
@scene('1Sa', '17', 'peach', 'goliath|battle|stone|sling|sword|spear|philistine|david')
def goliath(p): p.land([(0, 26), (120, 32)], 'moss'); ground(p, 'ochre', 14); p.who(66, 10, 'slate', 'stand', 'helmet', 2, -1) if not p.pix else giant(p, 66, 10); p.who(22, 9, 'red', 'up', 'hair', .95); p.brush([(29, 36, .6), (36, 43, .7), (32, 48, .7)], 'brown'); p.oval(33, 49, 1.8, 1.8, 'stone'); [p.oval(x, 5, 2, 1.4, 'stone') for x in (34, 39, 45)]
def giant(p, x, y): p.blob([(x - 11, y), (x - 9, y + 34), (x, y + 39), (x + 9, y + 34), (x + 11, y)], 'slate'); [p.brush([(x + q * 8, y + 33, 5), (x + q * 13, y + 22, 4.4), (x + q * 13, y + 16, 4)], 'slate') for q in (-1, 1)]; p.oval(x, y + 44, 5.4, 6, 'clay'); p.blob([(x - 5, y + 42), (x + 5, y + 42), (x + 3, y + 35), (x - 3, y + 35)], 'dark'); p.cut([(x - 6, y + 46), (x + 6, y + 46), (x + 5, y + 52), (x - 5, y + 52)], 'stone'); p.brush([(x, y + 52, 2.6), (x + 3, y + 57, 2.4)], 'red'); [p.oval(x + q * 2 - .4, y + 45, .8, .8, 'ink') for q in (-1, 1)]; bar(p, (x + 16, y), (x + 16, y + 56), 2.4, 'brown'); shield(p, x - 14, y + 20, 8, 'red')
@scene('1Sa', '18-20', 'cream', 'jonathan|arrow|friend|soul|love|covenant|bow')
def arrows(p): ground(p, 'moss', 14, 'green', 26); p.brush([(20, 12, 1.8), (36, 24, 2.6), (36, 44, 2.6), (20, 56, 1.8)], 'brown'); p.brush([(20, 12, .7), (20, 56, .7)], 'cream'); [(p.brush([(a, b, 1.2), (a + 26, b + 7, 1.2)], 'dark'), p.cut([(a + 25, b + 9.4), (a + 32, b + 8.6), (a + 26.4, b + 4)], 'stone'), p.cut([(a, b + 2), (a - 6, b + .4), (a, b - 2)], 'red')) for a, b in ((22, 32), (52, 52))]; rock(p, 82, 12, 11, 14)
@scene('1Sa', '21-31', 'brown', 'cave|saul|robe|david|mercy|hid|refuge|spare')
def cave(p): p.cut([(-5, -4), (-5, 60), (14, 70), (44, 72), (80, 70), (104, 58), (125, 60), (125, -4)], 'slate'); p.blob([(20, 8), (18, 36), (34, 56), (54, 58), (72, 40), (76, 8)], 'gold' if not p.pix else 'ochre'); p.land([(0, 12), (120, 12)], 'dark'); p.who(56, 11, 'wine', 'stand', 'crown', 1.15, -1); p.who(28, 10, 'green', 'kneel', 'hair', 1.1); [p.cut([(x, 72), (x + 6, 72), (x + 3, y)], 'slate') for x, y in ((34, 48), (52, 46), (64, 52))]

# 2 Samuel
@scene('2Sa', '1-5', 'dusk', 'jerusalem|city|king|zion|stronghold|anointed|hebron')
def davidcity(p): p.land([(0, 30), (120, 28)], 'wine'); mount(p, 48, 8, 58, 34, 'clay'); wall(p, 18, 32, 60, 13); city(p, 44, 24, 72, 22, ('sand', 'cream', 'stone'), 5, 'gold'); ground(p, 'dark', 12); [tree(p, x, 10, .8, 'cypress', 'green') for x in (8, 16, 84, 92)]
@scene('2Sa', '6', 'wheat', 'dance|ark|rejoic|david|music|before')
def dancing(p): ground(p, 'ochre', 12, 'clay', 24); arkbox(p, 26, 24, .9); p.who(12, 9, 'blue', s=.95); p.who(42, 9, 'green', s=.95, f=-1); p.who(66, 14, 'cream', 'up', 'crown', 1.4); harp(p, 88, 8, .7); [p.brush([(x, y, .4), (x + 3, y + 3, 1.2), (x + 5, y - 1, .4)], 'red') for x, y in ((52, 52), (80, 46), (50, 30))]
@scene('2Sa', '7,22-23', 'night', 'house|throne|forever|rock|fortress|lamp|kingdom|deliver')
def davidthrone(p): p.glow(48, 40, 26, 'ochre'); p.land([(0, 14), (120, 14)], 'dark'); throne(p, 48, 12, 1.3); shield(p, 14, 22, 8, 'blue'); harp(p, 84, 13, .85)
@scene('2Sa', '8-14', 'brown', 'table|kindness|mephibosheth|sinned|nathan|lamb|eat')
def table(p): p.land([(0, 12), (120, 12)], 'dark'); p.who(20, 14, 'wine', 'stand', 'crown', 1.3); p.who(76, 14, 'green', 'stand', s=1.2, f=-1); box(p, 14, 12, 68, 14, 'brown'); box(p, 10, 24, 76, 4, 'cream'); bread(p, 34, 28, .9); cup(p, 50, 28, .7); p.oval(64, 30, 6, 2.4, 'ochre'); p.oval(63, 33, 2, 2, 'red'); oillamp(p, 48, 56, .7); p.glow(58, 66, 5, 'ochre', 8)
@scene('2Sa', '15-20', 'green', 'absalom|son|oak|weep|battle|forest|mule')
def oak(p): p.land([(0, 20), (120, 24)], 'leaf'); tree(p, 44, 12, 2, 'round', 'moss'); beast(p, 80, 9, 1.2, 1, 'donkey'); p.land([(0, 10), (120, 10)], 'green'); tree(p, 8, 10, 1, 'round', 'green'); sword(p, 58, 6, .45, 60)
@scene('2Sa', '21,24', 'peach', 'threshing|altar|angel|plague|bethlehem|cost|araunah')
def threshing(p): p.land([(0, 26), (120, 24)], 'moss'); p.oval(46, 16, 40, 11, 'ochre'); p.oval(46, 17, 33, 8, 'gold'); altar(p, 46, 15, 1.1); sheaf(p, 14, 12, .9); angel(p, 82, 20, 1.2, 'cream', f=-1); beast(p, 22, 5, .7, 1, 'cow')

# 1 Kings
@scene('1Ki', '1-4', 'wheat', 'solomon|wisdom|throne|judge|understanding|king|discern')
def solomon(p): p.land([(0, 12), (120, 12)], 'brown'); [box(p, 26 - i * 5, 8 + (3 - i) * 4 - 6, 44 + i * 10, 5, ('stone', 'sand')[i % 2]) for i in range(4)]; throne(p, 48, 18, 1.25); p.who(48, 26, 'blue', 'stand', 'crown', 1.05); beast(p, 14, 12, .85, 1, 'lion', 'gold'); beast(p, 82, 12, .85, -1, 'lion', 'gold')
@scene('1Ki', '5-9', 'peach', 'temple|house|cedar|gold|dedicat|glory|dwell|name')
def temple_(p): p.land([(0, 22), (120, 24)], 'moss'); temple(p, 48, 14, 1.3); ground(p, 'ochre', 14); [p.brush([(x, 14, 4), (x, 36, 3.6), (x, 42, 5)], 'clay') for x in (22, 74)]; p.who(48, 7, 'red', 'up', 'crown', .75)
@scene('1Ki', '10-14', 'cream', 'sheba|queen|gold|spices|camels|riches|wisdom')
def sheba(p): ground(p, 'ochre', 14, 'sand', 28); tree(p, 14, 16, 1.2, 'palm'); beast(p, 34, 12, 1.5, 1, 'camel'); p.who(35, 41, 'red', 'stand', 'crown', .95); box(p, 66, 10, 20, 11, 'brown'); p.blob([(66, 21), (70, 27), (78, 28), (86, 21)], 'gold'); [p.oval(x, y, 1.6, 1.6, c, n=7) for x, y, c in ((72, 27, 'red'), (78, 26, 'sky'), (82, 24, 'gold'))]; jar(p, 94, 8, .7)
@scene('1Ki', '15-17', 'dusk', 'ravens|brook|elijah|drought|widow|flour|bread')
def ravens(p): p.land([(0, 38), (40, 30), (120, 40)], 'wine'); rock(p, 14, 14, 24, 40, 'slate'); ground(p, 'brown', 18); p.who(34, 14, 'sand', 'pray', s=1.2); [(bird(p, x, y, .85, -1, 'ink'), bread(p, x - 12, y - 3, .32)) for x, y in ((66, 48), (86, 60))]; p.water(9)
@scene('1Ki', '18', 'storm', 'carmel|fire|baal|altar|answer|rain|prophets')
def carmel(p): p.land([(0, 26), (120, 28)], 'green'); p.cut([(38, 74), (58, 74), (54, 40), (62, 40), (48, 24), (36, 42), (43, 42)], 'gold'); p.glow(48, 40, 20, 'ochre', 14); altar(p, 48, 14, 1.7); ground(p, 'dark', 13); p.water(6, 'sky'); p.who(84, 9, 'sand', 'up', s=1.1)
@scene('1Ki', '19', 'blue', 'whisper|wind|earthquake|cave|horeb|angel|broom|quiet')
def whisper(p): p.cut([(-5, -4), (-5, 56), (12, 66), (40, 58), (60, 34), (76, 12), (80, -4)], 'slate'); p.blob([(14, 10), (14, 32), (24, 42), (36, 38), (42, 24), (42, 10)], 'ink'); p.land([(0, 10), (120, 10)], 'dark'); p.who(34, 9, 'sand', 'stand', s=1.15); [p.brush([(56 + a, 30 + b, .4), (66 + a, 34 + b, 1.4), (76 + a, 30 + b, 1.2), (74 + a, 25 + b, .5)], 'sky') for a, b in ((0, 26), (12, 12), (4, 0))]
@scene('1Ki', '20-22', 'green', 'vineyard|naboth|ahab|inheritance|king|prophet')
def naboth(p): p.land([(0, 28), (120, 30)], 'moss'); box(p, 64, 24, 28, 36, 'cream'); box(p, 62, 58, 32, 5, 'gold'); [box(p, x, 40, 4, 8, 'dark') for x in (70, 82)]; p.land([(0, 12), (120, 12)], 'brown'); vine(p, 6, 10, 54, 26, 4); p.who(76, 8, 'wine', 'point', 'crown', 1, -1)

# 2 Kings
@scene('2Ki', '1-3', 'dusk', 'chariot|whirlwind|elijah|elisha|mantle|heaven|spirit')
def chariot(p): p.glow(40, 48, 24, 'ochre', 14); beast(p, 64, 36, 1.1, 1, 'horse', 'red'); beast(p, 72, 32, 1.1, 1, 'horse', 'ochre'); p.cut([(18, 42), (44, 42), (46, 56), (40, 52), (22, 52)], 'gold'); [p.oval(x, 38, 6.4, 6.4, 'red') or p.oval(x, 38, 4, 4, 'gold') for x in (24, 40)]; p.who(32, 45, 'sand', 'up', s=.9); [flame(p, x, y, s) for x, y, s in ((8, 30, .8), (20, 24, .7), (46, 26, .6))]; ground(p, 'dark', 12, 'wine', 20); p.who(84, 7, 'blue', 'up', s=.8)
@scene('2Ki', '4', 'wheat', 'oil|widow|jars|shunammite|son|vessels|debt')
def oiljars(p): p.land([(0, 14), (120, 14)], 'clay'); [jar(p, x, y, s, c) for x, y, s, c in ((14, 12, 1.1, 'clay'), (32, 13, 1.3, 'sand'), (14, 38, .7, 'brown'), (82, 11, 1.2, 'clay'), (92, 8, .8, 'sand'))]; p.who(62, 11, 'blue', 'stand', 'veil', 1.35, -1, 'sand'); jar(p, 47, 36, .55); p.brush([(43, 46, 1), (36, 45, 1.6), (33, 38, 1.4)], 'gold')
@scene('2Ki', '5', 'mint', 'naaman|jordan|wash|leprosy|clean|seven|gold')
def naaman(p): p.land([(0, 34), (120, 38)], 'moss'); beast(p, 80, 30, .9, -1, 'horse'); tree(p, 14, 32, .9); p.who(44, 20, 'cream', 'up', 'hair', 1.35); p.water(28); [p.brush([(44 - k, 26 - k * .3, .4), (44, 23 - k * .4, 1), (44 + k, 26 - k * .3, .4)], 'cream') for k in (12, 18)]; p.water(12, 'deep'); reeds(p, (8, 22), (90, 24))
@scene('2Ki', '6-8', 'red', 'chariots|horses|eyes|open|afraid|army|fire|see')
def hillsfire(p): p.land([(0, 40), (40, 48), (80, 42), (120, 48)], 'wine'); [(beast(p, x, y, .6, f, 'horse', 'ochre'), flame(p, x - f * 9, y + 2, .6)) for x, y, f in ((14, 44, 1), (44, 47, 1), (76, 43, -1))]; wall(p, 20, 16, 52, 16, 'clay'); ground(p, 'dark', 16); p.who(34, 11, 'sand', 'point', s=1.1); p.who(58, 11, 'blue', 'up', 'hair', 1)
@scene('2Ki', '9-17', 'storm', 'king|jehu|samaria|sin|assyria|evil|drove')
def jehu(p): p.land([(0, 26), (120, 24)], 'green'); beast(p, 70, 12, 1.3, 1, 'horse', 'brown'); p.cut([(12, 16), (44, 16), (48, 34), (40, 29), (16, 29)], 'red'); [(p.oval(x, 14, 8, 8, 'dark'), p.oval(x, 14, 5.4, 5.4, 'sand'), p.oval(x, 14, 2, 2, 'dark')) for x in (20, 40)]; bar(p, (44, 22), (62, 26), 1.4, 'dark'); p.who(28, 22, 'wine', 'point', 'crown', 1.05); ground(p, 'dark', 8)
@scene('2Ki', '18-21', 'blue', 'hezekiah|shadow|steps|pray|heal|angel|assyria|trust')
def sundial(p): sun(p, 78, 58, 8); p.land([(0, 12), (120, 12)], 'deep'); [box(p, 12 + i * 9, 10, 64 - i * 9, 6 + i * 6 - i * 0, 'sand' if i % 2 else 'stone') for i in range(6)]; box(p, 70, 10, 7, 46, 'clay'); [p.cut([(13 + i * 9, 16 + i * 6), (21 + i * 9, 16 + i * 6), (21 + i * 9, 14.4 + i * 6), (13 + i * 9, 14.4 + i * 6)], 'slate') for i in range(4)]; p.who(90, 8, 'red', 'up', 'crown', .95)
@scene('2Ki', '22-23', 'brown', 'josiah|book|law|found|covenant|read|heart')
def josiah(p): p.land([(0, 12), (120, 12)], 'dark'); wall(p, 4, 12, 24, 40, 'clay', False); p.who(38, 11, 'wine', 'point', 'crown', 1.35); scroll(p, 56, 22, 32, 28, 6); p.glow(72, 36, 26, 'ochre', 14); scroll(p, 56, 22, 32, 28, 6)
@scene('2Ki', '24-25', 'red', 'babylon|jerusalem|captive|burned|exile|carried|broke')
def exile(p): p.land([(0, 26), (120, 26)], 'wine'); city(p, 24, 4, 60, 30, ('dark', 'slate'), 3, 'gold'); [flame(p, x, y, s) for x, y, s in ((12, 42, .9), (30, 46, 1.1), (50, 40, .9))]; ground(p, 'dark', 16); [p.who(x, 8, c, 'stand', h, s) for x, c, h, s in ((34, 'slate', 'cloth', .95), (50, 'blue', 'veil', .95), (62, 'clay', 'hair', .6), (76, 'green', 'cloth', .95), (92, 'slate', 'helmet', 1))]; chain(p, 38, 18, 9, 5.6, 0, 'stone')

# 1 Chronicles
@scene('1Ch', '1-9', 'cream', 'sons|father|generations|descend|family|clans')
def familytree(p):
    ground(p, 'moss', 12, 'green', 20); p.brush([(48, 8, 8), (48, 28, 6), (48, 50, 4)], 'brown'); br = [(24, 34), (72, 36), (16, 50), (82, 52), (34, 60), (62, 62), (48, 66)]
    for x, y in br: p.brush([(48, max(22, y - 20), 2.6), ((48 + x) / 2, y - 6, 2), (x, y, 1.4)], 'brown'); p.blob([(x - 11, y - 2), (x - 6, y + 6), (x + 5, y + 6), (x + 11, y - 1), (x, y - 5)], ('moss', 'green')[int(x) % 2])
    for x, y in br: box(p, x - 6, y - 2, 12, 6, 'cream'); p.brush([(x - 4, y + 1, .8), (x, y + 1.3, 1), (x + 4, y + 1, .8)], 'dark')
@scene('1Ch', '10-12,18-20', 'wheat', 'mighty|men|army|spear|shield|strong|warriors')
def mightymen(p): ground(p, 'ochre', 12, 'clay', 26); [(p.who(x, y, c, 'stand', 'helmet', 1.15), shield(p, x + 1, y + 9, 6.6, k), bar(p, (x + 12, y), (x + 12, y + 42), 1.2, 'brown'), p.cut([(x + 10, y + 41), (x + 14, y + 41), (x + 12, y + 49)], 'stone')) for x, y, c, k in ((16, 16, 'slate', 'blue'), (44, 16, 'slate', 'red'), (72, 16, 'slate', 'green'))]
@scene('1Ch', '13-16', 'peach', 'thanks|sing|praise|music|joy|cymbals|harps|seek')
def musicians(p): ground(p, 'ochre', 12, 'moss', 22); p.who(16, 10, 'cream', s=1.2); harp(p, 32, 16, .8); p.who(54, 10, 'blue', 'up', s=1.2); [p.oval(x, 41, 4, 4, 'gold') for x in (43.6, 64.6)]; p.who(88, 10, 'red', 'point', s=1.2, f=-1); horn(p, 84, 37, .65, -1)
@scene('1Ch', '17,21-22,28', 'brown', 'plan|build|house|solomon|courage|david|work')
def plans(p): p.land([(0, 12), (120, 12)], 'dark'); p.who(14, 12, 'wine', 'point', 'crown', 1.4); p.who(84, 12, 'blue', 'stand', 'crown', 1, -1); scroll(p, 32, 14, 40, 44, 0); temple(p, 52, 26, .55, 'sand', 'clay'); [p.brush([(38, y, .8), (66, y, .8)], 'red') for y in (22, 52)]
@scene('1Ch', '23-27,29', 'wheat', 'gold|offering|willing|give|yours|greatness|levites|treasur')
def treasure(p):
    p.land([(0, 12), (120, 12)], 'brown'); box(p, 22, 10, 50, 22, 'clay'); [box(p, x, 10, 4, 22, 'gold') for x in (30, 60)]; p.cut([(22, 34), (72, 34), (68, 60), (26, 60)], 'brown'); p.blob([(24, 31), (30, 40), (46, 43), (62, 40), (70, 31)], 'gold'); [p.oval(x, y, 2.6, 2.4, c, n=8) for x, y, c in ((34, 37, 'red'), (44, 40, 'cream'), (54, 38, 'sky'), (61, 35, 'ochre'))]
    cup(p, 84, 8, .9); [p.oval(x, 7, 3.4, 1.6, 'gold') for x in (12, 18, 80)]; crown(p, 11, 12, .55)

# 2 Chronicles
@scene('2Ch', '1-4,8-9', 'mint', 'solomon|gold|ships|hiram|wisdom|cedar|riches')
def ships(p): p.land([(0, 34), (120, 32)], 'ochre'); p.water(28); boat(p, 44, 24, 1.2, 1, 'red', oars=True); p.water(16, 'blue', 'cream'); boat(p, 96, 33, .34, 1, 'cream'); p.water(8, 'deep'); [p.oval(x, 41, 3.6, 3, 'gold') for x in (30, 54, 62)]
@scene('2Ch', '5-7', 'dusk', 'glory|cloud|temple|humble|pray|heal|land|fire')
def cloudtemple(p): p.land([(0, 20), (120, 20)], 'wine'); temple(p, 48, 14, 1.35); [p.cloud(x, y, c, s) for x, y, c, s in ((26, 56, 'cream', 1.4), (68, 58, 'cream', 1.5), (48, 63, 'gold', 1.3), (14, 24, 'cream', .9), (82, 24, 'cream', .9))]; ground(p, 'dark', 13); [p.who(x, 6, c, 'pray', s=.75) for x, c in ((26, 'red'), (44, 'blue'), (62, 'green'))]
@scene('2Ch', '10-16', 'storm', 'strong|seek|eyes|asa|help|battle|cities|rely')
def towers(p): p.land([(0, 22), (120, 26)], 'green'); wall(p, 22, 14, 52, 28, 'stone', gate=(9, 21), line='slate'); wall(p, 8, 12, 18, 46, 'stone', line='slate'); wall(p, 70, 12, 18, 46, 'stone', line='slate'); [box(p, x, 42, 4, 7, 'gold') for x in (15, 77)]; ground(p, 'dark', 12); p.brush([(48, 45, 1.2), (48, 66, 1)], 'dark'); p.cut([(48, 66), (62, 62), (48, 57)], 'red')
@scene('2Ch', '17-25', 'wheat', 'jehoshaphat|sing|battle|praise|stand|afraid|army|victory')
def singers(p): ground(p, 'ochre', 12, 'moss', 26); [p.who(x, 18, 'slate', 'stand', 'helmet', .9) for x in (12, 26, 40, 54, 68, 82)]; p.land([(0, 14), (120, 14)], 'clay'); [p.who(x, 6, c, 'up', s=1.15) for x, c in ((20, 'cream'), (46, 'cream'), (72, 'cream'))]; [p.brush([(x, y, .5), (x, y + 6, .9), (x + 3, y + 5, .7)], 'red') for x, y in ((33, 50), (59, 54), (86, 50))]
@scene('2Ch', '26-32', 'peach', 'hezekiah|passover|doors|consecrat|priests|cleans|heart|uzziah')
def doorsopen(p): p.land([(0, 14), (120, 14)], 'ochre'); wall(p, 6, 12, 82, 52, 'sand', False); p.cut([(30, 12), (30, 46), (38, 56), (48, 58), (58, 56), (66, 46), (66, 12)], 'gold'); [p.cut([(48 + q * 18, 12), (48 + q * 18, 48), (48 + q * 32, 54), (48 + q * 32, 7)], 'brown') for q in (-1, 1)]; p.who(48, 11, 'cream', 'up', 'mitre', 1.2)
@scene('2Ch', '33-36', 'brown', 'cyrus|babylon|build|years|proclam|jerusalem|kingdom')
def decree(p): p.land([(0, 12), (120, 12)], 'dark'); p.oval(48, 38, 33, 15, 'clay'); [lines(p, 24 + abs(i - 2.5) * 2, 47 - i * 4, 48 - abs(i - 2.5) * 4, 1, 1, 'dark', 'dark') for i in range(6)]; [p.oval(48 + q * 31, 38, 4, 11, 'brown') for q in (-1, 1)]; crown(p, 48, 56, .7); box(p, 26, 10, 44, 13, 'stone')

# Ezra
@scene('Ezr', '1-2', 'peach', 'return|jerusalem|build|spirit|cyrus|exiles|king')
def caravan(p): p.land([(0, 36), (120, 42)], 'clay'); city(p, 38, 62, 94, 12, ('clay', 'sand'), 8); p.land([(0, 28), (120, 34)], 'ochre'); [p.who(12 + i * 12, 26 + i * 1.2, c, s=.6) for i, c in enumerate(('blue', 'red', 'green', 'cream', 'wine'))]; p.land([(0, 18), (120, 18)], 'sand'); beast(p, 22, 8, 1.2, 1, 'camel'); p.who(50, 9, 'red', 'point', s=1.15); beast(p, 74, 7, 1, 1, 'donkey'); p.who(92, 7, 'blue', 'stand', 'veil', 1)
@scene('Ezr', '3-4', 'wheat', 'foundation|altar|shout|praise|stones|wept|joy')
def foundation(p): ground(p, 'ochre', 12, 'clay', 26); [box(p, 10 + i % 4 * 18 + i // 4 * 9, 10 + i // 4 * 9, 17, 8.4, ('stone', 'sand')[i % 2]) for i in range(7)]; p.who(24, 28, 'cream', 'up', 'mitre', 1); p.who(60, 27, 'blue', 'up', s=1); p.who(88, 8, 'red', 'pray', s=1.05, f=-1)
@scene('Ezr', '5-6', 'brown', 'decree|vessels|gold|silver|house|expense|temple')
def vessels(p): p.land([(0, 14), (120, 14)], 'dark'); p.glow(46, 34, 26, 'ochre', 14); box(p, 8, 10, 80, 8, 'brown'); cup(p, 22, 18, 1.2); jar(p, 46, 18, 1.5, 'gold', 'ochre'); cup(p, 70, 18, 1.1, 'stone'); p.oval(84, 21, 6, 3, 'gold')
@scene('Ezr', '7-10', 'cream', 'ezra|law|study|hand|read|pray|teach|statutes')
def ezra(p): p.land([(0, 12), (120, 12)], 'brown'); p.who(18, 12, 'blue', 'point', s=1.5); scroll(p, 42, 14, 44, 38, 8); quill(p, 78, 40, .9)

# Nehemiah
@scene('Neh', '1-2', 'night', 'pray|king|night|walls|gates|broken|hand|heaven')
def nightride(p): wall(p, 40, 14, 30, 26, 'slate', line='ink'); p.cut([(70, 14), (70, 34), (78, 28), (84, 18), (90, 14)], 'slate'); wall(p, 0, 14, 18, 16, 'slate', line='ink'); ground(p, 'dark', 16); beast(p, 34, 8, 1.2, 1, 'donkey', 'clay'); p.who(32, 23, 'red', 'point', s=.95); moon(p, 78, 58, 8); [p.cut([(x, 8), (x + 7, 9), (x + 6, 14), (x, 13)], 'slate') for x in (62, 74, 86)]
@scene('Neh', '3-7', 'peach', 'wall|build|work|sword|enemies|guard|mind|repair')
def building(p): p.land([(0, 20), (120, 24)], 'moss'); wall(p, 4, 14, 50, 36); wall(p, 54, 14, 36, 20, teeth=False); box(p, 60, 34, 9, 5, 'clay'); ground(p, 'ochre', 13); p.who(66, 36, 'red', 'point', s=.95); p.who(24, 7, 'blue', 'stand', s=1.1); sword(p, 38, 7, .55, 80); p.who(84, 7, 'green', 'stand', s=1.1, f=-1); box(p, 70, 16, 8, 5, 'clay')
@scene('Neh', '8-10', 'wheat', 'joy|strength|law|read|book|understand|people|bless')
def platform(p): p.land([(0, 24), (120, 26)], 'ochre'); box(p, 28, 14, 40, 20, 'brown'); [p.brush([(30, y, .5), (48, y + .4, 1), (66, y, .5)], 'dark') for y in (20, 27)]; p.who(48, 34, 'cream', 'up', 'mitre', 1.15); p.land([(0, 12), (120, 12)], 'clay'); [p.who(x, 4, c, 'up' if i % 2 else 'stand', h, .85) for i, (x, c, h) in enumerate(((10, 'red', 'cloth'), (24, 'blue', 'veil'), (39, 'green', 'cloth'), (55, 'ochre', 'veil'), (71, 'wine', 'cloth'), (86, 'sky', 'veil')))]
@scene('Neh', '11-13', 'mint', 'dedicat|singers|thanks|gates|rejoic|choir|city')
def choir(p): p.land([(0, 16), (120, 18)], 'moss'); wall(p, 4, 12, 86, 32, gate=(10, 24)); [p.who(x, 47, c, 'up', s=.7) for x, c in ((12, 'cream'), (24, 'red'), (36, 'cream'), (60, 'blue'), (72, 'cream'), (84, 'green'))]; ground(p, 'ochre', 11); trumpet(p, 14, 4, .8); harp(p, 76, 3, .7)

# Esther
@scene('Est', '1-2', 'peach', 'queen|esther|crown|favor|king|beauty|feast')
def queen(p): p.land([(0, 12), (120, 12)], 'brown'); [(box(p, x, 10, 7, 56, 'cream'), box(p, x - 2, 62, 11, 5, 'gold')) for x in (6, 82)]; [p.brush([(8, 64, 2), (28 if q else 24, 56 - q * 4, 2.6), (48, 64, 2), (70, 56 - q * 4, 2.6), (88, 64, 2)], c) for q, c in ((0, 'wine'), (1, 'red'))]; p.who(48, 11, 'blue', 'stand', 'crown', 1.6); [lily(p, x, 9, 1.1, 'rose') for x in (24, 30, 68, 74)]
@scene('Est', '3-5', 'brown', 'scepter|king|perish|time|fast|mordecai|people')
def scepter(p): p.land([(0, 12), (120, 12)], 'dark'); throne(p, 22, 12, 1.2); p.who(22, 19, 'wine', 'point', 'crown', 1.15); p.brush([(38, 40, 1.8), (62, 50, 1.8)], 'gold'); p.oval(64, 51, 3, 3, 'gold'); p.oval(64, 51, 1.3, 1.3, 'red'); p.who(76, 11, 'blue', 'pray', 'crown', 1.3, -1)
@scene('Est', '6-8', 'wheat', 'mordecai|honor|horse|robe|haman|delight|light')
def honored(p): p.land([(0, 26), (120, 26)], 'ochre'); city(p, 24, 0, 100, 24, ('sand', 'cream', 'clay'), 6); ground(p, 'clay', 14); beast(p, 42, 8, 1.6, 1, 'horse', 'cream'); p.brush([(34, 38, 3.4), (42, 36, 4), (50, 38, 3.4)], 'red'); p.who(42, 36, 'blue', 'up', 'crown', 1); p.who(82, 7, 'green', 'stand', s=1.1)
@scene('Est', '9-10', 'dusk', 'purim|joy|feast|lot|gifts|sorrow|celebrat|peace')
def purim(p): p.land([(0, 14), (120, 14)], 'dark'); scroll(p, 14, 14, 50, 26, 5); [box(p, x, y, 9, 9, c) for x, y, c in ((70, 10, 'cream'), (81, 12, 'ochre'))]; [p.oval(x, y, 1.2, 1.2, 'ink') for x, y in ((72.6, 16.4), (76.4, 12.6), (85.4, 16.4))]; cup(p, 80, 26, .8); crown(p, 38, 48, .9); [p.brush([(x, y, .5), (x + 2, y + 3, 1.6), (x + 4, y, .5)], c) for x, y, c in ((12, 52, 'red'), (62, 54, 'gold'), (70, 62, 'sky'), (20, 64, 'moss'), (56, 66, 'rose'), (86, 54, 'cream'))]
