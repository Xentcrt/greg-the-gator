# Episode 15 boards. Runs inside engine/build.py (exec), so it uses the engine's helpers:
# Page, fact_page, G, GX, ell, squiggle, cue, op, sfx, greg, pages, SEC, fit and the colour constants.
import math

def popin(pg, d, color, w, fill, t, tr=''):
    i = pg.path(d, color, w, fill, tr)
    op('set', '#'+i, t, {'opacity': 1, 'strokeDashoffset': 0, 'fillOpacity': 1})
    op('fromTo', '#'+i, t, {'scale': 1, 'duration': 0.28, 'ease': 'back.out(3)'}, {'scale': 0.2, 'transformOrigin': '50% 50%'})
    return i


BEARC = '#9a6534'
SNOUT = '#e2c09a'
PINK = '#f4a6b8'
GREY = '#d8d0c8'
ROCK = '#8c8c8c'
LAVA = '#ff7a1a'
GAS = '#c9e8a0'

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
pg.text('(100% true. 0% useful.)', PW/2, 602, 50, GREEN, at=cue('intro', 0, 'poet'), rot=-1)
greg.append((cue('intro', 0, 'bear'), 'tap', (PX + 300, PY + 500)))
pages.append((pg, 'intro'))


# ---------------------------------------------------------------- page 1: Lord Byron kept a bear at Cambridge (dogs banned)
pg, S = fact_page(1, 'byron', 'FACT #1', 'LORD BYRON KEPT A BEAR', 'AT COLLEGE (DOGS BANNED)', cue('byron', 0, 'lord'), cue('byron', 0, 'bear'))
tc = cue('byron', 0, 'college')
sign = G([('M180 390 L 180 230', INK, 8, None, 0.4), ('M40 130 L 320 130 L 320 236 L 40 236 Z', INK, 6, WHITE, 1)], 0, 0)
pg.draw(sign, tc - 0.1, 0.6)
pg.text('NO DOGS', 180, 198, 36, INK, at=tc + 0.4, rot=0, pop=False)
tb = cue('byron', 0, 'banned')
popin(pg, ell(180, 183, 124, 44) + ' M90 152 L 270 214', RED, 8, None, tb)
tbear = cue('byron', 0, 'bear')
bear = G([(ell(600, 320, 92, 74), INK, 6, BEARC, 1),
          (ell(548, 170, 20), INK, 5, BEARC, 0.3), (ell(652, 170, 20), INK, 5, BEARC, 0.3),
          (ell(600, 212, 62, 54), INK, 6, BEARC, 1),
          (ell(600, 232, 26, 19), INK, 5, SNOUT, 0.4),
          ('M592 224 l 16 0', INK, 9, None, 0.1),
          ('M578 200 l 0 1 M622 200 l 0 1', INK, 11, None, 0.1),
          (ell(600, 330, 50, 40), INK, 4, SNOUT, 0.4)], 0, 0)
pg.draw(bear, tbear - 0.1, 0.9)
popin(pg, 'M536 152 L 600 128 L 664 152 L 600 176 Z', INK, 5, INK, tbear + 0.7)                   # graduation cap
popin(pg, 'M664 152 L 672 196', AMBER, 6, None, tbear + 0.8)                                          # tassel
tn = cue('byron', 1, 'rule')
popin(pg, 'M700 300 C 740 290, 760 270, 770 250', INK, 6, None, tn)                                   # paw wave line
pg.text('no rule!', 820, 230, 36, GREEN, at=tn, rot=6)
pg.text('CHECKMATE', 790, 120, 40, PURPLE, at=cue('byron', 1, 'checkmate'), rot=-5)

# ---------------------------------------------------------------- page 2: ostrich eye bigger than its brain
pg, S = fact_page(2, 'ostrich', 'FACT #2', "AN OSTRICH'S EYE IS", 'BIGGER THAN ITS BRAIN', cue('ostrich', 0, 'ostrich'), cue('ostrich', 0, 'bigger'))
to = cue('ostrich', 0, 'ostrich')
bird = G([('M400 300 C 392 350, 384 380, 384 400 L 470 400 C 470 380, 468 350, 482 300 Z', INK, 6, '#f2b8a8', 0.6),   # neck
          (ell(440, 220, 118, 96), INK, 6, GREY, 1),
          ('M548 210 C 630 206, 700 226, 722 250 C 690 276, 620 278, 548 264 Z', INK, 6, AMBER, 0.6),          # beak
          ('M550 240 L 710 248', INK, 4, None, 0.2),
          ('M410 128 l -12 -36 M440 124 l 0 -38 M470 128 l 12 -36', INK, 5, None, 0.3)], 0, 0)
pg.draw(bird, to - 0.1, 0.9)
te = cue('ostrich', 0, 'eye')
popin(pg, ell(470, 200, 50), INK, 6, WHITE, te)
popin(pg, ell(482, 204, 22), INK, 4, INK, te + 0.1)
popin(pg, ell(490, 196, 6), WHITE, 2, WHITE, te + 0.15)
pg.text('EYE', 640, 130, 40, BLUE, at=te + 0.2, rot=4)
popin(pg, 'M612 140 L 528 176', BLUE, 5, None, te + 0.25)
tbr = cue('ostrich', 0, 'brain')
popin(pg, ell(376, 180, 13, 9), INK, 3, PINK, tbr)
pg.text('brain', 200, 120, 36, RED, at=tbr + 0.1, rot=-6)
popin(pg, 'M240 134 L 360 174', RED, 4, None, tbr + 0.15)
tph = cue('ostrich', 1, 'phone')
popin(pg, 'M780 250 L 870 250 L 870 400 L 780 400 Z', INK, 6, '#333344', tph)
popin(pg, 'M792 266 L 858 266 L 858 380 L 792 380 Z', INK, 3, '#7fd3ff', tph + 0.08)
pg.text('(you)', 825, 220, 30, PURPLE, at=tph + 0.15, rot=-4, pop=False)

# ---------------------------------------------------------------- page 3: Chimborazo summit is farthest from Earth's centre
pg, S = fact_page(3, 'volcano', 'FACT #3', "ECUADOR'S VOLCANO CHIMBORAZO", "IS CLOSER TO SPACE THAN EVEREST", cue('volcano', 0, 'everest'), cue('volcano', 0, 'ecuador'))
earth = G([(ell(300, 250, 200, 150), INK, 6, '#5aa9e6', 1),
           ('M190 200 C 230 170, 290 190, 280 230 C 270 270, 200 280, 180 250 Z', INK, 4, '#5cb85c', 0.5),
           ('M330 270 C 380 250, 440 280, 410 330 C 380 360, 330 340, 330 300 Z', INK, 4, '#5cb85c', 0.5)], 0, 0)
pg.draw(earth, S + 0.05, 0.8)
tev = cue('volcano', 0, 'everest')
popin(pg, 'M186 132 L 222 86 L 258 132 Z', INK, 5, ROCK, tev)
popin(pg, 'M210 101 L 222 86 L 234 101 L 222 108 Z', INK, 3, WHITE, tev + 0.05)
pg.text('EVEREST', 82, 142, 26, INK, at=tev + 0.1, rot=-6, pop=False)
tv = cue('volcano', 0, 'volcano')
popin(pg, 'M496 204 L 582 238 L 582 262 L 496 296 Z', INK, 5, '#8a6a4a', tv)
popin(pg, 'M582 238 L 612 232 L 600 250 L 616 268 L 582 262 Z', RED, 4, LAVA, tv + 0.1)
pg.text('ECUADOR', 600, 190, 30, GREEN, at=cue('volcano', 0, 'ecuador'), rot=-4, pop=False)
tsp = cue('volcano', 0, 'closest')
pg.text('SPACE', 820, 255, 50, PURPLE, at=tsp, rot=3)
for k, (x, y) in enumerate(((760, 150), (880, 140), (800, 360), (900, 330))):
    popin(pg, 'M%d %d l 6 14 l 15 2 l -11 10 l 3 15 l -13 -8 l -13 8 l 3 -15 l -11 -10 l 15 -2 Z' % (x, y - 14), INK, 3, AMBER, tsp + 0.08 * k)
popin(pg, 'M630 250 L 730 250 M708 236 L 732 250 L 708 264', INK, 6, None, tsp + 0.2)
tf = cue('volcano', 1, 'fat')
popin(pg, 'M100 244 L 500 244 L 500 262 L 100 262 Z', INK, 4, BROWN, tf)                            # belt
popin(pg, 'M280 238 L 320 238 L 320 268 L 280 268 Z', INK, 4, AMBER, tf + 0.08)                      # buckle
pg.text('THICC', 640, 360, 40, RED, at=cue('volcano', 1, 'ass'), rot=-5)

# ---------------------------------------------------------------- page 4: stomach growl = borborygmi
pg, S = fact_page(4, 'growl', 'FACT #4', 'A STOMACH GROWL IS', 'CALLED BORBORYGMI', cue('growl', 0, 'stomach'), cue('growl', 0, 'borborygmi'))
ts = cue('growl', 0, 'stomach')
stom = G([('M300 150 C 420 130, 470 210, 430 270 C 400 320, 460 370, 380 388 C 300 404, 230 350, 260 290 C 280 250, 220 170, 300 150 Z', INK, 6, PINK, 1),
          ('M300 150 C 290 120, 300 96, 320 88', INK, 6, None, 0.3),
          ('M310 220 l 0 1 M360 214 l 0 1', INK, 11, None, 0.1),
          ('M318 260 l 10 -8 l 10 8 l 10 -8 l 10 8 l 10 -8', INK, 5, None, 0.3)], 0, 0)
pg.draw(stom, ts - 0.1, 0.9)
tg = cue('growl', 0, 'growl')
pg.text('GRRR!', 640, 160, 60, RED, at=tg, rot=-6)
popin(pg, 'M300 196 l 22 10 M372 196 l -22 10', INK, 5, None, tg + 0.1)                              # angry brows
tw = cue('growl', 1, 'wizard')
popin(pg, 'M262 156 L 330 84 L 410 140 Z', INK, 5, PURPLE, tw)                                       # wizard hat
popin(pg, 'M318 124 l 4 9 l 10 1 l -7 7 l 2 10 l -9 -5 l -9 5 l 2 -10 l -7 -7 l 10 -1 Z', AMBER, 2, AMBER, tw + 0.1)
popin(pg, 'M470 330 L 560 240', BROWN, 7, None, tw + 0.15)                                            # wand
popin(pg, 'M560 240 l 6 -14 M560 240 l 14 -4 M560 240 l 12 8', AMBER, 4, None, tw + 0.2)
tgas = cue('growl', 1, 'gas')
for k, (x, y, r) in enumerate(((620, 320, 22), (690, 280, 30), (780, 330, 26), (850, 270, 20))):
    popin(pg, ell(x, y, r), INK, 4, GAS, tgas + 0.1 * k)
pg.text('blorp', 760, 390, 34, GREEN, at=tgas + 0.4, rot=4, pop=False)

# ---------------------------------------------------------------- page 5: outro
pg = Page(5); S = SEC['outro']['start']
pg.text('HOMEWORK:', PW/2, 150, 96, BLUE, at=cue('outro', 0, 'class'), rot=-2)
s1, _ = fit('WHAT DID BYRON', 840, 150)
pg.text('WHAT DID BYRON', PW/2, 310, s1, RED, at=cue('outro', 1, 'what'), rot=-1.5)
s2, _ = fit('TAKE TO COLLEGE?', 820, 150)
pg.text('TAKE TO COLLEGE?', PW/2, 458, s2, RED, at=cue('outro', 1, 'college'), rot=1)
u = pg.path(squiggle(200, 750, 492, 9, 10), RED, 9)
tc = cue('outro', 1, 'comment')
op('set', '#'+u, tc, {'opacity': 1}); op('to', '#'+u, tc, {'strokeDashoffset': 0, 'duration': 0.3, 'ease': 'none'})
pg.text('answer in the comments', PW/2, 596, 52, GREEN, at=tc + 0.1, rot=-1)
greg.append((cue('outro', 1, 'college'), 'tap', (PX + 270, PY + 478)))
pages.append((pg, 'outro'))
