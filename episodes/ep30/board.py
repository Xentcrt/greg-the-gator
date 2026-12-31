# Episode 30 boards. Runs inside engine/build.py (exec), so it uses the engine's helpers.

def popin(pg, d, color, w, fill, t, tr=''):
    i = pg.path(d, color, w, fill, tr)
    op('set', '#'+i, t, {'opacity': 1, 'strokeDashoffset': 0, 'fillOpacity': 1})
    op('fromTo', '#'+i, t, {'scale': 1, 'duration': 0.28, 'ease': 'back.out(3)'}, {'scale': 0.2, 'transformOrigin': '50% 50%'})
    return i


PAPER = '#fff9db'
WOOD = '#c68642'
SHEET = '#a5d8ff'
SKIN = '#ffd8a8'
PINK = '#f783ac'
DPINK = '#e64980'
GREY = '#ced4da'
LEGC = '#f06595'
SHRIMP = '#ff8787'
HELM = '#f1f3f5'
VISOR = '#ffd43b'
STEAK = '#a0522d'
FAT = '#ffe8cc'
GRILL = '#495057'
FLAME = '#ff922b'
APPLE = '#fa5252'
LEAF = '#51cf66'
STEM = '#5c3d1e'
ROSE = '#e03131'
FRAME = '#e8b04a'
BOX = '#74c0fc'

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
pg.text('(100% true. 0% useful.)', PW/2, 602, 50, GREEN, at=cue('intro', 0, 'eleven'), rot=-1)
greg.append((cue('intro', 0, 'deleted'), 'tap', (PX + 300, PY + 500)))
pages.append((pg, 'intro'))

# ---------------------------------------------------------------- page 1: 1752 calendar skipped 11 days
pg, S = fact_page(1, 'cal', 'FACT #1', 'BRITAIN SKIPPED 11 DAYS', 'SEPT 2, THEN SEPT 14, 1752', cue('cal', 0, 'switched'), cue('cal', 0, 'fourteenth'))
pg.draw(G([('M80 110 L 440 110 L 440 390 L 80 390 Z', INK, 7, PAPER, 1),                         # calendar page
           ('M80 110 L 440 110 L 440 170 L 80 170 Z', INK, 6, RED, 0.5),
           ('M140 96 l 0 30 M380 96 l 0 30', INK, 8, None, 0.2),
           ('M80 260 L 440 260', INK, 3, None, 0.2)], 0, 0), S + 0.1, 0.9)
pg.text('SEPT 1752', 260, 152, 40, WHITE, at=S + 0.6, rot=0, pop=False)
pg.text('2', 140, 235, 56, BLUE, at=cue('cal', 0, 'second'), rot=-3, pop=True)
pg.text('3 ... 13', 260, 335, 50, INK, at=cue('cal', 0, 'followed'), rot=0, pop=True)
pg.text('14', 380, 235, 56, BLUE, at=cue('cal', 0, 'fourteenth'), rot=3, pop=True)
tg = cue('cal', 1, 'gone')
popin(pg, 'M150 290 L 370 370 M370 290 L 150 370', RED, 9, None, tg)                              # 3-13 crossed out
pg.draw(G([('M500 390 L 500 270 M880 390 L 880 300', INK, 8, None, 0.3),                         # bed
           ('M500 320 L 880 320 L 880 360 L 500 360 Z', INK, 6, WOOD, 0.4),
           (ell(560, 290, 40, 22), INK, 5, WHITE, 0.3),                                           # pillow
           (ell(580, 262, 32), INK, 5, SKIN, 0.3),                                                # sleepy head
           ('M566 260 l 12 0 M590 260 l 12 0', INK, 4, None, 0.1),
           ('M610 300 C 680 270, 800 280, 870 300 L 870 322 L 610 322 Z', INK, 5, SHEET, 0.4)], 0, 0), S + 0.9, 0.9)
pg.text('zzz', 650, 212, 34, BLUE, at=S + 1.8, rot=-8, pop=True)
pg.text('where my week?', 690, 105, 38, RED, at=tg + 0.2, rot=-4, pop=True)
pg.text('HAPPY NEW YEAR', 690, 158, 32, GREEN, at=cue('cal', 1, 'happy'), rot=4, pop=True)

# ---------------------------------------------------------------- page 2: flamingos pink from food
pg, S = fact_page(2, 'flam', 'FACT #2', 'FLAMINGOS ARE PINK', 'BECAUSE OF THEIR FOOD', cue('flam', 0, 'flamingos'), cue('flam', 0, 'food'))
pg.draw(G([(ell(680, 230, 110, 60), INK, 7, PINK, 1),                                            # body
           ('M780 210 L 880 240 L 790 260 Z', INK, 5, DPINK, 0.3),                                # tail
           ('M590 210 C 540 180, 600 130, 560 100 C 530 80, 490 90, 500 120', INK, 14, None, 0.5),  # neck
           ('M590 210 C 540 180, 600 130, 560 100 C 530 80, 490 90, 500 120', PINK, 8, None, 0.4),
           (ell(505, 118, 24), INK, 5, PINK, 0.2),                                                # head
           ('M484 112 L 450 130 L 466 150 Z', INK, 4, INK, 0.2),                                  # beak
           ('M510 112 l 0 3', INK, 8, None, 0.1),
           ('M670 290 L 670 390 M700 290 L 700 330 L 670 345', LEGC, 6, None, 0.4)], 0, 0), S + 0.1, 1.1)  # one leg tucked
tb = cue('flam', 1, 'babies')
popin(pg, ell(170, 330, 70, 55), INK, 6, GREY, tb)                                                 # grey fluffy chick
popin(pg, ell(150, 255, 40), INK, 5, GREY, tb + 0.03)
popin(pg, 'M118 250 L 92 262 L 118 270 Z', INK, 4, INK, tb + 0.04)
popin(pg, 'M140 245 l 0 3', INK, 8, None, tb + 0.05)
popin(pg, 'M150 385 l 0 14 M190 385 l 0 14', LEGC, 5, None, tb + 0.05)
pg.text('meh.', 250, 220, 40, BLUE, at=cue('flam', 1, 'grey'), rot=6, pop=True)
ts = cue('flam', 1, 'shrimp')
popin(pg, 'M340 150 C 360 110, 420 110, 430 150 C 420 140, 410 150, 400 160 C 390 150, 360 150, 340 150 Z', INK, 4, SHRIMP, ts)  # shrimp
popin(pg, 'M340 150 C 330 160, 320 175, 335 185', INK, 4, None, ts + 0.02)
popin(pg, 'M432 148 l 20 -20 M434 152 l 24 -8', INK, 3, None, ts + 0.02)
pg.text('nom', 400, 225, 36, RED, at=ts + 0.1, rot=-6, pop=True)
pg.text('+ shrimp = pink', 420, 392, 34, GREEN, at=cue('flam', 1, 'pink'), rot=-2, pop=True)

# ---------------------------------------------------------------- page 3: space smells like seared steak
pg, S = fact_page(3, 'space', 'FACT #3', 'SPACE SMELLS LIKE', 'SEARED STEAK', cue('space', 0, 'space'), cue('space', 0, 'seared'))
pg.draw(G([(ell(210, 240, 120), INK, 7, HELM, 1),                                               # helmet
           (ell(210, 240, 82, 70), INK, 6, VISOR, 0.6),
           ('M150 220 l 0 4 M260 220 l 0 4', INK, 10, None, 0.1),
           ('M170 275 C 195 290, 230 290, 250 275', INK, 4, None, 0.1),
           ('M120 360 L 300 360 L 300 395 L 120 395 Z', INK, 5, GREY, 0.3),
           ('M60 110 l 4 10 l 10 2 l -8 6 l 2 10 l -8 -6 l -8 6 l 2 -10 l -8 -6 l 10 -2 Z', AMBER, 3, None, 0.2),
           ('M380 100 l 3 8 l 8 2 l -6 4 l 1 8 l -6 -5 l -6 5 l 1 -8 l -6 -4 l 8 -2 Z', AMBER, 3, None, 0.2)], 0, 0), S + 0.1, 1.0)
tsm = cue('space', 0, 'smells')
popin(pg, 'M350 230 C 370 210, 350 190, 370 170 M390 250 C 410 230, 390 210, 410 190', GREEN, 6, None, tsm)  # stink lines
tst = cue('space', 0, 'steak')
popin(pg, 'M520 380 L 880 380 M540 340 L 860 340', GRILL, 8, None, tst)                           # grill
popin(pg, 'M560 340 L 540 395 M840 340 L 860 395', GRILL, 7, None, tst)
popin(pg, 'M570 300 C 560 230, 660 200, 740 220 C 830 230, 860 290, 820 320 C 760 350, 600 345, 570 300 Z', INK, 6, STEAK, tst + 0.03)
popin(pg, 'M590 300 C 585 250, 660 225, 735 240', FAT, 8, None, tst + 0.05)
popin(pg, 'M620 330 l 30 -60 M680 335 l 30 -60 M740 330 l 30 -60', INK, 4, None, tst + 0.06)
tbq = cue('space', 1, 'barbecue')
popin(pg, 'M620 200 C 600 160, 640 150, 630 110 C 670 140, 660 170, 650 200 Z', INK, 4, FLAME, tbq)  # flames
popin(pg, 'M760 200 C 740 160, 780 150, 770 110 C 810 140, 800 170, 790 200 Z', INK, 4, FLAME, tbq + 0.03)
pg.text('mmm', 870, 200, 40, RED, at=cue('space', 1, 'sticks'), rot=-6, pop=True)
pg.text('BBQ', 450, 120, 42, BLUE, at=tbq + 0.08, rot=8, pop=True)

# ---------------------------------------------------------------- page 4: apples are in the rose family
pg, S = fact_page(4, 'apple', 'FACT #4', 'APPLES ARE IN', 'THE ROSE FAMILY', cue('apple', 0, 'apples'), cue('apple', 0, 'rose'))
pg.draw(G([('M420 90 L 890 90 L 890 395 L 420 395 Z', INK, 8, FRAME, 1),                        # family photo frame
           ('M445 115 L 865 115 L 865 370 L 445 370 Z', INK, 4, PAPER, 0.4)], 0, 0), S + 0.1, 0.6)
tr = cue('apple', 0, 'rose')
popin(pg, 'M560 360 C 555 300, 570 250, 560 210', '#2f9e44', 7, None, tr)  # rose stem
popin(pg, 'M560 290 C 590 270, 610 280, 615 290 C 600 300, 580 300, 560 290 Z', INK, 3, LEAF, tr + 0.02)
popin(pg, 'M520 190 C 510 150, 540 120, 560 130 C 580 120, 610 150, 600 190 C 590 215, 530 215, 520 190 Z', INK, 5, ROSE, tr + 0.03)
popin(pg, 'M545 170 C 550 150, 575 150, 578 170 C 570 182, 552 182, 545 170 Z', INK, 3, None, tr + 0.04)
pg.text('MOM', 503, 300, 30, BLUE, at=tr + 0.1, rot=-4, pop=True)
pg.text('ME?', 690, 345, 30, BLUE, at=tr + 0.25, rot=4, pop=True)
pg.draw(G([('M760 200 C 720 170, 680 200, 690 260 C 700 330, 740 350, 760 330 C 780 350, 820 330, 830 260 C 840 200, 800 170, 760 200 Z', INK, 6, APPLE, 1),  # apple in the photo
           ('M760 200 C 758 180, 762 165, 770 150', STEM, 6, None, 0.2),
           ('M770 165 C 790 140, 815 150, 820 160 C 800 175, 785 172, 770 165 Z', INK, 3, LEAF, 0.2)], 0, 0), cue('apple', 0, 'apples'), 0.8)
tl = cue('apple', 1, 'lunch')
popin(pg, 'M80 260 L 340 260 L 340 390 L 80 390 Z', INK, 6, BOX, tl)                              # lunchbox
popin(pg, 'M170 260 C 170 220, 250 220, 250 260', INK, 7, None, tl + 0.02)
popin(pg, 'M80 300 L 340 300', INK, 4, None, tl + 0.03)
pg.text('sad apple', 210, 350, 34, WHITE, at=tl + 0.08, rot=-2, pop=False)
pg.text('a FLOWER?!', 220, 160, 44, RED, at=cue('apple', 1, 'flower'), rot=-6, pop=True)

# ---------------------------------------------------------------- page 5: outro
pg = Page(5); S = SEC['outro']['start']
pg.text('HOMEWORK:', PW/2, 150, 96, BLUE, at=cue('outro', 0, 'class'), rot=-2)
s1, _ = fit('HOW MANY DAYS DID', 840, 150)
pg.text('HOW MANY DAYS DID', PW/2, 310, s1, RED, at=cue('outro', 1, 'how'), rot=-1.5)
s2, _ = fit('BRITAIN DELETE?', 820, 150)
pg.text('BRITAIN DELETE?', PW/2, 458, s2, RED, at=cue('outro', 1, 'britain'), rot=1)
u = pg.path(squiggle(200, 750, 492, 9, 10), RED, 9)
tco = cue('outro', 1, 'comment')
op('set', '#'+u, tco, {'opacity': 1}); op('to', '#'+u, tco, {'strokeDashoffset': 0, 'duration': 0.3, 'ease': 'none'})
pg.text('answer in the comments', PW/2, 596, 52, GREEN, at=tco + 0.1, rot=-1)
greg.append((cue('outro', 1, 'delete'), 'tap', (PX + 270, PY + 478)))
pages.append((pg, 'outro'))
