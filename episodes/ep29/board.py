# Episode 29 boards. Runs inside engine/build.py (exec), so it uses the engine's helpers.

def popin(pg, d, color, w, fill, t, tr=''):
    i = pg.path(d, color, w, fill, tr)
    op('set', '#'+i, t, {'opacity': 1, 'strokeDashoffset': 0, 'fillOpacity': 1})
    op('fromTo', '#'+i, t, {'scale': 1, 'duration': 0.28, 'ease': 'back.out(3)'}, {'scale': 0.2, 'transformOrigin': '50% 50%'})
    return i


GOLD = '#ffc928'
FRBLUE = '#4dabf7'
STEEL = '#ced4da'
PAPER = '#fff9db'
HORSE = '#c68642'
MANE = '#5c3d1e'
SICK = '#8ce99a'
BUCKET = '#868e96'
STARC = '#bac8ff'
GLOW = '#e5dbff'
SUGAR = '#ffffff'
ROCK = '#adb5bd'
SNOW = '#f8f9fa'
MUG = '#ff8787'
COFFEE = '#8a5a2b'
PARK = '#8ce99a'
TREE = '#2f9e44'
DOME = '#ffe066'
BUN = '#f4a261'
DOG = '#e8590c'
CART = '#ffd8a8'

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
pg.text('(100% true. 0% useful.)', PW/2, 602, 50, GREEN, at=cue('intro', 0, 'sixteen'), rot=-1)
greg.append((cue('intro', 0, 'war'), 'tap', (PX + 300, PY + 500)))
pages.append((pg, 'intro'))

# ---------------------------------------------------------------- page 1: Hundred Years' War = 116 years
pg, S = fact_page(1, 'war', 'FACT #1', "THE HUNDRED YEARS' WAR", 'LASTED 116 YEARS', cue('war', 0, 'fought'), cue('war', 1, 'hundred'))
pg.draw(G([('M90 390 L 90 110', INK, 7, None, 0.4),                                                # English flag
           ('M90 110 L 250 110 L 250 220 L 90 220 Z', INK, 6, WHITE, 0.6),
           ('M170 110 L 170 220 M90 165 L 250 165', RED, 14, None, 0.4),
           ('M520 390 L 520 110', INK, 7, None, 0.4),                                              # French flag
           ('M520 110 L 680 110 L 680 220 L 520 220 Z', INK, 6, FRBLUE, 0.6),
           ('M590 150 C 580 130, 610 130, 600 150 C 615 140, 620 170, 600 168 L 600 190 L 590 190 L 590 168 C 570 170, 575 140, 590 150 Z', INK, 3, GOLD, 0.4),
           ('M300 380 L 460 240 M300 240 L 460 380', INK, 8, None, 0.5),                           # crossed swords
           ('M300 380 L 460 240', STEEL, 4, None, 0.2), ('M300 240 L 460 380', STEEL, 4, None, 0.2),
           ('M330 330 l 30 30 M430 330 l -30 30', INK, 8, None, 0.2)], 0, 0), S + 0.1, 1.0)
tf = cue('war', 0, 'fourteen')
pg.text('1337', 170, 300, 44, BLUE, at=cue('war', 0, 'thirteen'), rot=-4, pop=True)
pg.text('1453', 600, 300, 44, BLUE, at=tf, rot=4, pop=True)
tc = cue('war', 1, 'sixteen')
popin(pg, 'M720 130 L 900 130 L 900 330 L 720 330 Z', INK, 6, PAPER, tc)                         # calendar page
popin(pg, 'M720 130 L 900 130 L 900 170 L 720 170 Z', INK, 5, RED, tc + 0.02)
popin(pg, 'M760 120 l 0 24 M860 120 l 0 24', INK, 7, None, tc + 0.02)
pg.text('100', 810, 250, 64, INK, at=tc + 0.04, rot=-2, pop=False)
popin(pg, 'M752 190 L 868 270 M868 190 L 752 270', RED, 7, None, tc + 0.3)                        # crossed out
pg.text('116', 830, 390, 56, RED, at=tc + 0.35, rot=-6, pop=True)
pg.text('math?', 385, 190, 38, GREEN, at=cue('war', 1, 'count'), rot=6, pop=True)

# ---------------------------------------------------------------- page 2: horses can't vomit
pg, S = fact_page(2, 'horse', 'FACT #2', "HORSES CAN'T THROW UP", 'STOMACH VALVE TOO STRONG', cue('horse', 0, 'horses'), cue('horse', 1, 'valve'))
pg.draw(G([('M170 390 C 150 320, 160 250, 200 200 L 250 140 C 300 100, 380 110, 420 150 C 450 180, 470 230, 460 260 C 450 290, 400 300, 370 280 C 330 260, 300 270, 290 300 L 290 390 Z', INK, 7, HORSE, 1),  # head + neck
           ('M250 140 L 240 80 L 280 120 Z', INK, 5, HORSE, 0.3),                                  # ear
           ('M200 200 C 170 220, 150 280, 160 340 C 180 300, 200 260, 230 230', INK, 5, MANE, 0.4), # mane
           ('M320 170 l 0 4', INK, 12, None, 0.1),                                                 # eye
           (ell(440, 240, 7, 10), INK, 4, MANE, 0.1),                                              # nostril
           ('M400 280 C 420 290, 440 285, 455 270', INK, 4, None, 0.2)], 0, 0), S + 0.1, 1.0)
tt = cue('horse', 0, 'throw')
popin(pg, 'M240 180 C 280 220, 360 220, 400 200 C 420 240, 400 270, 370 275 C 330 262, 260 260, 230 230 Z', SICK, 2, SICK, tt)  # turns green
popin(pg, ell(320, 172, 18, 8), INK, 3, None, tt + 0.03)
tv = cue('horse', 1, 'valve')
popin(pg, 'M640 200 L 800 200 L 800 330 L 640 330 Z', INK, 6, GOLD, tv)                          # padlock
popin(pg, 'M670 200 L 670 150 C 670 100, 770 100, 770 150 L 770 200', INK, 9, None, tv + 0.02)
popin(pg, ell(720, 255, 14), INK, 4, INK, tv + 0.04)
popin(pg, 'M720 268 L 720 300', INK, 8, None, tv + 0.04)
pg.text('NO EXIT', 720, 380, 40, RED, at=tv + 0.08, rot=-3, pop=False)
pg.text('ugh.', 520, 140, 44, GREEN, at=cue('horse', 1, 'stuck'), rot=-8, pop=True)

# ---------------------------------------------------------------- page 3: neutron star sugar cube
pg, S = fact_page(3, 'star', 'FACT #3', 'SUGAR CUBE OF NEUTRON STAR', 'WEIGHS ~1 BILLION TONS', cue('star', 0, 'sugar'), cue('star', 0, 'billion'))
pg.draw(G([(ell(170, 220, 110), GLOW, 14, None, 0.3),
           (ell(170, 220, 86), INK, 7, STARC, 1),                                                  # the star
           ('M170 110 l 0 -26 M280 220 l 26 0 M60 220 l -26 0 M250 140 l 18 -18 M90 140 l -18 -18 M250 300 l 18 18 M90 300 l -18 18', AMBER, 6, None, 0.4),
           ('M140 200 l 0 4 M200 200 l 0 4', INK, 10, None, 0.1),
           ('M140 248 C 160 236, 180 236, 200 248', INK, 4, None, 0.1)], 0, 0), S + 0.1, 0.9)
ts = cue('star', 0, 'cube')
popin(pg, 'M330 300 L 390 300 L 390 360 L 330 360 Z M330 300 L 350 282 L 410 282 L 390 300 M390 360 L 410 342 L 410 282', INK, 5, SUGAR, ts)  # sugar cube
popin(pg, 'M300 230 l 24 50', INK, 4, None, ts + 0.02)
tb = cue('star', 0, 'billion')
popin(pg, 'M450 390 L 640 390 L 640 360 L 450 360 Z', INK, 5, STEEL, tb)                          # crushed scale
popin(pg, 'M470 360 L 500 330 L 520 356 L 550 320 L 580 358 L 620 330', INK, 5, None, tb + 0.03)
pg.text('CRACK', 545, 290, 40, RED, at=tb + 0.06, rot=-8, pop=True)
tm = cue('star', 1, 'mountain')
popin(pg, 'M660 390 L 780 150 L 900 390 Z', INK, 6, ROCK, tm)                                    # mountain
popin(pg, 'M740 230 L 780 150 L 820 230 L 800 216 L 780 232 L 760 216 Z', INK, 4, SNOW, tm + 0.03)
pg.text('=', 648, 330, 60, INK, at=tm + 0.05, rot=0, pop=False)
tco = cue('star', 1, 'put')
popin(pg, 'M450 120 L 450 200 C 450 230, 560 230, 560 200 L 560 120 Z', INK, 5, MUG, tco)        # coffee mug
popin(pg, ell(505, 120, 55, 12), INK, 4, COFFEE, tco + 0.02)
popin(pg, 'M560 140 C 600 140, 600 190, 560 190', INK, 6, None, tco + 0.02)
pg.text('NOPE', 650, 120, 34, BLUE, at=tco + 0.06, rot=3, pop=False)

# ---------------------------------------------------------------- page 4: Vatican City smaller than Central Park
pg, S = fact_page(4, 'vat', 'FACT #4', 'VATICAN CITY IS SMALLER', "THAN NYC'S CENTRAL PARK", cue('vat', 0, 'vatican'), cue('vat', 0, 'central'))
trees = ''.join(ell(x, y, 22) for x, y in [(430, 150), (520, 190), (610, 140), (700, 200), (790, 150), (470, 300), (580, 330), (690, 300), (800, 320)])
pg.draw(G([('M360 100 L 880 100 L 880 390 L 360 390 Z', INK, 7, PARK, 1),                       # the park
           (trees, INK, 4, TREE, 0.8),
           ('M380 250 C 480 220, 620 280, 860 240', '#d9a066', 10, None, 0.4)], 0, 0), S + 0.1, 1.0)
tv = cue('vat', 0, 'smaller')
popin(pg, 'M120 330 L 220 330 L 220 290 L 120 290 Z', INK, 5, WHITE, tv)                          # tiny Vatican
popin(pg, 'M132 290 C 132 240, 208 240, 208 290 Z', INK, 5, DOME, tv + 0.02)
popin(pg, 'M170 250 L 170 226 M162 234 L 178 234', INK, 4, None, tv + 0.03)
popin(pg, 'M240 330 L 240 270 L 274 282 L 240 294', INK, 4, GOLD, tv + 0.04)                    # little flag
pg.text('help', 250, 240, 30, BLUE, at=tv + 0.08, rot=-6, pop=False)
th = cue('vat', 1, 'hot')
popin(pg, 'M60 390 L 60 300 L 290 300 L 290 390 Z', INK, 6, CART, th)                             # hot dog cart hides it
popin(pg, 'M50 300 L 175 240 L 300 300 Z', INK, 5, RED, th + 0.02)
popin(pg, ell(100, 392, 18), INK, 5, STEEL, th + 0.03)
popin(pg, ell(250, 392, 18), INK, 5, STEEL, th + 0.03)
popin(pg, 'M110 350 C 110 330, 240 330, 240 350 C 240 370, 110 370, 110 350 Z', INK, 4, BUN, th + 0.05)
popin(pg, 'M118 348 L 232 348', DOG, 9, None, th + 0.06)
pg.text('where?', 175, 150, 40, RED, at=cue('vat', 1, 'lose'), rot=-5, pop=True)

# ---------------------------------------------------------------- page 5: outro
pg = Page(5); S = SEC['outro']['start']
pg.text('HOMEWORK:', PW/2, 150, 96, BLUE, at=cue('outro', 0, 'class'), rot=-2)
s1, _ = fit('HOW LONG WAS THE', 840, 150)
pg.text('HOW LONG WAS THE', PW/2, 310, s1, RED, at=cue('outro', 1, 'how'), rot=-1.5)
s2, _ = fit("100 YEARS' WAR?", 820, 150)
pg.text("100 YEARS' WAR?", PW/2, 458, s2, RED, at=cue('outro', 1, 'hundred'), rot=1)
u = pg.path(squiggle(200, 750, 492, 9, 10), RED, 9)
tco = cue('outro', 1, 'comment')
op('set', '#'+u, tco, {'opacity': 1}); op('to', '#'+u, tco, {'strokeDashoffset': 0, 'duration': 0.3, 'ease': 'none'})
pg.text('answer in the comments', PW/2, 596, 52, GREEN, at=tco + 0.1, rot=-1)
greg.append((cue('outro', 1, 'war'), 'tap', (PX + 270, PY + 478)))
pages.append((pg, 'outro'))
