# Episode 27 boards. Runs inside engine/build.py (exec), so it uses the engine's helpers.

def popin(pg, d, color, w, fill, t, tr=''):
    i = pg.path(d, color, w, fill, tr)
    op('set', '#'+i, t, {'opacity': 1, 'strokeDashoffset': 0, 'fillOpacity': 1})
    op('fromTo', '#'+i, t, {'scale': 1, 'duration': 0.28, 'ease': 'back.out(3)'}, {'scale': 0.2, 'transformOrigin': '50% 50%'})
    return i


SKIN = '#f3c1a8'
GOLD = '#ffc928'
ROPE = '#c8a165'
GRASS = '#7cc46a'
SHIRT1 = '#4dabf7'
SHIRT2 = '#ff8787'
NARW = '#8ea9c1'
SEA = '#a5d8ff'
TUSK = '#fff3d6'
PINE = '#ffd43b'
LEAF = '#37b24d'
TONGUE = '#ff8fa3'
ICE = '#e7f5ff'
ICE2 = '#bfe3f7'
BLOODR = '#c92a2a'
PENG = '#2b2b33'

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
pg.text('(100% true. 0% useful.)', PW/2, 602, 50, GREEN, at=cue('intro', 0, 'sport'), rot=-1)
greg.append((cue('intro', 0, 'tug'), 'tap', (PX + 300, PY + 500)))
pages.append((pg, 'intro'))


def puller(pg, x, shirt, lean, t):
    # lean: -1 leans left, +1 leans right
    hx = x + 34 * lean
    popin(pg, f'M{x-14} 396 L {x} 330 L {x+14} 396', INK, 7, None, t)                      # legs
    popin(pg, f'M{x} 330 L {hx} 262', INK, 8, None, t + 0.01)                               # body line
    popin(pg, f'M{x-16} 334 L {hx-14} 268 L {hx+14} 268 L {x+16} 334 Z', INK, 5, shirt, t + 0.02)
    popin(pg, ell(hx + 6 * lean, 238, 24), INK, 5, SKIN, t + 0.03)
    popin(pg, f'M{hx-2*lean} 234 l 0 3 M{hx+14*lean} 234 l 0 3', INK, 7, None, t + 0.04)
    popin(pg, f'M{hx-4} 252 L {hx+14} 252', INK, 4, None, t + 0.04)                         # grimace

# ---------------------------------------------------------------- page 1: Olympic tug of war
pg, S = fact_page(1, 'tug', 'FACT #1', '1900-1920: TUG OF WAR WAS', 'AN OLYMPIC SPORT', cue('tug', 0, 'tug'), cue('tug', 0, 'olympics'))
pg.draw(G([('M30 400 L 910 400', INK, 5, None, 0.2),
           ('M470 400 L 470 300', INK, 4, None, 0.2),
           ('M120 300 C 300 290, 640 290, 820 300', INK, 9, None, 0.6),
           ('M120 300 C 300 290, 640 290, 820 300', ROPE, 5, None, 0.6),
           ('M470 296 L 470 340 L 500 330 L 470 320', INK, 4, RED, 0.3)], 0, 0), S + 0.1, 0.8)
tp = cue('tug', 0, 'war')
puller(pg, 170, SHIRT1, -1, tp)
puller(pg, 260, SHIRT1, -1, tp + 0.06)
puller(pg, 680, SHIRT2, 1, tp + 0.03)
puller(pg, 770, SHIRT2, 1, tp + 0.09)
tg = cue('tug', 1, 'gold')
popin(pg, 'M430 96 L 470 160 L 510 96', INK, 5, BLUE, tg)                                   # medal ribbon
popin(pg, ell(470, 190, 38), INK, 6, GOLD, tg + 0.02)
pg.text('1', 470, 206, 44, INK, at=tg + 0.04, rot=0, pop=False)
tr = cue('tug', 1, 'rope')
pg.text('for a ROPE', 720, 150, 46, RED, at=tr, rot=-4, pop=False)
pg.text('PULL!!', 190, 150, 44, GREEN, at=tr + 0.1, rot=4, pop=False)

# ---------------------------------------------------------------- page 2: narwhal tusk is a tooth
pg, S = fact_page(2, 'narwhal', 'FACT #2', "A NARWHAL'S TUSK IS A TOOTH", 'GROWING THROUGH ITS LIP', cue('narwhal', 0, 'tusk'), cue('narwhal', 1, 'grows'))
pg.draw(G([('M30 340 C 140 320, 220 360, 330 340 C 440 320, 520 360, 630 340 C 740 320, 820 360, 910 340', SEA, 6, None, 0.5),
           ('M60 290 C 60 220, 150 190, 260 200 C 330 206, 370 240, 380 280 C 360 330, 250 350, 160 340 C 110 334, 80 320, 60 290 Z', INK, 6, NARW, 1),
           ('M70 280 L 30 240 L 40 290 L 30 330 Z', INK, 5, NARW, 0.3),
           ('M300 250 l 0 3', INK, 10, None, 0.1),
           ('M320 300 C 340 306, 360 300, 372 290', INK, 4, None, 0.2),
           ('M130 240 l 0 2 M170 220 l 0 2 M210 260 l 0 2 M150 290 l 0 2', '#5d7a93', 8, None, 0.2)], 0, 0), S + 0.1, 0.9)
tt = cue('narwhal', 0, 'tooth')
popin(pg, 'M372 268 L 880 150 L 884 160 L 378 284 Z', INK, 5, TUSK, tt)                     # the tusk
popin(pg, 'M450 252 L 460 264 M530 232 L 540 246 M610 214 L 620 228 M690 194 L 700 208 M770 176 L 780 190', INK, 3, None, tt + 0.02)
pg.text('TOOTH', 640, 260, 40, BLUE, at=tt + 0.05, rot=-13, pop=False)
tn = cue('narwhal', 1, 'nine')
popin(pg, 'M700 92 L 760 92 L 760 108 L 700 108 Z', INK, 4, SHIRT1, tn)                      # toothbrush handle
popin(pg, 'M760 86 L 800 86 L 800 108 L 760 108 Z', INK, 4, WHITE, tn + 0.02)
popin(pg, 'M766 86 L 766 76 M776 86 L 776 76 M786 86 L 786 76 M796 86 L 796 76', INK, 3, None, tn + 0.03)
pg.text('9 FT', 620, 108, 44, RED, at=tn + 0.04, rot=-3, pop=False)
pg.text('good luck flossing', 600, 390, 34, GREEN, at=cue('narwhal', 1, 'dental'), rot=-2, pop=False)

# ---------------------------------------------------------------- page 3: pineapple eats you back
pg, S = fact_page(3, 'pineapple', 'FACT #3', 'PINEAPPLE ENZYMES BREAK DOWN', 'PROTEIN IN YOUR MOUTH', cue('pineapple', 0, 'enzyme'), cue('pineapple', 1, 'eats'))
pg.draw(G([('M160 390 C 80 380, 80 200, 160 190 L 260 190 C 340 200, 340 380, 260 390 Z', INK, 6, PINE, 1),
           ('M130 230 L 290 370 M110 290 L 220 390 M180 190 L 320 300 M290 230 L 130 370 M310 290 L 200 390 M240 190 L 100 300', '#c99a06', 4, None, 0.5),
           ('M210 190 L 170 110 L 200 150 L 210 80 L 222 150 L 252 110 L 214 190 Z', INK, 5, LEAF, 0.4)], 0, 0), S + 0.1, 0.9)
te = cue('pineapple', 0, 'breaks')
popin(pg, 'M160 240 L 196 256 M260 240 L 224 256', INK, 7, None, te)                        # angry brows
popin(pg, ell(184, 270, 9), INK, 3, WHITE, te + 0.02)
popin(pg, ell(236, 270, 9), INK, 3, WHITE, te + 0.02)
popin(pg, 'M184 272 l 0 2 M236 272 l 0 2', INK, 7, None, te + 0.03)
tm = cue('pineapple', 1, 'mouth')
popin(pg, 'M170 310 L 250 310 L 240 340 L 180 340 Z', INK, 5, INK, tm)                      # open mouth
popin(pg, 'M178 310 L 186 324 L 194 310 L 202 324 L 210 310 L 218 324 L 226 310 L 234 324 L 242 310', INK, 3, WHITE, tm + 0.02)
popin(pg, 'M560 210 C 520 210, 520 300, 600 320 C 680 300, 680 210, 640 210 Z', INK, 6, TONGUE, tm + 0.04)   # victim tongue
popin(pg, 'M600 230 L 600 290', INK, 4, None, tm + 0.05)
popin(pg, ell(560, 160, 10), INK, 4, SEA, tm + 0.06)                                          # sweat drop
pg.text('OW', 720, 220, 56, RED, at=tm + 0.07, rot=6, pop=True)
pg.text('NOM NOM', 380, 150, 40, GREEN, at=tm + 0.1, rot=-6, pop=False)
pg.text('little bastard', 760, 360, 34, BLUE, at=cue('pineapple', 1, 'bastard'), rot=-3, pop=False)

# ---------------------------------------------------------------- page 4: Blood Falls
pg, S = fact_page(4, 'blood', 'FACT #4', "ANTARCTICA'S BLOOD FALLS", 'IS RED FROM RUSTING IRON', cue('blood', 0, 'antarctica'), cue('blood', 1, 'rusts'))
pg.draw(G([('M40 400 L 40 200 L 120 150 L 260 170 L 380 130 L 480 180 L 480 400 Z', INK, 6, ICE, 1),
           ('M40 260 L 480 240 M120 150 L 140 260 M380 130 L 360 240', ICE2, 5, None, 0.4),
           ('M30 400 L 910 400', INK, 5, None, 0.2)], 0, 0), S + 0.1, 0.8)
tf = cue('blood', 0, 'falls')
popin(pg, 'M250 240 C 236 290, 270 320, 250 400 L 300 400 C 290 330, 310 290, 280 240 Z', INK, 4, BLOODR, tf)
popin(pg, 'M220 400 C 240 384, 330 384, 350 400 Z', INK, 4, BLOODR, tf + 0.03)
tn = cue('blood', 1, 'dumbass')
popin(pg, 'M640 400 C 600 400, 590 300, 620 260 C 640 230, 690 230, 710 260 C 740 300, 730 400, 690 400 Z', INK, 6, PENG, tn)  # penguin
popin(pg, 'M640 390 C 620 380, 620 300, 650 280 C 660 300, 680 300, 690 280 C 712 300, 712 380, 690 390 Z', INK, 3, WHITE, tn + 0.02)
popin(pg, ell(650, 258, 9), INK, 3, WHITE, tn + 0.03)
popin(pg, ell(684, 258, 9), INK, 3, WHITE, tn + 0.03)
popin(pg, 'M650 260 l 0 2 M684 260 l 0 2', INK, 7, None, tn + 0.04)
popin(pg, 'M658 272 L 668 288 L 678 272 Z', INK, 3, GOLD, tn + 0.04)
pg.text('NOT BLOOD', 800, 190, 40, BLUE, at=tn + 0.06, rot=4, pop=False)
tr = cue('blood', 1, 'iron')
pg.text('Fe + O2 = RUST', 650, 120, 40, RED, at=tr, rot=-3, pop=False)
pg.text('\\m/', 820, 300, 52, GREEN, at=cue('blood', 1, 'metal'), rot=-6, pop=True)

# ---------------------------------------------------------------- page 5: outro
pg = Page(5); S = SEC['outro']['start']
pg.text('HOMEWORK:', PW/2, 150, 96, BLUE, at=cue('outro', 0, 'class'), rot=-2)
s1, _ = fit('WHO WINS TUG', 840, 150)
pg.text('WHO WINS TUG', PW/2, 310, s1, RED, at=cue('outro', 1, 'who'), rot=-1.5)
s2, _ = fit('OF WAR TODAY?', 820, 150)
pg.text('OF WAR TODAY?', PW/2, 458, s2, RED, at=cue('outro', 1, 'tug'), rot=1)
u = pg.path(squiggle(200, 750, 492, 9, 10), RED, 9)
tco = cue('outro', 1, 'comment')
op('set', '#'+u, tco, {'opacity': 1}); op('to', '#'+u, tco, {'strokeDashoffset': 0, 'duration': 0.3, 'ease': 'none'})
pg.text('answer in the comments', PW/2, 596, 52, GREEN, at=tco + 0.1, rot=-1)
greg.append((cue('outro', 1, 'tug'), 'tap', (PX + 270, PY + 478)))
pages.append((pg, 'outro'))
