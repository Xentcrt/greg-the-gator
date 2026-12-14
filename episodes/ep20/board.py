# Episode 20 boards. Runs inside engine/build.py (exec), so it uses the engine's helpers:
# Page, fact_page, G, GX, ell, squiggle, cue, op, sfx, greg, pages, SEC, fit and the colour constants.
import math

def popin(pg, d, color, w, fill, t, tr=''):
    i = pg.path(d, color, w, fill, tr)
    op('set', '#'+i, t, {'opacity': 1, 'strokeDashoffset': 0, 'fillOpacity': 1})
    op('fromTo', '#'+i, t, {'scale': 1, 'duration': 0.28, 'ease': 'back.out(3)'}, {'scale': 0.2, 'transformOrigin': '50% 50%'})
    return i

def star(cx, cy, r1, r2, n=5):
    pts = []
    for k in range(2 * n):
        r = r1 if k % 2 == 0 else r2
        a = math.pi * k / n - math.pi / 2
        pts.append('%.1f %.1f' % (cx + r * math.cos(a), cy + r * math.sin(a)))
    return 'M' + ' L '.join(pts) + ' Z'

MEAT = '#e8707a'
FAT = '#fbe3e0'
SKY = '#bfe6fb'
HILL = '#8fd38a'
HOUSE = '#e9c48a'
VULT = '#5a4a44'
PUKE = '#9fd04a'
HIPPO = '#9b8fb0'
REDGOO = '#e0472f'
BOTTLE = '#ffd86b'
TREE = '#3fae5a'
TRUNK = '#9a6436'
STARY = '#ffe36a'
COOKIE = '#f2c06b'
PAPER = '#fffdf2'

# ---------------------------------------------------------------- page 0: intro (already drawn at frame 0)
pg = Page(0)
pg.text("TODAY'S LESSON:", PW/2, 150, 82, BLUE, rot=-2)
pg.text('USELESS', PW/2, 318, 176, RED, rot=-1.5)
pg.text('FACTS', PW/2, 482, 176, RED, rot=1)
pg.static(G([(squiggle(215, 735, 520, 9, 6), RED, 9)]))
pg.static(G([
    ('M70 400 C 70 362, 128 362, 128 400 C 128 430, 98 426, 98 456', BLUE, 9), ('M98 484 l 0 3', BLUE, 12),
    ('M822 392 C 822 356, 876 356, 876 392 C 876 420, 848 418, 848 446', GREEN, 9), ('M848 474 l 0 3', GREEN, 12),
    ('M868 70 l 9 22 l 23 6 l -21 12 l -3 24 l -15 -18 l -24 4 l 13 -20 l -11 -22 l 23 8 Z', AMBER, 6),
    ('M66 76 l 7 17 l 18 5 l -16 9 l -2 19 l -12 -14 l -19 3 l 10 -16 l -9 -17 l 18 6 Z', AMBER, 6),
]))
pg.text('(100% true. 0% useful.)', PW/2, 602, 50, GREEN, at=cue('intro', 0, 'meat'), rot=-1)
greg.append((cue('intro', 0, 'kentucky'), 'tap', (PX + 300, PY + 500)))
pages.append((pg, 'intro'))


# ---------------------------------------------------------------- page 1: Kentucky meat shower, 1876
pg, S = fact_page(1, 'meat', 'FACT #1', '1876: CHUNKS OF MEAT FELL', 'FROM THE SKY IN KENTUCKY', cue('meat', 0, 'chunks'), cue('meat', 0, 'sky'))
scene = G([('M30 400 C 200 330, 420 330, 600 380 C 700 350, 830 340, 910 400 Z', INK, 6, HILL, 1),          # hills
           ('M90 360 L 90 300 L 135 262 L 180 300 L 180 360', INK, 6, HOUSE, 0.6),                          # farmhouse
           ('M122 360 l 0 -32 l 26 0 l 0 32', INK, 4, BROWN, 0.2),
           ('M760 140 m -36 0 a 36 36 0 1 0 72 0 a 36 36 0 1 0 -72 0', INK, 5, STARY, 0.4)], 0, 0)        # clear-sky sun
pg.draw(scene, S + 0.15, 0.9)
tf = cue('meat', 0, 'flesh')
chunks = [(260, 120), (380, 190), (500, 110), (330, 280), (580, 230), (450, 300), (650, 160)]
for k, (x, y) in enumerate(chunks):                                                                      # little steaks
    popin(pg, 'M%d %d c 14 -22 52 -20 58 2 c 6 20 -18 34 -36 28 c -16 -4 -28 -14 -22 -30 Z' % (x, y), INK, 4, MEAT, tf + 0.06 * k)
    popin(pg, 'M%d %d c 12 -6 26 -4 34 6' % (x + 8, y + 2), FAT, 4, None, tf + 0.06 * k)
    popin(pg, 'M%d %d l -6 -18 M%d %d l 6 -18' % (x + 20, y - 20, x + 40, y - 20), INK, 3, None, tf + 0.06 * k)   # falling lines
tv = cue('meat', 1, 'vultures')
popin(pg, 'M800 230 C 770 200, 720 200, 690 215 C 730 222, 760 236, 780 250 C 800 270, 840 270, 860 250 '
          'C 880 236, 900 222, 910 210 C 880 200, 840 205, 820 230 Z', INK, 5, VULT, tv)                 # vulture wings/body
popin(pg, ell(808, 228, 14) + ' M796 230 l -22 8 l 22 4', INK, 4, '#f3c1a8', tv + 0.05)                     # bald head + beak
tp = cue('meat', 1, 'puking')
popin(pg, 'M774 240 C 740 260, 720 300, 700 330 C 690 350, 720 360, 730 340 C 740 310, 760 280, 780 248 Z', INK, 3, PUKE, tp)
pg.text('BLEH', 660, 300, 36, GREEN, at=tp + 0.05, rot=-12, pop=False)
tl = cue('meat', 1, 'look')
popin(pg, 'M210 380 l 0 -40 M210 340 C 170 340, 165 300, 210 298 C 255 300, 250 340, 210 340', INK, 4, None, tl)   # stick guy
popin(pg, 'M175 300 C 180 260, 240 260, 245 300 Z', INK, 4, RED, tl + 0.05)                                  # umbrella
pg.text('!!', 270, 270, 50, RED, at=tl + 0.1, rot=8)

# ---------------------------------------------------------------- page 2: hippo red "sweat" = sunscreen
pg, S = fact_page(2, 'hippo', 'FACT #2', 'HIPPOS OOZE RED GOO', 'THAT WORKS AS SUNSCREEN', cue('hippo', 0, 'ooze'), cue('hippo', 0, 'sunscreen'))
th = cue('hippo', 0, 'hippos')
hip = G([('M120 220 C 120 140, 300 120, 340 190 C 360 230, 360 300, 320 340 C 280 380, 140 380, 110 330 C 90 300, 100 250, 120 220 Z', INK, 6, HIPPO, 1),
         ('M150 150 c -10 -30 20 -40 30 -10 M290 150 c 10 -30 40 -20 26 8', INK, 5, HIPPO, 0.3),         # ears
         ('M175 200 l 0 4 M275 200 l 0 4', INK, 13, None, 0.05),                                         # eyes
         (ell(190, 300, 10, 14) + ' ' + ell(270, 300, 10, 14), INK, 4, INK, 0.1),                          # nostrils
         ('M180 340 q 50 22 100 0', INK, 5, None, 0.1)], 0, 0)
pg.draw(hip, th - 0.05, 0.9)
tr = cue('hippo', 0, 'red')
for k, (x, y) in enumerate([(130, 250), (330, 240), (150, 320), (320, 320), (230, 160)]):
    popin(pg, 'M%d %d q -12 20 0 28 q 12 -8 0 -28 Z' % (x, y), INK, 3, REDGOO, tr + 0.05 * k)               # red drops
ts = cue('hippo', 0, 'sunscreen')
popin(pg, 'M520 380 L 520 200 C 520 180, 600 180, 600 200 L 600 380 Z M540 180 l 0 -30 l 40 0 l 0 30', INK, 6, BOTTLE, ts)
pg.text('SPF', 560, 270, 34, RED, at=ts + 0.05, rot=0, pop=False)
pg.text('HIPPO', 560, 318, 19, INK, at=ts + 0.05, rot=0, pop=False)
tb = cue('hippo', 1, 'beats')
popin(pg, ell(195, 205, 30, 20) + ' ' + ell(265, 205, 30, 20) + ' M225 205 L 235 205', INK, 5, INK, tb)    # shades
tlo = cue('hippo', 1, 'lotion')
popin(pg, 'M720 380 L 720 230 C 720 215, 800 215, 800 230 L 800 380 Z', INK, 5, '#e8e8f0', tlo)
pg.text('$1', 760, 310, 40, INK, at=tlo, rot=0, pop=False)
popin(pg, 'M690 210 L 830 400 M830 210 L 690 400', RED, 10, None, tlo + 0.1)

# ---------------------------------------------------------------- page 3: more trees than Milky Way stars
pg, S = fact_page(3, 'trees', 'FACT #3', 'EARTH HAS MORE TREES THAN', 'STARS IN THE MILKY WAY', cue('trees', 0, 'trees'), cue('trees', 0, 'stars'))
def tree(x, y, s=1.0):
    return ('M%d %d l 0 %d' % (x, y, 30 * s), 'M%d %d l %d %d l %d 0 Z' % (x, y - 70 * s, -34 * s, 74 * s, 68 * s))
tt = cue('trees', 0, 'trees')
pos = [(70, 340), (150, 370), (240, 330), (330, 370), (420, 340), (510, 375), (600, 335), (690, 370), (780, 340), (870, 372)]
for k, (x, y) in enumerate(pos):
    tk, cn = tree(x, y)
    popin(pg, tk, TRUNK, 8, None, tt + 0.05 * k)
    popin(pg, cn, INK, 4, TREE, tt + 0.05 * k)
tst = cue('trees', 0, 'stars')
for k, (x, y) in enumerate([(110, 105), (250, 135), (400, 100), (550, 130), (700, 100), (840, 135)]):
    popin(pg, star(x, y, 20, 8), INK, 3, STARY, tst + 0.05 * k)
tth = cue('trees', 1, 'trillion')
pg.text('3,000,000,000,000', PW/2, 232, 54, GREEN, at=tth, rot=-3)
thg = cue('trees', 1, 'hug')
popin(pg, 'M780 262 c -16 -26 -50 -6 -30 16 l 30 30 l 30 -30 c 20 -22 -14 -42 -30 -16 Z', INK, 4, RED, thg)  # heart

# ---------------------------------------------------------------- page 4: fortune cookies aren't Chinese
pg, S = fact_page(4, 'cookies', 'FACT #4', "FORTUNE COOKIES AREN'T CHINESE", 'THEY HAVE JAPANESE ROOTS', cue('cookies', 0, 'fortune'), cue('cookies', 0, 'japanese'))
tc = cue('cookies', 0, 'cookies')
ck = G([('M100 330 C 100 160, 360 120, 400 300 C 360 260, 290 270, 260 330 C 220 270, 150 270, 100 330 Z', INK, 6, COOKIE, 1),
        ('M260 330 C 262 300, 255 280, 245 270', INK, 4, None, 0.2),
        ('M250 290 L 420 250 L 430 285 L 262 322 Z', INK, 4, PAPER, 0.4)], 0, 0)
pg.draw(ck, tc - 0.05, 0.8)
tj = cue('cookies', 0, 'japanese')
popin(pg, 'M520 120 l 0 160', INK, 5, None, tj)
popin(pg, 'M522 120 l 130 0 l 0 86 l -130 0 Z', INK, 4, WHITE, tj + 0.03)
popin(pg, ell(587, 163, 24), RED, 3, RED, tj + 0.06)
tca = cue('cookies', 1, 'california')
popin(pg, 'M790 380 C 790 300, 780 240, 800 180', TRUNK, 10, None, tca)                                   # palm tree
popin(pg, 'M800 180 C 760 160, 730 175, 720 200 M800 180 C 840 155, 875 170, 885 195 M800 180 C 790 140, 810 120, 840 118 '
          'M800 180 C 770 140, 750 135, 730 140', TREE, 10, None, tca + 0.05)
pg.text('CA', 870, 340, 40, BLUE, at=tca + 0.1, rot=6, pop=False)
tli = cue('cookies', 1, 'lie')
pg.text('LIES', 338, 297, 26, RED, at=tli, rot=-14)
pg.text('surprise', 560, 360, 40, GREEN, at=tli + 0.05, rot=-4)

# ---------------------------------------------------------------- page 5: outro
pg = Page(5); S = SEC['outro']['start']
pg.text('HOMEWORK:', PW/2, 150, 96, BLUE, at=cue('outro', 0, 'class'), rot=-2)
s1, _ = fit('WHY DID IT', 840, 150)
pg.text('WHY DID IT', PW/2, 310, s1, RED, at=cue('outro', 1, 'what'), rot=-1.5)
s2, _ = fit('RAIN MEAT?', 820, 150)
pg.text('RAIN MEAT?', PW/2, 458, s2, RED, at=cue('outro', 1, 'meat'), rot=1)
u = pg.path(squiggle(200, 750, 492, 9, 10), RED, 9)
tco = cue('outro', 1, 'comment')
op('set', '#'+u, tco, {'opacity': 1}); op('to', '#'+u, tco, {'strokeDashoffset': 0, 'duration': 0.3, 'ease': 'none'})
pg.text('answer in the comments', PW/2, 596, 52, GREEN, at=tco + 0.1, rot=-1)
greg.append((cue('outro', 1, 'meat'), 'tap', (PX + 270, PY + 478)))
pages.append((pg, 'outro'))
