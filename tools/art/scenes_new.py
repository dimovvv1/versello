"""Scenes from Matthew to Revelation (see kit.py)."""
from kit import *
from scenes_law import ground, reeds
from scenes_prophets import pot

def net(p, pts, c='sand'):
    x0, x1 = min(q[0] for q in pts), max(q[0] for q in pts); y0, y1 = min(q[1] for q in pts), max(q[1] for q in pts)
    p.brush([(x, y, 1.2) for x, y in pts], 'brown')
    for i in range(7): k = i / 6; p.brush([(x0 + (x1 - x0) * k, y1 - 1, .7), ((x0 + x1) / 2 + (x1 - x0) * (k - .5) * .7, (y0 + y1) / 2, .7), ((x0 + x1) / 2 + (x1 - x0) * (k - .5) * .3, y0, .7)], c)
    for i in range(3): p.brush([(x0 + 3 + i * 3, y1 - 6 - i * 6, .7), ((x0 + x1) / 2, y1 - 9 - i * 6, .7), (x1 - 3 - i * 3, y1 - 6 - i * 6, .7)], c)
def room(p, floor='dark'): p.land([(0, 12), (120, 12)], floor)
def table(p, x, y, w, c='brown'): box(p, x + 3, y - 12, 4, 13, 'dark'); box(p, x + w - 7, y - 12, 4, 13, 'dark'); box(p, x, y - 2, w, 5, c)

# Matthew
@scene('Mat', '2', 'night', 'magi|star|gold|frankincense|myrrh|east|worship')
def magi(p): star(p, 82, 60, 9, 'gold'); p.land([(0, 28), (60, 34), (120, 26)], 'deep'); ground(p, 'ochre', 16); [(beast(p, x, y, .95, 1, 'camel', k), p.who(x - 1, y + 23, c, 'point', 'crown', .85)) for x, y, k, c in ((16, 12, 'clay', 'red'), (44, 9, 'sand', 'blue'), (72, 11, 'clay', 'wine'))]
@scene('Mat', '3-4', 'mint', 'baptiz|jordan|spirit|beloved son|tempt|repent|dove')
def baptism(p): p.land([(0, 34), (120, 38)], 'moss'); p.glow(48, 60, 12, 'gold', 12); bird(p, 48, 58, .8); p.who(48, 18, 'cream', 'up', 'halo', 1.15); p.who(74, 24, 'brown', 'point', 'hair', 1.1, -1); p.water(27); p.water(12, 'deep'); reeds(p, (8, 30), (16, 24), (92, 28))
@scene('Mat', '5', 'wheat', 'blessed|salt|light|mountain|peacemakers|meek|mourn|hunger')
def sermon(p): p.land([(0, 26), (40, 48), (120, 24)], 'moss'); p.who(44, 42, 'cream', 'up', 'halo', 1); ground(p, 'green', 22); [p.who(x, y, c, 'sit', h, .95, f) for x, y, c, h, f in ((12, 14, 'red', 'cloth', 1), (28, 9, 'blue', 'veil', 1), (46, 6, 'ochre', 'cloth', 1), (66, 9, 'wine', 'veil', -1), (84, 14, 'clay', 'cloth', -1))]
@scene('Mat', '6', 'mint', 'birds|lilies|worry|father|treasure|heaven|pray|clothed|tomorrow')
def birdslilies(p): ground(p, 'moss', 14, 'green', 26); [lily(p, x, y, s, c) for x, y, s, c in ((14, 9, 1.6, 'cream'), (28, 6, 2, 'rose'), (44, 10, 1.5, 'cream'), (62, 7, 1.9, 'red'), (78, 9, 1.6, 'cream'))]; [bird(p, x, y, s, f, c) for x, y, s, f, c in ((20, 58, 1, 1, 'brown'), (56, 62, .8, -1, 'blue'), (82, 50, .8, -1, 'brown'))]
@scene('Mat', '7', 'storm', 'rock|house|ask|seek|knock|narrow|gate|fruit|sand|wind')
def houserock(p): p.water(18, 'deep', 'cream', 3); p.cut([(10, 4), (16, 24), (28, 31), (66, 31), (78, 22), (86, 4)], 'slate'); house(p, 28, 30, 36, 24, 'sand', 'gold'); p.cut([(23, 53), (69, 53), (46, 67)], 'red'); [p.brush([(x, y, .3), (x - 3, y - 9, 1)], 'sky') for x, y in ((14, 60), (24, 70), (80, 66), (90, 54), (74, 46), (12, 42))]; p.water(9, 'blue', 'cream', 2.6)
@scene('Mat', '8-10,12', 'peach', 'heal|faith|follow|harvest|sparrow|sick|touch|compassion|centurion')
def healing(p): ground(p, 'ochre', 14, 'clay', 24); city(p, 24, 0, 96, 18, ('sand', 'cream'), 3); p.land([(0, 16), (120, 16)], 'ochre'); p.who(36, 10, 'cream', 'point', 'halo', 1.5); p.who(62, 10, 'brown', 'pray', s=1.35, f=-1); p.who(84, 12, 'slate', 'stand', 'helmet', 1.05, -1)
@scene('Mat', '11,18-19,21', 'cream', 'children|yoke|rest|weary|humble|lost sheep|kingdom|little')
def children(p): ground(p, 'moss', 14, 'green', 26); tree(p, 84, 14, 1.2); p.who(44, 12, 'cream', 'up', 'halo', 1.5); [p.who(x, y, c, 'up' if i % 2 else 'stand', 'hair', .72, f) for i, (x, y, c, f) in enumerate(((16, 9, 'red', 1), (28, 7, 'blue', 1), (62, 7, 'ochre', -1), (74, 9, 'green', -1)))]
@scene('Mat', '13', 'brown', 'pearl|treasure|hidden|kingdom|net|mustard|field|seed')
def pearl(p): p.glow(46, 36, 24, 'cream', 18); p.land([(0, 12), (120, 12)], 'dark'); p.blob([(14, 22), (22, 42), (46, 54), (70, 42), (78, 22), (46, 26)], 'rose'); [p.brush([(46, 26, .8), (46 + d, 47 - abs(d) * .25, 1.2)], 'wine') for d in (-24, -13, 0, 13, 24)]; p.blob([(12, 22), (20, 12), (46, 7), (72, 12), (80, 22), (46, 27)], 'clay'); p.oval(46, 25, 8, 8, 'cream', n=14)
@scene('Mat', '14-17', 'night', 'walk|water|peter|sink|courage|doubt|christ|transfigured')
def onwater(p): p.stars(3, 40, 50, 73); boat(p, 84, 32, .7, -1, 'sand'); p.water(34, 'deep', 'sky', 3); p.glow(38, 44, 15, 'cream', 14); p.who(34, 23, 'cream', 'point', 'halo', 1.4); p.who(62, 14, 'red', 'up', 'hair', 1.2); p.water(21, 'blue', 'cream', 3); p.water(8, 'deep')
@scene('Mat', '20,22-23,25', 'night', 'lamps|virgins|bridegroom|ready|talents|oil|wedding|servant')
def tenlamps(p): p.land([(0, 26), (120, 28)], 'deep'); house(p, 72, 22, 24, 36, 'sand', 'gold'); ground(p, 'dark', 15); [p.who(x, 9, c, 'stand', 'veil', 1.15, hair=h) for x, c, h in ((10, 'red', 'cream'), (34, 'blue', 'sky'), (58, 'green', 'rose'))]; [oillamp(p, x + 12, 25, .38) for x in (10, 34, 58)]; moon(p, 48, 60, 7)
@scene('Mat', '24,26', 'dusk', 'supper|bread|cup|gethsemane|watch|passover|body|covenant')
def supper(p): p.glow(48, 48, 16, 'ochre', 14); [p.who(x, 22, c, 'stand', h, 1.05 if h != 'halo' else 1.25) for x, c, h in ((12, 'red', 'cloth'), (28, 'green', 'cloth'), (48, 'cream', 'halo'), (68, 'blue', 'cloth'), (84, 'ochre', 'cloth'))]; room(p); box(p, 4, 10, 88, 14, 'brown'); box(p, 2, 23, 92, 4, 'cream'); bread(p, 34, 27, .8); cup(p, 60, 27, .6); [p.oval(x, 28, 3, 1.4, 'clay') for x in (16, 80)]

# Mark
@scene('Mar', '1', 'cream', 'nets|follow|fishers|men|prepare|messenger|good news|galilee')
def nets(p): p.land([(0, 36), (120, 34)], 'moss'); p.water(30); boat(p, 72, 24, .8, 1, None); p.land([(0, 12), (60, 10), (120, 4)], 'sand'); p.who(24, 9, 'cream', 'point', 'halo', 1.3); p.who(52, 10, 'red', 'pray', 'hair', 1.2, -1); net(p, [(62, 26), (76, 28), (90, 24), (88, 4)], 'sand')
@scene('Mar', '2-3', 'wheat', 'paralytic|roof|mat|forgiven|lowered|sabbath|house')
def roof(p): p.land([(0, 14), (120, 14)], 'ochre'); box(p, 8, 12, 78, 42, 'sand'); box(p, 14, 12, 66, 36, 'clay'); box(p, 4, 52, 28, 5, 'brown'); box(p, 60, 52, 30, 5, 'brown'); [p.brush([(x, 62, .9), (x, 32, .9)], 'dark') for x in (36, 56)]; box(p, 33, 29, 26, 3.4, 'cream'); p.oval(38, 34, 3, 2.8, 'clay' if not p.pix else 'brown'); p.blob([(41, 32), (42, 36), (54, 35), (58, 32)], 'blue'); p.who(24, 57, 'red', 'point', s=.6); p.who(68, 57, 'green', 'point', s=.6, f=-1); p.who(24, 12, 'cream', 'up', 'halo', 1); p.who(70, 12, 'wine', 'stand', s=1, f=-1)
@scene('Mar', '4', 'peach', 'sower|seed|soil|parable|grew|hundredfold|hear|mustard')
def sower(p): p.land([(0, 30), (120, 34)], 'moss'); sun(p, 82, 56, 8); ground(p, 'clay', 20); [p.brush([(x, 3 + k * 5, .4), (x + 14, 4 + k * 5, 1), (x + 28, 3 + k * 5, .4)], 'brown') for k in range(3) for x in (2, 36, 70)]; p.who(34, 14, 'red', 'point', s=1.5); basket(p, 27, 28, .7); [p.oval(x, y, 1, 1, 'gold', n=6) for x, y in ((56, 40), (62, 36), (60, 30), (68, 30), (72, 24), (64, 22), (78, 18))]
@scene('Mar', '5,7-9', 'teal', 'daughter|faith|touch|robe|afraid|believe|legion|deaf|unbelief')
def hem(p): p.land([(0, 26), (120, 26)], 'leaf'); room(p); p.glow(46, 30, 20, 'gold'); p.who(40, 10, 'cream', 'stand', 'halo', 1.7, -1); p.who(70, 9, 'red', 'pray', 'veil', 1.3, -1, 'rose'); p.who(12, 9, 'blue', 'stand', s=1.1)
@scene('Mar', '6', 'mint', 'loaves|fish|five thousand|basket|satisfied|shepherd|bread|rest')
def loaves(p): p.land([(0, 28), (120, 32)], 'moss'); [p.who(6 + i * 11, 28 + i % 2 * 2, c, 'stand', s=.55) for i, c in enumerate(('red', 'blue', 'ochre', 'wine', 'cream', 'clay', 'blue', 'red'))]; ground(p, 'green', 18); basket(p, 44, 7, 2.6); [bread(p, x, y, .9) for x, y in ((32, 30), (46, 30), (58, 30), (39, 35), (52, 35))]; fish(p, 80, 14, 1.1, -1, 'sky'); fish(p, 80, 6, 1, -1, 'stone')
@scene('Mar', '10-14', 'wheat', 'widow|coins|servant|ransom|bartimaeus|sight|fig|treasury|love')
def widowscoins(p): room(p, 'clay'); box(p, 12, 10, 34, 24, 'stone'); p.cut([(18, 34), (40, 34), (46, 46), (12, 46)], 'gold'); p.oval(29, 46, 16, 3, 'dark'); [p.oval(x, y, 3, 3, 'ochre', n=10) for x, y in ((40, 58), (30, 54))]; p.who(68, 10, 'slate', 'point', 'veil', 1.6, -1, 'slate'); [box(p, x, 10, 6, 58, 'sand') for x in (88,)]

# Luke
@scene('Luk', '1', 'blue', 'gabriel|mary|favor|greetings|virgin|angel|magnif|impossible|holy')
def gabriel(p): p.land([(0, 14), (120, 14)], 'deep'); p.glow(28, 34, 22, 'cream', 18); angel(p, 28, 12, 1.5, 'gold', 'point'); p.who(70, 11, 'red', 'pray', 'veil', 1.5, -1, 'sky'); lily(p, 50, 10, 1.7)
@scene('Luk', '2', 'night', 'shepherds|glory|highest|peace|angel|flocks|good news|manger')
def shepherds(p): p.glow(48, 54, 14, 'gold', 14); angel(p, 48, 42, 1.05, 'cream', 'up'); p.land([(0, 26), (120, 30)], 'deep'); ground(p, 'leaf', 18); p.who(18, 11, 'brown', 'up', s=1.05); p.who(76, 12, 'clay', 'pray', s=1.1, f=-1); p.sheep(42, 9, .95, 1); p.sheep(62, 5, .9, -1); fire(p, 90, 9, .5)
@scene('Luk', '3-5', 'mint', 'nets|catch|deep|fish|boat|simon|fishers|lowered')
def greatcatch(p): p.land([(0, 40), (120, 36)], 'moss'); boat(p, 40, 34, 1, 1, None); p.who(30, 39, 'red', 'point', 'hair', .95); p.who(48, 39, 'blue', 'point', 'cloth', .95); p.water(36, 'blue'); net(p, [(62, 40), (56, 26), (60, 8), (76, 4), (90, 10), (92, 26), (84, 38)]); [fish(p, x, y, .62, f, c) for x, y, f, c in ((70, 28, 1, 'cream'), (80, 22, -1, 'ochre'), (68, 18, 1, 'stone'), (80, 12, 1, 'cream'), (70, 10, -1, 'ochre'))]; fish(p, 22, 10, .8, 1, 'sky')
@scene('Luk', '6-9', 'peach', 'perfume|love|enemies|forgiven|tears|feet|merciful|give|measure')
def perfume(p): room(p, 'clay'); p.who(26, 14, 'cream', 'sit', 'halo', 1.6); box(p, 12, 10, 34, 8, 'brown'); p.who(66, 10, 'wine', 'pray', 'veil', 1.4, -1, 'rose'); jar(p, 50, 11, .8, 'cream', 'gold'); [p.brush([(x, 32, .4), (x + 2, 39, 1.2), (x - 1, 46, .4)], 'gold') for x in (47, 53)]; lily(p, 86, 10, 1.2, 'rose')
@scene('Luk', '10', 'wheat', 'samaritan|neighbor|mercy|martha|road|wounds|compassion|harvest')
def samaritan(p): mount(p, 20, 18, 32, 34, 'clay'); mount(p, 78, 18, 34, 28, 'ochre'); ground(p, 'sand', 17); beast(p, 74, 12, 1.2, -1, 'donkey'); p.who(40, 12, 'blue', 'pray', s=1.35, f=-1); p.blob([(8, 9), (12, 15), (24, 16), (30, 12), (28, 8)], 'rose'); p.oval(9, 14, 3.6, 3.6, 'clay'); p.brush([(6, 16, 1.6), (12, 17, 1.6)], 'cream'); jar(p, 52, 7, .5)
@scene('Luk', '11-14', 'brown', 'lamp|knock|midnight|banquet|treasure|ask|father|bread|invite')
def midnightknock(p): p.land([(0, 12), (120, 12)], 'dark'); box(p, 30, 10, 60, 60, 'clay'); box(p, 48, 11, 26, 44, 'dark'); box(p, 51, 11, 20, 41, 'brown'); p.oval(67, 31, 1.5, 1.5, 'gold'); box(p, 78, 40, 8, 10, 'gold'); p.who(30, 9, 'blue', 'point', s=1.5); [p.brush([(47, y, .4), (45, y + 3, 1), (47, y + 6, .4)], 'gold') for y in (38, 44)]
@scene('Luk', '15', 'peach', 'prodigal|father|son|lost|found|celebrat|robe|ran|sheep|repent')
def prodigal(p): p.land([(0, 32), (120, 36)], 'moss'); house(p, 6, 28, 28, 22, 'cream', 'dark'); p.cut([(2, 49), (38, 49), (20, 60)], 'red'); ground(p, 'ochre', 18); road(p, 60, -3, 40, 30, 28); p.who(44, 12, 'wine', 'point', s=1.5); p.who(68, 11, 'brown', 'pray', 'hair', 1.35, -1); sun(p, 84, 56, 7)
@scene('Luk', '16-18', 'dusk', 'humble|pray|tax collector|lepers|thank|widow|persist|faith|mustard')
def tenlepers(p): p.land([(0, 28), (120, 24)], 'wine'); ground(p, 'dark', 15); [p.who(x, 22, 'slate', 'stand', s=.6, f=1) for x in (60, 68, 76, 84, 92)]; p.land([(0, 18), (120, 20)], 'dark'); p.who(24, 10, 'cream', 'stand', 'halo', 1.5); p.who(54, 9, 'sand', 'pray', s=1.35, f=-1); sun(p, 80, 50, 8, 'ochre')
@scene('Luk', '19-21', 'cream', 'zacchaeus|tree|climbed|house|today|salvation|colt|hosanna')
def zacchaeus(p): ground(p, 'ochre', 14, 'moss', 26); tree(p, 60, 11, 1.95, 'round', 'moss', 'brown'); p.who(58, 38, 'wine', 'point', 'hair', .85, -1); p.who(20, 10, 'cream', 'up', 'halo', 1.3); p.who(84, 9, 'blue', 'up', s=.95); p.who(38, 8, 'red', 'stand', 'veil', .95)
@scene('Luk', '22-24', 'dusk', 'emmaus|road|opened|eyes|scriptures|burning|hearts|stay|evening')
def emmaus(p): p.land([(0, 34), (120, 38)], 'wine'); sun(p, 78, 40, 9); p.land([(0, 30), (120, 32)], 'wine'); city(p, 30, 60, 90, 9, ('sand', 'clay'), 3, 'gold'); ground(p, 'dark', 22); road(p, 40, -3, 54, 74, 30, 'brown'); [p.who(x, 10, c, 'stand', h, 1.25) for x, c, h in ((18, 'red', 'cloth'), (38, 'cream', 'halo'), (58, 'blue', 'cloth'))]

# John
@scene('Jhn', '1', 'brown', 'word|beginning|light|darkness|flesh|life|lamb of god|grace')
def wordlight(p): p.glow(48, 48, 23, 'gold', 20); p.land([(0, 12), (120, 12)], 'dark'); p.cut([(8, 14), (46, 18), (46, 42), (8, 38)], 'cream'); p.cut([(88, 14), (50, 18), (50, 42), (88, 38)], 'cream'); lines(p, 13, 34, 28, 5, 4, 'ink'); lines(p, 54, 36, 28, 5, 4, 'ink', 'ink'); p.brush([(48, 16, 2.6), (48, 42, 2.6)], 'brown'); flame(p, 48, 42, 1.15, ('ochre', 'gold', 'cream'))
@scene('Jhn', '2', 'wheat', 'cana|wine|wedding|jars|water|temple|house|sign')
def cana(p): room(p, 'clay'); [jar(p, x, 11, s, c, 'wine') for x, s, c in ((12, 1.3, 'stone'), (30, 1.4, 'sand'), (48, 1.3, 'stone'))]; p.who(72, 10, 'cream', 'point', 'halo', 1.45, -1); cup(p, 30, 42, .7); [p.brush([(8 + i * 22, 66, .8), (19 + i * 22, 61, 1), (30 + i * 22, 66, .8)], 'green') for i in range(4)]; [p.oval(8 + i * 11, 64 - i % 2 * 3, 2, 2, ('rose', 'red')[i % 2]) for i in range(9)]
@scene('Jhn', '3', 'night', 'nicodemus|born again|loved|world|wind|spirit|eternal life|believes')
def nicodemus(p): moon(p, 80, 58, 9); p.land([(0, 28), (120, 30)], 'deep'); wall(p, 0, 12, 96, 9, 'slate', False, line='ink'); p.who(26, 20, 'cream', 'point', 'halo', 1.45); p.who(62, 20, 'wine', 'stand', s=1.4, f=-1); oillamp(p, 44, 21, .55); ground(p, 'dark', 10)
@scene('Jhn', '4-5', 'peach', 'samaritan|well|living water|thirst|worship|truth|woman|drink|pool')
def livingwater(p): ground(p, 'ochre', 14, 'moss', 26); tree(p, 84, 14, 1.3, 'palm'); well(p, 46, 11, 1.5); p.who(16, 11, 'cream', 'point', 'halo', 1.35); p.who(72, 10, 'red', 'stand', 'veil', 1.35, -1, 'rose'); jar(p, 60, 26, .55)
@scene('Jhn', '6-7', 'wheat', 'bread|life|hungry|loaves|manna|thirst|eat|heaven|rivers')
def breadoflife(p): p.glow(48, 36, 27, 'ochre', 20); room(p, 'clay'); bread(p, 48, 20, 3.6); [wheat(p, x, 10, 34) for x in (10, 15, 82, 87)]
@scene('Jhn', '8-9', 'dusk', 'light of the world|blind|see|stone|free|truth|eyes|darkness')
def firststone(p): p.land([(0, 30), (120, 28)], 'wine'); ground(p, 'dark', 16); p.glow(46, 34, 20, 'gold'); p.who(40, 10, 'cream', 'pray', 'halo', 1.6); p.who(72, 11, 'red', 'stand', 'veil', 1.35, -1, 'rose'); [rock(p, x, y, 4, 4) for x, y in ((10, 8), (18, 5), (88, 6), (56, 4), (28, 12))]; p.brush([(50, 6, .4), (56, 8, 1), (62, 5, .8), (66, 8, .4)], 'sand')
@scene('Jhn', '11-12', 'purple', 'lazarus|resurrection|life|wept|come out|martha|grain|die')
def lazarus(p): rock(p, 30, 10, 36, 50, 'stone'); p.cut([(16, 10), (16, 32), (30, 44), (44, 32), (44, 10)], 'ink'); p.who(30, 11, 'cream', 'stand', 'veil', 1.25); [p.brush([(25, y, 1), (30, y + 1, 1), (35, y, 1)], 'sand') for y in (15, 20, 25)]; ground(p, 'dark', 13); p.who(66, 10, 'cream', 'up', 'halo', 1.35); p.who(88, 9, 'red', 'pray', 'veil', 1.1, -1, 'rose')
@scene('Jhn', '13-14', 'brown', 'feet|wash|love|new commandment|way|truth|home|troubled|servant|peace')
def footwash(p): p.glow(48, 40, 20, 'ochre'); room(p); p.who(26, 9, 'cream', 'pray', 'halo', 1.6); p.who(72, 20, 'blue', 'sit', s=1.45, f=-1); box(p, 62, 10, 26, 11, 'brown'); p.blob([(42, 9), (40, 17), (58, 17), (56, 9)], 'ochre'); p.oval(49, 17, 9, 2, 'sky'); jar(p, 90, 9, .8)
@scene('Jhn', '15-18', 'green', 'vine|branches|abide|fruit|remain|joy|friends|gardener|spirit')
def truevine(p): p.land([(0, 16), (120, 16)], 'leaf'); p.brush([(48, 6, 7), (45, 28, 6), (50, 48, 5)], 'brown'); [p.brush([(48, 44, 3), (48 + q * 20, 54, 2.4), (48 + q * 40, 48, 1)], 'brown') for q in (-1, 1)]; [p.blob([(x - 8, y), (x - 4, y + 7), (x + 4, y + 7), (x + 9, y), (x, y - 3)], c) for x, y, c in ((16, 52, 'moss'), (32, 54, 'green'), (64, 55, 'moss'), (80, 51, 'green'), (48, 53, 'moss'))]; [grapes(p, x, y, .95, c) for x, y, c in ((20, 42, 'wine'), (74, 43, 'wine'), (34, 36, 'red'))]
@scene('Jhn', '21', 'peach', 'breakfast|fish|feed my sheep|love me|shore|net|follow')
def breakfast(p): p.water(38, 'blue', 'cream'); boat(p, 74, 34, .7, -1, 'red'); p.water(30, 'sky', 'cream'); sun(p, 20, 58, 7); p.land([(0, 22), (120, 14)], 'sand'); fire(p, 44, 10, .9); bar(p, (32, 26), (56, 26), 1, 'dark'); fish(p, 45, 27, .7, 1, 'stone'); p.who(20, 10, 'cream', 'point', 'halo', 1.35); p.who(74, 8, 'red', 'sit', 'hair', 1.25, -1)

# Acts
@scene('Act', '1', 'air', 'ascen|cloud|witnesses|power|heaven|taken up|promise')
def ascension(p): p.cloud(48, 44, 'cream', 1.8); p.who(48, 46, 'cream' if not p.pix else 'gold', 'up', 'halo', .95); p.land([(0, 24), (50, 32), (120, 24)], 'moss'); ground(p, 'green', 18); [p.who(x, y, c, 'up', h, .95) for x, y, c, h in ((14, 10, 'red', 'cloth'), (32, 8, 'blue', 'veil'), (54, 7, 'ochre', 'cloth'), (74, 9, 'wine', 'cloth'))]
@scene('Act', '2', 'red', 'pentecost|tongues|fire|spirit|wind|baptized|together|poured')
def pentecost(p): room(p); [(p.who(x, y, c, 'up', h, 1.1), flame(p, x, y + (27 if p.pix else 33), .62)) for x, y, c, h in ((14, 10, 'blue', 'cloth'), (32, 16, 'cream', 'veil'), (50, 10, 'green', 'cloth'), (68, 16, 'ochre', 'veil'), (86, 10, 'slate', 'cloth'))]
@scene('Act', '3-5', 'wheat', 'beautiful gate|walk|leaping|name|silver|gold|jesus|shared|bold')
def leaping(p): p.land([(0, 14), (120, 14)], 'ochre'); wall(p, 2, 12, 90, 50, 'sand', gate=(15, 36)); p.cut([(34, 12), (34, 36), (47, 47), (60, 36), (60, 12)], 'gold'); p.who(48, 17, 'green', 'up', 'hair', 1.15); p.who(22, 9, 'red', 'point', s=1.25); p.who(76, 9, 'blue', 'stand', s=1.2, f=-1)
@scene('Act', '6-8', 'cream', 'philip|chariot|ethiopian|stephen|scripture|read|baptized|scattered')
def ethiopian(p): p.land([(0, 30), (120, 28)], 'ochre'); tree(p, 12, 26, 1.1, 'palm'); beast(p, 74, 11, 1.2, 1, 'horse', 'brown'); p.cut([(18, 18), (50, 18), (54, 34), (46, 30), (22, 30)], 'blue'); [(p.oval(x, 15, 8, 8, 'dark'), p.oval(x, 15, 5.4, 5.4, 'gold'), p.oval(x, 15, 2, 2, 'dark')) for x in (26, 46)]; p.who(30, 25, 'gold', 'point', 'crown', 1.05); scroll(p, 45, 38, 12, 9, 2); ground(p, 'clay', 8); p.who(12, 6, 'red', 'point', s=1)
@scene('Act', '9', 'dusk', 'saul|damascus|light|voice|persecut|blind|scales|chosen')
def damascus(p): p.cut([(60, 73), (84, 73), (58, 14), (20, 14)], 'gold'); ground(p, 'dark', 16, 'wine', 24); city(p, 22, 78, 100, 14, ('sand', 'clay'), 4, 'gold'); beast(p, 18, 13, 1, -1, 'horse', 'brown'); p.who(44, 9, 'blue', 'pray', 'hair', 1.4); ground(p, 'dark', 8)
@scene('Act', '10-11', 'mint', 'cornelius|sheet|animals|clean|gentiles|vision|favoritism|roof')
def sheet(p): p.cut([(14, 62), (30, 44), (60, 42), (80, 62), (68, 38), (48, 32), (26, 38)], 'cream'); p.blob([(16, 60), (28, 38), (48, 33), (68, 38), (78, 60), (60, 48), (34, 48)], 'cream'); beast(p, 36, 46, .6, 1, 'goat', 'clay'); beast(p, 58, 47, .55, -1, 'camel'); bird(p, 47, 62, .4); [p.brush([(a, 60, .9), (a + d, 73, .9)], 'sand') for a, d in ((15, -3), (79, 3))]; ground(p, 'ochre', 12); house(p, 60, 10, 34, 14, 'sand', 'dark'); p.who(28, 8, 'red', 'pray', s=1.1)
@scene('Act', '12', 'brown', 'peter|prison|angel|chains|gate|rescued|asleep')
def prisonangel(p): p.land([(0, 12), (120, 12)], 'dark'); [box(p, x, 12, 2.6, 58, 'slate') for x in (62, 70, 78, 86)]; box(p, 60, 44, 32, 3, 'slate'); p.glow(28, 36, 22, 'cream', 18); angel(p, 26, 11, 1.4, 'cream', 'point'); p.who(54, 10, 'red', 'sit', s=1.25, f=-1); chain(p, 40, 6, 5, 6)
@scene('Act', '13-16', 'night', 'jail|midnight|singing|earthquake|believe|household|doors|hymns|lydia')
def midnightsong(p): p.land([(0, 12), (120, 12)], 'dark'); wall(p, 2, 10, 90, 56, 'slate', False, line='ink'); p.cut([(22, 12), (74, 12), (74, 50), (22, 50)], 'ink'); p.cut([(52, 66), (56, 54), (50, 50), (58, 50), (60, 58), (58, 66)], 'night'); p.who(36, 12, 'red', 'up', s=1.2); p.who(60, 12, 'blue', 'up', s=1.2); [p.brush([(x, y, .6), (x, y + 6, .9), (x + 3, y + 5, .7)], 'gold') for x, y in ((46, 42), (27, 40), (69, 40))]; oillamp(p, 47, 13, .45)
@scene('Act', '17-26', 'peach', 'athens|unknown god|paul|areopagus|gentiles|grace|testify|race|ephesus')
def athens(p): p.land([(0, 30), (120, 26)], 'moss'); mount(p, 62, 14, 46, 26, 'stone'); temple(p, 62, 34, .72, 'cream', 'sand'); ground(p, 'ochre', 15); p.who(20, 10, 'red', 'up', s=1.35); [p.who(x, 8, c, 'stand', 'hair', 1, -1) for x, c in ((48, 'cream'), (64, 'blue'), (80, 'green'))]
@scene('Act', '27-28', 'storm', 'shipwreck|storm|ship|sea|malta|anchor|courage|rome|island')
def shipwreck(p): p.cut([(84, 73), (76, 56), (81, 57), (74, 42), (88, 60), (83, 60), (90, 73)], 'gold'); p.land([(70, 22), (120, 36)], 'leaf'); p.water(30, 'blue', 'cream', 5); p.cut(spline([(10, 20), (4, 42), (18, 34), (40, 28), (62, 24), (70, 14)], 8), 'brown'); p.brush([(30, 28, 2.6), (44, 60, 2)], 'dark'); p.cut([(44, 60), (62, 50), (58, 38), (39, 44)], 'cream'); p.water(18, 'deep', 'cream', 4); [bar(p, (x, y), (x + 12, y + 3), 2, 'brown') for x, y in ((18, 8), (52, 12), (78, 14))]; p.who(72, 6, 'red', 'up', s=.8); p.water(7, 'blue', 'cream', 2)

# Romans
@scene('Rom', '1-4', 'brown', 'righteousness|faith|law|judg|justified|gospel|sinned|glory')
def gavel(p): p.glow(48, 42, 28, 'gold', 20); room(p); p.brush([(48, 12, 3), (48, 64, 3)], 'stone'); p.cut([(36, 10), (60, 10), (54, 16), (42, 16)], 'stone'); p.brush([(18, 50, 2.2), (48, 60, 3), (78, 62, 2.2)], 'stone'); [(p.brush([(x, y, .7), (x - 10, y - 20, .7)], 'sand'), p.brush([(x, y, .7), (x + 10, y - 20, .7)], 'sand'), p.blob([(x - 13, y - 20), (x + 13, y - 20), (x + 7, y - 27), (x - 7, y - 27)], 'slate')) for x, y in ((18, 50), (78, 62))]; cross(p, 18, 31, .5); [rock(p, x, 42, 4, 5, 'slate') for x in (74, 82)]
@scene('Rom', '5-7', 'dusk', 'sin|death|grace|free|slaves|peace|baptized|life|christ died')
def brokenchains(p): sun(p, 48, 44, 14); p.land([(0, 28), (120, 28)], 'wine'); ground(p, 'dark', 14); p.who(48, 11, 'cream', 'up', 'hair', 1.55); chain(p, 14, 40, 3, 6, 4, 'stone'); chain(p, 70, 48, 3, 6, -4, 'stone'); [rock(p, x, 6, 4, 4, 'slate') for x in (20, 76, 84)]
@scene('Rom', '8', 'mint', 'creation|nothing|separate|love|spirit|groan|glory|adoption|conquer|heirs')
def nothingseparates(p): p.cut([(-5, -4), (-5, 26), (28, 26), (36, -4)], 'moss'); p.cut([(62, -4), (68, 26), (125, 26), (125, -4)], 'moss'); mount(p, 86, 24, 20, 20, 'stone'); cross(p, 48, 26, 1.05, 'brown'); box(p, 24, 23, 50, 4.6, 'brown'); p.who(16, 26, 'red', 'point', s=1.15); p.water(7, 'deep'); tree(p, 80, 24, .9)
@scene('Rom', '9-11', 'wheat', 'olive|grafted|root|israel|mercy|potter|riches|depth|gentiles')
def grafted(p): ground(p, 'ochre', 14, 'moss', 24); tree(p, 44, 10, 1.85, 'round', 'moss', 'brown'); p.brush([(48, 26, 3), (62, 34, 2.6), (74, 46, 1.6)], 'dark'); [p.blob([(x - 6, y), (x, y + 5), (x + 7, y + 1), (x, y - 3)], 'green') for x, y in ((66, 42), (76, 50), (80, 42))]; p.brush([(53, 27, 2), (55, 33, 2)], 'red'); [p.oval(44 + a, 10 + b, 1.5, 2.1, 'leaf') for a, b in ((-18, 40), (-8, 48), (4, 46), (-12, 34))]
@scene('Rom', '12-16', 'peach', 'body|gifts|love|living sacrifice|overcome|hope|welcome|night|day|members')
def onetable(p): p.land([(0, 28), (120, 26)], 'moss'); sun(p, 48, 58, 9); [p.who(x, 20, c, 'stand', h, 1.05) for x, c, h in ((12, 'red', 'cloth'), (30, 'blue', 'veil'), (48, 'ochre', 'hair'), (66, 'green', 'cloth'), (84, 'wine', 'veil'))]; ground(p, 'ochre', 10); box(p, 5, 9, 86, 13, 'brown'); box(p, 2, 21, 92, 4, 'cream'); [bread(p, x, 25, .6) for x in (22, 74)]; cup(p, 48, 25, .55)

# Corinthians
@scene('1Co', '1-3', 'wheat', 'foundation|planted|watered|grow|builder|temple|wisdom|field|cross')
def watering(p): ground(p, 'clay', 14, 'moss', 26); p.who(18, 10, 'blue', 'point', s=1.4); jar(p, 42, 30, .7); p.brush([(48, 36, 1.2), (54, 30, 1.6), (56, 18, 1)], 'sky'); [(p.brush([(x, 10, 1.6), (x, 10 + h, 1)], 'green'), p.blob([(x, 6 + h), (x - 7, 11 + h), (x - 2, 14 + h), (x + 6, 13 + h), (x + 8, 9 + h)], c)) for x, h, c in ((58, 8, 'moss'), (72, 16, 'green'), (88, 26, 'moss'))]; sun(p, 60, 60, 6)
@scene('1Co', '4-9', 'cream', 'race|run|prize|crown|body|temple|freedom|discipline|athlete')
def race(p): p.land([(0, 30), (120, 30)], 'moss'); p.land([(0, 22), (120, 22)], 'clay'); [p.brush([(-4, y, 1), (60, y + .4, 1), (124, y, 1)], 'cream') for y in (18, 8)]; [p.who(x, y, c, 'up' if i == 2 else 'point', 'hair', 1.2) for i, (x, y, c) in enumerate(((16, 13, 'blue'), (38, 9, 'green'), (66, 12, 'red')))]; [p.blob([(86 + 9 * math.cos(a), 52 + 9 * math.sin(a)), (86 + 14 * math.cos(a + .2), 52 + 14 * math.sin(a + .2)), (86 + 10 * math.cos(a + .5), 52 + 10 * math.sin(a + .5))], 'green') for a in np.linspace(-1, 4, 11)]
@scene('1Co', '10-12', 'brown', 'bread|cup|body|remembrance|members|gifts|spirit|one')
def breadcup(p): p.glow(48, 38, 27, 'ochre', 20); room(p); box(p, 8, 10, 80, 7, 'cream'); cup(p, 62, 17, 1.5); bread(p, 30, 17, 2.1); p.brush([(30, 18, .8), (32, 26, 1), (29, 32, .8)], 'brown')
@scene('1Co', '13', 'dusk', 'love|patient|kind|mirror|faith|hope|child|greatest|never fails')
def love(p): p.glow(48, 40, 27, 'gold', 20); ground(p, 'dark', 12, 'wine', 20); heart(p, 48, 16, 2.05); heart(p, 48, 24, 1.1, 'rose'); [heart(p, x, y, .3, 'rose') for x, y in ((14, 44), (82, 50), (20, 60), (78, 26))]
@scene('1Co', '14-16', 'peach', 'trumpet|resurrection|death|victory|sting|raised|imperishable|changed')
def lasttrumpet(p): sun(p, 48, 34, 12); angel(p, 30, 38, 1, 'cream', 'point'); trumpet(p, 42, 58, .75); p.land([(0, 26), (120, 26)], 'moss'); ground(p, 'green', 14); [(box(p, x - 7, 8, 14, 5, 'stone'), p.who(x, 12, 'cream', 'up', h, .9)) for x, h in ((22, 'hair'), (50, 'veil'), (76, 'hair'))]
@scene('2Co', '1-4', 'brown', 'treasure|jars|clay|light|letter|comfort|veil|glory|perplexed')
def treasurejar(p): p.glow(48, 40, 25, 'gold', 20); room(p); jar(p, 48, 11, 2.4, 'clay', 'brown'); [p.brush(q, 'gold') for q in ([(42, 18, .8), (46, 28, 1.6), (42, 36, .8)], [(56, 20, .8), (52, 30, 1.6), (57, 38, .8)], [(46, 28, 1), (52, 30, 1)])]; p.oval(48, 60, 8, 2.4, 'gold')
@scene('2Co', '5-7', 'night', 'tent|eternal|house|new creation|reconcil|ambassadors|walk by faith|seen')
def newcreation(p): p.land([(0, 26), (120, 28)], 'deep'); tent(p, 22, 14, 1.2, 'clay', 'brown'); ground(p, 'dark', 15); p.glow(72, 44, 18, 'gold', 16); house(p, 58, 26, 28, 26, 'cream', 'gold', True); p.cloud(72, 21, 'cream', 1.5); p.who(42, 9, 'red', 'point', s=1.15)
@scene('2Co', '8-9', 'wheat', 'giver|cheerful|generous|sow|reap|abound|gift|rich|poor')
def cheerfulgiver(p): p.land([(0, 28), (120, 30)], 'moss'); ground(p, 'ochre', 14); hand(p, 30, 34, 1.2, 'clay', 'red'); [p.oval(x, y, 3.4, 3.4, 'gold', n=10) for x, y in ((38, 44), (45, 42), (42, 49))]; basket(p, 72, 11, 1.8); [p.oval(x, y, 3, 3, c) for x, y, c in ((62, 29, 'red'), (70, 30, 'gold'), (79, 29, 'moss'), (74, 34, 'red'))]; [wheat(p, x, 8, 18) for x in (8, 14, 50, 92)]
@scene('2Co', '10-13', 'storm', 'weakness|power|thorn|grace|sufficient|weapons|strong|boast')
def thorn(p): p.glow(48, 46, 20, 'gold', 16); ground(p, 'dark', 14, 'slate', 22); p.brush([(8, 18, 3), (30, 26, 2.8), (52, 22, 2.6), (74, 32, 2.2), (92, 28, 1)], 'brown'); [p.cut([(x - 1.6, y), (x + q, y + d * 9), (x + 1.6, y)], 'brown') for x, y, d, q in ((16, 20, 1, -3), (26, 25, -1, 2), (38, 25, 1, 3), (62, 26, -1, 3), (72, 31, 1, -2), (84, 30, -1, 2))]; [p.oval(48 + 6 * math.cos(a), 46 + 6 * math.sin(a), 4.6, 4.6, 'red') for a in np.linspace(0, 5, 5)]; p.oval(48, 46, 4, 4, 'rose'); p.brush([(48, 23, 1.6), (47, 38, 1.4)], 'green')

# Galatians to Colossians
@scene('Gal', '1-4', 'peach', 'freedom|sons|faith|law|heir|abba|crucified with|promise|slave')
def adopted(p): ground(p, 'moss', 14, 'green', 26); house(p, 58, 13, 34, 30, 'cream', 'gold'); p.cut([(54, 42), (96, 42), (75, 56)], 'red'); p.who(44, 10, 'blue', 'point', s=1.5, f=-1); p.who(20, 9, 'ochre', 'up', 'hair', 1); chain(p, 6, 5, 3, 6)
@scene('Gal', '5', 'mint', 'fruit|spirit|joy|peace|patience|kindness|gentleness|self-control|walk')
def spiritfruit(p): ground(p, 'moss', 14, 'green', 24); tree(p, 46, 10, 2, 'round'); [p.oval(46 + a, 10 + b, 3, 3.2, c, n=9) for a, b, c in ((-20, 40, 'red'), (-10, 50, 'gold'), (3, 54, 'rose'), (14, 48, 'red'), (21, 38, 'gold'), (-13, 36, 'rose'), (0, 42, 'red'), (9, 34, 'ochre'), (-4, 33, 'gold'))]; bird(p, 86, 56, .8, -1)
@scene('Gal', '6', 'wheat', 'burdens|sow|reap|weary|harvest|carry|good|new creation')
def burdens(p): p.land([(0, 28), (120, 34)], 'clay'); ground(p, 'ochre', 15); [p.who(x, 14 if p.pix else 10, c, 'up', h, 1.3) for x, c, h in ((28, 'red', 'cloth'), (60, 'blue', 'hair'))]; p.blob([(14, 44), (18, 58), (44, 62), (70, 58), (74, 44), (44, 42)], 'brown'); p.brush([(30, 42, 1.4), (30, 61, 1.4)], 'sand'); p.brush([(58, 42, 1.4), (58, 61, 1.4)], 'sand'); [wheat(p, x, 4, 16) for x in (6, 84, 92)]
@scene('Eph', '1-2', 'cream', 'grace|saved|wall|peace|cornerstone|blessing|adoption|workmanship|gift')
def wallbroken(p): ground(p, 'moss', 14, 'green', 24); wall(p, 0, 12, 26, 38, 'stone', line='slate'); wall(p, 68, 12, 26, 38, 'stone', line='slate'); [p.cut([(x, y), (x + 6, y + 1), (x + 5, y + 5), (x, y + 4)], 'stone') for x, y in ((28, 8), (62, 7), (30, 16), (60, 15))]; p.who(38, 10, 'red', 'up', s=1.25); p.who(58, 10, 'blue', 'up', s=1.25); cross(p, 48, 46, .62, 'gold')
@scene('Eph', '3-4', 'green', 'rooted|love|breadth|depth|one body|unity|spirit|humility|kind')
def rootedlove(p): p.land([(0, 26), (120, 26)], 'brown'); [p.brush([(48, 26, 3.4), (48 + d * .5, 17, 2.4), (48 + d, 5, 1)], 'dark') for d in (-34, -18, -4, 12, 28)]; p.brush([(48, 24, 6), (48, 38, 5)], 'brown'); heart(p, 48, 32, 1.65, 'moss'); [heart(p, x, y, .28, 'red') for x, y in ((38, 54), (48, 48), (58, 54), (48, 60), (42, 44))]
@scene('Eph', '5', 'dusk', 'light|children|awake|christ|church|husbands|wives|walk|songs')
def childrenoflight(p): p.land([(0, 28), (120, 30)], 'wine'); ground(p, 'dark', 15); [(p.who(x, 9, c, 'point', h, s), oillamp(p, x + 14 * s, 9 + 18 * s, .42), p.glow(x + 14 * s + 6, 14 + 18 * s, 8, 'ochre', 9)) for x, c, h, s in ((12, 'red', 'cloth', 1.3), (42, 'blue', 'veil', 1.25), (70, 'ochre', 'hair', .75))]
@scene('Eph', '6', 'storm', 'armor|shield|sword|helmet|stand|belt|breastplate|evil|strong|parents')
def armor(p): p.glow(48, 40, 28, 'ochre', 20); ground(p, 'dark', 12, 'slate', 20); p.blob([(30, 14), (26, 40), (32, 50), (48, 47), (64, 50), (70, 40), (66, 14), (48, 11)], 'stone'); p.brush([(28, 21, 3), (48, 19, 3.4), (68, 21, 3)], 'ochre'); [p.brush([(34, y, .6), (48, y - 1, 1.2), (62, y, .6)], 'slate') for y in (28, 34, 40)]; p.blob([(40, 52), (39, 62), (48, 67), (57, 62), (56, 52), (52, 57), (44, 57)], 'stone'); p.brush([(42, 66, 1.6), (50, 71, 3), (58, 66, 1.6)], 'red'); shield(p, 18, 24, 11, 'red'); sword(p, 82, 10, 1.1)
@scene('Php', '1-2', 'night', 'stars|shine|humbled|servant|prison|gain|name|knee|blameless|mind')
def shinestars(p): p.stars(5, 60, 40, 74); [star(p, x, y, r, 'gold') for x, y, r in ((18, 60, 6), (48, 66, 5), (78, 56, 7))]; p.land([(0, 28), (120, 26)], 'deep'); ground(p, 'dark', 15); [p.who(x, 9, c, 'pray', h, 1.25) for x, c, h in ((18, 'red', 'cloth'), (46, 'cream', 'veil'), (74, 'blue', 'cloth'))]
@scene('Php', '3', 'wheat', 'goal|prize|press on|citizenship|knowing|loss|righteousness|toward')
def goal(p): p.land([(0, 28), (120, 32)], 'moss'); sun(p, 74, 56, 9); ground(p, 'ochre', 16); road(p, 36, -3, 40, 74, 30); p.who(36, 10, 'red', 'point', 'hair', 1.5); [p.brush([(x, 28, 1.6), (x, 56, 1.4)], 'brown') for x in (62, 86)]; p.brush([(62, 55, 3), (74, 52, 3), (86, 55, 3)], 'red')
@scene('Php', '4', 'mint', 'rejoice|peace|anxious|guard|content|strength|true|thankful|prayer')
def peaceguard(p): p.land([(0, 28), (120, 30)], 'green'); p.water(24, 'sky', 'cream', .8); ground(p, 'moss', 14); bird(p, 48, 54, 1.5); p.brush([(66, 54, .9), (74, 50, 1.2), (80, 52, .6)], 'green'); [p.oval(x, y, 1.8, 1, 'green', n=6) for x, y in ((70, 54), (75, 48), (79, 54))]; p.who(48, 9, 'blue', 'pray', s=1.2); [lily(p, x, 7, 1) for x in (12, 22, 80, 90)]
@scene('Col', '1', 'night', 'creation|visible|invisible|firstborn|image|hold together|things|thrones|fullness')
def holdtogether(p): p.stars(8, 70, 30, 74); [p.brush([(48 + a * math.cos(t), 42 + b * math.sin(t), .8) for t in np.linspace(0, 6.3, 25)], 'sky') for a, b in ((22, 9), (36, 15))]; sun(p, 48, 42, 8, 'gold', False); [p.oval(x, y, r, r, c) for x, y, r, c in ((27, 45, 3.4, 'red'), (66, 48, 4.4, 'blue'), (80, 34, 5, 'ochre'), (18, 33, 3.6, 'teal'))]; crown(p, 48, 57, .6); ground(p, 'deep', 10)
@scene('Col', '2-3', 'peach', 'clothe|compassion|above|new self|rooted|heart|forgive|thankful|love|bond')
def newclothes(p): room(p, 'clay'); p.brush([(8, 58, 1.8), (48, 60, 2), (90, 58, 1.8)], 'brown'); [(p.blob([(x - 8, 14), (x - 7, 42), (x - 14, 32), (x - 17, 38), (x - 6, 54), (x + 6, 54), (x + 17, 38), (x + 14, 32), (x + 7, 42), (x + 8, 14)], c), p.brush([(x - 6, 33, 1.6), (x, 32, 2), (x + 6, 33, 1.6)], t)) for x, c, t in ((26, 'cream', 'gold'), (68, 'blue', 'ochre'))]; p.blob([(40, 9), (44, 15), (56, 15), (60, 9), (50, 7)], 'slate')
@scene('Col', '4', 'brown', 'prayer|grace|letter|chains|door|salt|greet|fellow')
def prisonletter(p): p.glow(62, 48, 14, 'ochre'); room(p); p.who(18, 11, 'red', 'point', 'hair', 1.5); table(p, 38, 22, 52); letter(p, 44, 26, 24, 16, 3); quill(p, 40, 30, .7); oillamp(p, 78, 26, .8); chain(p, 6, 5, 6, 6)

# Thessalonians to Philemon
@scene('1Th', '4', 'peach', 'trumpet|clouds|coming|lord himself|asleep|meet|encourage|hope|archangel')
def inclouds(p): [p.cloud(x, y, 'cream', s) for x, y, s in ((22, 52, 1.5), (72, 54, 1.6), (48, 44, 1.7))]; p.who(48, 46, 'gold', 'up', 'halo', .95); p.land([(0, 24), (120, 26)], 'moss'); ground(p, 'green', 14); [p.who(x, 9, c, 'up', h, 1.05) for x, c, h in ((16, 'red', 'cloth'), (38, 'blue', 'veil'), (60, 'ochre', 'cloth'), (82, 'wine', 'veil'))]
@scene('1Th', '5', 'dusk', 'thief|night|awake|day|sober|rejoice always|pray|thanks|test')
def awake(p): sun(p, 48, 32, 14, 'ochre'); p.land([(0, 28), (120, 28)], 'wine'); city(p, 24, 58, 96, 24, ('slate', 'dark'), 2, 'gold'); ground(p, 'dark', 16); p.who(28, 10, 'cream', 'up', 'cloth', 1.45); oillamp(p, 52, 12, .7)
@scene('1Th', '1-3', 'cream', 'gentle|mother|labor|father|faith|joy|crown|imitat|nursing')
def nursing(p): ground(p, 'moss', 14, 'green', 24); tree(p, 80, 12, 1.4); p.who(36, 10, 'blue', 'sit', 'veil', 1.7, hair='rose'); p.blob([(44, 17), (42, 25), (52, 27), (60, 22), (58, 16)], 'cream'); p.oval(56, 24, 3.4, 3.4, 'clay'); [lily(p, x, 7, 1, c) for x, c in ((10, 'cream'), (18, 'rose'))]
@scene('2Th', '1-2', 'red', 'revealed|flaming|fire|glory|chosen|firm|stand|truth|angels')
def flamingfire(p): p.glow(48, 44, 27, 'ochre', 20); [flame(p, x, y, s) for x, y, s in ((24, 22, 1.5), (72, 22, 1.5), (48, 18, 2.2))]; angel(p, 48, 26, 1.1, 'cream', 'up'); ground(p, 'dark', 15, 'wine', 24)
@scene('2Th', '3', 'wheat', 'work|idle|bread|eat|busy|weary|example|good|labor')
def workshop(p): room(p, 'clay'); p.who(22, 11, 'red', 'point', s=1.45); table(p, 38, 22, 50); bar(p, (42, 27), (84, 27), 3.4, 'ochre'); p.brush([(52, 40, 1.8), (60, 32, 1.8)], 'brown'); p.cut([(46, 38), (54, 44), (51, 47), (44, 41)], 'stone'); [box(p, x, 44, 2, 14, 'brown') for x in (66, 74, 82)]; [box(p, x - 1, 56, 4, 6, 'stone') for x in (66, 74, 82)]
@scene('1Ti', '1-3', 'dusk', 'pillar|truth|church|overseer|mediator|ransom|pray|mystery|household')
def pillartruth(p): p.glow(48, 44, 27, 'gold', 20); ground(p, 'dark', 12, 'wine', 20); box(p, 32, 10, 32, 6, 'stone'); p.cut([(38, 16), (58, 16), (56, 54), (40, 54)], 'cream'); [p.brush([(x, 18, 1), (x, 52, 1)], 'sand') for x in (43, 48, 53)]; box(p, 34, 53, 28, 5, 'gold'); flame(p, 48, 58, .6); [p.who(x, 9, c, 'pray', h, 1.1, f) for x, c, h, f in ((16, 'red', 'cloth', 1), (80, 'blue', 'veil', -1))]
@scene('1Ti', '4,6', 'wheat', 'godliness|contentment|fight|money|rich|root|good fight|train|crown')
def goodfight(p): ground(p, 'ochre', 14, 'clay', 24); shield(p, 48, 38, 20, 'blue'); cross(p, 48, 26, .62, 'cream'); sword(p, 14, 10, 1.05, 84); sword(p, 84, 10, 1.05, 96); [p.oval(x, 6, 3, 1.6, 'gold') for x in (30, 38, 62)]
@scene('1Ti', '5', 'mint', 'widows|honor|elder|mother|family|care|youth')
def elders(p): ground(p, 'moss', 14, 'green', 24); house(p, 4, 13, 30, 28, 'cream', 'dark'); p.who(44, 10, 'slate', 'stand', 'veil', 1.35, hair='cream'); p.who(66, 10, 'red', 'point', 'hair', 1.25, -1); bar(p, (54, 10), (55, 32), 1.4, 'brown'); tree(p, 88, 12, 1.2)
@scene('2Ti', '1-2', 'cream', 'soldier|athlete|farmer|workman|gift|fan into flame|power|endure|vessel')
def threeworkers(p): ground(p, 'ochre', 14, 'moss', 24); p.who(16, 11, 'slate', 'stand', 'helmet', 1.35); shield(p, 24, 22, 7, 'red'); p.who(46, 11, 'red', 'up', 'hair', 1.3); [p.oval(46 + 7 * math.cos(a), 57 + 4 * math.sin(a), 1.8, 1.8, 'green') for a in np.linspace(0, 5.6, 9)]; p.who(74, 11, 'brown', 'point', s=1.35); [wheat(p, x, 8, 26) for x in (88, 93)]
@scene('2Ti', '3', 'brown', 'scripture|god-breathed|teaching|useful|childhood|last days|equipped')
def godbreathed(p): p.glow(48, 38, 29, 'gold', 20); room(p); scroll(p, 20, 16, 56, 38, 7); [p.brush([(70 + a, 58 + b, .4), (78 + a, 61 + b, 1.4), (86 + a, 58 + b, .5)], 'sky') for a, b in ((0, 0), (4, 6), (-50, 4))]
@scene('2Ti', '4', 'dusk', 'finished|race|kept the faith|crown|preach|parchments|cloak|departure|season')
def finished(p): room(p); crown(p, 66, 40, .95, 'gold'); p.glow(66, 50, 17, 'ochre', 14); table(p, 40, 24, 50); [bar(p, (46 + i * 9, 28), (54 + i * 9, 28 + i % 2 * 3), 4.4, 'cream') for i in range(4)]; p.who(20, 11, 'red', 'pray', 'cloth', 1.6)
@scene('Tit', '1-2', 'blue', 'crete|elder|sound|grace|appeared|hope|teach|good deeds')
def crete(p): star(p, 30, 60, 5, 'cream'); p.water(26, 'deep', 'sky'); p.blob([(28, 16), (34, 34), (52, 42), (74, 38), (88, 24), (94, 14)], 'leaf'); city(p, 34, 48, 76, 14, ('cream', 'sand'), 4, 'gold'); box(p, 40, 32, 7, 26, 'stone'); box(p, 38, 56, 11, 7, 'gold'); boat(p, 18, 18, .5, 1, 'cream'); p.water(13, 'blue')
@scene('Tit', '3', 'mint', 'washing|renewal|mercy|kindness|poured|rebirth|heirs|saved')
def renewal(p): ground(p, 'moss', 14, 'green', 24); p.blob([(12, 46), (18, 60), (32, 62), (36, 52), (28, 44)], 'clay'); p.brush([(34, 56, 2), (46, 50, 5), (50, 34, 6), (50, 16, 9)], 'sky'); p.brush([(48, 46, .6), (52, 30, 1.4), (50, 16, 1)], 'cream'); p.oval(50, 13, 22, 5, 'blue'); lily(p, 76, 9, 1.8); lily(p, 86, 7, 1.4, 'rose'); lily(p, 14, 8, 1.3, 'rose')
@scene('Phm', '1', 'peach', 'brother|onesimus|welcome|slave|refresh|love|useful')
def brothers(p): ground(p, 'ochre', 14, 'moss', 24); house(p, 54, 13, 38, 32, 'sand', 'gold'); p.cut([(50, 44), (96, 44), (92, 50), (54, 50)], 'clay'); p.who(26, 10, 'blue', 'point', s=1.5); p.who(52, 10, 'brown', 'point', 'hair', 1.45, -1); heart(p, 38, 54, .5)
@scene('Phm', '1', 'brown', 'paul|prisoner|appeal|grace|thank|prayers|letter|write|account')
def ownhand(p): p.glow(40, 36, 27, 'ochre', 18); room(p); letter(p, 14, 14, 46, 36, 7); quill(p, 56, 26, 1.4); pot(p, 80, 12, .7, 'slate')

# Hebrews to Jude
@scene('Heb', '1-5,7-8', 'brown', 'high priest|son|angels|throne|rest|covenant|melchizedek|majesty')
def heavenlythrone(p): p.glow(48, 44, 28, 'gold', 20); [p.cloud(x, 12, 'cream', 1.4) for x in (16, 48, 80)]; throne(p, 48, 15, 1.35); [p.brush([(x, 14, 2), (x, 34, 1.8)], 'gold') or flame(p, x, 34, .7, ('ochre', 'gold', 'cream')) for x in (16, 80)]; p.land([(0, 8), (120, 8)], 'dark')
@scene('Heb', '6', 'teal', 'anchor|hope|soul|firm|secure|promise|oath|behind the curtain')
def hope(p): p.water(40, 'blue', 'cream', 3); boat(p, 24, 38, .55, 1, 'cream'); p.water(34, 'teal' if not p.pix else 'blue', 'cream', 1.6); anchor(p, 54, 9, 1.35, 'gold'); chain(p, 30, 38, 4, 5.4, 4, 'stone'); [fish(p, x, y, .6, f, 'ochre') for x, y, f in ((16, 16, 1), (88, 24, -1))]; p.land([(0, 7), (120, 7)], 'deep')
@scene('Heb', '9-10', 'dusk', 'curtain|blood|once for all|sanctuary|confidence|draw near|sacrifice|torn')
def veil(p): p.glow(48, 38, 20, 'gold', 14); p.cut([(38, 10), (58, 10), (52, 68), (45, 68)], 'gold'); [p.cut([(48 + q * 3, 70), (48 + q * 44, 70), (48 + q * 44, 10), (48 + q * 14, 10), (48 + q * 9, 40)], c) for q, c in ((-1, 'blue'), (1, 'blue'))]; [p.brush([(48 + q * a, 68, .8), (48 + q * (a + 1), 40, 1.6), (48 + q * (a + 2), 12, .8)], c) for q in (-1, 1) for a, c in ((16, 'wine'), (25, 'red'), (34, 'wine'))]; p.brush([(4, 70, 2), (92, 70, 2)], 'gold'); room(p); p.who(48, 8, 'cream', 'up', s=1)
@scene('Heb', '11', 'cream', 'faith|by faith|city|promised|noah|abraham|unseen|strangers|assurance')
def byfaith(p): p.cloud(72, 48, 'cream', 1.7); city(p, 50, 56, 90, 16, ('gold', 'sand'), 4, 'dark'); p.land([(0, 28), (120, 32)], 'moss'); ground(p, 'ochre', 18); tent(p, 14, 17, .8); [p.who(x, 9, c, 'point' if i == 2 else 'stand', h, s) for i, (x, c, h, s) in enumerate(((30, 'blue', 'veil', 1.05), (46, 'red', 'cloth', 1.15), (64, 'brown', 'cloth', 1.2)))]; bar(p, (76, 8), (77, 36), 1.4, 'dark')
@scene('Heb', '4,12-13', 'storm', 'sword|word|living|active|witnesses|run|discipline|shaken|piercing')
def twoedged(p): p.glow(48, 44, 26, 'gold', 20); ground(p, 'dark', 12, 'slate', 20); letter(p, 22, 14, 52, 20, 3, False); sword(p, 48, 12, 1.4)
@scene('Jas', '1-2', 'cream', 'mirror|doers|trials|gift|above|widows|orphans|wisdom|faith without')
def mirror(p): room(p, 'clay'); p.oval(36, 42, 20, 24, 'gold', n=15); p.oval(36, 42, 16, 20, 'sky', n=15); p.brush([(26, 44, .5), (32, 54, 1.6), (38, 58, .5)], 'cream'); p.brush([(36, 18, 3), (36, 10, 3)], 'gold'); p.who(74, 10, 'red', 'point', s=1.6, f=-1); p.who(35, 27, 'red', 'stand', s=1.05)
@scene('Jas', '3', 'dusk', 'tongue|rudder|ship|small|fire|spark|forest|bridle|wisdom from')
def rudder(p): sun(p, 78, 54, 9, 'ochre'); p.water(32, 'wine' if not p.pix else 'blue', 'cream', 2.4); boat(p, 44, 26, 1.25, 1, 'cream'); p.brush([(4, 34, 1.4), (8, 22, 3), (10, 12, 4)], 'dark'); p.water(16, 'deep', 'cream', 2.4); p.water(7, 'blue')
@scene('Jas', '4-5', 'wheat', 'rain|farmer|patient|prayer|elijah|humble|vapor|sick|harvest')
def patientfarmer(p): p.land([(0, 30), (120, 28)], 'moss'); p.cloud(28, 60, 'slate' if not p.pix else 'stone', 1.6); [p.brush([(x, y, .4), (x - 2, y - 7, 1)], 'blue') for x, y in ((16, 54), (24, 48), (32, 54), (40, 48), (20, 40), (36, 38))]; ground(p, 'clay', 18); [wheat(p, x, 4, 16 + x * 7 % 8) for x in range(4, 60, 6)]; p.who(76, 11, 'green', 'pray', s=1.4, f=-1)
@scene('1Pe', '1-2', 'peach', 'living stones|chosen|holy|priesthood|cornerstone|imperishable|exiles|grass')
def livingstones(p): p.glow(46, 34, 28, 'ochre', 20); ground(p, 'ochre', 12, 'moss', 20); [box(p, 14 + i % 4 * 16 + j % 2 * 6 - 2, 11 + j * 8.6, 15, 7.8, ('stone', 'sand', 'gold' if (i, j) == (0, 0) else 'stone')[(i + j) % 3] if (i, j) != (0, 0) else 'gold') for j in range(4) for i in range(4 - (j == 3))]; p.cut([(14, 46), (80, 46), (47, 64)], 'cream'); p.who(90, 8, 'red', 'up', s=.95)
@scene('1Pe', '3-4', 'mint', 'love covers|suffering|gifts|hospitality|beauty|gentle|flood|hope')
def hospitality(p): ground(p, 'moss', 14, 'green', 24); box(p, 8, 12, 46, 44, 'sand'); p.cut([(3, 55), (59, 55), (31, 69)], 'red'); box(p, 22, 12, 20, 32, 'gold'); p.who(32, 12, 'blue', 'up', 'veil', 1.15, hair='rose'); p.who(68, 9, 'brown', 'point', s=1.3, f=-1); p.who(86, 8, 'ochre', 'stand', 'hair', .72, -1)
@scene('1Pe', '5', 'dusk', 'anxiety|cast|cares|lion|shepherd|humble|crown|resist|alert')
def prowling(p): p.land([(0, 30), (120, 28)], 'wine'); p.who(20, 14, 'cream', 'point', 'halo', 1.5); bar(p, (38, 12), (38, 50), 1.6, 'brown'); beast(p, 76, 20, 1.15, -1, 'lion', 'brown'); ground(p, 'dark', 16); p.sheep(24, 7, .95, 1); p.sheep(48, 6, .95, -1)
@scene('2Pe', '1', 'night', 'morning star|lamp|dark place|prophecy|goodness|knowledge|promises|dawn')
def morningstar(p): star(p, 66, 58, 11, 'gold'); p.land([(0, 30), (40, 38), (120, 26)], 'deep'); ground(p, 'dark', 16); oillamp(p, 34, 14, 1.35); p.glow(54, 34, 11, 'ochre', 12)
@scene('2Pe', '2', 'storm', 'false|springs|mists|noah|rescue|storm|lot|judgment')
def dryspring(p): p.land([(0, 26), (120, 28)], 'slate'); [p.cloud(x, y, 'stone', s) for x, y, s in ((24, 56, 1.4), (70, 60, 1.5))]; ground(p, 'brown', 16); well(p, 44, 9, 1.6); [p.brush(q, 'dark') for q in ([(6, 8, .6), (14, 10, 1.4), (20, 6, .6)], [(66, 6, .6), (74, 9, 1.4), (84, 7, .6)], [(74, 9, 1), (78, 14, .6)])]; tree(p, 84, 12, 1.2, 'bare')
@scene('2Pe', '3', 'peach', 'thousand years|day|new heavens|earth|patient|slow|promise|home')
def newearth(p): sun(p, 48, 52, 11); p.land([(0, 34), (50, 40), (120, 32)], 'moss'); p.water(28, 'sky', 'cream', 1); p.land([(0, 18), (120, 20)], 'green'); tree(p, 14, 14, 1.4); fruit(p, 14, 14, 1.4); [lily(p, x, 7, 1.1, c) for x, c in ((36, 'cream'), (46, 'rose'), (76, 'red'), (88, 'cream'))]; beast(p, 66, 13, .9, -1, 'deer')
@scene('1Jn', '1-2', 'night', 'light|darkness|walk|fellowship|confess|advocate|abide|world')
def walklight(p): p.cut([(28, 73), (44, 73), (78, 6), (10, 6)], 'gold'); p.land([(0, 16), (120, 16)], 'deep'); p.cut([(18, 16), (72, 16), (84, -4), (4, -4)], 'ochre'); [p.who(x, 9, c, 'stand', h, 1.3) for x, c, h in ((32, 'red', 'cloth'), (56, 'blue', 'veil'))]
@scene('1Jn', '3-4', 'peach', 'children of god|love|god is love|fear|perfect|brother|lavished|sent')
def beloved(p): ground(p, 'moss', 14, 'green', 24); heart(p, 48, 42, 1.25); [p.who(x, 9, c, 'up' if i in (1, 3) else 'stand', h, s) for i, (x, c, h, s) in enumerate(((12, 'blue', 'cloth', 1.25), (32, 'ochre', 'hair', .75), (48, 'red', 'veil', 1.2), (64, 'green', 'hair', .75), (82, 'wine', 'cloth', 1.25)))]
@scene('1Jn', '5', 'teal', 'overcomes|world|eternal life|water|blood|victory|testimony|hears|idols')
def overcomes(p): p.glow(48, 48, 22, 'gold', 16); p.water(32, 'blue', 'cream', 3); rock(p, 48, 8, 30, 26, 'slate'); cross(p, 48, 32, .95, 'cream'); p.water(14, 'deep', 'cream', 3)
@scene('2Jn', '1', 'cream', 'lady|truth|children|love|commandment|walking|letter')
def electlady(p): ground(p, 'moss', 14, 'green', 24); house(p, 4, 13, 38, 32, 'cream', 'dark'); p.cut([(0, 44), (46, 44), (42, 50), (4, 50)], 'clay'); p.who(52, 10, 'red', 'stand', 'veil', 1.4, hair='sky'); letter(p, 64, 22, 12, 9, 2, False); p.who(74, 8, 'ochre', 'up', 'hair', .75); p.who(88, 8, 'blue', 'stand', 'hair', .75, -1)
@scene('2Jn', '1', 'dusk', 'deceivers|watch|reward|teaching|house|abides|face to face|joy|paper')
def guardeddoor(p): p.land([(0, 28), (120, 28)], 'wine'); ground(p, 'dark', 13); wall(p, 12, 11, 70, 46, 'clay', False); p.cut([(32, 12), (32, 40), (47, 50), (62, 40), (62, 12)], 'dark'); p.cut([(36, 12), (36, 38), (47, 46), (58, 38), (58, 12)], 'brown'); [p.brush([(36, y, .8), (58, y, .8)], 'dark') for y in (20, 30)]; p.oval(54, 25, 1.4, 1.4, 'gold'); oillamp(p, 70, 38, .6); p.glow(78, 47, 7, 'ochre', 9)
@scene('3Jn', '1', 'wheat', 'gaius|health|strangers|send|journey|walking|truth|support')
def travelers(p): p.land([(0, 32), (120, 28)], 'moss'); house(p, 62, 25, 30, 20, 'cream', 'dark'); ground(p, 'ochre', 18); road(p, 30, -3, 44, 72, 27); [(p.who(x, 9, c, 'stand', s=1.3), bar(p, (x + 12, 9), (x + 12, 40), 1.4, 'dark')) for x, c in ((16, 'red'), (44, 'blue'))]; p.who(80, 14, 'green', 'up', s=1)
@scene('3Jn', '1', 'brown', 'pen|ink|friends|peace|imitate|good|write|beloved')
def penandink(p): p.glow(40, 36, 26, 'ochre', 18); room(p); scroll(p, 14, 13, 40, 30, 5); pot(p, 76, 12, 1.15, 'slate'); quill(p, 76, 32, 1.2)
@scene('Jud', '1', 'storm', 'clouds|waves|wandering stars|trees|contend|faith|ungodly|darkness')
def wildwaves(p): [p.cloud(x, y, 'stone', s) for x, y, s in ((20, 60, 1.4), (62, 64, 1.5))]; star(p, 86, 52, 5, 'cream'); p.brush([(82, 55, 1.6), (66, 62, .4)], 'sand'); p.water(34, 'blue', 'cream', 6); p.water(20, 'deep', 'cream', 5); p.land([(70, -2), (120, 24)], 'dark'); tree(p, 88, 12, 1.1, 'bare'); p.water(7, 'blue', 'cream', 2)
@scene('Jud', '1', 'red', 'fire|snatch|mercy|keep|stumbling|glory|present|love|save')
def snatched(p): p.land([(0, 14), (120, 14)], 'dark'); [flame(p, x, 8, s) for x, s in ((60, 1.6), (76, 2), (92, 1.6))]; p.who(66, 12, 'cream', 'point', 'hair', 1.2, -1); p.who(30, 10, 'blue', 'point', s=1.5)

# Revelation
@scene('Rev', '1-2', 'night', 'lampstands|alpha|omega|churches|seven|stars|first|overcomes|patmos')
def sevenlamps(p): [star(p, 12 + i * 12, 64 - abs(i - 3) * 1.4, 3, 'cream') for i in range(7)]; p.glow(48, 34, 22, 'gold', 16); p.who(48, 13, 'cream', 'up', 'halo', 1.35); ground(p, 'dark', 13); [(p.brush([(x, 10, 2), (x, 30, 1.8)], 'gold'), p.cut([(x - 4, 9), (x + 4, 9), (x + 1, 13), (x - 1, 13)], 'gold'), flame(p, x, 30, .5, ('ochre', 'gold', 'cream'))) for x in (6, 17, 28, 68, 79, 90)]
@scene('Rev', '3', 'dusk', 'door|knock|voice|open|eat|lukewarm|ears|hold')
def atthedoor(p): p.land([(0, 12), (120, 12)], 'dark'); wall(p, 42, 10, 50, 54, 'stone', False, line='slate'); p.cut([(52, 11), (52, 42), (66, 54), (80, 42), (80, 11)], 'brown'); p.cut([(55, 11), (55, 40), (66, 50), (77, 40), (77, 11)], 'clay'); [p.brush([(56, y, .9), (76, y, .9)], 'dark') for y in (18, 34)]; p.oval(59, 27, 1.6, 1.6, 'gold'); p.who(30, 9, 'cream', 'point', 'halo', 1.6); p.brush([(88, 11, 1.4), (90, 30, 1.6), (86, 48, 1.4), (90, 60, .8)], 'green'); oillamp(p, 10, 14, .7)
@scene('Rev', '4', 'purple', 'throne|rainbow|holy|elders|crowns|worthy|creatures|glass')
def rainbowthrone(p): [p.brush([(48 + (40 - 3.4 * i) * math.cos(a * math.pi / 12), 22 + (46 - 3.4 * i) * math.sin(a * math.pi / 12), 3.4) for a in range(13)], c) for i, c in enumerate(('red', 'ochre', 'gold', 'green', 'sky'))]; throne(p, 48, 16, 1); p.water(16, 'sky', 'cream', .8); [p.who(x, 6, 'cream', 'pray', 'crown', .85, f) for x, f in ((16, 1), (34, 1), (62, -1), (80, -1))]
@scene('Rev', '5', 'brown', 'lamb|scroll|seals|worthy|lion of judah|slain|every nation|power')
def lambscroll(p): p.glow(48, 40, 28, 'gold', 20); p.land([(0, 12), (120, 12)], 'dark'); box(p, 20, 10, 56, 8, 'stone'); p.sheep(44, 24, 1.35, 1) if not p.pix else p.sheep(46, 22); bar(p, (18, 58), (76, 58), 7, 'cream'); [p.oval(23 + i * 8.2, 58, 2.4, 2.4, 'red') for i in range(7)]
@scene('Rev', '6,9', 'red', 'horse|seal|rider|conquer|famine|sword|wrath|souls')
def fourhorses(p): p.land([(0, 24), (120, 26)], 'wine'); [p.cloud(x, 56, 'dark', 1.4) for x in (22, 70)]; [beast(p, x, y, 1, 1, 'horse', c) for x, y, c in ((16, 26, 'cream'), (62, 27, 'red'), (30, 11, 'slate'), (76, 11, 'sand'))]; ground(p, 'dark', 10)
@scene('Rev', '7', 'wheat', 'multitude|palm|white robes|nations|tears|shepherd|springs|tribulation')
def multitude(p): p.land([(0, 30), (120, 32)], 'moss'); sun(p, 48, 60, 9); [(p.who(x, y, 'cream', 'up', h, s), p.brush([(x + 8 * s, y + 26 * s, .7), (x + 11 * s, y + 33 * s, 2.4), (x + 9 * s, y + 40 * s, .5)], 'green')) for x, y, h, s in ((12, 22, 'hair', .85), (34, 23, 'veil', .85), (56, 23, 'cloth', .85), (78, 22, 'hair', .85), (20, 6, 'cloth', 1.1), (46, 6, 'hair', 1.1), (72, 6, 'veil', 1.1))]
@scene('Rev', '8,10-11,14-18', 'storm', 'trumpet|angel|babylon|thunder|fallen|kingdom|bowls|woe|earth')
def seventrumpets(p): [(angel(p, x, y, 1, c, 'point', f), trumpet(p, x + f * 11, y + 20, .62, f)) for x, y, c, f in ((22, 32, 'gold', -1), (48, 40, 'cream', 1), (74, 30, 'sky', 1))]; p.water(24, 'deep', 'cream', 2.4); ground(p, 'dark', 11)
@scene('Rev', '12-13', 'night', 'woman|sun|moon|dragon|stars|michael|serpent|beast|child')
def womansun(p): sun(p, 34, 40, 20, 'gold'); p.who(34, 22, 'blue', 'up', 'veil', 1.35, hair='cream'); [star(p, 34 + 15 * math.cos(a), 56 + 11 * math.sin(a), 2.4, 'cream') for a in np.linspace(.2, 2.94, 7)]; moon(p, 34, 17, 7, 'cream'); ground(p, 'deep', 11); snake(p, [(94, 8), (78, 12), (86, 22), (72, 28), (82, 38), (70, 46)], 'red', 6)
@scene('Rev', '19-20', 'dusk', 'white horse|faithful|true|king of kings|hallelujah|wedding|word of god|books')
def whitehorse(p): p.glow(48, 48, 24, 'gold', 16); [p.cloud(x, y, 'cream', s) for x, y, s in ((16, 18, 1.2), (48, 14, 1.6), (80, 18, 1.2))]; beast(p, 44, 18, 1.5, 1, 'horse', 'cream'); p.who(42, 43, 'red', 'point', 'crown', 1); ground(p, 'wine', 10)
@scene('Rev', '21', 'peach', 'new jerusalem|city|gates|pearl|gold|tears|dwelling|bride|new|jasper')
def newjerusalem(p): p.glow(48, 44, 30, 'gold', 22); wall(p, 6, 14, 84, 26, 'gold', line='ochre'); [p.cut([(x - 6, 14), (x - 6, 26), (x, 32), (x + 6, 26), (x + 6, 14)], 'cream') for x in (22, 48, 74)]; city(p, 42, 14, 82, 22, ('sand', 'gold', 'cream'), 7, 'sky'); [box(p, 6 + i * 12, 11, 12, 4, c) for i, c in enumerate(('red', 'green', 'sky', 'wine', 'blue', 'moss', 'rose'))]; ground(p, 'moss', 11)
@scene('Rev', '22', 'mint', 'river|life|tree|coming soon|spirit and bride|come|leaves|healing|face')
def riveroflife(p): p.land([(0, 34), (120, 34)], 'moss'); sun(p, 48, 52, 9); p.land([(0, 28), (120, 28)], 'green'); p.cut(spline([(46, 35), (42, 26), (32, 12), (20, -4)]) + spline([(78, -4), (64, 12), (54, 26), (50, 35)]), 'sky'); [p.brush([(x, y, .4), (x + 6, y + 1, 1.2), (x + 12, y, .4)], 'cream') for x, y in ((42, 20), (38, 10), (48, 4))]; [(tree(p, x, 14, 1.5), fruit(p, x, 14, 1.5, c)) for x, c in ((15, 'red'), (80, 'gold'))]
