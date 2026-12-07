# Episode 16 boards. Runs inside engine/build.py (exec), so it uses the engine's helpers:
# Page, fact_page, G, GX, ell, squiggle, cue, op, sfx, greg, pages, SEC, fit and the colour constants.
import math

def popin(pg, d, color, w, fill, t, tr=''):
    i = pg.path(d, color, w, fill, tr)
    op('set', '#'+i, t, {'opacity': 1, 'strokeDashoffset': 0, 'fillOpacity': 1})
    op('fromTo', '#'+i, t, {'scale': 1, 'duration': 0.28, 'ease': 'back.out(3)'}, {'scale': 0.2, 'transformOrigin': '50% 50%'})
    return i


SKIN = '#f2c9a0'
PLAT = '#8a5a2b'
BILL = '#3a3a44'
GLOW = '#39ff9c'
SAND = '#e8c37a'
SAND2 = '#c9963f'
CAPPLE = '#ff6a3a'
NUT = '#e9d3a3'
COUCH = '#5b7fd1'
SILVER = '#c8ccd6'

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
pg.text('(100% true. 0% useful.)', PW/2, 602, 50, GREEN, at=cue('intro', 0, 'danced'), rot=-1)
greg.append((cue('intro', 0, 'weeks'), 'tap', (PX + 300, PY + 500)))
pages.append((pg, 'intro'))


# ---------------------------------------------------------------- page 1: 1518 Strasbourg dancing plague
def dancer(x, y, col, flip=1):
    # round head, stick body, one arm up, legs kicking
    return [(ell(x, y, 26), INK, 5, SKIN, 0.4),
            ('M%d %d L %d %d' % (x, y + 26, x, y + 110), col, 9, None, 0.3),
            ('M%d %d L %d %d L %d %d' % (x, y + 50, x + 40 * flip, y + 20, x + 52 * flip, y - 18), col, 8, None, 0.3),
            ('M%d %d L %d %d' % (x, y + 50, x - 44 * flip, y + 78), col, 8, None, 0.2),
            ('M%d %d L %d %d L %d %d' % (x, y + 110, x + 36 * flip, y + 150, x + 70 * flip, y + 136), col, 8, None, 0.3),
            ('M%d %d L %d %d' % (x, y + 110, x - 20 * flip, y + 170), col, 8, None, 0.2),
            ('M%d %d l 0 1 M%d %d l 0 1' % (x - 9, y - 4, x + 9, y - 4), INK, 8, None, 0.1),
            ('M%d %d q 10 -8 20 0' % (x - 10, y + 14), INK, 4, None, 0.1)]   # frown: they hate it

pg, S = fact_page(1, 'dance', 'FACT #1', 'HUNDREDS IN STRASBOURG (1518)', 'DANCED FOR WEEKS', cue('dance', 0, 'strasbourg'), cue('dance', 0, 'weeks'))
td = cue('dance', 0, 'dancing')
pg.draw(G(dancer(220, 190, BLUE, 1)), td - 0.2, 0.7)
pg.draw(G(dancer(440, 170, RED, -1)), td + 0.2, 0.7)
pg.draw(G(dancer(650, 190, GREEN, 1)), td + 0.5, 0.7)
for k, (x, y) in enumerate(((150, 260), (520, 250), (740, 250))):
    popin(pg, 'M%d %d l -22 -10 M%d %d l -24 6' % (x, y, x, y + 20), INK, 4, None, td + 0.3 + 0.1 * k)   # motion lines
tw = cue('dance', 0, 'weeks')
pg.text('DAY 37', 830, 130, 42, PURPLE, at=tw, rot=6)
tp = cue('dance', 1, 'party')
popin(pg, 'M806 312 L 846 230 L 886 312 Z', INK, 5, AMBER, tp)                                  # sad party hat
popin(pg, 'M846 230 l -8 -14 M846 230 l 10 -12', RED, 4, None, tp + 0.08)
pg.text('make it stop', 846, 370, 32, RED, at=tp + 0.2, rot=-4, pop=False)
pg.text('???', 90, 120, 50, BLUE, at=cue('dance', 1, 'nobody'), rot=-8)

# ---------------------------------------------------------------- page 2: platypus glows under UV
pg, S = fact_page(2, 'platypus', 'FACT #2', 'PLATYPUS FUR GLOWS', 'UNDER UV LIGHT', cue('platypus', 0, 'platypus'), cue('platypus', 0, 'uv'))
tp = cue('platypus', 0, 'platypus')
body = G([('M200 300 C 130 300, 100 360, 150 380 C 200 395, 230 370, 260 350 Z', INK, 6, BROWN, 0.4),          # tail
          (ell(380, 300, 150, 80), INK, 6, PLAT, 1),
          ('M520 268 C 600 250, 680 262, 690 290 C 680 318, 600 326, 520 312 Z', INK, 6, BILL, 0.6),          # bill
          ('M490 278 l 0 1', INK, 12, None, 0.1),
          ('M320 372 l -10 24 l 24 0 M430 372 l -6 24 l 24 0', INK, 6, None, 0.3)], 0, 0)
pg.draw(body, tp - 0.1, 0.9)
tu = cue('platypus', 0, 'uv')
popin(pg, 'M640 90 L 820 90 L 800 140 L 660 140 Z', INK, 5, PURPLE, tu)                           # UV lamp
popin(pg, 'M690 150 L 620 220 M730 150 L 700 230 M770 150 L 780 230', PURPLE, 5, None, tu + 0.08)
pg.text('UV', 730, 124, 34, WHITE, at=tu + 0.05, rot=0, pop=False)
tg = cue('platypus', 0, 'glows')
popin(pg, ell(380, 300, 168, 98), GLOW, 7, None, tg)                                            # glow halo
for k, (x, y) in enumerate(((210, 210), (560, 200), (300, 410), (600, 380))):
    popin(pg, 'M%d %d l 0 -22 M%d %d l -11 -11 l 22 0' % (x, y, x, y - 11), GLOW, 5, None, tg + 0.08 * k)
ts = cue('platypus', 1, 'spurs')
popin(pg, 'M410 380 l 8 22 l 8 -22 Z', INK, 3, RED, ts)                                         # poison spur
pg.text('show-off', 820, 330, 42, GREEN, at=cue('platypus', 1, 'off'), rot=-6)

# ---------------------------------------------------------------- page 3: Sudan has more pyramids than Egypt
pg, S = fact_page(3, 'pyramids', 'FACT #3', 'SUDAN HAS MORE PYRAMIDS', 'THAN EGYPT', cue('pyramids', 0, 'sudan'), cue('pyramids', 0, 'egypt'))
pg.draw(G([('M30 400 L 900 400', SAND2, 6, None, 1)]), S + 0.05, 0.4)
tsu = cue('pyramids', 0, 'sudan')
pg.text('SUDAN', 230, 140, 44, GREEN, at=tsu, rot=-3)
for k, (x, h) in enumerate(((60, 120), (120, 150), (180, 110), (240, 160), (300, 130), (360, 100), (100, 80), (280, 90))):
    popin(pg, 'M%d 400 L %d %d L %d 400 Z' % (x - 26, x, 400 - h, x + 26), INK, 4, SAND, tsu + 0.25 + 0.06 * k)
te = cue('pyramids', 0, 'egypt')
pg.text('EGYPT', 680, 140, 44, BLUE, at=te, rot=3)
popin(pg, 'M560 400 L 640 300 L 720 400 Z', INK, 5, SAND, te + 0.2)
popin(pg, 'M680 400 L 760 280 L 840 400 Z', INK, 5, SAND, te + 0.3)
tpub = cue('pyramids', 1, 'publicist')
popin(pg, 'M730 330 L 790 330 L 790 346 L 730 346 Z M750 330 l 0 -8 l 20 0 l 0 8', INK, 4, INK, tpub)   # sunglasses on pyramid
popin(pg, 'M846 200 L 900 176 L 900 252 L 846 228 Z M826 204 L 846 204 L 846 224 L 826 224 Z', INK, 5, RED, tpub + 0.1)  # megaphone
pg.text('PR TEAM', 820, 300, 32, RED, at=tpub + 0.2, rot=-5, pop=False)

# ---------------------------------------------------------------- page 4: cashew hangs off the cashew apple
pg, S = fact_page(4, 'cashew', 'FACT #4', 'A CASHEW GROWS HANGING', 'OFF THE BOTTOM OF A FRUIT', cue('cashew', 0, 'cashew'), cue('cashew', 0, 'fruit'))
tf = cue('cashew', 0, 'fruit')
fruit = G([('M300 100 L 300 140', BROWN, 8, None, 0.2),
           ('M320 118 C 360 90, 400 100, 410 116 C 380 130, 350 130, 320 118 Z', INK, 4, GREEN, 0.3),
           ('M230 160 C 250 132, 350 132, 370 160 C 390 220, 360 290, 330 300 C 310 306, 290 306, 270 300 C 240 290, 210 220, 230 160 Z', INK, 6, CAPPLE, 1)], 0, 0)
pg.draw(fruit, cue('cashew', 0, 'cashew') - 0.1, 0.8)
td = cue('cashew', 0, 'dangling')
popin(pg, 'M280 300 C 250 320, 250 380, 290 390 C 320 396, 340 370, 320 350 C 305 336, 300 320, 310 302 Z', INK, 5, NUT, td)   # the nut
pg.text('the nut', 470, 330, 38, BROWN, at=td + 0.15, rot=4, pop=False)
popin(pg, 'M418 330 L 340 350', BROWN, 4, None, td + 0.2)
pg.text('wtf', 470, 170, 46, RED, at=cue('cashew', 0, 'bottom'), rot=-8)
tc = cue('cashew', 1, 'like')
popin(pg, 'M620 260 L 880 260 L 880 340 L 620 340 Z', INK, 5, COUCH, tc)                       # couch
popin(pg, 'M600 240 L 640 240 L 640 340 L 600 340 Z M860 240 L 900 240 L 900 340 L 860 340 Z', INK, 5, COUCH, tc + 0.05)
popin(pg, 'M640 340 l 0 20 M860 340 l 0 20', INK, 6, None, tc + 0.05)
popin(pg, ell(750, 246, 110, 26), INK, 5, AMBER, cue('cashew', 1, 'dumb'))                                      # slob lying on couch
popin(pg, ell(650, 222, 28), INK, 5, SKIN, cue('cashew', 1, 'dumb') + 0.05)                                             # head
popin(pg, 'M856 240 L 900 290 L 900 380 M846 252 L 884 300 L 884 386', INK, 7, None, cue('cashew', 1, 'ass'))    # legs dangling off the arm
pg.text('(you)', 680, 160, 32, PURPLE, at=cue('cashew', 1, 'ass') + 0.1, rot=-4, pop=False)

# ---------------------------------------------------------------- page 5: outro
pg = Page(5); S = SEC['outro']['start']
pg.text('HOMEWORK:', PW/2, 150, 96, BLUE, at=cue('outro', 0, 'class'), rot=-2)
s1, _ = fit('WHY COULDN\'T THEY', 840, 150)
pg.text('WHY COULDN\'T THEY', PW/2, 310, s1, RED, at=cue('outro', 1, 'why'), rot=-1.5)
s2, _ = fit('STOP DANCING?', 820, 150)
pg.text('STOP DANCING?', PW/2, 458, s2, RED, at=cue('outro', 1, 'dancing'), rot=1)
u = pg.path(squiggle(200, 750, 492, 9, 10), RED, 9)
tc = cue('outro', 1, 'comment')
op('set', '#'+u, tc, {'opacity': 1}); op('to', '#'+u, tc, {'strokeDashoffset': 0, 'duration': 0.3, 'ease': 'none'})
pg.text('answer in the comments', PW/2, 596, 52, GREEN, at=tc + 0.1, rot=-1)
greg.append((cue('outro', 1, 'dancing'), 'tap', (PX + 270, PY + 478)))
pages.append((pg, 'outro'))
