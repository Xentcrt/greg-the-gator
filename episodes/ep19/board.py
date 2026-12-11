# Episode 19 boards. Runs inside engine/build.py (exec), so it uses the engine's helpers:
# Page, fact_page, G, GX, ell, squiggle, cue, op, sfx, greg, pages, SEC, fit and the colour constants.
import math

def popin(pg, d, color, w, fill, t, tr=''):
    i = pg.path(d, color, w, fill, tr)
    op('set', '#'+i, t, {'opacity': 1, 'strokeDashoffset': 0, 'fillOpacity': 1})
    op('fromTo', '#'+i, t, {'scale': 1, 'duration': 0.28, 'ease': 'back.out(3)'}, {'scale': 0.2, 'transformOrigin': '50% 50%'})
    return i

def star(cx, cy, r1, r2, n=8):
    pts = []
    for k in range(2 * n):
        r = r1 if k % 2 == 0 else r2
        a = math.pi * k / n - math.pi / 2
        pts.append('%.1f %.1f' % (cx + r * math.cos(a), cy + r * math.sin(a)))
    return 'M' + ' L '.join(pts) + ' Z'

GREY = '#c9c9d2'
CRATER = '#a9a9b4'
SEAH = '#f3a83c'
POUCH = '#f7c9a0'
SEA = '#8fd0f0'
LAND = '#8fd38a'
CARP = '#8a3fc2'
CARO = '#f08a24'
LEAF = '#2f9e44'
WOOD = '#c48a52'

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
pg.text('(100% true. 0% useful.)', PW/2, 602, 50, GREEN, at=cue('intro', 0, 'nuke'), rot=-1)
greg.append((cue('intro', 0, 'show'), 'tap', (PX + 300, PY + 500)))
pages.append((pg, 'intro'))


# ---------------------------------------------------------------- page 1: Project A119, 1958
pg, S = fact_page(1, 'moon', 'FACT #1', '1958: THE US AIR FORCE PLANNED', 'TO NUKE THE MOON', cue('moon', 0, 'air'), cue('moon', 0, 'nuke'))
moon = G([(ell(200, 260, 130), INK, 6, GREY, 1),
          (ell(130, 200, 20) + ' ' + ell(270, 330, 22) + ' ' + ell(120, 330, 13), INK, 4, CRATER, 0.3),
          ('M165 245 l 0 4 M235 245 l 0 4', INK, 12, None, 0.05),                                          # eyes
          ('M170 305 q 30 -22 60 0', INK, 5, None, 0.1)], 0, 0)                                              # worried mouth
pg.draw(moon, S + 0.15, 0.7)
tn = cue('moon', 0, 'nuke')
popin(pg, 'M820 230 L 570 230 C 540 230, 520 240, 500 250 C 520 260, 540 270, 570 270 L 820 270 Z', INK, 6, WHITE, tn)   # rocket body
popin(pg, 'M820 230 L 860 196 L 860 304 L 820 270 Z', INK, 5, RED, tn + 0.05)                                         # fins
popin(pg, 'M862 236 L 905 226 L 884 250 L 905 274 L 862 264 Z', INK, 4, AMBER, tn + 0.08)                             # flame
popin(pg, ell(680, 250, 15), INK, 4, AMBER, tn + 0.1)                                                                 # warhead dot
pg.text('BOOM?', 690, 190, 40, RED, at=tn + 0.2, rot=-4, pop=False)
tf = cue('moon', 0, 'flash')
popin(pg, star(330, 170, 46, 18), AMBER, 5, '#ffe36a', tf)
pg.text('oooh', 450, 120, 40, GREEN, at=tf + 0.1, rot=-8)
tc = cue('moon', 1, 'cancelled')
popin(pg, 'M520 175 L 890 330 M890 175 L 520 330', RED, 12, None, tc)
pg.text('CANCELLED', 705, 390, 46, RED, at=tc + 0.05, rot=-3, pop=False)
tg = cue('moon', 1, 'goddamn')
popin(pg, 'M312 230 q -14 24 0 32 q 14 -8 0 -32 Z', INK, 3, SEA, tg)                                                 # sweat drop
pg.text('phew', 90, 115, 40, BLUE, at=tg + 0.05, rot=-10)

# ---------------------------------------------------------------- page 2: seahorse dads give birth
pg, S = fact_page(2, 'seahorse', 'FACT #2', 'MALE SEAHORSES GET PREGNANT', 'AND GIVE BIRTH', cue('seahorse', 0, 'male'), cue('seahorse', 0, 'birth'))
tm = cue('seahorse', 0, 'male')
sh = G([('M250 120 C 310 100, 340 160, 305 200 C 370 230, 375 320, 305 345 C 265 355, 240 330, 255 300 '
         'C 220 270, 225 215, 262 200 C 235 185, 225 140, 250 120 Z', INK, 6, SEAH, 1),                     # body
        ('M246 140 L 180 150 L 180 168 L 250 162', INK, 5, SEAH, 0.3),                                    # snout
        ('M300 340 C 300 390, 240 400, 235 368 C 232 348, 262 346, 262 366', INK, 6, None, 0.3),           # curly tail
        ('M310 130 l 18 -16 l 4 22 l 16 -10 l -4 24', INK, 4, None, 0.15),                                 # crest
        ('M275 142 l 0 3', INK, 12, None, 0.05)], 0, 0)                                                    # eye
pg.draw(sh, tm - 0.1, 0.9)
popin(pg, 'M188 176 q 18 14 36 0 q -18 4 -36 0 Z', INK, 4, BROWN, tm + 0.7)                                  # dad moustache
tp = cue('seahorse', 0, 'pregnant')
popin(pg, ell(322, 278, 36, 46), INK, 5, POUCH, tp)                                                         # pouch
pg.text('DAD', 322, 290, 26, RED, at=tp + 0.05, rot=0, pop=False)
tt = cue('seahorse', 1, 'thousand')
spots = [(430, 150), (500, 120), (570, 160), (450, 230), (530, 210), (610, 235), (420, 310), (500, 290), (580, 320), (650, 170)]
for k, (x, y) in enumerate(spots):
    popin(pg, 'M%d %d c 10 -6 16 6 8 14 c 12 8 8 24 -2 24 c -8 0 -10 8 -2 12' % (x, y), INK, 4, None, tt + 0.04 * k)
pg.text('x 1,000', 540, 390, 44, RED, at=tt + 0.3, rot=-4)
tcr = cue('seahorse', 1, 'crib')
popin(pg, 'M700 330 L 900 300 M705 380 L 895 395 M720 330 L 730 385 M760 322 L 752 388 M800 318 L 815 390 M845 310 L 838 392 M880 304 L 892 395', WOOD, 8, None, tcr)
pg.text('?!', 800, 250, 70, RED, at=tcr + 0.08, rot=10)

# ---------------------------------------------------------------- page 3: France has the most time zones
pg, S = fact_page(3, 'timezones', 'FACT #3', 'FRANCE HAS THE MOST TIME ZONES', 'TWELVE OF THEM', cue('timezones', 0, 'france'), cue('timezones', 0, 'twelve'))
tfr = cue('timezones', 0, 'france')
globe = G([(ell(210, 270, 120), INK, 6, SEA, 1),
           ('M140 200 C 170 180, 210 190, 220 220 C 230 250, 190 260, 170 250 C 150 240, 120 230, 140 200 Z '
            'M240 290 C 270 280, 300 300, 290 330 C 280 360, 240 360, 235 330 Z', INK, 4, LAND, 0.4)], 0, 0)
pg.draw(globe, tfr - 0.1, 0.8)
tw = cue('timezones', 0, 'twelve')
fl = [(130, 300), (200, 180), (270, 230), (150, 360), (300, 300), (230, 350)]
for k, (x, y) in enumerate(fl):                                                                             # little tricolours everywhere
    popin(pg, 'M%d %d l 0 -36' % (x, y), INK, 3, None, tw + 0.04 * k)
    popin(pg, 'M%d %d l 10 0 l 0 18 l -10 0 Z' % (x, y - 36), INK, 2, BLUE, tw + 0.04 * k)
    popin(pg, 'M%d %d l 10 0 l 0 18 l -10 0 Z' % (x + 10, y - 36), INK, 2, WHITE, tw + 0.04 * k)
    popin(pg, 'M%d %d l 10 0 l 0 18 l -10 0 Z' % (x + 20, y - 36), INK, 2, RED, tw + 0.04 * k)
for k in range(12):                                                                                          # 12 clocks
    cx, cy = 490 + 115 * (k % 4), 150 + 95 * (k // 4)
    a = math.radians(30 * k - 90)
    popin(pg, ell(cx, cy, 36) + ' M%d %d L %.1f %.1f M%d %d l 0 -24' % (cx, cy, cx + 22 * math.cos(a), cy + 22 * math.sin(a), cx, cy),
          INK, 4, WHITE, tw + 0.3 + 0.05 * k)
pg.text('Russia: 11', 470, 400, 32, BLUE, at=cue('timezones', 1, 'russia'), rot=-3)
pg.text('USA: 11', 680, 400, 32, BLUE, at=cue('timezones', 1, 'america'), rot=2)
tfk = cue('timezones', 1, 'fucking')
popin(pg, 'M120 160 C 130 120, 290 120, 300 160 C 260 172, 160 172, 120 160 Z M206 128 l 4 -18', INK, 5, INK, tfk)   # beret on the globe
pg.text('#1', 360, 130, 56, RED, at=tfk + 0.08, rot=-10)

# ---------------------------------------------------------------- page 4: the first carrots were purple
pg, S = fact_page(4, 'carrots', 'FACT #4', 'THE FIRST FARMED CARROTS', 'WERE PURPLE', cue('carrots', 0, 'first'), cue('carrots', 0, 'purple'))
CAR = 'M%d 150 C %d 138, %d 138, %d 150 C %d 250, %d 330, %d 398 C %d 330, %d 250, %d 150 Z'
def carrot(x, fill):
    return G([(CAR % (x, x + 50, x + 110, x + 150, x + 125, x + 95, x + 75, x + 55, x + 25, x), INK, 6, fill, 1),
              ('M%d 200 l 30 0 M%d 260 l 24 0 M%d 320 l 16 0' % (x + 40, x + 80, x + 50), INK, 4, None, 0.2),
              ('M%d 145 C %d 100, %d 80, %d 70 M%d 145 L %d 60 M%d 145 C %d 100, %d 80, %d 70' %
               (x + 45, x + 30, x + 38, x + 55, x + 75, x + 75, x + 105, x + 120, x + 112, x + 95), LEAF, 8, None, 0.4)], 0, 0)
tpu = cue('carrots', 0, 'purple')
pg.draw(carrot(110, CARP), tpu - 0.15, 0.8)
pg.text('OG', 70, 300, 40, CARP, at=tpu + 0.6, rot=-4, pop=False)
to = cue('carrots', 1, 'orange')
popin(pg, 'M310 260 L 560 260 M536 242 L 562 260 L 536 278', INK, 7, None, to)
pg.text('way later', 435, 235, 40, GREEN, at=to + 0.05, rot=-4, pop=False)
pg.draw(carrot(620, CARO), to + 0.1, 0.7)
tl = cue('carrots', 1, 'lie')
popin(pg, ell(675, 190, 18) + ' ' + ell(721, 190, 18) + ' M693 190 L 703 190', INK, 5, '#dff3ff', tl)          # disguise glasses
popin(pg, 'M668 226 q 30 22 60 0 q -30 8 -60 0 Z', INK, 4, BROWN, tl + 0.05)                                 # fake moustache
pg.text('IMPOSTOR', 840, 330, 34, RED, at=tl + 0.1, rot=8)

# ---------------------------------------------------------------- page 5: outro
pg = Page(5); S = SEC['outro']['start']
pg.text('HOMEWORK:', PW/2, 150, 96, BLUE, at=cue('outro', 0, 'class'), rot=-2)
s1, _ = fit('WHY NUKE', 840, 150)
pg.text('WHY NUKE', PW/2, 310, s1, RED, at=cue('outro', 1, 'why'), rot=-1.5)
s2, _ = fit('THE MOON?', 820, 150)
pg.text('THE MOON?', PW/2, 458, s2, RED, at=cue('outro', 1, 'moon'), rot=1)
u = pg.path(squiggle(200, 750, 492, 9, 10), RED, 9)
tc = cue('outro', 1, 'comment')
op('set', '#'+u, tc, {'opacity': 1}); op('to', '#'+u, tc, {'strokeDashoffset': 0, 'duration': 0.3, 'ease': 'none'})
pg.text('answer in the comments', PW/2, 596, 52, GREEN, at=tc + 0.1, rot=-1)
greg.append((cue('outro', 1, 'moon'), 'tap', (PX + 270, PY + 478)))
pages.append((pg, 'outro'))
