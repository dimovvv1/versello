"""Scenes from Job to Malachi (see kit.py)."""
from kit import *
from scenes_law import ground, reeds

def swirl(p, x, y, s=1, c='sky'):
    for k in range(6): w = (5 + k * 4) * s; p.brush([(x - w, y + k * 8 * s, .5), (x - w * .3, y + (k * 8 - 3) * s, 2.2 * s), (x + w * .6, y + (k * 8 - 1.6) * s, 2 * s), (x + w, y + (k * 8 + 2) * s, .6)], c)
def ruins(p, y, c='stone'): p.cut([(6, y), (6, y + 26), (10, y + 30), (14, y + 20), (20, y + 24), (22, y)], c); p.cut([(28, y), (29, y + 14), (36, y + 18), (40, y + 10), (46, y + 12), (46, y)], 'slate'); p.cut([(62, y), (62, y + 32), (70, y + 36), (72, y + 24), (80, y + 20), (84, y)], c); p.cut([(66, y), (66, y + 12), (70, y + 16), (75, y + 12), (75, y)], 'ink')
def pot(p, x, y, s=1, c='clay'): p.blob(at(x, y, s)((-5, 0), (-10, 7), (-9, 14), (-5, 18), (5, 18), (9, 14), (10, 7), (5, 0)), c); p.oval(x, y + 18 * s, 6 * s, 1.8 * s, 'dark')

# Job
@scene('Job', '1-2', 'red', 'job|lord gave|taken away|blameless|sores|ashes|integrity')
def ashes(p): p.land([(0, 26), (120, 24)], 'wine'); ground(p, 'dark', 14); p.blob([(14, 8), (24, 20), (48, 24), (72, 18), (84, 8)], 'slate'); p.who(46, 20, 'sand', 'sit', 'hair', 1.4); [p.brush([(x, y, .5), (x - 2, y + 7, 1.4), (x + 1, y + 13, .4)], 'stone') for x, y in ((22, 22), (74, 20), (64, 26))]; pot(p, 88, 6, .6)
@scene('Job', '3-25,32-37', 'brown', 'friends|words|answer|comfort|counsel|wisdom|sorrow')
def friends(p): p.land([(0, 28), (120, 26)], 'dark'); ground(p, 'brown', 14); p.who(22, 12, 'sand', 'sit', 'hair', 1.35); [p.who(x, y, c, 'sit', s=1.15, f=-1) for x, y, c in ((50, 16, 'blue'), (68, 11, 'red'), (88, 14, 'green'))]; oillamp(p, 40, 46, .7); p.glow(49, 56, 6, 'ochre', 9)
@scene('Job', '26-31', 'teal', 'mine|gold|depth|wisdom|precious|hidden|earth|found')
def mine(p): p.land([(0, 60), (60, 64), (120, 58)], 'dark'); p.blob([(20, 6), (14, 34), (40, 48), (72, 40), (80, 20), (74, 6)], 'ink'); [p.cut([(x, y), (x + 3, y + 5), (x + 7, y + 3), (x + 6, y - 2), (x + 2, y - 3)], c) for x, y, c in ((26, 32, 'gold'), (44, 42, 'sky'), (62, 34, 'red'), (30, 14, 'sky'), (12, 52, 'gold'), (86, 48, 'gold'), (70, 16, 'gold'))]; p.who(48, 8, 'red', 'up', 'hair', 1.1); p.oval(39, 38, 2, 2, 'gold')
@scene('Job', '38', 'storm', 'whirlwind|where were you|foundation|sea|dawn|snow|declare')
def whirlwind(p): p.land([(0, 22), (120, 26)], 'slate'); swirl(p, 54, 18, 1.15, 'stone'); swirl(p, 56, 20, .8, 'sky'); ground(p, 'dark', 13); p.who(18, 9, 'sand', 'pray', 'hair', 1.2)
@scene('Job', '9', 'night', 'orion|pleiades|bear|stars|stretches|heavens|constellation')
def orion(p):
    P = [(30, 66), (54, 62), (38, 48), (43, 47), (48, 46), (32, 30), (57, 32)]; [p.brush([(*P[a], .6), (*P[b], .6)], 'slate') for a, b in ((0, 1), (0, 2), (1, 4), (2, 3), (3, 4), (2, 5), (4, 6), (5, 6))]; [star(p, x, y, 4, 'cream') for x, y in P]; [star(p, x, y, 2.6, 'sky') for x, y in ((80, 60), (84, 63), (87, 59), (83, 56), (78, 55), (89, 54))]; ground(p, 'deep', 16, 'night', 24); p.who(82, 11, 'red', 'up', s=1)
@scene('Job', '39-40', 'green', 'behemoth|ostrich|horse|eagle|strength|animals|grass')
def behemoth(p): p.land([(0, 30), (120, 34)], 'leaf'); p.blob([(18, 14), (14, 30), (24, 44), (46, 47), (64, 42), (72, 30), (68, 14)], 'slate'); p.blob([(60, 24), (62, 40), (74, 44), (88, 36), (91, 24), (82, 17), (68, 17)], 'stone'); [box(p, x, 6, 9, 14, 'slate') for x in (22, 36, 52, 62)]; p.oval(74, 36, 1.4, 1.6, 'ink'); [p.oval(x, 33, 1, 1.2, 'ink') for x in (85, 88)]; p.brush([(76, 23, .6), (84, 22, 1.3), (91, 25, .6)], 'ink'); p.brush([(16, 34, 4), (8, 40, 3), (4, 36, 1.6)], 'slate'); p.oval(66, 45, 2.6, 2.8, 'slate'); p.water(9, 'teal', 'sky'); reeds(p, (6, 28), (94, 30))
@scene('Job', '41', 'teal', 'leviathan|sea|deep|hook|fierce')
def leviathan(p): p.water(38, 'blue'); [p.brush([(x - 9, 28, 8), (x - 5, 42 + h, 9), (x + 5, 42 + h, 9), (x + 9, 28, 8)], 'teal') for x, h in ((22, 0), (48, 4))]; p.brush([(70, 24, 10), (68, 46, 9.6), (76, 60, 9), (84, 60, 7)], 'teal'); p.cut([(78, 65), (96, 60), (94, 54), (80, 55)], 'teal'); p.oval(82, 62, 1.5, 1.6, 'gold'); p.brush([(84, 57, .6), (95, 57, 1)], 'cream'); [p.cut([(x, y), (x + 3, y + 6), (x + 6, y)], 'red') for x, y in ((14, 46), (22, 46), (40, 50), (48, 50), (64, 62), (70, 65))]; p.water(26, 'deep', 'cream', 2.4); p.water(12, 'blue')
@scene('Job', '42', 'peach', 'restored|redeemer|blessed|seen|repent|prosper')
def restored(p): p.land([(0, 28), (120, 34)], 'moss'); sun(p, 74, 54, 9); house(p, 8, 26, 26, 18, 'cream'); p.land([(0, 18), (120, 20)], 'green'); p.who(38, 14, 'red', 'up', s=1.2); beast(p, 62, 14, .9, 1, 'camel'); p.sheep(18, 8, .9, 1); p.sheep(80, 7, .9, -1); beast(p, 54, 4, .8, -1, 'cow')

# Psalms
@scene('Psa', '1,92', 'cream', 'tree|streams|fruit|planted|leaf|prosper|delight|palm')
def streamtree(p): p.land([(0, 24), (120, 28)], 'moss'); tree(p, 44, 18, 1.8); fruit(p, 44, 18, 1.8, 'ochre'); p.land([(0, 18), (60, 20), (120, 14)], 'green'); p.cut(spline([(-5, 2), (24, 12), (54, 8), (84, 16), (125, 12)]) + [(125, -4), (-5, -4)], 'blue'); p.ripples('sky', 5, 1, 7); lily(p, 80, 14, 1)
@scene('Psa', '8,19,104,147-148', 'night', 'moon|stars|heavens|majest|skies|fingers|glory|works')
def moonman(p): moon(p, 66, 50, 15); p.stars(9, 80, 34, 73); [star(p, x, y, r, 'cream') for x, y, r in ((20, 58, 4), (36, 66, 3), (90, 64, 3.4), (88, 38, 3))]; ground(p, 'deep', 16, 'night', 26); p.who(28, 13, 'red', 'up', s=1)
@scene('Psa', '42-43,63', 'mint', 'thirst|soul|deer|water|long|pant|waves')
def deer(p): p.land([(0, 34), (120, 38)], 'moss'); [tree(p, x, 32, .9, 'cypress', 'leaf') for x in (8, 16)]; tree(p, 88, 32, .9); p.land([(0, 22), (120, 20)], 'green'); beast(p, 42, 14, 1.45, 1, 'deer'); p.water(13); reeds(p, (10, 22), (84, 20), (90, 26))
@scene('Psa', '121,125', 'air', 'mountain|hills|help|lift|eyes|keeper|foot|slumber')
def mountains(p): mount(p, 24, 16, 34, 40, 'sky', 'cream'); mount(p, 74, 16, 38, 48, 'slate', 'cream'); p.land([(0, 26), (120, 24)], 'moss'); ground(p, 'green', 14); road(p, 44, -2, 26, 62, 26); p.who(40, 10, 'red', 'up', s=1.05)
@scene('Psa', '33,57,71,81,98,108,144', 'wheat', 'harp|sing|song|music|lyre|melod|joy|praise')
def harp_(p): p.land([(0, 14), (120, 14)], 'clay'); harp(p, 44, 13, 1.7); [p.brush([(x, y, .6), (x, y + 8, 1), (x + 4, y + 6.6, .8)], 'dark') or p.oval(x - 1.4, y, 1.8, 1.4, 'dark') for x, y in ((74, 44), (84, 54), (16, 52))]; lily(p, 82, 10, 1.1, 'rose'); lily(p, 90, 8, 1)
@scene('Psa', '18,27,31,46,59,61-62,71', 'storm', 'rock|refuge|fortress|stronghold|shield|deliver|strength|tower')
def fortress(p): p.water(20, 'deep', 'cream', 3); p.cut([(8, 6), (16, 26), (28, 34), (72, 36), (84, 22), (90, 6)], 'slate'); wall(p, 28, 33, 44, 16, 'stone', gate=(6, 12), line='slate'); wall(p, 22, 32, 12, 28, 'stone', line='slate'); wall(p, 66, 32, 12, 28, 'stone', line='slate'); box(p, 26, 46, 4, 6, 'gold'); box(p, 70, 46, 4, 6, 'gold'); p.water(11, 'blue', 'cream', 2.6)
@scene('Psa', '17,36,91,103', 'peach', 'wings|shadow|eagle|cover|feathers|youth|shelter|compassion')
def eaglewings(p): mount(p, 20, 10, 34, 26, 'clay'); mount(p, 78, 10, 36, 32, 'slate'); eagle(p, 48, 52, 1.35); ground(p, 'ochre', 14); [p.oval(x, 14, 3.6, 3, 'cream') or p.cut([(x + 3, 15), (x + 6, 14), (x + 3, 13)], 'ochre') for x in (38, 48, 58)]; p.blob([(28, 12), (34, 6), (62, 6), (68, 12), (48, 10)], 'brown')
@scene('Psa', '69,77,93,107,124', 'teal', 'sea|waves|waters|ship|storm|depths|haven|calm')
def seaships(p): moon(p, 80, 58, 7, 'cream'); p.water(32, 'blue', 'cream', 3.4); boat(p, 42, 26, 1.15, 1, 'cream'); p.water(18, 'deep', 'cream', 3); p.water(8, 'blue')
@scene('Psa', '84,65,122,134', 'cream', 'courts|house|sparrow|altar|dwell|swallow|day|doorkeeper')
def sparrow(p): p.land([(0, 12), (120, 12)], 'ochre'); box(p, 14, 10, 64, 40, 'sand'); box(p, 10, 48, 72, 7, 'gold'); [box(p, x, 10, 8, 39, 'cream') for x in (18, 66)]; p.blob([(34, 24), (38, 17), (54, 17), (58, 24)], 'brown'); [p.oval(x, 25, 3, 3, 'clay') or p.cut([(x - 1.4, 27), (x, 30), (x + 1.4, 27)], 'ochre') for x in (41, 49)]; bird(p, 74, 64, .9, -1, 'brown'); bird(p, 24, 61, .6, 1, 'brown')
@scene('Psa', '2,24,45,47-48,72,87,89,99,110,132', 'dusk', 'zion|king|gates|city|reign|throne|scepter|nations|glory')
def zion(p): p.glow(48, 48, 22, 'gold', 14); mount(p, 48, 8, 62, 30, 'wine'); wall(p, 16, 26, 64, 14, gate=(8, 13)); city(p, 40, 28, 68, 20, ('cream', 'sand'), 5, 'gold'); road(p, 48, -3, 34, 48, 27); ground(p, 'dark', 6)
@scene('Psa', '137,126', 'blue', 'babylon|wept|rivers|captiv|exile|tears|sow|remember')
def willows(p): p.land([(0, 28), (120, 30)], 'leaf'); p.water(18, 'deep'); p.land([(0, 14), (50, 12), (120, 4)], 'green'); p.brush([(26, 8, 6), (28, 30, 5), (34, 50, 4)], 'dark'); [p.brush([(34, 50, 2.4), (34 + d * .7, 62, 2.6), (34 + d, 48, 2.2), (34 + d * 1.1, 24 + abs(d) * .2, .5)], 'moss' if i % 2 else 'green') for i, d in enumerate((-28, -20, -11, 12, 22, 32, 40))]; harp(p, 50, 24, .75); p.who(74, 7, 'red', 'sit', 'veil', 1.1, -1)
@scene('Psa', '34,66-68,95-96,100,111,113,117,135,145-146,149-150', 'wheat', 'praise|hallelujah|worship|thanks|trumpet|cymbals|shout|bless|exalt')
def praise(p): ground(p, 'ochre', 14, 'clay', 24); [p.who(x, 11, c, 'up', h, 1.3) for x, c, h in ((18, 'red', 'cloth'), (46, 'blue', 'veil'), (74, 'green', 'cloth'))]; sun(p, 47, 62, 7); trumpet(p, 86, 14, .7)
@scene('Psa', '22-23,116', 'brown', 'cup|table|oil|overflow|anoint|prepare|goodness|enemies')
def overflow(p): p.land([(0, 16), (120, 16)], 'dark'); p.glow(48, 36, 25, 'ochre'); cup(p, 48, 14, 1.9); [p.brush([(48 + q * 11, 51, 1.6), (48 + q * 15, 42, 2.4), (48 + q * 15, 24, 1)], 'wine' if not p.pix else 'red') for q in (-1, 1)]; bread(p, 82, 14, 1)
@scene('Psa', '4-6,13,30,88,130,143', 'dusk', 'morning|night|watch|wait|weeping|dawn|sleep|cry|depths')
def watchman(p): sun(p, 78, 32, 10, 'ochre'); p.land([(0, 26), (120, 30)], 'wine'); wall(p, 14, 10, 30, 42, 'slate', line='ink'); p.who(29, 52, 'blue', 'point', s=.85); ground(p, 'dark', 12); [tree(p, x, 10, .7, 'cypress') for x in (62, 92)]
@scene('Psa', '127-128,133', 'mint', 'children|olive|house|builds|vine|brothers|unity|labor|family')
def olives(p): ground(p, 'moss', 14, 'green', 24); house(p, 6, 14, 30, 26, 'cream', 'dark'); tree(p, 60, 12, 1.5, 'round', 'moss', 'brown'); [p.oval(60 + a, 12 + b, 1.4, 2, 'leaf') for a, b in ((-12, 32), (-4, 38), (6, 34), (12, 30), (0, 28))]; [p.who(x, 8, c, 'stand', h, s) for x, c, h, s in ((38, 'red', 'cloth', .95), (84, 'blue', 'veil', .95), (50, 'ochre', 'hair', .6), (72, 'green', 'hair', .6))]
@scene('Psa', '119', 'brown', 'word|law|precepts|statutes|commandments|meditate|teach|path|testimonies')
def lawstudy(p): p.land([(0, 14), (120, 14)], 'dark'); scroll(p, 14, 14, 52, 34, 7); oillamp(p, 78, 16, 1.1); p.glow(93, 34, 8, 'ochre', 10); quill(p, 66, 40, .8)

# Proverbs
@scene('Pro', '1-4', 'mint', 'path|wisdom|knowledge|instruction|understanding|trust|straight|son')
def paths(p): p.land([(0, 34), (60, 40), (120, 34)], 'moss'); p.land([(0, 20), (120, 24)], 'green'); p.cut([(34, -3), (62, -3), (58, 12), (44, 24), (56, 34), (52, 40), (48, 40), (48, 34), (32, 24), (40, 10)], 'sand'); sun(p, 50, 54, 8); p.who(58, 7, 'red', 'point', s=1.15); p.who(74, 6, 'ochre', 'stand', 'hair', .7, -1); tree(p, 14, 18, 1.1)
@scene('Pro', '6,10,12-13', 'wheat', 'ant|slacker|diligent|hand|work|harvest|poor|sluggard')
def ants(p):
    ground(p, 'ochre', 16, 'clay', 26); p.blob([(58, 14), (66, 30), (78, 34), (88, 26), (96, 14)], 'brown'); p.oval(77, 32, 3, 1.4, 'ink')
    for x, y, s in ((22, 16, 1.3), (48, 18, .9)): t = at(x, y, s); [p.brush(t((a, 5, 1.1), (a + k, 7.4, 1), (a + k * 2, 0, .8)), 'ink') for a, k in ((-4, -2), (0, 0.6), (4, 2))]; p.oval(*t((-8, 6))[0], 5 * s, 3.6 * s, 'dark'); p.oval(*t((0, 6))[0], 3 * s, 2.6 * s, 'dark'); p.oval(*t((7, 8))[0], 3.6 * s, 3.2 * s, 'dark'); p.brush(t((9, 10, .9), (12, 15, .8), (15, 15, .5)), 'ink'); wheat(p, x + 10 * s, y + 8 * s, 18 * s)
@scene('Pro', '8-9', 'peach', 'wisdom|pillars|house|call|beginning|fear|feast|rejoic')
def pillarhouse(p): ground(p, 'moss', 12, 'green', 22); box(p, 8, 14, 80, 5, 'stone'); [box(p, 12 + i * 11.4, 18, 4.6, 30, 'cream') for i in range(7)]; p.cut([(6, 48), (90, 48), (48, 66)], 'gold'); p.who(48, 17, 'blue', 'up', 'veil', 1.1, hair='rose')
@scene('Pro', '11,16,20', 'brown', 'scales|weigh|honest|just|balance|measure|heart|plans')
def scales(p): p.glow(48, 40, 28, 'ochre', 20); p.land([(0, 12), (120, 12)], 'dark'); p.brush([(48, 12, 3), (48, 36, 2.6), (48, 62, 3)], 'gold'); p.cut([(34, 10), (62, 10), (54, 16), (42, 16)], 'gold'); p.brush([(20, 56, 2), (48, 60, 3), (76, 56, 2)], 'gold'); [(p.brush([(x, 56, .7), (x - 9, 34, .7)], 'sand'), p.brush([(x, 56, .7), (x + 9, 34, .7)], 'sand'), p.blob([(x - 12, 34), (x + 12, 34), (x + 7, 27), (x - 7, 27)], 'ochre')) for x in (20, 76)]; heart(p, 20, 34, .5); bar(p, (72, 36), (80, 46), 3.6, 'cream')
@scene('Pro', '15,17,24-25,27', 'wheat', 'honey|sweet|apples|gold|word|pleasant|friend|gentle|iron')
def honeycomb(p):
    p.land([(0, 14), (120, 14)], 'clay')
    for i, (a, b) in enumerate(((0, 0), (1, 0), (2, 0), (.5, 1), (1.5, 1), (2.5, 1), (-.5, 1), (0, 2), (1, 2), (2, 2))): x, y = 28 + a * 15, 24 + b * 13; q = [(x + 8 * math.sin(k * math.pi / 3), y + 8 * math.cos(k * math.pi / 3)) for k in range(6)]; p.cut(q, 'ochre'); p.cut([(x + (u - x) * .68, y + (v - y) * .68) for u, v in q], 'gold' if i % 3 else 'clay')
    pot(p, 80, 12, 1, 'brown'); p.brush([(74, 28, 2), (73, 20, 3), (74, 15, 1.6)], 'gold'); [(p.oval(x, y, 2.4, 1.8, 'gold'), p.oval(x - .8, y + 2.4, 2, 1.2, 'cream')) for x, y in ((74, 56), (84, 48), (14, 62))]
@scene('Pro', '18,28-30', 'storm', 'tower|name|lion|bold|righteous|run|safe|strong|word')
def tower(p): p.land([(0, 24), (120, 28)], 'green'); wall(p, 34, 14, 28, 54, 'stone', gate=(6, 15), line='slate'); box(p, 45, 50, 6, 8, 'gold'); ground(p, 'dark', 14); beast(p, 82, 9, .95, -1, 'lion'); p.who(18, 9, 'red', 'point', s=1)
@scene('Pro', '31', 'cream', 'wife|noble|wool|hands|household|charm|lamp|clothed')
def weaver(p): p.land([(0, 12), (120, 12)], 'brown'); [box(p, x, 10, 3.6, 52, 'brown') for x in (14, 58)]; box(p, 12, 58, 52, 4, 'brown'); [p.brush([(20 + i * 5, 58, .8), (20 + i * 5, 18, .8)], 'cream') for i in range(8)]; [box(p, 18, 18 + i * 5, 40, 4.4, ('red', 'blue', 'ochre', 'cream', 'green')[i]) for i in range(5)]; p.who(80, 10, 'wine', 'point', 'veil', 1.35, -1, 'sand'); basket(p, 94, 6, .7)
@scene('Pro', '5,7,14,19,21-23,26', 'dusk', 'heart|guard|spring|flows|life|proud|humble|anger')
def fountain(p): p.land([(0, 26), (120, 28)], 'wine'); ground(p, 'dark', 14); p.blob([(20, 12), (24, 26), (72, 26), (76, 12), (48, 7)], 'stone'); p.oval(48, 26, 24, 4, 'blue'); heart(p, 48, 34, 1.25); [p.brush([(48 + q * 10, 56, 1), (48 + q * 20, 50, 1.8), (48 + q * 19, 28, 1.2)], 'sky') for q in (-1, 1)]

# Ecclesiastes
@scene('Ecc', '1-2', 'wheat', 'sun|wind|futil|vanity|toil|generation|river|new')
def circles(p): p.land([(0, 26), (120, 30)], 'ochre'); [p.brush([(48 + 34 * math.cos(a * math.pi / 8), 24 + 40 * math.sin(a * math.pi / 8), .9) for a in range(9)], 'clay')]; [sun(p, x, y, r, c) for x, y, r, c in ((16, 38, 5, 'ochre'), (48, 60, 7, 'gold'), (80, 38, 5, 'red'))]; ground(p, 'clay', 16); p.water(8); p.who(48, 14, 'blue', 'stand', 'crown', 1.1)
@scene('Ecc', '3', 'cream', 'time|season|born|plant|laugh|dance|beautiful|appointed')
def seasons(p): p.land([(0, 16), (120, 16)], 'ochre'); tree(p, 12, 12, .95, 'bare'); p.blob([(4, 11), (12, 14), (20, 11)], 'cream'); tree(p, 36, 12, .95, 'round', 'moss'); fruit(p, 36, 12, .95, 'cream'); tree(p, 60, 12, .95); fruit(p, 60, 12, .95); tree(p, 84, 12, .95, 'round', 'ochre'); [p.oval(x, y, 1.3, .9, 'red') for x, y in ((78, 14), (86, 12), (92, 16), (82, 20))]; sun(p, 48, 58, 6)
@scene('Ecc', '4-8', 'brown', 'two|cord|better|friend|warm|vow|alone|lift')
def cord(p): p.glow(48, 26, 18, 'ochre'); p.land([(0, 14), (120, 14)], 'dark'); fire(p, 48, 12, 1.15); p.who(20, 11, 'red', 'pray', s=1.35); p.who(76, 11, 'blue', 'pray', s=1.35, f=-1); [p.brush([(16, 58 + d, 2.4), (32, 60 - d, 2.4), (48, 58 + d, 2.4), (64, 60 - d, 2.4), (80, 58 + d, 2.4)], c) for d, c in ((2, 'sand'), (-2, 'clay'), (0, 'ochre'))]
@scene('Ecc', '9-12', 'blue', 'bread|cast|waters|youth|remember|creator|clouds|end|dust')
def castbread(p): p.land([(0, 36), (120, 32)], 'green'); p.water(28, 'blue'); [bread(p, x, y, s) for x, y, s in ((30, 22, .8), (48, 15, 1), (18, 12, .6))]; p.land([(0, 2), (60, 4), (84, 16), (120, 18)], 'dark'); p.who(82, 13, 'cream', 'point', s=1.3, f=-1)

# Song of Solomon
@scene('Sng', '1-2', 'peach', 'lily|flowers|banner|rose|apple|winter|dove|arise|beloved')
def lilies(p): ground(p, 'moss', 16, 'green', 26); [lily(p, x, y, s, c) for x, y, s, c in ((14, 12, 1.8, 'cream'), (30, 8, 2.1, 'red'), (48, 12, 2.4, 'cream'), (66, 8, 2, 'rose'), (82, 12, 1.8, 'cream'))]; bird(p, 24, 62, .8); bird(p, 72, 64, .7, -1)
@scene('Sng', '3-4', 'night', 'watchmen|garden|spring|myrrh|beautiful|mountain|night|sought')
def nightgarden(p): moon(p, 78, 58, 8); wall(p, 0, 16, 96, 16, 'slate', line='ink'); ground(p, 'leaf', 16); tree(p, 22, 12, 1.4); fruit(p, 22, 12, 1.4); lily(p, 46, 9, 1.2); lily(p, 74, 8, 1.3, 'rose'); p.who(60, 10, 'red', 'stand', 'veil', 1.15, hair='sky')
@scene('Sng', '5-6', 'wheat', 'gazelle|hills|beloved|mine|leaping|voice')
def gazelle(p): mount(p, 20, 12, 30, 34, 'clay'); mount(p, 76, 12, 34, 40, 'ochre'); ground(p, 'moss', 16, 'green', 24); beast(p, 50, 26, 1.15, 1, 'deer'); lily(p, 14, 8, 1.1); lily(p, 84, 8, 1.1, 'rose')
@scene('Sng', '7-8', 'dusk', 'vineyard|seal|love|fire|flame|waters|foxes|strong')
def sealoflove(p): p.glow(48, 40, 24, 'ochre'); ground(p, 'dark', 12, 'wine', 20); flame(p, 48, 14, 2.4); heart(p, 48, 20, 1); p.water(8)

# Isaiah
@scene('Isa', '1,5', 'green', 'vineyard|scarlet|snow|sins|justice|vine|grapes')
def vineyard(p): p.land([(0, 30), (120, 34)], 'moss'); wall(p, 66, 24, 18, 32, 'sand'); p.land([(0, 14), (120, 14)], 'brown'); vine(p, 6, 12, 56, 26, 4); p.who(84, 9, 'red', 'pray', f=-1)
@scene('Isa', '2-4', 'cream', 'swords|plowshares|peace|nations|war|mountain|teach')
def plowshares(p): p.land([(0, 28), (120, 26)], 'moss'); ground(p, 'clay', 16); [p.brush([(x, 3 + i * 4, .4), (x + 12, 4 + i * 4, 1), (x + 26, 3 + i * 4, .4)], 'brown') for i in range(3) for x in (4, 34, 64)]; beast(p, 74, 14, 1.2, 1, 'cow'); p.brush([(62, 26, 1.8), (46, 20, 2.4), (32, 34, 2)], 'brown'); p.cut([(46, 22), (56, 10), (42, 13)], 'stone'); p.who(24, 13, 'red', 'point', s=1.15)
@scene('Isa', '6', 'brown', 'seraph|holy|send|coal|throne|robe|temple|lips')
def seraph(p): p.glow(48, 40, 30, 'ochre', 20); p.land([(0, 12), (120, 12)], 'dark'); [p.blob([(48 + q * a, b) for a, b in P], 'gold') for q in (-1, 1) for P in (((3, 40), (18, 58), (32, 66), (30, 52), (16, 38)), ((3, 34), (22, 38), (36, 34), (26, 26), (10, 26)), ((2, 26), (12, 22), (16, 10), (6, 12)))]; p.who(48, 22, 'cream', 'pray', 'hair', 1.1); p.oval(61, 39, 2, 2, 'red'); p.who(86, 9, 'blue', 'pray', s=1, f=-1)
@scene('Isa', '7,9', 'night', 'light|darkness|child|born|great|counselor|prince|virgin|son')
def greatlight(p): star(p, 48, 54, 15, 'gold'); p.glow(48, 54, 17, 'cream', 14); p.land([(0, 26), (120, 28)], 'deep'); city(p, 18, 8, 88, 16, ('night', 'deep') if p.pix else ('slate', 'dark'), 4, 'gold'); ground(p, 'dark', 14); [p.who(x, 6, c, 'up', s=.75) for x, c in ((30, 'red'), (48, 'blue'), (66, 'green'))]
@scene('Isa', '11-12,65', 'mint', 'wolf|lamb|leopard|child|lead|branch|stump|jesse|new')
def wolflamb(p): ground(p, 'moss', 16, 'green', 28); beast(p, 22, 12, 1.05, 1, 'wolf'); p.sheep(50, 11, 1.05, -1); p.who(70, 10, 'red', 'point', 'hair', .7, -1); beast(p, 82, 20, .95, -1, 'lion'); p.brush([(44, 26, 5), (44, 32, 5)], 'brown'); p.brush([(45, 32, 1.2), (47, 44, .9)], 'green'); p.blob([(47, 40), (54, 45), (50, 38)], 'moss')
@scene('Isa', '13-24,28-34', 'red', 'babylon|earth|kings|oracle|judgment|cornerstone|tested|fallen')
def fallenstar(p): p.land([(0, 28), (120, 26)], 'wine'); city(p, 22, 34, 96, 24, ('dark', 'slate', 'brown'), 6, 'ochre'); ground(p, 'dark', 16); star(p, 26, 40, 8, 'gold'); p.brush([(30, 44, 3), (46, 58, 2), (66, 70, .5)], 'ochre'); p.brush([(28, 47, 2), (42, 62, 1.2), (54, 71, .4)], 'gold')
@scene('Isa', '25-27', 'wheat', 'feast|death|swallow|tears|trust|peace|mountain|perfect')
def mountainfeast(p): mount(p, 48, 10, 66, 40, 'moss'); ground(p, 'green', 14); [p.who(x, 17, c, 'up', h, 1.05) for x, c, h in ((22, 'red', 'cloth'), (48, 'blue', 'veil'), (74, 'ochre', 'cloth'))]; box(p, 10, 9, 76, 12, 'brown'); box(p, 7, 20, 82, 4, 'cream'); bread(p, 34, 24, .7); cup(p, 61, 24, .55); [p.oval(x, 26, 2.4, 2.4, c) for x, c in ((14, 'red'), (84, 'moss'))]
@scene('Isa', '35,43,55', 'peach', 'desert|bloom|streams|wilderness|way|rose|thirsty|come|rivers')
def desertbloom(p): p.land([(0, 34), (50, 42), (120, 32)], 'clay'); sun(p, 80, 54, 7); p.land([(0, 24), (120, 26)], 'ochre'); p.cut(spline([(50, 34), (40, 26), (58, 18), (36, 8), (30, -4)]) + spline([(66, -4), (66, 8), (74, 18), (54, 27), (53, 34)]), 'blue'); [lily(p, x, y, s, c) for x, y, s, c in ((12, 8, 1.4, 'rose'), (24, 16, 1.1, 'red'), (78, 8, 1.4, 'red'), (88, 16, 1.1, 'rose'), (18, 22, .8, 'cream'))]; tree(p, 12, 26, 1, 'palm')
@scene('Isa', '40-41', 'air', 'eagles|strength|weary|wait|run|soar|comfort|grass|valley')
def soaring(p): mount(p, 18, 0, 36, 36, 'slate', 'cream'); mount(p, 82, 0, 34, 28, 'sky', 'cream'); eagle(p, 54, 54, 1.2); ground(p, 'moss', 13); p.who(52, 9, 'red', 'up', s=1)
@scene('Isa', '42,44-51,58-60', 'dusk', 'hands|light|servant|walls|arise|shine|formed|palms|graven|mother')
def openhand(p): p.glow(44, 46, 18, 'gold', 14); hand(p, 40, 26, 1.7, 'clay', 'cream'); city(p, 32, 30, 62, 15, ('sand', 'cream'), 3, 'dark'); ground(p, 'dark', 8)
@scene('Isa', '52-54', 'purple', 'lamb|pierced|sorrows|transgressions|wounds|healed|despised|iniquity')
def silentlamb(p): p.land([(0, 26), (60, 30), (120, 24)], 'wine'); ground(p, 'dark', 14); p.sheep(40, 16, 1.4, 1) if not p.pix else p.sheep(40, 14); p.brush([(76, 10, 2.4), (76, 42, 2.4)], 'dark'); p.brush([(66, 34, 2.2), (86, 34, 2.2)], 'dark'); p.oval(30, 60, 7, 4, 'brown'); p.oval(30, 60, 4.6, 2.2, 'wine'); [p.brush([(30 + 7 * math.cos(a), 60 + 4 * math.sin(a), 1), (30 + 11 * math.cos(a), 60 + 7 * math.sin(a), .3)], 'brown') for a in np.linspace(0, 5.6, 9)]
@scene('Isa', '36-39,56-57,61-64,66', 'cream', 'feet|good news|messenger|proclaim|mountains|oaks|broken|gates')
def messenger(p): p.cut([(-5, -4), (-5, 30), (20, 40), (44, 42), (70, 28), (96, 8), (125, 2), (125, -4)], 'moss'); mount(p, 92, 2, 26, 26, 'slate'); p.who(38, 40, 'red', 'point', s=1.2); road(p, 30, -3, 26, 42, 40); vee(p, (74, 60), (84, 54))

# Jeremiah
@scene('Jer', '1', 'dusk', 'almond|boiling|youth|womb|appointed|mouth|afraid')
def almond(p): p.land([(0, 14), (120, 14)], 'dark'); p.brush([(8, 20, 4), (34, 36, 3), (64, 44, 2.2), (86, 60, 1)], 'brown'); p.brush([(38, 38, 2), (44, 54, 1.4), (42, 66, .6)], 'brown'); [([p.oval(x + 3.4 * math.cos(k * 1.257), y + 3.4 * math.sin(k * 1.257), 2.6, 2.6, 'cream', n=7) for k in range(5)], p.oval(x, y, 1.5, 1.5, 'red', n=6)) for x, y in ((24, 36), (42, 58), (58, 38), (66, 54), (80, 50), (30, 24), (48, 44))]; p.oval(88, 62, 2.4, 2.4, 'rose')
@scene('Jer', '2-6', 'wheat', 'cistern|living water|broken|forsaken|ancient paths|backslid')
def cistern(p): p.land([(0, 26), (120, 26)], 'ochre'); ground(p, 'clay', 14); p.cut([(26, 8), (24, 36), (32, 40), (40, 34), (48, 38), (58, 32), (70, 37), (72, 34), (70, 8)], 'stone'); p.brush([(52, 34, .8), (48, 26, 1.6), (54, 18, 1.6), (50, 9, .8)], 'ink'); p.brush([(66, 24, 2), (76, 18, 3), (84, 8, 5)], 'sky'); p.blob([(76, 6), (84, 10), (98, 6), (88, 2)], 'blue'); p.who(12, 9, 'red', s=1.05)
@scene('Jer', '7-16,20', 'storm', 'temple|weep|heal|balm|mourn|word|fire|bones|joy')
def tears(p): p.land([(0, 22), (120, 24)], 'slate'); city(p, 20, 46, 96, 24, ('dark', 'slate'), 5, 'ochre'); ground(p, 'dark', 14); p.who(24, 10, 'blue', 'sit', s=1.7); [p.oval(x, y, 1, 1.6, 'sky', n=6) for x, y in ((30, 25), (33, 20), (29, 16))]; [p.brush([(x, y, .3), (x - 2, y - 7, .8)], 'sky') for x, y in ((12, 60), (30, 66), (50, 62), (68, 68), (84, 60), (42, 52), (60, 52))]
@scene('Jer', '17', 'cream', 'tree|water|trust|heat|heart|roots|blessed|leaves')
def rootedtree(p): p.land([(0, 22), (120, 22)], 'brown'); [p.brush([(46, 22, 3.4), (46 + d * .5, 14, 2.4), (46 + d, 5, 1)], 'dark') for d in (-26, -12, 8, 24, 38)]; tree(p, 46, 20, 1.75, 'round', 'moss'); p.water(6); sun(p, 86, 58, 6, 'ochre')
@scene('Jer', '18-19', 'brown', 'potter|clay|hand|vessel|jar|shaped|house')
def potter(p): p.land([(0, 12), (120, 12)], 'dark'); box(p, 42, 10, 6, 14, 'brown'); p.oval(45, 26, 20, 3.6, 'stone'); p.oval(45, 9, 16, 3, 'brown'); pot(p, 45, 27, 1.35); p.who(80, 10, 'blue', 'point', s=1.55, f=-1); [pot(p, x, 12, .7, c) for x, c in ((8, 'sand'), (22, 'clay'))]
@scene('Jer', '21-25,27-28', 'peach', 'figs|yoke|shepherd|branch|baskets|babylon|serve|good')
def figs(p): p.land([(0, 14), (120, 14)], 'clay'); basket(p, 28, 12, 2); basket(p, 72, 12, 2); [p.oval(28 + a, 32 + b, 4, 4.4, 'wine') for a, b in ((-11, 0), (-3, 1), (6, 0), (12, 1), (-7, 7), (2, 8), (8, 6))]; [p.oval(72 + a, 32 + b, 3.6, 3.4, 'slate') for a, b in ((-10, 0), (-2, 0), (7, 0), (0, 5))]; p.blob([(20, 46), (24, 54), (32, 50), (28, 44)], 'green')
@scene('Jer', '29-33', 'mint', 'hope|future|plans|new covenant|heart|everlasting love|build|plant|deed')
def deedjar(p): ground(p, 'moss', 14, 'green', 26); jar(p, 34, 12, 2, 'clay', 'ochre'); bar(p, (30, 46), (38, 66), 7, 'cream'); p.brush([(30, 55, 1.6), (39, 57, 1.6)], 'red'); p.brush([(70, 12, 1.6), (71, 24, 1.4), (70, 34, 1)], 'green'); [p.blob([(70, y), (70 + q * 6, y + 6), (70 + q * 13, y + 6), (70 + q * 7, y - 1)], c) for y, q, c in ((20, 1, 'moss'), (24, -1, 'green'), (32, 1, 'green'), (32, -1, 'moss'))]; p.blob([(60, 10), (70, 15), (82, 10)], 'brown')
@scene('Jer', '26,34-36,45', 'red', 'scroll|burned|king|read|baruch|written|words|fire')
def burningscroll(p): p.land([(0, 12), (120, 12)], 'dark'); fire(p, 40, 10, 1.6); p.cut([(24, 40), (54, 48), (50, 64), (22, 58)], 'cream'); lines(p, 26, 57, 22, 4, 4, 'ink'); flame(p, 28, 38, .7); flame(p, 48, 44, .7); p.who(80, 10, 'wine', 'point', 'crown', 1.4, -1)
@scene('Jer', '37-44,46-52', 'blue', 'cistern|mud|rope|rescue|ebed|pit|captur|fled')
def mudpit(p): p.cut([(-5, -4), (-5, 56), (30, 58), (30, 4), (66, 4), (66, 58), (125, 54), (125, -4)], 'dark'); p.cut([(30, 4), (66, 4), (66, 57), (30, 57)], 'ink'); p.land([(0, 5), (120, 5)], 'brown'); p.who(48, 6, 'sand', 'up', s=1.15); p.brush([(56, 36, 1), (57, 50, 1), (62, 62, 1)], 'ochre'); p.who(78, 54, 'red', 'point', 'hair', .72, -1); [p.brush([(x, y, .4), (x + 5, y + .6, 1), (x + 10, y, .4)], 'brown') for x, y in ((6, 40), (12, 24), (74, 36), (82, 20), (4, 14))]

# Lamentations
@scene('Lam', '1-2', 'storm', 'lonely|city|weeps|zion|tears|desolate|widow')
def lonelycity(p): p.land([(0, 22), (120, 22)], 'slate'); ruins(p, 18); ground(p, 'dark', 15); p.who(52, 10, 'slate', 'sit', 'veil', 1.4, hair='slate')
@scene('Lam', '3', 'peach', 'mercies|morning|faithful|hope|compassion|new|wait|portion|love')
def newmorning(p): sun(p, 50, 46, 14); p.land([(0, 28), (120, 28)], 'clay'); ruins(p, 20, 'sand'); ground(p, 'ochre', 16); lily(p, 36, 9, 1.3); lily(p, 54, 7, 1.1, 'rose'); lily(p, 86, 9, 1); p.brush([(20, 12, .8), (22, 20, 1), (18, 26, .8)], 'green')
@scene('Lam', '4-5', 'dusk', 'restore|remember|crown|fallen|renew|return|children')
def fallencrown(p): p.land([(0, 26), (120, 24)], 'wine'); ground(p, 'dark', 16); p.blob([(20, 8), (30, 14), (66, 14), (76, 8)], 'slate'); crown(p, 48, 14, 1.35); [p.cut([(x, y), (x + 8, y + 1), (x + 7, y + 6), (x + 1, y + 7)], 'stone') for x, y in ((10, 10), (80, 9), (88, 14))]

# Ezekiel
@scene('Eze', '1,10', 'storm', 'wheels|creatures|wings|glory|spirit|eyes|cherub|throne')
def wheels(p):
    p.glow(48, 40, 27, 'ochre', 18); [p.brush([(48 + 25 * math.cos(a) * k + 0, 38 + 25 * math.sin(a) * m, 3) for a in np.linspace(0, 6.3, 17)], c) for k, m, c in ((1, 1, 'gold'), (.38, 1, 'ochre'))]; [p.brush([(48, 38, 1.4), (48 + 23 * math.cos(a), 38 + 23 * math.sin(a), 1.4)], 'gold') for a in np.linspace(0, 5.5, 8)]; [p.oval(48 + 25 * math.cos(a), 38 + 25 * math.sin(a), 2.2, 2.2, 'sky', n=8) for a in np.linspace(.4, 5.9, 8)]; p.oval(48, 38, 4.4, 4.4, 'red'); [p.blob([(48 + q * a, b) for a, b in ((26, 40), (34, 56), (45, 62), (42, 46), (32, 34))], 'cream') for q in (-1, 1)]; ground(p, 'dark', 8)
@scene('Eze', '2-3', 'brown', 'scroll|eat|honey|sweet|sent|mouth|watchman')
def eatscroll(p): p.land([(0, 12), (120, 12)], 'dark'); p.glow(70, 48, 14, 'ochre', 12); p.who(28, 10, 'blue', 'point', s=1.75); scroll(p, 56, 36, 26, 18, 4)
@scene('Eze', '4-9,12-32', 'red', 'sword|city|siege|tyre|egypt|nations|idols|judgment')
def siege(p): p.land([(0, 26), (120, 28)], 'wine'); wall(p, 28, 16, 44, 32, 'clay', gate=(7, 17)); [flame(p, x, 50, .7) for x in (36, 62)]; ground(p, 'dark', 15); p.cut([(2, 14), (8, 14), (26, 40), (22, 42)], 'brown'); [p.who(x, 8, 'slate', 'stand', 'helmet', 1) for x in (12, 80, 92)]; [p.cut([(x, y), (x + 5, y + 2.4), (x + 4, y + 1)], 'gold') for x, y in ((18, 58), (74, 56), (84, 62))]
@scene('Eze', '33,35,38-39', 'dusk', 'watchman|warn|trumpet|life|turn|wicked|blood')
def trumpetwatch(p): p.land([(0, 28), (120, 32)], 'wine'); wall(p, 18, 10, 34, 34, 'stone', line='slate'); p.who(34, 45, 'blue', 'point', s=1); horn(p, 41, 62, .75); ground(p, 'dark', 12); city(p, 12, 60, 96, 13, ('clay', 'brown'), 4, 'gold')
@scene('Eze', '11,36', 'mint', 'new heart|stone|flesh|spirit|clean|sprinkle|within')
def newheart(p): ground(p, 'moss', 14, 'green', 24); p.blob([(26, 14), (12, 28), (8, 40), (12, 50), (22, 50), (27, 45), (32, 50), (42, 50), (46, 40), (42, 28)], 'stone'); p.brush([(28, 44, .8), (24, 34, 1.6), (30, 26, 1.6), (26, 16, .8)], 'ink'); heart(p, 72, 14, 1.7); p.cut([(48, 34), (52, 34), (52, 37), (56, 32), (52, 27), (52, 30), (48, 30)], 'ochre')
@scene('Eze', '37', 'dusk', 'bones|breath|live|valley|dry|sinews|army')
def drybones(p):
    mount(p, 8, 10, 30, 44, 'wine'); mount(p, 90, 10, 32, 50, 'wine'); ground(p, 'brown', 20)
    for x, y, a in ((10, 14, .3), (26, 6, -.4), (58, 5, .2), (74, 14, -.3), (84, 5, .5), (44, 12, 1.2)): u, v = 7 * math.cos(a), 7 * math.sin(a); p.brush([(x - u, y - v, 1.7), (x + u, y + v, 1.7)], 'cream'); [p.oval(x + k * u, y + k * v + d, 1.5, 1.4, 'cream', n=6) for k in (-1, 1) for d in (-1, 1)]
    p.who(40, 17, 'cream', 'up', 'hair', 1.05); p.who(62, 18, 'sand', 'up', 'hair', 1); swirl(p, 50, 44, .6, 'sky')
@scene('Eze', '40-48', 'cream', 'river|temple|trees|water|healing|fruit|measur|gate')
def templeriver(p): p.land([(0, 36), (120, 36)], 'moss'); temple(p, 48, 34, .8); p.land([(0, 24), (120, 24)], 'green'); p.cut(spline([(44, 37), (40, 28), (28, 14), (14, -4)]) + spline([(82, -4), (68, 14), (56, 28), (52, 37)]), 'blue'); p.ripples('sky', 6, 2, 22) if not p.pix else None; tree(p, 14, 18, .95); fruit(p, 14, 18, .95); tree(p, 82, 18, .95); fruit(p, 82, 18, .95, 'ochre'); fish(p, 46, 7, .7)

# Daniel
@scene('Dan', '1', 'wheat', 'vegetables|water|wisdom|young|king|babylon|healthy')
def vegetables(p): p.land([(0, 12), (120, 12)], 'clay'); box(p, 8, 10, 78, 14, 'brown'); [p.who(x, 25, c, 'stand', 'hair', 1) for x, c in ((16, 'blue'), (34, 'red'), (62, 'green'), (80, 'ochre'))]; box(p, 5, 23, 84, 4, 'cream'); [p.oval(x, 29, 3.4, 3, c) for x, c in ((24, 'moss'), (44, 'red'), (52, 'ochre'), (72, 'green'))]
@scene('Dan', '2', 'dusk', 'statue|dream|gold|silver|iron|clay|stone|kingdom|mysteries')
def statue(p): ground(p, 'dark', 12, 'wine', 22); box(p, 40, 10, 6, 14, 'clay'); box(p, 52, 10, 6, 14, 'clay'); box(p, 40, 20, 7, 14, 'slate'); box(p, 51, 20, 7, 14, 'slate'); p.cut([(38, 33), (60, 33), (62, 46), (36, 46)], 'ochre'); p.cut([(34, 46), (64, 46), (66, 60), (32, 60)], 'stone'); [p.brush([(49 + q * 17, 58, 5), (49 + q * 20, 46, 4), (49 + q * 19, 36, 3.6)], 'stone') for q in (-1, 1)]; p.oval(49, 66, 6, 6.6, 'gold'); p.oval(12, 22, 11, 10, 'slate'); p.who(86, 9, 'blue', 'point', 'hair', 1.05, -1)
@scene('Dan', '3', 'red', 'furnace|fire|bow|image|worship|flames|shadrach')
def furnace(p): p.land([(0, 12), (120, 12)], 'dark'); p.cut([(8, 10), (88, 10), (82, 58), (66, 66), (30, 66), (14, 58)], 'brown'); p.cut([(18, 12), (78, 12), (78, 42), (66, 54), (48, 58), (30, 54), (18, 42)], 'ochre'); [flame(p, x, 10, s) for x, s in ((24, 1.6), (40, 1.1), (56, 1.2), (72, 1.6))]; p.who(48, 20, 'gold', 'stand', 'halo', 1.15); [p.who(x, 13, c, 'up' if i == 1 else 'stand', 'hair', 1) for i, (x, c) in enumerate(((30, 'blue'), (50, 'blue'), (68, 'green'))) if i != 1]
@scene('Dan', '4', 'green', 'tree|dew|beast|nebuchadnezzar|heaven|pride|kingdom')
def greattree(p): p.land([(0, 22), (120, 24)], 'leaf'); tree(p, 48, 12, 1.95, 'round', 'moss'); fruit(p, 48, 12, 1.95); ground(p, 'green', 13); beast(p, 20, 8, .8, 1, 'cow'); beast(p, 80, 8, .8, -1, 'deer'); bird(p, 86, 58, .7, -1)
@scene('Dan', '5', 'brown', 'writing|wall|feast|weighed|numbered|vessels|fingers')
def handwriting(p): box(p, 4, 30, 86, 42, 'sand'); [p.brush([(x, y, .4), (x + 6, y + .3, .8), (x + 13, y, .4)], 'clay') for x, y in ((8, 66), (66, 68), (10, 36), (60, 34))]; [p.brush([(12 + i * 9, 58, 1.6), (15 + i * 9, 48, 1.8), (18 + i * 9, 57, 1.4)] if i % 2 else [(12 + i * 9, 48, 1.6), (13 + i * 9, 58, 1.8), (18 + i * 9, 50, 1.4)], 'red') for i in range(5)]; p.blob([(66, 44), (62, 50), (66, 56), (76, 54), (84, 46), (76, 40)], 'clay'); p.brush([(66, 54, 2.8), (60, 58, 2.4), (57, 56, 1.8)], 'clay'); p.land([(0, 12), (120, 12)], 'dark'); box(p, 8, 10, 60, 12, 'brown'); cup(p, 20, 22, .55); cup(p, 34, 22, .55); p.who(80, 9, 'wine', 'up', 'crown', 1.1)
@scene('Dan', '6', 'night', 'lions|den|prayer|angel|shut|window|innocent')
def lionsden(p): p.cut([(-5, -4), (-5, 70), (20, 72), (34, 58), (62, 58), (76, 72), (125, 70), (125, -4)], 'slate'); p.cut([(34, 73), (62, 73), (62, 58), (34, 58)], 'deep'); p.glow(48, 62, 7, 'cream', 8); p.land([(0, 14), (120, 14)], 'dark'); p.who(48, 11, 'blue', 'pray', 'hair', 1.35); beast(p, 20, 10, 1.1, 1, 'lion'); beast(p, 80, 11, 1.1, -1, 'lion')
@scene('Dan', '7-12', 'teal', 'beasts|sea|ancient|son of man|vision|clouds|horns|end|stars')
def visions(p): p.cloud(48, 48, 'cream', 1.8); p.who(48, 50, 'gold', 'up', 'halo', .74); p.water(32, 'blue', 'cream', 3.4); beast(p, 20, 26, .95, 1, 'lion'); beast(p, 78, 26, .95, -1, 'ram', 'clay'); p.water(24, 'deep', 'cream', 3); p.water(10, 'blue')

# Hosea, Joel, Amos, Obadiah
@scene('Hos', '1-3', 'dusk', 'wife|love|betroth|marry|faithful|return|valley')
def reunion(p): p.land([(0, 26), (120, 28)], 'wine'); house(p, 6, 14, 34, 28, 'sand', 'gold'); ground(p, 'dark', 14); p.who(48, 10, 'blue', 'point', s=1.35); p.who(72, 10, 'red', 'stand', 'veil', 1.35, -1, 'rose'); heart(p, 60, 50, .6)
@scene('Hos', '4-13', 'peach', 'cords|child|walk|ephraim|israel|sow|reap|dawn|mercy')
def teachwalk(p): p.land([(0, 28), (120, 32)], 'moss'); sun(p, 82, 50, 8); ground(p, 'ochre', 15); p.who(34, 10, 'red', 'point', s=1.6); p.who(58, 9, 'cream', 'up', 'hair', .75); lily(p, 80, 9, 1.1)
@scene('Hos', '14', 'mint', 'dew|lily|cedar|blossom|heal|return|roots|olive')
def dewlily(p): ground(p, 'moss', 14, 'green', 24); [tree(p, x, 18, 1.6, 'cypress', 'leaf') for x in (10, 86)]; lily(p, 34, 10, 2.6); lily(p, 60, 10, 2.2); [p.oval(x, y, 1.3, 1.9, 'sky', n=7) for x, y in ((46, 40), (28, 28), (72, 34), (52, 24), (22, 46), (66, 54))]
@scene('Joe', '1', 'wheat', 'locust|field|wine|mourn|fast|vine|drought')
def locusts(p):
    ground(p, 'ochre', 14, 'clay', 24); [p.brush([(x, 0, 1), (x + 1, 14 + x % 9, .7)], 'brown') for x in range(4, 118, 9)]
    for x, y, s in ((36, 22, 1.7), (74, 40, .9), (16, 48, .8)): t = at(x, y, s); p.blob(t((-14, 2), (-4, 5), (8, 6), (12, 3), (6, 0), (-8, 0)), 'moss'); p.brush(t((-2, 3, 1.6), (-8, 11, 1.7), (-13, -2, 1)), 'green'); p.brush(t((4, 1, .9), (6, -5, .8)), 'green'); p.brush(t((0, 1, .9), (1, -5, .8)), 'green'); p.brush(t((11, 5, .7), (17, 10, .4)), 'green'); p.oval(*t((9.6, 4))[0], 1 * s, 1 * s, 'ink')
@scene('Joe', '2', 'purple', 'spirit|pour|dream|visions|sons|daughters|return|trumpet|rend')
def outpour(p): [p.brush([(x, 70, .6), (x + 1, 56, 2.2), (x - 1, y, .8)], c) for x, y, c in ((14, 46, 'gold'), (28, 42, 'ochre'), (44, 48, 'gold'), (60, 42, 'ochre'), (76, 46, 'gold'), (88, 50, 'ochre'))]; p.land([(0, 22), (120, 24)], 'wine'); ground(p, 'dark', 14); [p.who(x, 9, c, 'up', h, s) for x, c, h, s in ((16, 'red', 'cloth', 1), (36, 'blue', 'veil', 1), (56, 'cream', 'cloth', 1), (74, 'green', 'hair', .72), (90, 'ochre', 'veil', .95))]
@scene('Joe', '3', 'red', 'valley|sickle|harvest|decision|zion|roar|nations')
def sickle(p): mount(p, 6, 10, 34, 44, 'wine'); mount(p, 90, 10, 34, 40, 'wine'); ground(p, 'dark', 16); sheaf(p, 28, 12, 1.1); sheaf(p, 72, 12, 1.1); p.brush([(48, 14, 3), (50, 28, 2.8)], 'brown'); p.brush([(50, 28, 2.6), (36, 40, 3.4), (38, 56, 3.6), (54, 64, 2.6), (64, 60, .8)], 'stone')
@scene('Amo', '1-4', 'wheat', 'shepherd|lion|roar|tekoa|walk|together|prophesy')
def tekoa(p): p.land([(0, 30), (60, 36), (120, 30)], 'clay'); tree(p, 14, 26, 1.3, 'round', 'moss'); ground(p, 'ochre', 16); p.who(42, 11, 'brown', 'point', s=1.4); p.sheep(20, 7, .9, 1); p.sheep(66, 8, 1, -1); beast(p, 86, 24, .8, -1, 'lion')
@scene('Amo', '5-6', 'air', 'justice|roll|river|righteousness|seek|stream|live')
def justiceriver(p): mount(p, 18, 20, 30, 40, 'slate', 'cream'); mount(p, 80, 20, 32, 44, 'stone', 'cream'); p.land([(0, 26), (120, 26)], 'moss'); p.cut(spline([(44, 36), (30, 24), (36, 12), (6, -4)]) + spline([(92, -4), (72, 12), (62, 24), (54, 36)]), 'blue'); [p.brush([(x, y, .5), (x + 8, y + 2, 1.6), (x + 18, y, .5)], 'cream') for x, y in ((38, 24), (40, 14), (28, 5), (54, 6))]
@scene('Amo', '7-9', 'cream', 'plumb|line|wall|basket|summer|fruit|restore|vineyards')
def plumbline(p): ground(p, 'ochre', 12, 'moss', 22); wall(p, 6, 10, 38, 44); p.who(78, 9, 'blue', 'point', s=1.3, f=-1); p.brush([(56, 66, 1), (56, 28, 1)], 'dark'); p.cut([(53, 28), (59, 28), (56, 18)], 'slate'); basket(p, 92, 6, .8)
@scene('Oba', '1', 'dusk', 'edom|rock|heights|eagle|stars|pride|clefts')
def edom(p): p.cut([(-5, -4), (-5, 62), (16, 68), (28, 60), (32, 4)], 'red'); p.cut([(60, 4), (62, 58), (76, 66), (98, 60), (125, 64), (125, -4)], 'red'); p.cut([(32, 4), (30, 50), (62, 48), (60, 4)], 'rose'); [p.cut([(x, 8), (x + 4, 8), (x + 4, 34), (x, 34)], 'clay') for x in (35, 43, 51)]; box(p, 33, 34, 26, 4, 'clay'); p.cut([(34, 38), (58, 38), (46, 46)], 'clay'); box(p, 43, 8, 8, 16, 'ink'); ground(p, 'dark', 9); eagle(p, 48, 62, .55, 'dark')
@scene('Oba', '1', 'purple', 'zion|deliverance|kingdom|saviors|possess|jacob')
def zionfire(p): p.glow(48, 48, 20, 'gold', 14); mount(p, 48, 8, 60, 34, 'wine'); temple(p, 48, 34, .62); [flame(p, x, 10, .9) for x in (12, 84)]; ground(p, 'dark', 12)

# Jonah, Micah, Nahum, Habakkuk, Zephaniah, Haggai
@scene('Jon', '1', 'storm', 'ship|sailors|wind|storm|sea|lot|tarshish|fled')
def jonahship(p): [p.cloud(x, y, 'slate' if not p.pix else 'dark', 1.3) for x, y in ((20, 64), (72, 62))]; p.water(34, 'blue', 'cream', 4); boat(p, 48, 28, 1.25, 1, None); p.brush([(46, 34, 2.4), (44, 58, 2)], 'dark'); [p.who(x, 33, c, 'up', h, .72) for x, c, h in ((30, 'red', 'cloth'), (58, 'green', 'cloth'), (70, 'blue', 'hair'))]; p.water(20, 'deep', 'cream', 4); p.water(8, 'blue', 'cream', 2)
@scene('Jon', '3', 'wheat', 'nineveh|repent|city|forty|sackcloth|relent')
def nineveh(p): p.land([(0, 22), (120, 24)], 'ochre'); wall(p, 18, 16, 70, 34, 'clay', gate=(10, 24), line='brown'); [wall(p, x, 16, 12, 46, 'clay', line='brown') for x in (14, 80)]; [p.cut([(x, y), (x + 5, y), (x + 5, y + 6), (x, y + 6)], 'blue') for x, y in ((30, 42), (68, 42))]; ground(p, 'ochre', 14); p.who(30, 9, 'cream', 'up', 'hair', 1.15); p.who(64, 8, 'slate', 'pray', s=1); p.who(80, 7, 'slate', 'pray', s=1)
@scene('Jon', '4', 'peach', 'plant|shade|worm|sun|compassion|angry|east')
def shade(p): p.land([(0, 28), (120, 30)], 'ochre'); city(p, 28, 58, 96, 12, ('clay', 'sand'), 4); sun(p, 84, 58, 8); ground(p, 'clay', 15); p.brush([(12, 10, 2.6), (14, 34, 2.2), (28, 50, 1.6), (46, 50, .8)], 'green'); [p.blob([(x - 9, y), (x - 4, y + 7), (x + 6, y + 6), (x + 9, y - 2), (x, y - 3)], c) for x, y, c in ((14, 44, 'moss'), (26, 52, 'green'), (40, 50, 'moss'), (50, 45, 'green'), (32, 43, 'green'))]; p.who(34, 11, 'cream', 'sit', 'hair', 1.4)
@scene('Mic', '1-3,7', 'cream', 'fig|vine|afraid|god like you|sins|mercy|mountains')
def figtree(p): p.land([(0, 26), (120, 30)], 'moss'); tree(p, 36, 12, 1.7); fruit(p, 36, 12, 1.7, 'wine'); vine(p, 64, 10, 26, 26, 2); ground(p, 'green', 13); p.who(46, 9, 'red', 'sit', s=1.2, f=-1)
@scene('Mic', '4-5', 'night', 'bethlehem|ruler|shepherd|mountain|nations|small|ancient')
def bethlehem(p): p.land([(0, 30), (48, 40), (120, 28)], 'deep'); city(p, 36, 22, 74, 14, ('sand', 'clay'), 7, 'gold'); star(p, 48, 64, 8, 'gold'); p.land([(0, 20), (120, 24)], 'leaf'); p.sheep(24, 11, .95, 1); p.sheep(74, 9, .95, -1); p.who(50, 8, 'brown', 'stand', s=1.05)
@scene('Mic', '6', 'dusk', 'justice|mercy|humbly|require|walk|offering')
def walkhumbly(p): p.land([(0, 28), (120, 32)], 'wine'); sun(p, 60, 40, 11, 'gold'); p.land([(0, 26), (120, 28)], 'wine'); ground(p, 'dark', 20); road(p, 40, -3, 44, 60, 27, 'brown'); p.who(44, 10, 'cream', 'stand', s=1.35)
@scene('Nah', '1', 'storm', 'refuge|good|storm|trouble|slow|mountains|yoke')
def dayoftrouble(p): [p.cut([(x + 7, 72), (x, 56), (x + 5, 57), (x, 42), (x + 12, 60), (x + 7, 60), (x + 12, 72)], 'gold') for x in (8, 78)]; p.cut([(10, 6), (20, 34), (34, 48), (64, 48), (78, 32), (88, 6)], 'slate'); p.blob([(34, 14), (34, 30), (48, 40), (62, 30), (62, 14)], 'ochre'); ground(p, 'dark', 15); p.who(40, 12, 'blue', 'sit', s=1); p.who(56, 12, 'red', 'sit', 'veil', 1, -1); p.who(48, 11, 'ochre', 'stand', 'hair', .55)
@scene('Nah', '2', 'red', 'lions|chariots|river gates|shields|nineveh|den')
def redshields(p): p.land([(0, 24), (120, 26)], 'wine'); wall(p, 4, 14, 84, 30, 'brown', line='dark'); [shield(p, x, 32, 8) for x in (18, 46, 74)]; ground(p, 'dark', 13); beast(p, 30, 7, .95, 1, 'lion'); beast(p, 72, 7, .8, -1, 'lion')
@scene('Nah', '1,3', 'blue', 'feet|good news|peace|mountains|city|celebrate')
def peacefeet(p): p.land([(0, 26), (30, 44), (70, 40), (120, 22)], 'deep'); sun(p, 80, 54, 7); p.who(40, 42, 'cream', 'up', s=1.05); p.land([(0, 14), (120, 16)], 'leaf'); city(p, 12, 10, 88, 14, ('sand', 'clay', 'stone'), 9, 'gold')
@scene('Hab', '1-2', 'dusk', 'watch|vision|tablets|write|wait|faith|answer|glory')
def watchpost(p): p.land([(0, 26), (120, 24)], 'wine'); wall(p, 10, 10, 30, 36, 'stone', line='slate'); p.who(25, 47, 'blue', 'point', s=.95); ground(p, 'dark', 12); tablets(p, 70, 11, 1.3)
@scene('Hab', '3', 'peach', 'fig tree|rejoice|deer|heights|strength|vines|joy')
def deerheights(p): p.cut([(-5, -4), (-5, 20), (16, 30), (28, 38), (52, 40), (64, 24), (80, 14), (96, -4)], 'slate'); beast(p, 38, 38, 1, 1, 'deer'); mount(p, 90, 0, 30, 38, 'clay'); ground(p, 'ochre', 8); tree(p, 78, 6, 1.1, 'bare')
@scene('Hab', '2', 'teal', 'earth|filled|knowledge|glory|waters|cover|sea|silence')
def filledearth(p): p.oval(48, 40, 27, 27, 'blue', n=16); p.blob([(30, 48), (38, 60), (52, 60), (50, 50), (42, 44)], 'moss'); p.blob([(52, 40), (62, 46), (70, 38), (62, 24), (54, 30)], 'green'); p.blob([(30, 32), (38, 34), (40, 24), (34, 20)], 'moss'); p.glow(48, 40, 31, 'gold', 24); p.water(12, 'deep', 'cream', 2.4)
@scene('Zep', '1', 'brown', 'lamps|search|day|jerusalem|silent|near')
def searching(p): p.land([(0, 30), (120, 30)], 'dark'); city(p, 26, 0, 96, 28, ('brown', 'dark'), 8, 'ink'); ground(p, 'dark', 13); p.who(44, 8, 'cream', 'point', s=1.4); oillamp(p, 66, 34, .8); p.glow(77, 46, 10, 'ochre', 12)
@scene('Zep', '2', 'green', 'humble|seek|gather|shepherds|coast|sheltered')
def remnant(p): p.land([(0, 28), (120, 32)], 'leaf'); ground(p, 'moss', 18, 'green', 26); p.sheep(18, 13, .95, 1); p.sheep(48, 18, .95, -1); p.sheep(76, 12, .95, -1); p.sheep(44, 4, .9, 1); tree(p, 88, 20, 1.2)
@scene('Zep', '3', 'wheat', 'singing|rejoice|quiet|love|mighty|midst|delight')
def singing(p): sun(p, 48, 50, 13); ground(p, 'moss', 16, 'ochre', 26); p.who(26, 11, 'red', 'up', 'veil', 1.3, hair='rose'); p.who(70, 11, 'blue', 'up', s=1.3); p.who(48, 9, 'green', 'up', 'hair', .75); [lily(p, x, 7, .9, 'cream') for x in (10, 84, 92)]
@scene('Hag', '1', 'cream', 'house|build|consider|bag|holes|timber|ways|harvest')
def timber(p): mount(p, 80, 14, 34, 36, 'moss'); ground(p, 'ochre', 15, 'clay', 22); [bar(p, (8, 12 + i * 5), (52 - i * 4, 13 + i * 5), 4.4, ('brown', 'clay')[i % 2]) for i in range(4)]; p.who(70, 10, 'blue', 'point', s=1.25, f=-1); p.brush([(56, 44, 1.6), (62, 28, 1.6)], 'brown'); p.cut([(50, 42), (60, 47), (58, 50), (49, 46)], 'stone'); [tree(p, x, 24, 1, 'cypress') for x in (90, 98)]
@scene('Hag', '2', 'wheat', 'glory|temple|greater|silver|gold|peace|shake|work')
def rebuilt(p): ground(p, 'ochre', 12, 'moss', 22); temple(p, 48, 12, 1.2); box(p, 21, 48, 54, 8, 'sand'); bar(p, (14, 12), (14, 60), 2, 'brown'); bar(p, (14, 58), (30, 58), 2, 'brown'); ladder(p, (84, 12), (76, 52), 8, 'brown', 8); p.who(34, 8, 'red', 'up', s=.9); p.who(66, 8, 'blue', 'up', s=.9)
@scene('Hag', '2', 'dusk', 'signet|ring|chosen|servant|zerubbabel|kingdoms')
def signet(p): p.glow(48, 38, 27, 'ochre', 18); [p.brush([(48 + 17 * math.cos(a), 28 + 17 * math.sin(a), 5) for a in np.linspace(0, 6.3, 15)], 'gold')]; p.cut([(36, 44), (60, 44), (63, 58), (48, 63), (33, 58)], 'gold'); p.oval(48, 53, 8, 6, 'red'); star(p, 48, 53, 4.4, 'cream'); ground(p, 'dark', 9)

# Zechariah, Malachi
@scene('Zec', '1-2,6', 'green', 'horses|myrtle|measuring|angel|walls|return|chariots')
def myrtles(p): p.land([(0, 28), (120, 32)], 'leaf'); [tree(p, x, 22, 1.2, 'round', 'moss') for x in (12, 86)]; ground(p, 'dark', 15); beast(p, 28, 10, 1.1, 1, 'horse', 'red'); beast(p, 58, 13, 1.1, 1, 'horse', 'cream'); p.who(27, 24, 'blue', 'point', s=.85); beast(p, 84, 7, 1, -1, 'horse', 'brown')
@scene('Zec', '3-5', 'brown', 'lampstand|olive|spirit|might|power|joshua|garments|flying')
def olivelamp(p): p.glow(48, 48, 18, 'ochre'); p.land([(0, 14), (120, 14)], 'dark'); tree(p, 13, 12, 1.3, 'round', 'moss', 'brown'); tree(p, 83, 12, 1.3, 'round', 'moss', 'brown'); lampstand(p, 48, 12, 1.15); [p.oval(x, y, 1.3, 1.8, 'leaf') for x, y in ((8, 40), (18, 44), (78, 42), (88, 40))]
@scene('Zec', '7-9', 'peach', 'donkey|king|gentle|righteous|rejoice|peace|triumphant|children')
def humbleking(p): p.land([(0, 26), (120, 28)], 'moss'); wall(p, 58, 18, 34, 30, gate=(9, 21)); ground(p, 'ochre', 14); beast(p, 32, 9, 1.45, 1, 'donkey'); p.who(30, 26, 'cream', 'point', 'halo', 1.05); [p.brush([(x, 5, .8), (x + 5, 8, 2.6), (x + 13, 7, .5)], 'green') for x in (54, 68, 82)]; p.who(80, 8, 'red', 'up', 'hair', .72)
@scene('Zec', '10-13', 'mint', 'fountain|cleanse|sin|pierced|shepherd|strengthen|scattered')
def openfountain(p): ground(p, 'moss', 14, 'green', 24); box(p, 24, 10, 48, 11, 'stone'); p.oval(48, 21, 24, 3.6, 'blue'); box(p, 44, 20, 8, 20, 'sand'); p.oval(48, 40, 13, 3, 'stone'); [p.brush([(48, 42, 1.6), (48 + d * .6, 56, 1.8), (48 + d, 24, 1.2)], 'sky') for d in (-19, -10, 10, 19)]; p.who(84, 8, 'red', 'pray', s=1.1, f=-1); p.who(10, 9, 'blue', 'pray', 'veil', 1.1)
@scene('Zec', '14', 'dusk', 'mount|olives|split|king|living waters|one|light')
def splitmount(p): p.cut([(-5, 10), (6, 34), (24, 50), (36, 52), (42, 12)], 'moss'); p.cut([(56, 12), (62, 52), (76, 48), (94, 32), (125, 20), (125, 8)], 'moss'); p.glow(49, 44, 12, 'gold', 12); p.cut([(42, 12), (45, 34), (52, 34), (56, 12), (70, -4), (28, -4)], 'blue'); [tree(p, x, y, .6) for x, y in ((14, 38), (28, 48), (76, 46), (90, 32))]; p.ripples('sky', 5, 1, 20) if not p.pix else None
@scene('Mal', '1-2,4', 'cream', 'sun|healing|wings|rise|righteousness|calves|fathers|hearts')
def healingsun(p): [p.blob([(48 + q * a, b) for a, b in ((12, 44), (24, 60), (42, 66), (44, 54), (36, 42), (22, 36))], 'cream' if not p.pix else 'gold') for q in (-1, 1)]; [p.brush([(48 + q * 20, 44 + k * 4, .4), (48 + q * 29, 49 + k * 4, 1.2), (48 + q * 38, 51 + k * 4, .4)], 'ochre') for q in (-1, 1) for k in range(3)]; sun(p, 48, 46, 13, 'gold'); ground(p, 'moss', 15, 'green', 24); beast(p, 24, 9, .9, 1, 'cow'); beast(p, 72, 10, .9, 1, 'cow', 'cream')
@scene('Mal', '3', 'brown', 'refiner|silver|purify|fire|messenger|gold|change')
def refiner(p): p.glow(40, 36, 24, 'ochre'); p.land([(0, 12), (120, 12)], 'dark'); fire(p, 40, 10, 1.3); p.blob([(24, 44), (28, 34), (40, 31), (52, 34), (56, 44)], 'slate'); p.oval(40, 44, 15.6, 3.4, 'cream'); [p.oval(x, y, 1.4, 1.4, 'gold') for x, y in ((34, 52), (46, 55), (40, 60))]; p.who(80, 10, 'red', 'pray', s=1.5, f=-1)
@scene('Mal', '3', 'peach', 'tithe|windows|storehouse|blessing|pour|test|robbing|give')
def windows(p): [(p.cut([(x, 52), (x + 12, 52), (x + 12, 68), (x + 6, 72), (x, 68)], 'blue'), [p.oval(x + 6 + d, y, 1.3, 1.7, c) for d, y, c in ((-2, 46, 'gold'), (3, 40, 'ochre'), (-3, 34, 'gold'), (2, 29, 'ochre'))]) for x in (22, 60)]; ground(p, 'ochre', 14, 'moss', 22); basket(p, 28, 10, 1.6, 'clay'); basket(p, 66, 10, 1.6, 'clay'); [bread(p, x, 25, .8) for x in (28, 66)]; p.who(47, 9, 'blue', 'up', s=1.05); [wheat(p, x, 8, 24) for x in (6, 11, 86, 91)]
