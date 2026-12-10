# Episode 18 boards. Runs inside engine/build.py (exec), so it uses the engine's helpers:
# Page, fact_page, G, GX, ell, squiggle, cue, op, sfx, greg, pages, SEC, fit and the colour constants.
import math

def popin(pg, d, color, w, fill, t, tr=''):
    i = pg.path(d, color, w, fill, tr)
    op('set', '#'+i, t, {'opacity': 1, 'strokeDashoffset': 0, 'fillOpacity': 1})
    op('fromTo', '#'+i, t, {'scale': 1, 'duration': 0.28, 'ease': 'back.out(3)'}, {'scale': 0.2, 'transformOrigin': '50% 50%'})
    return i


PIG = '#f7b6c8'
SAND = '#f1d58a'
SEA = '#8fd0f0'
SHIP = '#9b6b3e'
GREY = '#c9c9d2'
FUR = '#f0a24a'
SASH = '#4b7be0'
OZ = '#e8873a'
HALO = '#ffd84a'
BRAIN = '#f6a7b8'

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
pg.text('(100% true. 0% useful.)', PW/2, 602, 50, GREEN, at=cue('intro', 0, 'war'), rot=-1)
greg.append((cue('intro', 0, 'pig'), 'tap', (PX + 300, PY + 500)))
pages.append((pg, 'intro'))


# ---------------------------------------------------------------- page 1: the Pig War, 1859
pg, S = fact_page(1, 'pig', 'FACT #1', '1859: USA & BRITAIN NEARLY WENT', 'TO WAR OVER A PIG', cue('pig', 0, 'american'), cue('pig', 0, 'pig'))
tp = cue('pig', 0, 'british')
island = G([('M40 360 C 60 320, 140 300, 230 300 C 320 300, 400 320, 420 360 C 380 390, 80 392, 40 360 Z', INK, 5, SAND, 0.6),
            ('M30 392 q 20 -10 40 0 q 20 10 40 0 M330 396 q 20 -10 40 0 q 20 10 40 0', BLUE, 4, None, 0.2)], 0, 0)
pg.draw(island, S + 0.15, 0.6)
pig = G([(ell(230, 260, 80, 52), INK, 6, PIG, 1),                                                          # body
         (ell(312, 240, 40, 36), INK, 6, PIG, 0.6),                                                         # head
         (ell(338, 248, 14, 11), INK, 4, '#ef8fab', 0.2),                                                   # snout
         ('M334 246 l 0 2 M342 246 l 0 2', INK, 6, None, 0.05),
         ('M300 208 l 6 -22 l 14 18 Z', INK, 4, PIG, 0.15),                                                 # ear
         ('M312 228 l 0 2', INK, 9, None, 0.05),                                                            # eye
         ('M180 306 l 0 -14 M210 310 l 0 -12 M250 310 l 0 -12 M280 306 l 0 -14', INK, 8, None, 0.2),       # legs
         ('M150 250 c -20 -10, -10 -30, -26 -24', INK, 4, None, 0.1)], 0, 0)                                # curly tail
pg.draw(pig, tp - 0.2, 0.8)
ts = cue('pig', 0, 'soldiers')
for k, x in enumerate((470, 520, 570)):                                                                    # stick soldiers
    popin(pg, ell(x, 250, 14) + ' M%d 264 l 0 50 M%d 280 l -18 16 M%d 280 l 18 16 M%d 314 l -14 30 M%d 314 l 14 30' % (x, x, x, x, x), INK, 5, WHITE, ts + 0.07 * k)
    popin(pg, 'M%d 238 l 28 0 l -4 -14 l -20 0 Z' % (x - 14), INK, 3, BLUE if k < 2 else RED, ts + 0.07 * k + 0.03)
tw = cue('pig', 0, 'warships')
popin(pg, 'M650 320 L 900 320 L 870 372 L 680 372 Z', INK, 6, SHIP, tw)                                    # hull
popin(pg, 'M760 320 L 760 150 M760 160 L 840 240 L 760 240 Z', INK, 5, WHITE, tw + 0.05)                     # mast + sail
popin(pg, ell(705, 344, 9) + ' ' + ell(745, 344, 9) + ' ' + ell(785, 344, 9) + ' ' + ell(825, 344, 9), INK, 3, INK, tw + 0.1)  # cannon ports
tc = cue('pig', 1, 'casualty')
popin(pg, ell(312, 188, 34, 10), AMBER, 5, None, tc)                                                       # halo
popin(pg, 'M196 210 C 170 170, 150 190, 160 214 Z M246 208 C 270 168, 292 186, 280 212 Z', INK, 4, WHITE, tc + 0.06)  # angel wings
pg.text('RIP', 120, 150, 52, RED, at=cue('pig', 1, 'goddamn'), rot=-8)

# ---------------------------------------------------------------- page 2: Stubbs the cat, honorary mayor
pg, S = fact_page(2, 'stubbs', 'FACT #2', 'A CAT WAS HONORARY MAYOR', 'OF AN ALASKA TOWN ~20 YEARS', cue('stubbs', 0, 'cat'), cue('stubbs', 0, 'alaska'))
tcat = cue('stubbs', 0, 'cat')
cat = G([('M150 400 C 150 300, 180 270, 250 270 C 320 270, 350 300, 350 400 Z', INK, 6, FUR, 0.8),          # body
         (ell(250, 210, 82, 70), INK, 6, FUR, 1),                                                          # head
         ('M178 170 L 184 110 L 222 148 Z M322 170 L 316 110 L 278 148 Z', INK, 5, FUR, 0.3),               # ears
         ('M222 200 l 0 4 M278 200 l 0 4', INK, 12, None, 0.05),                                           # eyes
         ('M240 230 l 10 8 l 10 -8 Z', INK, 3, '#ef8fab', 0.05),
         ('M250 238 q -10 14 -22 6 M250 238 q 10 14 22 6', INK, 4, None, 0.1),
         ('M200 232 l -50 -8 M200 242 l -50 6 M300 232 l 50 -8 M300 242 l 50 6', INK, 3, None, 0.2)], 0, 0)  # whiskers
pg.draw(cat, tcat - 0.1, 0.9)
tm = cue('stubbs', 0, 'mayor')
popin(pg, 'M180 290 L 330 380 L 312 398 L 162 308 Z', INK, 4, SASH, tm)                                   # sash
pg.text('MAYOR', 246, 350, 30, WHITE, at=tm + 0.05, rot=31, pop=False)
popin(pg, 'M196 146 L 200 112 L 222 132 L 250 100 L 278 132 L 300 112 L 304 146 Z', INK, 5, HALO, tm + 0.1)  # tiny crown
tr_ = cue('stubbs', 1, 'running')
popin(pg, 'M520 120 L 880 120 L 880 300 L 520 300 Z', INK, 6, WHITE, tr_)                                 # campaign sign
popin(pg, 'M690 300 L 690 400', INK, 8, None, tr_ + 0.03)
pg.text('VOTE CAT', 700, 190, 56, RED, at=tr_ + 0.08, rot=-3, pop=False)
pg.text('approval: 100%', 700, 260, 34, GREEN, at=tr_ + 0.15, rot=-2, pop=False)
pg.text('meow.', 440, 110, 36, BLUE, at=cue('stubbs', 1, 'sorry'), rot=-10)

# ---------------------------------------------------------------- page 3: Australia is wider than the Moon
pg, S = fact_page(3, 'australia', 'FACT #3', 'AUSTRALIA IS WIDER', 'THAN THE MOON', cue('australia', 0, 'australia'), cue('australia', 0, 'moon'))
ta = cue('australia', 0, 'australia')
oz = G([('M520 230 C 540 190, 600 190, 620 170 C 640 150, 660 170, 670 150 L 690 160 C 700 190, 720 200, 740 170 '
         'L 760 140 C 780 170, 800 200, 830 230 C 860 270, 860 320, 830 350 C 800 380, 760 370, 740 360 '
         'C 720 345, 700 350, 690 330 C 660 320, 620 330, 590 340 C 550 350, 520 330, 515 300 C 510 270, 505 250, 520 230 Z', INK, 6, OZ, 1),
        (ell(790, 386, 14, 10), INK, 4, OZ, 0.15)], 0, 0)
pg.draw(oz, ta - 0.1, 0.8)
tmo = cue('australia', 0, 'moon')
moon = G([(ell(230, 245, 150), INK, 6, GREY, 1),
          (ell(150, 150, 20) + ' ' + ell(300, 330, 22) + ' ' + ell(130, 330, 12), INK, 4, '#a9a9b4', 0.3)], 0, 0)
pg.draw(moon, tmo - 0.1, 0.7)
tf = cue('australia', 1, 'four')
popin(pg, 'M512 116 L 860 116 M512 104 l 0 24 M860 104 l 0 24', RED, 5, None, tf)
pg.text('~4,000 km', 686, 100, 38, RED, at=tf + 0.05, rot=0, pop=False)
tt = cue('australia', 1, 'thirty')
popin(pg, 'M80 245 L 380 245 M80 233 l 0 24 M380 233 l 0 24', BLUE, 5, None, tt)
pg.text('3,476 km', 230, 230, 34, BLUE, at=tt + 0.05, rot=0, pop=False)
tsu = cue('australia', 1, 'suck')
popin(pg, 'M190 290 q 40 -26 80 0', INK, 5, None, tsu)                                                     # sad moon
popin(pg, 'M560 260 L 640 260 M560 260 q 0 26 30 26 q 26 0 26 -26 M616 260 q 0 26 26 26 q 24 0 24 -26', INK, 5, INK, tsu + 0.05)  # Australia's shades
pg.text('L', 400, 140, 70, RED, at=tsu + 0.1, rot=-10)

# ---------------------------------------------------------------- page 4: you can't tickle yourself
pg, S = fact_page(4, 'tickle', 'FACT #4', "YOU CAN'T TICKLE YOURSELF", 'YOUR BRAIN CANCELS IT', cue('tickle', 0, 'tickle'), cue('tickle', 0, 'cancels'))
tt = cue('tickle', 0, 'tickle')
guy = G([(ell(220, 170, 70), INK, 6, '#f2c9a0', 1),
         ('M196 160 l 0 3 M244 160 l 0 3', INK, 10, None, 0.05),
         ('M196 200 L 244 200', INK, 5, None, 0.1),                                                        # flat mouth
         ('M220 240 L 220 340 M220 260 L 300 230 M220 260 L 150 300 M220 340 L 180 400 M220 340 L 260 400', INK, 7, None, 0.6)], 0, 0)
pg.draw(guy, tt - 0.1, 0.8)
popin(pg, 'M300 230 C 340 200, 360 260, 330 300 C 320 280, 310 260, 300 230 Z', INK, 4, PURPLE, tt + 0.5)   # feather
pg.text('...', 330, 130, 60, INK, at=tt + 0.6, rot=0, pop=False)
tb = cue('tickle', 0, 'brain')
popin(pg, 'M560 230 C 540 160, 620 120, 680 140 C 740 110, 830 150, 820 220 C 860 260, 820 320, 760 310 C 720 340, 620 340, 600 300 C 550 300, 530 260, 560 230 Z', INK, 6, BRAIN, tb)
popin(pg, 'M620 200 q 30 -20 50 10 M700 180 q 30 20 60 0 M640 270 q 40 -20 80 10', INK, 4, None, tb + 0.05)
tca = cue('tickle', 0, 'cancels')
popin(pg, 'M590 360 L 850 360 L 850 410 L 590 410 Z', RED, 6, None, tca)                                   # NOPE stamp
pg.text('CANCELED', 720, 400, 40, RED, at=tca + 0.03, rot=-3, pop=False)
pg.text('weirdo', 450, 400, 44, GREEN, at=cue('tickle', 1, 'weird'), rot=-8)

# ---------------------------------------------------------------- page 5: outro
pg = Page(5); S = SEC['outro']['start']
pg.text('HOMEWORK:', PW/2, 150, 96, BLUE, at=cue('outro', 0, 'class'), rot=-2)
s1, _ = fit('WHO WON THE', 840, 150)
pg.text('WHO WON THE', PW/2, 310, s1, RED, at=cue('outro', 1, 'who'), rot=-1.5)
s2, _ = fit('PIG WAR?', 820, 150)
pg.text('PIG WAR?', PW/2, 458, s2, RED, at=cue('outro', 1, 'pig'), rot=1)
u = pg.path(squiggle(200, 750, 492, 9, 10), RED, 9)
tc = cue('outro', 1, 'comment')
op('set', '#'+u, tc, {'opacity': 1}); op('to', '#'+u, tc, {'strokeDashoffset': 0, 'duration': 0.3, 'ease': 'none'})
pg.text('answer in the comments', PW/2, 596, 52, GREEN, at=tc + 0.1, rot=-1)
greg.append((cue('outro', 1, 'pig'), 'tap', (PX + 270, PY + 478)))
pages.append((pg, 'outro'))
