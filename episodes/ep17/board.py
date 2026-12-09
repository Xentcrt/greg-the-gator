# Episode 17 boards. Runs inside engine/build.py (exec), so it uses the engine's helpers:
# Page, fact_page, G, GX, ell, squiggle, cue, op, sfx, greg, pages, SEC, fit and the colour constants.
import math

def popin(pg, d, color, w, fill, t, tr=''):
    i = pg.path(d, color, w, fill, tr)
    op('set', '#'+i, t, {'opacity': 1, 'strokeDashoffset': 0, 'fillOpacity': 1})
    op('fromTo', '#'+i, t, {'scale': 1, 'duration': 0.28, 'ease': 'back.out(3)'}, {'scale': 0.2, 'transformOrigin': '50% 50%'})
    return i


SKIN = '#f2c9a0'
COMB = '#e23b2e'
BEAK = '#f2b51c'
FEATHER = '#fbfbf6'
SUN = '#ffc43a'
BOLT = '#ffe14a'
SHELL = '#d9a85b'
POD = '#6cc26a'
SPIT = '#cfe9f2'
SICK = '#b9e07a'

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
pg.text('(100% true. 0% useful.)', PW/2, 602, 50, GREEN, at=cue('intro', 0, 'chicken'), rot=-1)
greg.append((cue('intro', 0, 'head'), 'tap', (PX + 300, PY + 500)))
pages.append((pg, 'intro'))


# ---------------------------------------------------------------- page 1: Mike the headless chicken
pg, S = fact_page(1, 'mike', 'FACT #1', 'A CHICKEN LIVED 18 MONTHS', 'WITH NO HEAD (1945)', cue('mike', 0, 'chicken'), cue('mike', 0, 'head'))
tc = cue('mike', 0, 'chicken')
chicken = G([
    ('M250 250 C 190 220, 180 180, 200 150 C 220 190, 240 200, 270 215 Z', INK, 5, FEATHER, 0.3),             # tail
    ('M230 200 C 200 170, 210 140, 230 130 C 240 170, 255 185, 280 200 Z', INK, 5, FEATHER, 0.2),
    (ell(370, 280, 130, 88), INK, 6, FEATHER, 1),                                                           # body
    ('M430 215 C 440 180, 450 160, 456 140 L 490 146 C 486 170, 480 200, 476 230 Z', INK, 6, FEATHER, 0.4),  # neck
    ('M330 270 C 360 300, 410 300, 430 270', INK, 5, None, 0.3),                                             # wing
    ('M340 366 L 334 400 M334 400 l -22 6 M334 400 l 8 8 M334 400 l 22 2', BEAK, 7, None, 0.3),               # legs
    ('M400 364 L 410 400 M410 400 l -20 6 M410 400 l 10 8 M410 400 l 22 0', BEAK, 7, None, 0.3),
], 0, 0)
pg.draw(chicken, tc - 0.1, 0.9)
tl = cue('mike', 0, 'lost')
popin(pg, ell(473, 142, 20, 8), INK, 4, COMB, tl)                                                        # stump
popin(pg, ell(500, 80, 40, 36), '#9a9aa6', 4, None, tl + 0.1)                                              # dotted "missing head"
pg.text('head: N/A', 640, 90, 40, RED, at=tl + 0.25, rot=-5, pop=False)
popin(pg, 'M560 92 L 540 86', RED, 4, None, tl + 0.3)
pg.text('MIKE', 350, 248, 40, BLUE, at=cue('mike', 0, 'mike'), rot=-3, pop=False)
te = cue('mike', 0, 'eighteen')
popin(pg, 'M700 180 L 860 180 L 860 320 L 700 320 Z', INK, 5, WHITE, te)                                  # calendar
popin(pg, 'M700 180 L 860 180 L 860 214 L 700 214 Z', INK, 5, RED, te + 0.03)
pg.text('18 MO', 780, 280, 46, INK, at=te + 0.1, rot=0, pop=False)
ts = cue('mike', 1, 'strutting')
for k, (x, y) in enumerate(((200, 330), (200, 370), (190, 400))):
    popin(pg, 'M%d %d l -40 0' % (x, y), INK, 4, None, ts + 0.08 * k)                                     # motion lines
pg.text('strut strut', 690, 380, 36, GREEN, at=ts + 0.1, rot=-4, pop=False)

# ---------------------------------------------------------------- page 2: lightning ~5x hotter than the sun's surface
pg, S = fact_page(2, 'lightning', 'FACT #2', "LIGHTNING IS ABOUT 5X HOTTER", "THAN THE SUN'S SURFACE", cue('lightning', 0, 'lightning'), cue('lightning', 0, 'surface'))
tsun = cue('lightning', 0, 'sun')
sun = G([(ell(230, 250, 95), INK, 6, SUN, 1)] +
        [('M%d %d L %d %d' % (230 + 110 * math.cos(a), 250 + 110 * math.sin(a), 230 + 140 * math.cos(a), 250 + 140 * math.sin(a)), AMBER, 7, None, 0.1)
         for a in [k * math.pi / 4 for k in range(8)]] +
        [('M200 230 l 0 2 M260 230 l 0 2', INK, 10, None, 0.1)], 0, 0)
pg.draw(sun, cue('lightning', 0, 'hotter') - 0.15, 0.8)
pg.text('11,000°F', 230, 415, 36, AMBER, at=tsun, rot=-3, pop=False)
tli = cue('lightning', 0, 'lightning')
popin(pg, 'M640 80 L 560 240 L 630 240 L 560 400 L 760 200 L 680 200 L 740 80 Z', INK, 6, BOLT, tli)    # bolt
pg.text('50,000°F', 790, 340, 40, RED, at=cue('lightning', 0, 'five'), rot=5)
to = cue('lightning', 1, 'outdone')
popin(pg, 'M200 290 q 30 -22 60 0', INK, 5, None, to)                                                     # sun frowns
popin(pg, 'M330 180 C 320 200, 320 214, 332 216 C 344 214, 344 200, 330 180 Z', INK, 3, '#7fc8ff', to + 0.1)  # sweat drop
pg.text('L', 470, 140, 60, RED, at=cue('lightning', 1, 'spark'), rot=-10)

# ---------------------------------------------------------------- page 3: peanuts are legumes
pg, S = fact_page(3, 'peanuts', 'FACT #3', "PEANUTS AREN'T NUTS", "THEY'RE LEGUMES", cue('peanuts', 0, 'peanuts'), cue('peanuts', 0, 'legumes'))
tp = cue('peanuts', 0, 'peanuts')
peanut = G([('M180 200 C 180 140, 280 140, 280 200 C 280 230, 262 240, 262 260 C 262 280, 290 290, 290 330 C 290 400, 170 400, 170 330 C 170 290, 198 280, 198 260 C 198 240, 180 230, 180 200 Z', INK, 6, SHELL, 1),
            ('M205 190 l 6 4 M246 178 l 6 4 M200 330 l 6 4 M250 350 l 6 4', BROWN, 4, None, 0.2)], 0, 0)
pg.draw(peanut, tp - 0.1, 0.8)
tn = cue('peanuts', 0, 'nuts')
popin(pg, 'M310 120 L 380 190 M380 120 L 310 190', RED, 9, None, tn)
pg.text('nut?', 345, 230, 38, RED, at=tn + 0.05, rot=6, pop=False)
tb = cue('peanuts', 0, 'beans')
popin(pg, 'M450 300 C 470 230, 560 200, 660 220 C 600 250, 540 290, 480 320 Z', INK, 5, POD, tb)        # pea pod
popin(pg, ell(520, 278, 14) + ' ' + ell(560, 260, 14) + ' ' + ell(600, 242, 14), INK, 3, '#3f9c3d', tb + 0.1)
pg.text('cousin', 560, 350, 36, GREEN, at=tb + 0.15, rot=-4, pop=False)
td = cue('peanuts', 1, 'peanut')
popin(pg, 'M198 214 L 222 214 M238 214 L 262 214 M222 214 Q 230 206 238 214', INK, 5, None, td)          # disguise glasses
popin(pg, ell(210, 216, 12) + ' ' + ell(250, 216, 12), INK, 5, WHITE, td + 0.03)
popin(pg, 'M206 244 C 216 234, 228 244, 230 240 C 232 244, 244 234, 254 244 C 240 252, 220 252, 206 244 Z', INK, 3, INK, td + 0.06)  # fake mustache
tbu = cue('peanuts', 1, 'bean')
popin(pg, 'M720 170 L 860 170 L 870 390 L 710 390 Z', INK, 6, '#c98a3e', tbu)                            # jar
popin(pg, 'M710 140 L 870 140 L 870 172 L 710 172 Z', INK, 6, RED, tbu + 0.03)
popin(pg, 'M725 240 L 855 240 L 855 320 L 725 320 Z', INK, 4, WHITE, tbu + 0.06)
pg.text('BEAN', 790, 272, 34, INK, at=tbu + 0.1, rot=0, pop=False)
pg.text('BUTTER', 790, 306, 26, INK, at=tbu + 0.1, rot=0, pop=False)

# ---------------------------------------------------------------- page 4: up to 1.5 L of saliva a day
pg, S = fact_page(4, 'spit', 'FACT #4', 'YOU MAKE UP TO 1.5 LITERS', 'OF SPIT EVERY DAY', cue('spit', 0, 'make'), cue('spit', 0, 'spit'))
tm = cue('spit', 0, 'liter')
bottle = G([('M360 90 L 400 90 L 400 130 C 440 150, 450 180, 450 210 L 450 390 C 450 400, 440 404, 430 404 L 330 404 C 320 404, 310 400, 310 390 L 310 210 C 310 180, 320 150, 360 130 Z', INK, 6, SPIT, 1),
            ('M352 70 L 408 70 L 408 92 L 352 92 Z', INK, 5, BLUE, 0.3)], 0, 0)
pg.draw(bottle, tm - 0.1, 0.8)
popin(pg, 'M318 250 L 442 250 L 442 320 L 318 320 Z', INK, 4, WHITE, tm + 0.4)
pg.text('SPIT', 380, 286, 34, BLUE, at=tm + 0.45, rot=0, pop=False)
pg.text('1.5 L', 380, 314, 22, INK, at=tm + 0.45, rot=0, pop=False)
for k, (x, y) in enumerate(((340, 360), (410, 220), (360, 200), (420, 370))):
    popin(pg, ell(x, y, 7), INK, 3, WHITE, tm + 0.5 + 0.06 * k)                                          # bubbles
pg.text('fresh!', 180, 160, 44, GREEN, at=cue('spit', 0, 'every'), rot=-8)
tn = cue('spit', 1, 'nasty')
popin(pg, ell(700, 250, 90), INK, 6, SICK, tn)                                                            # grossed-out face
popin(pg, 'M664 230 l 20 -10 M664 214 l 20 10 M716 230 l 20 -10 M716 214 l 20 10', INK, 5, None, tn + 0.05)
popin(pg, 'M650 290 q 12 -14 25 0 q 12 14 25 0 q 12 -14 25 0 q 12 14 25 0', INK, 5, None, tn + 0.08)
pg.text('BLEGH', 820, 130, 44, RED, at=tn + 0.12, rot=8)

# ---------------------------------------------------------------- page 5: outro
pg = Page(5); S = SEC['outro']['start']
pg.text('HOMEWORK:', PW/2, 150, 96, BLUE, at=cue('outro', 0, 'class'), rot=-2)
s1, _ = fit('HOW DID IT LIVE', 840, 150)
pg.text('HOW DID IT LIVE', PW/2, 310, s1, RED, at=cue('outro', 1, 'how'), rot=-1.5)
s2, _ = fit('WITH NO HEAD?', 820, 150)
pg.text('WITH NO HEAD?', PW/2, 458, s2, RED, at=cue('outro', 1, 'head'), rot=1)
u = pg.path(squiggle(200, 750, 492, 9, 10), RED, 9)
tc = cue('outro', 1, 'comment')
op('set', '#'+u, tc, {'opacity': 1}); op('to', '#'+u, tc, {'strokeDashoffset': 0, 'duration': 0.3, 'ease': 'none'})
pg.text('answer in the comments', PW/2, 596, 52, GREEN, at=tc + 0.1, rot=-1)
greg.append((cue('outro', 1, 'head'), 'tap', (PX + 270, PY + 478)))
pages.append((pg, 'outro'))
