# Episode 25 boards. Runs inside engine/build.py (exec), so it uses the engine's helpers.

def popin(pg, d, color, w, fill, t, tr=''):
    i = pg.path(d, color, w, fill, tr)
    op('set', '#'+i, t, {'opacity': 1, 'strokeDashoffset': 0, 'fillOpacity': 1})
    op('fromTo', '#'+i, t, {'scale': 1, 'duration': 0.28, 'ease': 'back.out(3)'}, {'scale': 0.2, 'transformOrigin': '50% 50%'})
    return i


SKIN = '#f3c1a8'
REDC = '#e5484d'
GOLD = '#ffc928'
SKY = '#1d2350'
STONE = '#9aa3ad'
SNOW = '#f4f7fb'
GRASS = '#7cc46a'
OLIVE = '#6b7d3a'
DUNG = '#7a4e2a'
BEETLE = '#2f6b4f'
SAND = '#f1c96b'
BEER = '#f2a541'
PINK = '#ff8fa3'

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
pg.text('(100% true. 0% useful.)', PW/2, 602, 50, GREEN, at=cue('intro', 0, 'christmas'), rot=-1)
greg.append((cue('intro', 0, 'banned'), 'tap', (PX + 300, PY + 500)))
pages.append((pg, 'intro'))


TREE = '#2f9e44'
PUD = '#6b3f1f'
ORANGE = '#ff8c42'
WATER = '#74c0fc'
HONEY = '#f5a623'
JAR = '#fff1c9'
WRAP = '#efe6cf'
ELFG = '#37b24d'
SIGNG = '#1f7a3f'
PAPER = '#fff7d6'

# ---------------------------------------------------------------- page 1: England banned Christmas
pg, S = fact_page(1, 'xmas', 'FACT #1', "1640s: ENGLAND'S PARLIAMENT", 'BANNED CHRISTMAS', cue('xmas', 0, 'england'), cue('xmas', 0, 'banned'))
pg.draw(G([('M200 110 L 300 250 L 250 250 L 330 340 L 70 340 L 150 250 L 100 250 Z', INK, 6, TREE, 1),
           ('M180 340 L 220 340 L 220 390 L 180 390 Z', INK, 5, BROWN, 0.2),
           ('M200 84 l 8 18 l 20 3 l -15 13 l 4 20 l -17 -10 l -17 10 l 4 -20 l -15 -13 l 20 -3 Z', INK, 4, GOLD, 0.3),
           (ell(170, 220, 10), INK, 3, REDC, 0.1), (ell(240, 290, 10), INK, 3, '#4dabf7', 0.1), (ell(140, 310, 10), INK, 3, GOLD, 0.1),
           ('M30 400 L 910 400', INK, 5, None, 0.2)], 0, 0), S + 0.1, 0.9)
tb = cue('xmas', 0, 'banned')
popin(pg, ell(200, 240, 150, 150), REDC, 14, None, tb)                                                   # NO circle
popin(pg, 'M95 135 L 305 345', REDC, 14, None, tb + 0.03)
tp = cue('xmas', 0, 'parliament')
popin(pg, 'M520 398 L 530 330 L 560 330 L 570 398', INK, 7, None, tp)                                     # puritan
popin(pg, 'M506 332 C 502 280, 522 262, 545 262 C 568 262, 588 280, 584 332 Z', INK, 6, INK, tp + 0.02)
popin(pg, 'M528 270 L 562 270 L 556 292 L 534 292 Z', INK, 3, WHITE, tp + 0.03)                          # white collar
popin(pg, ell(545, 232, 26), INK, 5, SKIN, tp + 0.03)
popin(pg, 'M512 210 L 578 210 M524 210 L 530 150 L 560 150 L 566 210 Z', INK, 6, INK, tp + 0.04)          # tall hat
popin(pg, 'M532 196 L 558 196 L 558 206 L 532 206 Z', INK, 2, GOLD, tp + 0.05)
popin(pg, 'M530 244 L 560 240', INK, 5, None, tp + 0.05)                                                 # frown
popin(pg, 'M506 300 L 420 280', INK, 9, None, tp + 0.06)                                                 # pointing at tree
tr = cue('xmas', 1, 'pudding')
popin(pg, 'M680 390 C 650 390, 640 330, 690 300 C 730 280, 790 280, 830 300 C 880 330, 870 390, 840 390 Z', INK, 6, PUD, tr)
popin(pg, 'M690 306 C 720 280, 800 280, 830 306 C 810 330, 790 316, 770 330 C 750 316, 730 334, 690 306 Z', INK, 4, WHITE, tr + 0.02)
popin(pg, 'M740 280 C 730 260, 750 252, 760 266 C 770 252, 790 260, 780 280', INK, 4, TREE, tr + 0.03)  # holly
popin(pg, ell(760, 280, 8), INK, 3, REDC, tr + 0.04)
popin(pg, 'M720 340 L 744 352 M800 340 L 776 352', INK, 6, None, tr + 0.04)                               # angry brows
popin(pg, 'M724 362 l 0 3 M796 362 l 0 3', INK, 10, None, tr + 0.05)
popin(pg, 'M860 340 L 900 290', INK, 8, None, tr + 0.06)                                                 # fist up
popin(pg, ell(902, 282, 14), INK, 5, PUD, tr + 0.07)
pg.text('RIOT!', 770, 230, 52, RED, at=tr + 0.1, rot=-6, pop=False)
pg.text('legends', 680, 140, 40, GREEN, at=cue('xmas', 1, 'heroes'), rot=-3, pop=False)

# ---------------------------------------------------------------- page 2: starfish have no brain and no blood
pg, S = fact_page(2, 'star', 'FACT #2', 'STARFISH HAVE NO BRAIN', 'AND NO BLOOD', cue('star', 0, 'starfish'), cue('star', 0, 'blood'))
star = 'M300 110 L 340 220 L 460 224 L 366 296 L 400 400 L 300 340 L 200 400 L 234 296 L 140 224 L 260 220 Z'
pg.draw(G([('M30 400 C 250 380, 650 380, 910 396 L 910 404 L 30 404 Z', INK, 5, SAND, 0.3),
           (star, INK, 7, ORANGE, 1),
           ('M300 150 l 0 3 M330 228 l 0 3 M420 238 l 0 3 M370 330 l 0 3 M230 330 l 0 3 M190 238 l 0 3', '#c2541b', 9, None, 0.3),
           (ell(280, 260, 16), INK, 4, WHITE, 0.1), (ell(322, 264, 12), INK, 4, WHITE, 0.1),
           ('M276 262 l 0 3 M326 266 l 0 3', INK, 9, None, 0.1),
           ('M282 300 C 296 312, 312 312, 324 296', INK, 5, None, 0.1)], 0, 0), S + 0.1, 0.9)
tb = cue('star', 0, 'brain')
popin(pg, 'M520 120 C 520 90, 560 80, 590 96 C 620 70, 680 76, 690 106 C 730 100, 750 150, 720 170 C 740 200, 690 222, 660 206 C 630 230, 570 224, 556 200 C 520 206, 500 160, 520 120 Z', INK, 5, WHITE, tb)
popin(pg, ell(470, 216, 12), INK, 4, WHITE, tb + 0.02)
popin(pg, ell(440, 244, 8), INK, 4, WHITE, tb + 0.03)
pg.text('(empty)', 624, 170, 40, BLUE, at=tb + 0.05, rot=-4, pop=False)
tw = cue('star', 1, 'seawater')
popin(pg, 'M580 400 L 580 300 L 700 300 L 700 400 Z', INK, 6, '#adb5bd', tw)                               # pump
popin(pg, 'M624 300 L 624 262 L 656 262 L 656 300 M606 262 L 674 262', INK, 6, None, tw + 0.02)
popin(pg, 'M580 340 C 500 340, 420 330, 378 312', WATER, 12, None, tw + 0.04)                              # hose to star
popin(pg, 'M720 330 C 712 346, 728 352, 728 338 C 728 330, 722 324, 720 330 Z M760 300 C 752 316, 768 322, 768 308 C 768 300, 762 294, 760 300 Z', INK, 3, WATER, tw + 0.05)
pg.text('BLOOD', 640, 364, 26, INK, at=tw + 0.06, rot=0, pop=False)
tc = cue('star', 1, 'smarter')
popin(pg, 'M770 380 L 790 250 L 900 260 L 880 392 Z', INK, 5, PAPER, tc)                                 # test paper
pg.text('A+', 836, 340, 64, RED, at=tc + 0.04, rot=6, pop=False)

# ---------------------------------------------------------------- page 3: honey basically never goes bad
pg, S = fact_page(3, 'honey', 'FACT #3', 'HONEY BASICALLY', 'NEVER GOES BAD', cue('honey', 0, 'honey'), cue('honey', 0, 'bad'))
pg.draw(G([('M150 160 L 350 160 C 400 200, 400 380, 350 398 L 150 398 C 100 380, 100 200, 150 160 Z', INK, 7, JAR, 1),
           ('M120 240 C 160 226, 340 226, 380 240 C 392 300, 386 372, 350 396 L 150 396 C 114 372, 108 300, 120 240 Z', HONEY, 2, HONEY, 0.4),
           ('M150 160 L 350 160 C 400 200, 400 380, 350 398 L 150 398 C 100 380, 100 200, 150 160 Z', INK, 7, None, 0.2),
           ('M140 116 L 360 116 L 360 160 L 140 160 Z', INK, 6, BROWN, 0.3),
           ('M170 160 C 170 190, 186 200, 186 170 M300 160 C 300 210, 318 214, 318 172', INK, 4, HONEY, 0.3),
           ('M180 270 L 320 270 L 320 330 L 180 330 Z', INK, 4, WHITE, 0.3)], 0, 0), S + 0.1, 0.9)
pg.text('HONEY', 250, 314, 38, BROWN, at=S + 1.0, rot=-2, pop=False)
tt = cue('honey', 1, 'egyptian')
popin(pg, 'M450 398 L 600 150 L 750 398 Z', INK, 6, SAND, tt)                                             # pyramid
popin(pg, 'M520 300 L 680 300 M490 350 L 710 350 M556 240 L 644 240', '#b98a2e', 4, None, tt + 0.02)
tm = cue('honey', 1, 'thousands')
pg.text('EXP: NEVER', 600, 120, 40, RED, at=tm, rot=-4, pop=False)
tl = cue('honey', 1, 'leftovers')
popin(pg, 'M770 398 L 760 300 L 900 300 L 890 398 Z', INK, 6, WHITE, tl)                                   # takeout box
popin(pg, 'M760 300 L 790 260 L 870 260 L 900 300', INK, 6, WHITE, tl + 0.02)
popin(pg, 'M790 250 C 780 230, 800 216, 790 196 M830 250 C 820 230, 840 216, 830 196 M870 250 C 860 230, 880 216, 870 196', GREEN, 5, None, tl + 0.03)  # stink
popin(pg, ell(820, 170, 8, 5), INK, 3, INK, tl + 0.05)                                                    # fly
popin(pg, 'M812 164 C 806 152, 816 150, 818 160 M826 160 C 828 150, 838 152, 830 164', INK, 2, WHITE, tl + 0.05)
pg.text('RIP', 830, 360, 40, RED, at=cue('honey', 1, 'die'), rot=-4, pop=False)

# ---------------------------------------------------------------- page 4: a town in Indiana called Santa Claus
pg, S = fact_page(4, 'santa', 'FACT #4', 'THERE IS A TOWN IN INDIANA', 'CALLED SANTA CLAUS', cue('santa', 0, 'town'), cue('santa', 0, 'santa'))
pg.draw(G([('M50 110 L 510 110 L 510 260 L 50 260 Z', WHITE, 8, SIGNG, 1),
           ('M240 260 L 240 400 M320 260 L 320 400', INK, 8, None, 0.3),
           ('M30 400 L 910 400', INK, 5, None, 0.2)], 0, 0), S + 0.1, 0.8)
pg.text('WELCOME TO', 280, 160, 40, WHITE, at=S + 0.6, rot=0, pop=False)
pg.text('SANTA CLAUS', 280, 228, 50, WHITE, at=cue('santa', 0, 'santa'), rot=0, pop=False)
te = cue('santa', 1, 'elves')
popin(pg, 'M600 398 L 610 340 L 636 340 L 646 398', INK, 6, None, te)                                    # elf
popin(pg, 'M590 342 C 586 296, 604 282, 623 282 C 642 282, 660 296, 656 342 Z', INK, 6, ELFG, te + 0.02)
popin(pg, ell(623, 258, 22), INK, 5, SKIN, te + 0.03)
popin(pg, 'M598 248 L 648 248 L 680 196 Z', INK, 5, REDC, te + 0.04)                                     # pointy hat
popin(pg, ell(682, 194, 8), INK, 3, WHITE, te + 0.05)
popin(pg, 'M598 258 L 586 246 L 602 262 M648 258 L 660 246 L 644 262', INK, 4, SKIN, te + 0.05)          # pointy ears
popin(pg, 'M612 270 C 618 266, 628 266, 634 270', INK, 4, None, te + 0.06)                               # sad mouth
tl = cue('santa', 1, 'letters')
for k, (x, y) in enumerate(((720, 360), (790, 368), (860, 356), (750, 318), (830, 312), (790, 270))):
    popin(pg, f'M{x-34} {y-22} L {x+34} {y-22} L {x+34} {y+22} L {x-34} {y+22} Z M{x-34} {y-22} L {x} {y+2} L {x+34} {y-22}', INK, 4, PAPER, tl + 0.04 * k)
tf = cue('santa', 1, 'free')
popin(pg, 'M560 110 L 820 104 L 824 176 L 564 182 Z', INK, 5, PAPER, tf)                                  # payslip
pg.text('PAY: $0', 692, 156, 40, RED, at=tf + 0.03, rot=-2, pop=False)

# ---------------------------------------------------------------- page 5: outro
pg = Page(5); S = SEC['outro']['start']
pg.text('HOMEWORK:', PW/2, 150, 96, BLUE, at=cue('outro', 0, 'class'), rot=-2)
s1, _ = fit('WHY BAN', 840, 150)
pg.text('WHY BAN', PW/2, 310, s1, RED, at=cue('outro', 1, 'why'), rot=-1.5)
s2, _ = fit('CHRISTMAS?', 820, 150)
pg.text('CHRISTMAS?', PW/2, 458, s2, RED, at=cue('outro', 1, 'christmas'), rot=1)
u = pg.path(squiggle(200, 750, 492, 9, 10), RED, 9)
tco = cue('outro', 1, 'comment')
op('set', '#'+u, tco, {'opacity': 1}); op('to', '#'+u, tco, {'strokeDashoffset': 0, 'duration': 0.3, 'ease': 'none'})
pg.text('answer in the comments', PW/2, 596, 52, GREEN, at=tco + 0.1, rot=-1)
greg.append((cue('outro', 1, 'christmas'), 'tap', (PX + 270, PY + 478)))
pages.append((pg, 'outro'))
