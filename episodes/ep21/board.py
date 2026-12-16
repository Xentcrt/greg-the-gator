# Episode 21 boards. Runs inside engine/build.py (exec), so it uses the engine's helpers:
# Page, fact_page, G, GX, ell, squiggle, cue, op, sfx, greg, pages, SEC, fit and the colour constants.
import math

def popin(pg, d, color, w, fill, t, tr=''):
    i = pg.path(d, color, w, fill, tr)
    op('set', '#'+i, t, {'opacity': 1, 'strokeDashoffset': 0, 'fillOpacity': 1})
    op('fromTo', '#'+i, t, {'scale': 1, 'duration': 0.28, 'ease': 'back.out(3)'}, {'scale': 0.2, 'transformOrigin': '50% 50%'})
    return i

PEE = '#f4d940'
CLAY = '#d98a52'
SKIN = '#f3c1a8'
TOGA = '#fbf7ea'
COIN = '#ffcf3f'
PINK = '#f5a9b4'
GRASS = '#8fd38a'
LAND = '#8fcf7a'
SAND = '#f0c86e'
SEA = '#bfe6fb'
APPLE = '#e2483d'
FLESH = '#fff3cf'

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
pg.text('(100% true. 0% useful.)', PW/2, 602, 50, GREEN, at=cue('intro', 0, 'clothes'), rot=-1)
greg.append((cue('intro', 0, 'piss'), 'tap', (PX + 300, PY + 500)))
pages.append((pg, 'intro'))


# ---------------------------------------------------------------- page 1: Roman fullers + Vespasian's urine tax
pg, S = fact_page(1, 'piss', 'FACT #1', 'ROMANS WASHED CLOTHES', 'IN STALE URINE', cue('piss', 0, 'laundries'), cue('piss', 0, 'urine'))
pg.draw(G([('M90 260 L 120 390 L 400 390 L 430 260 Z', INK, 6, CLAY, 1),                                    # tub
           ('M110 345 L 410 345', INK, 4, None, 0.2),
           (ell(260, 260, 170, 26), INK, 6, PEE, 0.5)], 0, 0), S + 0.1, 0.8)
tsk = cue('piss', 0, 'soaked')
popin(pg, 'M190 262 L 198 160 C 190 130, 330 130, 322 160 L 330 262 C 290 276, 230 276, 190 262 Z', INK, 5, TOGA, tsk)  # toga
popin(pg, 'M214 150 L 300 258 M250 140 L 324 226', PURPLE, 7, None, tsk + 0.04)
popin(pg, ell(260, 112, 28), INK, 5, SKIN, tsk + 0.06)                                                       # head
popin(pg, 'M248 106 l 8 8 M256 106 l -8 8 M266 106 l 8 8 M274 106 l -8 8 M250 128 q 10 -9 20 0', INK, 4, None, tsk + 0.08)  # disgusted
tu = cue('piss', 0, 'urine')
for k, x in enumerate((60, 395, 460)):                                                                      # stink
    popin(pg, 'M%d 230 q -16 -18 0 -36 q 16 -18 0 -36' % x, GREEN, 6, None, tu + 0.05 * k)
te = cue('piss', 1, 'emperor')
popin(pg, 'M630 390 C 630 290, 680 270, 730 270 C 780 270, 830 290, 830 390 Z', INK, 5, '#9a5bd0', te)       # robe
popin(pg, ell(730, 205, 56, 60), INK, 5, SKIN, te + 0.03)
popin(pg, 'M712 200 l 0 4 M748 200 l 0 4', INK, 11, None, te + 0.05)
popin(pg, 'M706 226 q 24 26 48 0', INK, 5, None, te + 0.05)
for k, (x, y, a) in enumerate([(676, 178, -60), (688, 156, -35), (710, 144, -12), (750, 144, 12), (772, 156, 35), (784, 178, 60)]):
    popin(pg, ell(0, 0, 9, 17), INK, 3, '#3fae5a', te + 0.06, 'translate(%d %d) rotate(%d)' % (x, y, a))      # laurel
tb = cue('piss', 1, 'bill')
popin(pg, 'M520 190 l 100 0 l 0 160 l -14 -12 l -14 12 l -14 -12 l -15 12 l -14 -12 l -15 12 l -14 -12 Z', INK, 4, WHITE, tb)
pg.text('PEE', 570, 235, 34, BLUE, at=tb + 0.03, rot=0, pop=False)
pg.text('TAX', 570, 275, 34, RED, at=tb + 0.03, rot=0, pop=False)
popin(pg, 'M538 296 l 64 0 M538 312 l 44 0', INK, 4, None, tb + 0.05)
for k, (x, y) in enumerate([(868, 330), (884, 290), (868, 250)]):
    popin(pg, ell(x, y, 22), INK, 4, COIN, tb + 0.05 * k)

# ---------------------------------------------------------------- page 2: cows have preferred partners (best friends)
pg, S = fact_page(2, 'cows', 'FACT #2', 'COWS HAVE BEST FRIENDS', 'AND STAY CALMER TOGETHER', cue('cows', 0, 'best'), cue('cows', 0, 'calmer'))
def cow(ox, patch):
    return [('M%d 190 q -46 -22 -54 14 q 26 22 56 8 Z M%d 190 q 46 -22 54 14 q -26 22 -56 8 Z' % (ox - 62, ox + 62), INK, 5, patch, 0.2),
            ('M%d 160 q -22 -10 -20 -40 q 20 8 36 28 Z M%d 160 q 22 -10 20 -40 q -20 8 -36 28 Z' % (ox - 36, ox + 36), INK, 4, '#f1e3b5', 0.2),
            ('M%d 220 C %d 130, %d 130, %d 220 C %d 300, %d 340, %d 340 C %d 340, %d 300, %d 220 Z'
             % (ox - 72, ox - 72, ox + 72, ox + 72, ox + 72, ox + 50, ox, ox - 50, ox - 72, ox - 72), INK, 6, WHITE, 0.7),
            ('M%d 162 C %d 150, %d 170, %d 220 C %d 250, %d 250, %d 220 Z' % (ox + 10, ox + 60, ox + 70, ox + 66, ox + 50, ox + 14, ox + 14), patch, 3, patch, 0.2),
            (ell(ox, 300, 58, 40), INK, 5, PINK, 0.3),
            (ell(ox - 20, 294, 6, 8) + ' ' + ell(ox + 20, 294, 6, 8), INK, 3, INK, 0.1),
            ('M%d 314 q 24 18 48 0' % (ox - 24), INK, 5, None, 0.1),
            (ell(ox - 30, 222, 15), INK, 4, WHITE, 0.1), (ell(ox + 34, 222, 15), INK, 4, WHITE, 0.1),
            ('M%d 224 l 0 3 M%d 224 l 0 3' % (ox - 27, ox + 33), INK, 13, None, 0.05)]
pg.draw(G([('M30 400 C 120 360, 480 360, 570 400 Z', INK, 5, GRASS, 0.3)], 0, 0), S + 0.05, 0.2)
pg.draw(G(cow(170, '#3a3a42')), S + 0.12, 0.65)
pg.draw(G(cow(430, BROWN)), S + 0.3, 0.65)
tc = cue('cows', 0, 'calmer')
popin(pg, 'M300 160 c -22 -36 -70 -8 -42 22 l 42 42 l 42 -42 c 28 -30 -20 -58 -42 -22 Z', INK, 5, RED, tc)
tbe = cue('cows', 1, 'bestie')
popin(pg, 'M150 345 L 170 372 L 190 345 M410 345 L 430 372 L 450 345', INK, 4, None, tbe)
popin(pg, ell(170, 382, 17) + ' ' + ell(430, 382, 17), INK, 4, COIN, tbe + 0.03)
pg.text('BFF', 170, 388, 15, INK, at=tbe + 0.04, rot=0, pop=False)
pg.text('BFF', 430, 388, 15, INK, at=tbe + 0.04, rot=0, pop=False)
ty = cue('cows', 1, 'you')
popin(pg, ell(740, 170, 40), INK, 5, WHITE, ty)                                                              # sad stick guy
popin(pg, 'M726 164 l 0 3 M754 164 l 0 3', INK, 9, None, ty + 0.02)
popin(pg, 'M724 190 q 16 -14 32 0', INK, 4, None, ty + 0.02)
popin(pg, 'M740 210 L 740 310 M740 310 L 710 390 M740 310 L 770 390 M740 240 L 690 270 M740 240 L 800 262', INK, 6, None, ty + 0.03)
tch = cue('cows', 1, 'charger')
popin(pg, 'M802 240 l 44 0 l 0 44 l -44 0 Z M846 252 l 16 0 M846 272 l 16 0', INK, 5, '#dfe3ea', tch)
popin(pg, 'M824 284 C 824 360, 880 330, 872 390', INK, 5, None, tch + 0.04)
pg.text('my bestie', 800, 120, 32, GREEN, at=tch + 0.05, rot=6, pop=False)

# ---------------------------------------------------------------- page 3: Maine is the closest US state to Africa
pg, S = fact_page(3, 'maine', 'FACT #3', 'CLOSEST US STATE TO AFRICA?', "IT'S MAINE", cue('maine', 0, 'closest'), cue('maine', 0, 'maine'))
pg.draw(G([('M30 110 L 915 110 L 915 400 L 30 400 Z', '#7fb6d6', 4, SEA, 0.5),
           ('M30 122 L 230 122 C 270 112, 300 96, 330 110 C 350 130, 320 152, 290 166 C 262 180, 268 200, 240 214 '
            'C 226 240, 206 262, 200 290 C 204 320, 222 350, 212 378 C 196 372, 184 340, 172 318 C 130 318, 80 320, 30 326 Z', INK, 6, LAND, 1),   # US east coast
           ('M915 178 C 860 164, 800 170, 770 200 C 740 240, 712 280, 716 322 C 730 356, 770 380, 800 400 L 915 400 Z', INK, 6, SAND, 0.9)], 0, 0),  # NW Africa
        S + 0.12, 0.95)
taf = cue('maine', 0, 'africa')
pg.text('AFRICA', 826, 300, 40, INK, at=taf, rot=-4, pop=False)
tm = cue('maine', 0, 'maine')
popin(pg, 'M276 124 C 296 106, 318 98, 330 110 C 350 130, 320 152, 290 166 C 282 152, 280 138, 276 124 Z', INK, 4, RED, tm)
pg.text('MAINE', 400, 98, 38, RED, at=tm, rot=-2, pop=False)
popin(pg, 'M344 130 Q 560 100 752 200', RED, 8, None, tm + 0.06)
popin(pg, 'M728 178 L 756 204 L 720 206', RED, 8, None, tm + 0.08)
pg.text('~3,150 mi', 540, 168, 34, RED, at=tm + 0.1, rot=5, pop=False)
tf = cue('maine', 1, 'florida')
popin(pg, 'M230 362 Q 460 400 702 316', BLUE, 6, None, tf)
popin(pg, 'M676 308 L 706 314 L 688 340', BLUE, 6, None, tf + 0.03)
pg.text('FLORIDA', 106, 374, 30, BLUE, at=tf, rot=-2, pop=False)
pg.text('~4,085 mi', 470, 348, 32, BLUE, at=tf + 0.04, rot=-3, pop=False)
tg = cue('maine', 1, 'stubborn')
pg.text('NOPE!', 480, 272, 64, GREEN, at=tg + 0.04, rot=-5, pop=False)

# ---------------------------------------------------------------- page 4: apples are ~25% air
pg, S = fact_page(4, 'apple', 'FACT #4', 'APPLES ARE ABOUT 25% AIR', "THAT'S WHY THEY FLOAT", cue('apple', 0, 'twenty'), cue('apple', 1, 'float'))
def apple(cx, cy, s):
    f = lambda *p: ' '.join('%.1f %.1f' % (cx + x * s, cy + y * s) for x, y in p)
    return ('M' + f((0, -60)) + ' C ' + f((-50, -100), (-120, -60), (-105, 20)) + ' C ' + f((-95, 80), (-40, 115), (0, 92))
            + ' C ' + f((40, 115), (95, 80), (105, 20)) + ' C ' + f((120, -60), (50, -100), (0, -60)) + ' Z')
ta = cue('apple', 0, 'apple')
pg.draw(G([(apple(200, 260, 1.15), INK, 6, APPLE, 1),
           ('M200 190 C 198 160, 206 140, 222 124', BROWN, 9, None, 0.15),
           ('M214 150 C 240 110, 290 116, 300 134 C 276 166, 236 166, 214 150 Z', INK, 4, '#3fae5a', 0.2),
           ('M160 258 l 0 5 M240 258 l 0 5', INK, 14, None, 0.1),
           ('M166 306 q 34 24 68 0', INK, 6, None, 0.1)], 0, 0), ta - 0.1, 0.75)
tp = cue('apple', 0, 'percent')
popin(pg, ell(440, 240, 78), INK, 5, APPLE, tp)                                                              # pie chart
popin(pg, 'M440 240 L 440 162 A 78 78 0 0 1 518 240 Z', INK, 5, '#d9f1ff', tp + 0.05)
pg.text('25%', 552, 170, 46, BLUE, at=tp + 0.06, rot=4, pop=False)
pg.text('AIR', 440, 372, 40, BLUE, at=cue('apple', 0, 'air'), rot=-3, pop=False)
tfl = cue('apple', 1, 'float')
popin(pg, 'M600 300 C 630 284, 655 316, 690 300 C 725 284, 750 316, 785 300 C 820 284, 850 316, 900 300 L 900 396 L 600 396 Z', INK, 5, '#8fd0f5', tfl)
popin(pg, apple(750, 262, 0.55), INK, 5, APPLE, tfl + 0.05)
popin(pg, 'M728 246 l 18 0 l 0 12 l -18 0 Z M756 246 l 18 0 l 0 12 l -18 0 Z M746 250 l 10 0', INK, 5, INK, tfl + 0.08)   # sunglasses
popin(pg, 'M738 276 q 12 10 24 0', INK, 4, None, tfl + 0.08)
popin(pg, 'M690 312 C 720 336, 780 336, 812 312 C 800 350, 702 350, 690 312 Z', INK, 4, '#ffd86b', tfl + 0.1)               # pool float
tpd = cue('apple', 1, 'paid')
pg.text('$$$ for air', 770, 170, 44, GREEN, at=tpd, rot=-4)

# ---------------------------------------------------------------- page 5: outro
pg = Page(5); S = SEC['outro']['start']
pg.text('HOMEWORK:', PW/2, 150, 96, BLUE, at=cue('outro', 0, 'class'), rot=-2)
s1, _ = fit('WHAT DID ROME', 840, 150)
pg.text('WHAT DID ROME', PW/2, 310, s1, RED, at=cue('outro', 1, 'what'), rot=-1.5)
s2, _ = fit('WASH WITH?', 820, 150)
pg.text('WASH WITH?', PW/2, 458, s2, RED, at=cue('outro', 1, 'wash'), rot=1)
u = pg.path(squiggle(200, 750, 492, 9, 10), RED, 9)
tco = cue('outro', 1, 'comment')
op('set', '#'+u, tco, {'opacity': 1}); op('to', '#'+u, tco, {'strokeDashoffset': 0, 'duration': 0.3, 'ease': 'none'})
pg.text('answer in the comments', PW/2, 596, 52, GREEN, at=tco + 0.1, rot=-1)
greg.append((cue('outro', 1, 'wash'), 'tap', (PX + 270, PY + 478)))
pages.append((pg, 'outro'))
