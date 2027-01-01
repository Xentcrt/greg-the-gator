# Episode 31 boards. Runs inside engine/build.py (exec), so it uses the engine's helpers.

def popin(pg, d, color, w, fill, t, tr=''):
    i = pg.path(d, color, w, fill, tr)
    op('set', '#'+i, t, {'opacity': 1, 'strokeDashoffset': 0, 'fillOpacity': 1})
    op('fromTo', '#'+i, t, {'scale': 1, 'duration': 0.28, 'ease': 'back.out(3)'}, {'scale': 0.2, 'transformOrigin': '50% 50%'})
    return i


SAND = '#f5c66b'
DSAND = '#d9a441'
SUN = '#ffd43b'
FUR = '#8d5a3b'
DFUR = '#6b4226'
TUSK = '#fff4e0'
SEA = '#74c0fc'
ISLE = '#8ce99a'
SHELL = '#e8a15c'
SLUG = '#c0eb75'
TONGUE = '#ff8fab'
CHEESE = '#ffd43b'
FIG = '#845ef7'
FIGIN = '#ff8787'
WASPY = '#fcc419'
WING = '#e7f5ff'
STONE = '#adb5bd'
SKIN = '#ffd8a8'
DIAPER = '#ffffff'
JELLY = '#99e9f2'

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
pg.text('(100% true. 0% useful.)', PW/2, 602, 50, GREEN, at=cue('intro', 0, 'sit'), rot=-1)
greg.append((cue('intro', 0, 'pyramids'), 'tap', (PX + 300, PY + 500)))
pages.append((pg, 'intro'))

# ---------------------------------------------------------------- page 1: mammoths alive when the Great Pyramid was built
pg, S = fact_page(1, 'mam', 'FACT #1', 'THE GREAT PYRAMID WENT UP', 'WHILE MAMMOTHS LIVED', cue('mam', 0, 'great'), cue('mam', 0, 'mammoths'))
pg.draw(G([(ell(110, 130, 34), INK, 5, SUN, 0.3),                                                 # sun
           ('M60 390 L 400 390', INK, 6, None, 0.2),                                               # desert
           ('M90 390 L 230 150 L 370 390 Z', INK, 7, SAND, 1),                                     # pyramid
           ('M230 150 L 260 390 L 370 390 Z', INK, 4, DSAND, 0.4),
           ('M140 320 L 320 320 M165 270 L 295 270 M195 215 L 265 215', INK, 3, None, 0.3)], 0, 0), S + 0.1, 1.0)
tm = cue('mam', 0, 'mammoths')
pg.draw(G([('M480 390 C 520 330, 860 330, 900 390 Z', INK, 6, SEA, 0.4),                          # island in the sea
           ('M540 380 C 580 350, 800 350, 840 380 Z', INK, 5, ISLE, 0.3)], 0, 0), tm - 0.5, 0.5)
popin(pg, ell(700, 280, 120, 70), INK, 7, FUR, tm)                                                 # mammoth body
popin(pg, ell(590, 225, 60, 55), INK, 6, FUR, tm + 0.03)                                           # head
popin(pg, 'M560 250 C 530 300, 520 340, 545 360', DFUR, 16, None, tm + 0.05)                       # trunk
popin(pg, 'M565 262 C 540 300, 560 320, 590 305', INK, 8, TUSK, tm + 0.05)                         # tusk
popin(pg, 'M640 340 l 0 40 M690 345 l 0 35 M740 345 l 0 35 M790 340 l 0 40', INK, 16, None, tm + 0.06)  # legs
popin(pg, 'M640 210 C 660 180, 700 190, 720 210 M670 205 l 6 -20 M700 208 l 10 -18', DFUR, 5, None, tm + 0.07)  # hair tufts
popin(pg, 'M580 212 l 0 4', INK, 10, None, tm + 0.08)                                              # eye
tv = cue('mam', 1, 'vibing')
pg.text('sup', 470, 150, 44, BLUE, at=tv, rot=-8, pop=True)
popin(pg, 'M830 200 l 30 -20 M840 230 l 40 0', GREEN, 5, None, tv + 0.05)                          # vibe lines
pg.text('stack rocks', 230, 100, 36, RED, at=cue('mam', 1, 'rocks'), rot=4, pop=True)
pg.text('~4,000 yrs ago', 720, 110, 34, GREEN, at=cue('mam', 1, 'goddamn'), rot=-3, pop=True)

# ---------------------------------------------------------------- page 2: snails have thousands of teeth
pg, S = fact_page(2, 'snail', 'FACT #2', 'SNAILS CAN HAVE', 'THOUSANDS OF TEETH', cue('snail', 0, 'snail'), cue('snail', 0, 'teeth'))
pg.draw(G([('M120 390 C 120 340, 160 330, 220 330 L 520 330 C 560 330, 580 360, 560 390 Z', INK, 7, SLUG, 1),  # foot
           (ell(330, 230, 120, 110), INK, 7, SHELL, 1),                                              # shell
           ('M330 230 C 330 200, 380 200, 380 235 C 380 280, 300 285, 285 235 C 270 170, 390 150, 415 220', INK, 5, None, 0.5),
           ('M520 330 C 525 280, 530 240, 540 200 M555 335 C 570 290, 585 250, 600 215', INK, 6, None, 0.3),  # eye stalks
           (ell(540, 196, 12), INK, 4, WHITE, 0.2), (ell(602, 212, 12), INK, 4, WHITE, 0.2)], 0, 0), S + 0.1, 1.1)
tt = cue('snail', 1, 'tongue')
popin(pg, 'M565 370 C 620 365, 680 360, 720 372 C 700 392, 620 392, 565 385 Z', INK, 5, TONGUE, tt)  # tongue
popin(pg, 'M585 372 l 8 -10 l 8 10 l 8 -10 l 8 10 l 8 -10 l 8 10 l 8 -10 l 8 10 l 8 -10 l 8 10 l 8 -10 l 8 10 l 8 -10 l 8 10 l 8 -10 l 8 10', INK, 3, WHITE, tt + 0.05)
pg.text('up to ~15,000', 700, 110, 40, GREEN, at=cue('snail', 1, 'all'), rot=-4, pop=True)
tc = cue('snail', 1, 'cheese')
popin(pg, 'M760 380 L 900 380 L 900 280 L 760 330 Z', INK, 6, CHEESE, tc)                          # cheese wedge
popin(pg, ell(800, 355, 10) + ' ' + ell(860, 330, 12) + ' ' + ell(875, 365, 7), INK, 3, AMBER, tc + 0.03)
pg.text('grrr', 640, 300, 38, RED, at=cue('snail', 1, 'grater'), rot=-10, pop=True)
pg.text('slow', 160, 300, 30, BLUE, at=cue('snail', 1, 'slow'), rot=-6, pop=True)

# ---------------------------------------------------------------- page 3: some figs need a wasp to crawl in and die
pg, S = fact_page(3, 'fig', 'FACT #3', 'SOME FIGS NEED A WASP', 'TO CRAWL IN AND DIE', cue('fig', 0, 'figs'), cue('fig', 0, 'die'))
pg.draw(G([('M300 110 C 280 160, 130 220, 140 310 C 150 390, 450 390, 460 310 C 470 220, 320 160, 300 110 Z', INK, 7, FIG, 1),  # fig
           ('M300 110 C 300 95, 305 85, 315 78', '#2f9e44', 7, None, 0.2),
           ('M200 300 C 220 250, 380 250, 400 300 C 380 350, 220 350, 200 300 Z', INK, 4, FIGIN, 0.5),   # fig flesh
           ('M240 300 l 0 3 M270 285 l 0 3 M300 310 l 0 3 M330 290 l 0 3 M360 305 l 0 3', INK, 7, None, 0.2)], 0, 0), S + 0.1, 1.0)
tw = cue('fig', 0, 'wasp')
popin(pg, ell(420, 120, 34, 18), INK, 5, WASPY, tw)                                                 # wasp
popin(pg, 'M400 108 l 0 24 M420 104 l 0 32 M440 108 l 0 24', INK, 5, None, tw + 0.02)
popin(pg, ell(410, 92, 18, 12) + ' ' + ell(436, 92, 18, 12), INK, 3, WING, tw + 0.03)
popin(pg, 'M388 120 L 330 118', RED, 4, None, tw + 0.05)                                           # "this way" arrow
popin(pg, 'M345 108 L 330 118 L 345 128', RED, 4, None, tw + 0.05)
td = cue('fig', 0, 'die')
popin(pg, 'M640 390 L 640 230 C 640 160, 800 160, 800 230 L 800 390 Z', INK, 6, STONE, td)          # tombstone
pg.text('RIP', 720, 265, 50, INK, at=td + 0.05, rot=0, pop=True)
pg.text('wasp', 720, 330, 34, INK, at=td + 0.08, rot=0, pop=True)
popin(pg, ell(720, 145, 40, 10), AMBER, 5, None, td + 0.12)                                         # halo
pg.text('pollinated!', 760, 100, 36, GREEN, at=cue('fig', 1, 'pollinated'), rot=4, pop=True)
pg.text('yum?', 110, 140, 40, RED, at=cue('fig', 1, 'snack'), rot=-8, pop=True)

# ---------------------------------------------------------------- page 4: babies have no bony kneecaps
pg, S = fact_page(4, 'knee', 'FACT #4', "BABIES' KNEECAPS ARE", 'CARTILAGE, NOT BONE', cue('knee', 0, 'babies'), cue('knee', 1, 'cartilage'))
pg.draw(G([(ell(300, 150, 70), INK, 7, SKIN, 1),                                                  # baby head
           ('M272 140 l 0 4 M328 140 l 0 4', INK, 10, None, 0.1),
           ('M285 178 C 295 188, 305 188, 315 178', INK, 4, None, 0.1),
           ('M300 80 C 290 65, 315 60, 305 75', INK, 4, None, 0.1),                                 # curl
           (ell(300, 280, 80, 65), INK, 7, SKIN, 0.8),                                              # body
           ('M225 300 C 240 350, 360 350, 375 300 L 375 320 C 360 370, 240 370, 225 320 Z', INK, 5, DIAPER, 0.4),  # diaper
           ('M240 335 L 170 390 M360 335 L 430 390', INK, 22, None, 0.4),                           # legs
           ('M240 335 L 170 390 M360 335 L 430 390', SKIN, 14, None, 0.3)], 0, 0), S + 0.1, 1.2)
tk = cue('knee', 0, 'kneecaps')
pg.text('?', 190, 350, 52, RED, at=tk, rot=-6, pop=True)
pg.text('?', 412, 350, 52, RED, at=tk + 0.1, rot=6, pop=True)
ts = cue('knee', 1, 'squishy')
popin(pg, 'M600 380 C 560 380, 560 300, 620 280 C 650 230, 760 230, 790 280 C 850 300, 850 380, 800 380 Z', INK, 6, JELLY, ts)  # jelly knee
popin(pg, 'M650 300 l 0 4 M760 300 l 0 4', INK, 10, None, ts + 0.04)
popin(pg, 'M675 330 C 690 345, 720 345, 735 330', INK, 4, None, ts + 0.05)
pg.text('boing', 700, 190, 42, BLUE, at=ts + 0.1, rot=-6, pop=True)
pg.text('bone by ~10-12 yrs', 660, 110, 32, GREEN, at=cue('knee', 1, 'holy'), rot=3, pop=True)

# ---------------------------------------------------------------- page 5: outro
pg = Page(5); S = SEC['outro']['start']
pg.text('HOMEWORK:', PW/2, 150, 96, BLUE, at=cue('outro', 0, 'class'), rot=-2)
s1, _ = fit('WHAT WAS ALIVE WHEN', 840, 150)
pg.text('WHAT WAS ALIVE WHEN', PW/2, 310, s1, RED, at=cue('outro', 1, 'what'), rot=-1.5)
s2, _ = fit('PYRAMIDS WENT UP?', 820, 150)
pg.text('PYRAMIDS WENT UP?', PW/2, 458, s2, RED, at=cue('outro', 1, 'pyramids'), rot=1)
u = pg.path(squiggle(200, 750, 492, 9, 10), RED, 9)
tco = cue('outro', 1, 'comment')
op('set', '#'+u, tco, {'opacity': 1}); op('to', '#'+u, tco, {'strokeDashoffset': 0, 'duration': 0.3, 'ease': 'none'})
pg.text('answer in the comments', PW/2, 596, 52, GREEN, at=tco + 0.1, rot=-1)
greg.append((cue('outro', 1, 'went'), 'tap', (PX + 270, PY + 478)))
pages.append((pg, 'outro'))
