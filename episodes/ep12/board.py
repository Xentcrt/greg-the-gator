# Episode 12 boards. Runs inside engine/build.py (exec), so it uses the engine's helpers:
# Page, fact_page, G, GX, ell, squiggle, cue, op, sfx, greg, pages, SEC, fit and the colour constants.
import math

def popin(pg, d, color, w, fill, t, tr=''):
    i = pg.path(d, color, w, fill, tr)
    op('set', '#'+i, t, {'opacity': 1, 'strokeDashoffset': 0, 'fillOpacity': 1})
    op('fromTo', '#'+i, t, {'scale': 1, 'duration': 0.28, 'ease': 'back.out(3)'}, {'scale': 0.2, 'transformOrigin': '50% 50%'})
    return i

SKIN = '#ffd9b3'
PINK = '#f7b6c2'
CUKE = '#b5652a'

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
pg.text('(100% true. 0% useful.)', PW/2, 602, 50, GREEN, at=cue('intro', 0, 'france'), rot=-1)
greg.append((cue('intro', 0, 'pig'), 'tap', (PX + 300, PY + 500)))
pages.append((pg, 'intro'))

# ---------------------------------------------------------------- page 1: 1386 Falaise pig trial
pg, S = fact_page(1, 'pig', 'FACT #1', 'IN 1386 A FRENCH TOWN PUT', 'A PIG ON TRIAL', cue('pig', 0, 'thirteen'), cue('pig', 0, 'trial'))
tt = cue('pig', 0, 'trial')
dock = G([('M120 300 L 400 300 L 400 396 L 120 396 Z', INK, 6, '#c98b4f', 1),
          ('M120 330 L 400 330', INK, 3, None, 0.2)], 0, 0)
pig = G([(ell(260, 250, 80, 62), INK, 6, PINK, 1),                                                # body
         (ell(260, 160, 58, 50), INK, 6, PINK, 0.8),                                              # head
         ('M214 128 L 206 92 L 236 116 Z M306 128 L 314 92 L 284 116 Z', INK, 5, PINK, 0.3),     # ears
         (ell(260, 178, 22, 15), INK, 5, '#f39aae', 0.3),
         ('M252 178 l 0 1 M268 178 l 0 1', INK, 8, None, 0.1),
         ('M238 148 l 0 1 M282 148 l 0 1', INK, 11, None, 0.1)], 0, 0)
pg.draw(pig, S + 0.05, 0.9)
pg.draw(dock, S + 0.5, 0.5)
pg.text('1386', 120, 120, 50, PURPLE, at=cue('pig', 0, 'thirteen') + 0.3, rot=-8)
judge = G([('M600 260 L 880 260 L 880 396 L 600 396 Z', INK, 6, '#8a5a2b', 1),                   # bench
           ('M690 190 q -10 -60 50 -62 q 60 2 50 62 q 0 30 -14 50 M690 190 q 0 30 14 50', INK, 5, WHITE, 0.6),  # wig
           (ell(740, 200, 46, 44), INK, 5, SKIN, 0.6),                                             # judge head
           ('M724 196 l 0 1 M756 196 l 0 1', INK, 9, None, 0.1),
           ('M728 222 q 12 -8 24 0', INK, 4, None, 0.1)], 0, 0)
pg.draw(judge, tt - 0.1, 0.8)
tm = cue('pig', 0, 'murder')
popin(pg, 'M540 150 L 600 210 M520 150 L 560 110 L 590 140 L 550 180 Z', INK, 6, '#a0662e', tm)  # gavel
pg.text('ORDER!', 520, 100, 40, RED, at=tm + 0.1, rot=-8)
tc = cue('pig', 1, 'clothes')
popin(pg, 'M190 230 L 330 230 L 340 300 L 180 300 Z M260 230 L 240 300 M260 230 L 280 300', INK, 5, BLUE, tc - 0.2)  # little jacket
popin(pg, 'M236 206 L 260 216 L 236 226 Z M284 206 L 260 216 L 284 226 Z', INK, 4, RED, tc)       # bow tie
tf = cue('pig', 1, 'fancy')
popin(pg, 'M226 116 L 294 116 M236 116 L 240 62 L 280 62 L 284 116', INK, 6, INK, tf)            # top hat
pg.text('not guilty??', 430, 250, 32, PURPLE, at=tf + 0.3, rot=6, pop=False)

# ---------------------------------------------------------------- page 2: sea cucumbers breathe through their butts
pg, S = fact_page(2, 'cucumber', 'FACT #2', 'SEA CUCUMBERS BREATHE', 'THROUGH THEIR BUTTS', cue('cucumber', 0, 'sea'), cue('cucumber', 0, 'butts'))
ts = cue('cucumber', 0, 'sea')
cuke = G([('M200 300 C 200 230, 300 210, 450 214 C 600 218, 700 236, 700 300 C 700 360, 600 372, 450 372 C 300 372, 200 360, 200 300 Z',
           INK, 6, CUKE, 1),
          ('M280 240 l 0 -14 M360 226 l 0 -14 M440 222 l 0 -14 M520 224 l 0 -14 M600 234 l 0 -14', INK, 5, None, 0.3),  # bumps
          ('M236 286 l 0 1 M262 280 l 0 1', INK, 11, None, 0.1),                                   # eyes
          ('M222 320 q 16 10 32 0', INK, 4, None, 0.1)], 0, 0)
pg.draw(cuke, ts - 0.1, 1.0)
tb = cue('cucumber', 0, 'butts')
for k, (x, y, r) in enumerate(((740, 280, 14), (780, 240, 18), (830, 190, 22))):
    popin(pg, ell(x, y, r, r), BLUE, 4, '#d6efff', tb + 0.1 * k)                                   # breath bubbles
pg.text('BREATHING HOLE', 760, 110, 32, RED, at=tb + 0.2, rot=-4)
popin(pg, 'M720 130 L 706 270 M690 250 L 706 272 L 722 252', RED, 5, None, tb + 0.3)
tr = cue('cucumber', 1, 'reverse')
pg.text('pffft', 820, 320, 36, PURPLE, at=tr, rot=8, pop=False)
salad = G([(ell(110, 130, 70, 22), INK, 5, '#5fb35a', 1),
           ('M70 126 l 0 1 M100 132 l 0 1 M140 126 l 0 1', '#2f7a30', 7, None, 0.1)], 0, 0)
pg.draw(salad, tr + 0.2, 0.5)
pg.text('not this one', 120, 200, 28, GREEN, at=tr + 0.5, rot=-5, pop=False)
pg.text('RESPECT', 450, 120, 46, AMBER, at=cue('cucumber', 1, 'respect'), rot=3)

# ---------------------------------------------------------------- page 3: world's shortest flight
pg, S = fact_page(3, 'flight', 'FACT #3', "THE WORLD'S SHORTEST FLIGHT", 'LASTS ABOUT 90 SECONDS', cue('flight', 0, 'shortest'), cue('flight', 0, 'minute'))
SEA = '#9fd3f5'
land = G([('M20 360 q 40 -14 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0 t 80 0 L 900 396 L 20 396 Z', INK, 5, SEA, 1),
          ('M40 362 C 60 300, 200 300, 230 362 Z', INK, 5, '#8fcf6e', 0.6),
          ('M690 362 C 720 300, 860 300, 880 362 Z', INK, 5, '#8fcf6e', 0.6)], 0, 0)
pg.draw(land, S + 0.05, 0.8)
tw = cue('flight', 0, 'shortest')
popin(pg, 'M150 300 C 300 140, 600 140, 770 300', INK, 3, None, tw + 0.2)                         # flight path
plane = G([('M390 170 L 520 170 q 20 0 20 14 q 0 14 -20 14 L 390 198 Z', INK, 5, WHITE, 1),
           ('M440 170 L 470 130 L 490 130 L 470 170 Z M440 198 L 470 234 L 490 234 L 470 198 Z', INK, 4, RED, 0.6),
           ('M390 170 L 370 150 L 384 150 L 400 170', INK, 4, RED, 0.3),
           ('M542 168 l 0 32', INK, 5, None, 0.1)], 0, 0)
pg.draw(plane, tw + 0.3, 0.7)
tm = cue('flight', 0, 'minute')
pg.text('1:30', 640, 110, 52, BLUE, at=tm, rot=-6)
pg.text('are we there yet', 300, 110, 28, PURPLE, at=tm + 0.4, rot=-4, pop=False)
tr = cue('flight', 1, 'fifty')
pg.text('RECORD: 53 SEC', 460, 270, 40, RED, at=tr, rot=-3)
tp = cue('flight', 1, 'piss')
loo = G([('M820 120 L 880 120 L 880 230 L 820 230 Z', INK, 5, '#d8dde3', 0.6)], 0, 0)
pg.draw(loo, tp - 0.3, 0.3)
pg.text('WC', 850, 160, 26, INK, at=tp - 0.1, rot=0, pop=False)
pg.text('CLOSED', 850, 210, 22, RED, at=tp, rot=-10)

# ---------------------------------------------------------------- page 4: humans are the only animals with true chins
pg, S = fact_page(4, 'chin', 'FACT #4', 'HUMANS ARE THE ONLY ANIMALS', 'WITH TRUE CHINS', cue('chin', 0, 'humans'), cue('chin', 0, 'chins'))
th = cue('chin', 0, 'humans')
human = G([('M200 120 C 120 120, 110 220, 140 280 C 160 330, 210 360, 250 380 L 290 380 C 300 350, 290 330, 270 320 '
            'C 300 300, 300 260, 290 240 L 310 230 L 296 200 C 300 140, 260 120, 200 120 Z', INK, 6, SKIN, 1),
           ('M262 196 l 0 1', INK, 11, None, 0.1),
           ('M276 286 q -12 6 -20 0', INK, 4, None, 0.1),
           ('M160 120 C 180 90, 260 90, 290 130', INK, 8, '#6b4a2b', 0.3)], 0, 0)
pg.draw(human, th - 0.1, 0.9)
monkey = G([(ell(640, 250, 84, 86), INK, 6, '#9a6b3f', 1),
            (ell(640, 280, 58, 44), INK, 5, '#e6c39a', 0.5),
            ('M612 230 l 0 1 M668 230 l 0 1', INK, 11, None, 0.1),
            ('M622 296 q 18 8 36 0', INK, 4, None, 0.1),
            (ell(552, 240, 18, 22), INK, 5, '#e6c39a', 0.2), (ell(728, 240, 18, 22), INK, 5, '#e6c39a', 0.2)], 0, 0)
tc = cue('chin', 0, 'chins')
pg.draw(monkey, tc - 0.3, 0.8)
popin(pg, 'M380 380 L 300 376 M318 360 L 298 376 L 320 392', RED, 6, None, tc)
pg.text('CHIN', 420, 350, 40, RED, at=tc + 0.05, rot=-4)
pg.text('no chin :(', 640, 380, 30, BLUE, at=tc + 0.3, rot=3, pop=False)
tn = cue('chin', 1, 'nobody')
pg.text('???', 840, 130, 56, PURPLE, at=tn, rot=10)
pg.text('USELESS', 420, 120, 46, RED, at=cue('chin', 1, 'useless'), rot=-6)

# ---------------------------------------------------------------- page 5: outro
pg = Page(5); S = SEC['outro']['start']
pg.text('HOMEWORK:', PW/2, 150, 96, BLUE, at=cue('outro', 0, 'class'), rot=-2)
s1, _ = fit('WHO WENT', 840, 150)
pg.text('WHO WENT', PW/2, 310, s1, RED, at=cue('outro', 1, 'who'), rot=-1.5)
s2, _ = fit('ON TRIAL?', 820, 150)
pg.text('ON TRIAL?', PW/2, 458, s2, RED, at=cue('outro', 1, 'trial'), rot=1)
u = pg.path(squiggle(200, 750, 492, 9, 10), RED, 9)
tc = cue('outro', 1, 'comment')
op('set', '#'+u, tc, {'opacity': 1}); op('to', '#'+u, tc, {'strokeDashoffset': 0, 'duration': 0.3, 'ease': 'none'})
pg.text('answer in the comments', PW/2, 596, 52, GREEN, at=tc + 0.1, rot=-1)
greg.append((cue('outro', 1, 'trial'), 'tap', (PX + 270, PY + 478)))
pages.append((pg, 'outro'))
