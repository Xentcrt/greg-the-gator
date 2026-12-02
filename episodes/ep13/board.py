# Episode 13 boards. Runs inside engine/build.py (exec), so it uses the engine's helpers:
# Page, fact_page, G, GX, ell, squiggle, cue, op, sfx, greg, pages, SEC, fit and the colour constants.
import math

def popin(pg, d, color, w, fill, t, tr=''):
    i = pg.path(d, color, w, fill, tr)
    op('set', '#'+i, t, {'opacity': 1, 'strokeDashoffset': 0, 'fillOpacity': 1})
    op('fromTo', '#'+i, t, {'scale': 1, 'duration': 0.28, 'ease': 'back.out(3)'}, {'scale': 0.2, 'transformOrigin': '50% 50%'})
    return i

SKIN = '#ffd9b3'
PINK = '#f7a1c0'
BERRY = '#c8102e'
LAKE = '#9fd3f5'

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
pg.text('(100% true. 0% useful.)', PW/2, 602, 50, GREEN, at=cue('intro', 0, 'olympic'), rot=-1)
greg.append((cue('intro', 0, 'car'), 'tap', (PX + 300, PY + 500)))
pages.append((pg, 'intro'))

# ---------------------------------------------------------------- page 1: 1904 marathon, winner rode in a car
pg, S = fact_page(1, 'marathon', 'FACT #1', '1904 OLYMPIC MARATHON:', '1ST FINISHER RODE IN A CAR', cue('marathon', 0, 'nineteen'), cue('marathon', 0, 'car'))
road = G([('M20 370 L 900 370', INK, 6, None, 1), ('M60 390 l 60 0 M200 390 l 60 0 M340 390 l 60 0 M480 390 l 60 0', INK, 4, None, 0.4)], 0, 0)
pg.draw(road, S + 0.05, 0.5)
pg.text('1904', 110, 120, 50, PURPLE, at=cue('marathon', 0, 'nineteen') + 0.3, rot=-8)
finish = G([('M800 370 L 800 150 M880 370 L 880 150', INK, 6, None, 0.6),
            ('M800 160 L 880 160 L 880 200 L 800 200 Z', INK, 4, WHITE, 0.4)], 0, 0)
pg.draw(finish, cue('marathon', 0, 'finish') - 0.2, 0.6)
pg.text('FINISH', 840, 182, 18, RED, at=cue('marathon', 0, 'finish') + 0.3, rot=0, pop=False)
tc = cue('marathon', 0, 'car')
car = G([('M300 330 L 300 270 L 380 270 L 400 230 L 500 230 L 520 270 L 600 270 L 600 330 Z', INK, 6, BLUE, 1),   # old car body
         (ell(350, 340, 30), INK, 6, '#555', 0.4), (ell(550, 340, 30), INK, 6, '#555', 0.4),
         (ell(450, 205, 26), INK, 5, SKIN, 0.4),                                                     # runner head
         ('M440 200 l 0 1 M460 200 l 0 1', INK, 9, None, 0.1), ('M440 214 q 10 8 20 0', INK, 4, None, 0.1),
         ('M476 200 L 520 150', INK, 6, None, 0.2), (ell(524, 144, 10), INK, 4, SKIN, 0.1),            # waving arm
         ('M420 280 L 480 280 L 480 316 L 420 316 Z', INK, 3, WHITE, 0.3)], 0, 0)                    # race bib
pg.draw(car, tc - 0.2, 0.9)
pg.text('#1', 450, 300, 26, RED, at=tc + 0.6, rot=0, pop=False)
for k in range(3):
    popin(pg, 'M%d %d l -60 0' % (290 - 10 * k, 280 + 22 * k), INK, 5, None, tc + 0.5 + 0.08 * k)  # speed lines
pg.text('VROOM', 180, 220, 40, AMBER, at=tc + 0.6, rot=-6)
tl = cue('marathon', 1, 'caught')
pg.text('CHEATER!', 640, 110, 50, RED, at=tl, rot=6)
pg.text('legend tho', 380, 120, 30, GREEN, at=cue('marathon', 1, 'legend'), rot=-4, pop=False)

# ---------------------------------------------------------------- page 2: a group of flamingos is a flamboyance
pg, S = fact_page(2, 'flamingo', 'FACT #2', 'A GROUP OF FLAMINGOS IS', 'CALLED A FLAMBOYANCE', cue('flamingo', 0, 'group'), cue('flamingo', 0, 'flamboyance'))
def flamingo(x):
    return G([('M%d 396 L %d 300 M%d 396 l 0 0 M%d 300 L %d 340 L %d 356' % (x, x, x, x, x + 26, x), INK, 5, None, 0.5),   # one leg tucked
              (ell(x + 10, 270, 62, 40), INK, 6, PINK, 1),                                                               # body
              ('M%d 250 C %d 200, %d 160, %d 130' % (x + 60, x + 80, x + 40, x + 60), INK, 12, None, 0.6),              # neck
              (ell(x + 72, 118, 26, 22), INK, 5, PINK, 0.4),                                                             # head
              ('M%d 112 l 34 8 l -14 22 Z' % (x + 92), INK, 4, INK, 0.2),                                                # beak
              ('M%d 112 l 0 1' % (x + 72), INK, 9, None, 0.1)], 0, 0)
tg = cue('flamingo', 0, 'group')
pg.draw(flamingo(160), tg - 0.1, 0.8)
pg.draw(flamingo(380), tg + 0.3, 0.8)
tf = cue('flamingo', 0, 'flamboyance')
pg.draw(flamingo(600), tf - 0.4, 0.8)
popin(pg, 'M640 110 L 720 110 M648 100 L 672 100 L 680 120 L 652 120 Z M688 100 L 712 100 L 716 120 L 690 120 Z', INK, 4, INK, tf)  # sunglasses on #3
popin(pg, 'M600 220 q 20 -20 40 0 q 20 20 40 0 q 20 -20 40 0', PURPLE, 9, None, tf + 0.2)       # feather boa
for k, (x, y) in enumerate(((300, 120), (540, 96), (860, 160))):
    popin(pg, 'M%d %d l 8 -22 l 8 22 l 22 8 l -22 8 l -8 22 l -8 -22 l -22 -8 Z' % (x, y), AMBER, 4, AMBER, tf + 0.3 + 0.1 * k)  # sparkles
pg.text('NOT A FLOCK', 820, 370, 30, RED, at=cue('flamingo', 1, 'flock'), rot=-6)
pg.text('FABULOUS', 820, 290, 38, PURPLE, at=cue('flamingo', 1, 'fabulous'), rot=4)

# ---------------------------------------------------------------- page 3: cranberries are sorted by bouncing
pg, S = fact_page(3, 'cranberry', 'FACT #3', 'FARMERS SORT CRANBERRIES', 'BY BOUNCING THEM', cue('cranberry', 0, 'farmers'), cue('cranberry', 0, 'bouncing'))
floor = G([('M20 380 L 900 380', INK, 6, None, 1)], 0, 0)
pg.draw(floor, S + 0.05, 0.4)
tb = cue('cranberry', 0, 'bouncing')
popin(pg, 'M90 360 Q 170 130, 250 360 Q 320 190, 390 360 Q 450 250, 510 360', INK, 3, None, tb)   # bounce path
berry = G([(ell(510, 330, 36), INK, 6, BERRY, 1),
           ('M498 322 l 0 1 M522 322 l 0 1', INK, 9, None, 0.1), ('M496 340 q 14 12 28 0', INK, 4, None, 0.1),
           ('M510 294 l 4 -14', '#2f7a30', 5, None, 0.1)], 0, 0)
pg.draw(berry, tb + 0.2, 0.5)
pg.text('BOING', 170, 150, 42, AMBER, at=tb + 0.3, rot=-8)
pg.text('BOING', 330, 200, 34, AMBER, at=tb + 0.5, rot=6, pop=False)
tg = cue('cranberry', 0, 'good')
pg.text('GOOD', 510, 250, 36, GREEN, at=tg, rot=-4)
tbad = cue('cranberry', 1, 'bad')
dud = G([('M680 380 C 680 340, 800 340, 800 380 Z', INK, 6, '#7a1a26', 1),
         ('M716 362 l 14 0 M752 362 l 14 0', INK, 5, None, 0.1)], 0, 0)                       # flat, bored berry
pg.draw(dud, tbad - 0.1, 0.6)
pg.text('BAD', 740, 290, 36, RED, at=tbad + 0.1, rot=4)
pg.text('...', 820, 330, 36, PURPLE, at=cue('cranberry', 1, 'sit'), rot=0, pop=False)
pg.text('(you)', 740, 150, 44, BLUE, at=cue('cranberry', 1, 'like'), rot=-6)
popin(pg, 'M740 180 L 740 260 M724 244 L 740 262 L 756 244', BLUE, 5, None, cue('cranberry', 1, 'like') + 0.1)

# ---------------------------------------------------------------- page 4: Canada has over half the world's lakes
pg, S = fact_page(4, 'lakes', 'FACT #4', 'CANADA HAS OVER HALF', "THE WORLD'S LAKES", cue('lakes', 0, 'canada'), cue('lakes', 0, 'lakes'))
tc = cue('lakes', 0, 'canada')
land = G([('M90 380 C 70 300, 120 240, 110 180 C 160 120, 240 150, 300 110 C 380 90, 420 140, 500 110 '
           'C 580 90, 640 130, 700 120 C 780 110, 820 170, 800 230 C 860 280, 820 350, 760 380 Z', INK, 6, '#8fcf6e', 1)], 0, 0)
pg.draw(land, tc - 0.1, 0.9)
tl = cue('lakes', 0, 'lakes')
spots = [(180, 260, 30, 18), (260, 200, 22, 14), (330, 300, 40, 20), (420, 220, 26, 16), (480, 320, 30, 18), (560, 200, 34, 18),
         (620, 290, 24, 14), (700, 220, 28, 16), (720, 320, 22, 14), (240, 330, 20, 12), (380, 160, 18, 10), (650, 160, 18, 10)]
for k, (x, y, rx, ry) in enumerate(spots):
    popin(pg, ell(x, y, rx, ry), BLUE, 4, LAKE, tl + 0.06 * k)
pg.text('62%', 470, 110, 56, BLUE, at=cue('lakes', 1, 'over'), rot=-5)
moose = G([(ell(820, 140, 44, 34), INK, 5, '#9a6b3f', 1),
           ('M790 112 l -22 -30 l 10 0 l 6 -14 l 8 14 M850 112 l 22 -30 l -10 0 l -6 -14 l -8 14', INK, 5, None, 0.3),
           ('M806 136 l 0 1 M834 136 l 0 1', INK, 9, None, 0.1)], 0, 0)
tcalm = cue('lakes', 1, 'calm')
pg.draw(moose, tcalm - 0.3, 0.5)
pg.text('sorry', 700, 110, 34, PURPLE, at=tcalm + 0.2, rot=6, pop=False)

# ---------------------------------------------------------------- page 5: outro
pg = Page(5); S = SEC['outro']['start']
pg.text('HOMEWORK:', PW/2, 150, 96, BLUE, at=cue('outro', 0, 'class'), rot=-2)
s1, _ = fit('WHAT DID THE', 840, 150)
pg.text('WHAT DID THE', PW/2, 310, s1, RED, at=cue('outro', 1, 'what'), rot=-1.5)
s2, _ = fit('WINNER RIDE?', 820, 150)
pg.text('WINNER RIDE?', PW/2, 458, s2, RED, at=cue('outro', 1, 'ride'), rot=1)
u = pg.path(squiggle(200, 750, 492, 9, 10), RED, 9)
tc = cue('outro', 1, 'comment')
op('set', '#'+u, tc, {'opacity': 1}); op('to', '#'+u, tc, {'strokeDashoffset': 0, 'duration': 0.3, 'ease': 'none'})
pg.text('answer in the comments', PW/2, 596, 52, GREEN, at=tc + 0.1, rot=-1)
greg.append((cue('outro', 1, 'ride'), 'tap', (PX + 270, PY + 478)))
pages.append((pg, 'outro'))
