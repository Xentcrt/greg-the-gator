# Episode 14 boards. Runs inside engine/build.py (exec), so it uses the engine's helpers:
# Page, fact_page, G, GX, ell, squiggle, cue, op, sfx, greg, pages, SEC, fit and the colour constants.
import math

def popin(pg, d, color, w, fill, t, tr=''):
    i = pg.path(d, color, w, fill, tr)
    op('set', '#'+i, t, {'opacity': 1, 'strokeDashoffset': 0, 'fillOpacity': 1})
    op('fromTo', '#'+i, t, {'scale': 1, 'duration': 0.28, 'ease': 'back.out(3)'}, {'scale': 0.2, 'transformOrigin': '50% 50%'})
    return i

SKIN = '#ffd9b3'
WATER = '#bfe6f7'
SHELL = '#e8d3a3'
NUT = '#8cc63f'
FLAME = '#ff7a1a'
PINE = '#2f7a30'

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
pg.text('(100% true. 0% useful.)', PW/2, 602, 50, GREEN, at=cue('intro', 0, 'hiccups'), rot=-1)
greg.append((cue('intro', 0, 'years'), 'tap', (PX + 300, PY + 500)))
pages.append((pg, 'intro'))

# ---------------------------------------------------------------- page 1: Charles Osborne, hiccups 1922-1990
pg, S = fact_page(1, 'hiccups', 'FACT #1', 'CHARLES OSBORNE HAD THE', 'HICCUPS FOR 68 YEARS', cue('hiccups', 0, 'charles'), cue('hiccups', 0, 'stopped'))
def face(x, y, old=False):
    parts = [(ell(x, y, 62, 70), INK, 6, SKIN, 1),
             ('M%d %d l 0 1 M%d %d l 0 1' % (x - 22, y - 12, x + 22, y - 12), INK, 10, None, 0.1),
             (ell(x, y + 32, 14, 12), INK, 5, '#7a1a26', 0.3)]                                     # "hic" mouth
    if old:
        parts += [('M%d %d C %d %d, %d %d, %d %d Z' % (x - 56, y + 20, x - 40, y + 120, x + 40, y + 120, x + 56, y + 20), INK, 5, WHITE, 0.6),  # white beard
                  (ell(x, y + 32, 14, 12), INK, 5, '#7a1a26', 0.2),
                  ('M%d %d q 22 -18 44 0 M%d %d q 22 -18 44 0' % (x - 44, y - 40, x, y - 40), INK, 4, None, 0.2)]          # wrinkly brows
    else:
        parts += [('M%d %d C %d %d, %d %d, %d %d' % (x - 60, y - 30, x - 40, y - 90, x + 40, y - 90, x + 60, y - 30), INK, 6, BROWN, 0.5)]  # hair
    return G(parts, 0, 0)
t0 = cue('hiccups', 0, 'charles')
pg.draw(face(180, 240), t0 - 0.1, 0.8)
pg.text('1922', 180, 380, 44, PURPLE, at=cue('hiccups', 0, 'nineteen'), rot=-4)
popin(pg, 'M290 250 L 560 250 M530 226 L 562 250 L 530 274', INK, 7, None, cue('hiccups', 0, 'stopped') - 0.3)  # arrow of time
td = cue('hiccups', 0, 'stopped')
pg.draw(face(700, 220, old=True), td - 0.1, 0.8)
pg.text('1990', 700, 380, 44, PURPLE, at=td + 0.6, rot=4)
th = cue('hiccups', 1, 'hic')
for k, (x, y, r) in enumerate(((310, 130, -10), (430, 100, 6), (560, 150, -4), (850, 110, 8))):
    pg.text('HIC!', x, y, 40, RED, at=th - 0.3 + 0.15 * k, rot=r)
pg.text('68 YRS', 425, 330, 40, GREEN, at=cue('hiccups', 1, 'sixty'), rot=-3)

# ---------------------------------------------------------------- page 2: mantis shrimp smashes aquarium glass
pg, S = fact_page(2, 'mantis', 'FACT #2', 'A MANTIS SHRIMP CAN PUNCH', 'HARD ENOUGH TO BREAK GLASS', cue('mantis', 0, 'mantis'), cue('mantis', 0, 'glass'))
tank = G([('M80 120 L 620 120 L 620 400 L 80 400 Z', INK, 7, WATER, 1),
          ('M80 150 q 30 -12 60 0 q 30 12 60 0 q 30 -12 60 0 q 30 12 60 0 q 30 -12 60 0 q 30 12 60 0 q 30 -12 60 0 q 30 12 60 0 q 30 -12 60 0', BLUE, 4, None, 0.5),
          ('M120 400 C 110 360, 140 340, 120 300 M170 400 C 180 370, 150 350, 170 320', PINE, 5, None, 0.4)], 0, 0)
pg.draw(tank, S + 0.05, 0.7)
tm = cue('mantis', 0, 'mantis')
shrimp = G([('M220 330 C 240 260, 340 250, 420 270 C 470 280, 500 300, 520 320 C 470 340, 360 350, 220 330 Z', INK, 6, '#3fb27f', 1),   # body
            ('M280 280 l 6 50 M330 270 l 4 66 M380 272 l 2 68 M430 282 l 0 54', INK, 4, None, 0.3),                         # segments
            ('M220 330 l -40 -30 l 10 40 l -30 20 Z', INK, 5, FLAME, 0.3),                                                   # tail fan
            (ell(510, 280, 12), INK, 4, '#e83f8a', 0.2), (ell(530, 268, 12), INK, 4, '#e83f8a', 0.2),                      # stalk eyes
            ('M510 268 l 0 1 M530 256 l 0 1', INK, 8, None, 0.1)], 0, 0)
pg.draw(shrimp, tm - 0.1, 0.9)
tg = cue('mantis', 0, 'smash')
glove = popin(pg, 'M520 320 C 560 290, 610 296, 606 330 C 610 366, 560 370, 530 350 Z', INK, 5, RED, tg - 0.15)          # boxing glove
popin(pg, 'M620 250 L 660 210 L 650 260 L 700 250 L 660 290 L 700 320 L 650 310 L 670 360', INK, 5, None, tg + 0.1)       # crack
popin(pg, 'M620 330 L 690 300 M620 330 L 700 360', INK, 4, None, tg + 0.2)
pg.text('POW!', 790, 200, 64, AMBER, at=tg, rot=8)
tj = cue('mantis', 1, 'jar')
jar = G([('M760 300 L 760 390 C 760 400, 880 400, 880 390 L 880 300 Z', INK, 5, '#f4f4f4', 1),
         ('M750 280 L 890 280 L 890 304 L 750 304 Z', INK, 5, PURPLE, 0.4)], 0, 0)
pg.draw(jar, tj - 0.3, 0.5)
pg.text('(you)', 820, 350, 30, BLUE, at=tj + 0.1, rot=-4, pop=False)

# ---------------------------------------------------------------- page 3: piles of pistachios can self-ignite
pg, S = fact_page(3, 'pistachio', 'FACT #3', 'PILES OF PISTACHIOS CAN', 'CATCH FIRE BY THEMSELVES', cue('pistachio', 0, 'pistachios'), cue('pistachio', 0, 'fire'))
tp = cue('pistachio', 0, 'piles')
nuts = [(300, 370), (370, 372), (440, 370), (510, 372), (580, 370), (335, 330), (405, 330), (475, 330), (545, 330), (370, 290), (440, 290), (510, 290), (440, 252)]
for k, (x, y) in enumerate(nuts):
    popin(pg, ell(x, y, 34, 22), INK, 5, SHELL, tp + 0.05 * k)
    popin(pg, ell(x + 6, y - 2, 12, 9), INK, 3, NUT, tp + 0.05 * k + 0.05)
tf = cue('pistachio', 0, 'fire')
for k, x in enumerate((330, 400, 470, 540)):
    popin(pg, 'M%d 250 C %d 200, %d 190, %d 140 C %d 180, %d 170, %d 120 C %d 180, %d 210, %d 250 Z' % (x - 30, x - 40, x - 10, x - 6, x + 6, x + 14, x + 26, x + 46, x + 40, x + 30), RED, 5, FLAME, tf + 0.1 * k)
pg.text('WHY?!', 160, 200, 50, RED, at=tf + 0.4, rot=-8)
tdg = cue('pistachio', 1, 'dangerous')
popin(pg, 'M780 120 L 880 290 L 680 290 Z', INK, 6, AMBER, tdg)                                    # danger sign
pg.text('!', 780, 270, 90, INK, at=tdg + 0.1, rot=0, pop=False)
tps = cue('pistachio', 1, 'psycho')
popin(pg, 'M420 236 l 14 8 M460 236 l -14 8', INK, 5, None, tps)                                    # angry brows on the top nut
pg.text('psycho', 780, 350, 40, PURPLE, at=tps, rot=5)

# ---------------------------------------------------------------- page 4: Boring, Oregon is paired with Dull, Scotland
pg, S = fact_page(4, 'boring', 'FACT #4', 'BORING, OREGON IS PAIRED', 'WITH DULL, SCOTLAND', cue('boring', 0, 'town'), cue('boring', 0, 'dull'))
ground = G([('M20 390 L 900 390', INK, 6, None, 1)], 0, 0)
pg.draw(ground, S + 0.05, 0.4)
tb = cue('boring', 0, 'boring')
sign1 = G([('M200 390 L 200 200', INK, 8, None, 0.4), ('M80 140 L 320 140 L 320 210 L 80 210 Z', INK, 6, GREEN, 1),
           ('M90 390 L 120 300 L 150 390 Z M80 330 L 120 250 L 160 330 Z', INK, 5, PINE, 0.5)], 0, 0)          # sign + pine tree
pg.draw(sign1, tb - 0.2, 0.7)
pg.text('BORING', 200, 188, 46, WHITE, at=tb + 0.3, rot=0, pop=False)
pg.text('OR', 280, 260, 30, GREEN, at=tb + 0.4, rot=0, pop=False)
td = cue('boring', 0, 'dull')
sign2 = G([('M720 390 L 720 200', INK, 8, None, 0.4), ('M610 140 L 830 140 L 830 210 L 610 210 Z', INK, 6, BLUE, 1),
           ('M812 390 l 0 -20 M856 390 l 0 -20', INK, 6, None, 0.1),
           (ell(834, 340, 46, 32), INK, 5, '#eeeeee', 0.4),
           (ell(884, 318, 18, 15), INK, 5, '#444444', 0.2),
           ('M880 316 q 6 -4 12 0', WHITE, 3, None, 0.1)], 0, 0)  # sign + bored sheep (half-closed eyes)
pg.draw(sign2, td - 0.2, 0.7)
pg.text('DULL', 720, 188, 50, WHITE, at=td + 0.3, rot=0, pop=False)
pg.text('SCOT', 640, 260, 30, BLUE, at=td + 0.4, rot=0, pop=False)
tpd = cue('boring', 0, 'paired')
popin(pg, 'M460 300 C 400 250, 400 200, 440 200 C 460 200, 460 220, 460 230 C 460 220, 460 200, 480 200 C 520 200, 520 250, 460 300 Z', INK, 5, '#f7a1c0', tpd)  # heart
tz = cue('boring', 1, 'partners')
for k, (x, y, s) in enumerate(((420, 150, 30), (470, 120, 40), (530, 90, 50))):
    pg.text('z', x, y, s, PURPLE, at=tz + 0.12 * k, rot=-8)
pg.text('BFFs', 460, 350, 40, RED, at=cue('boring', 1, 'like'), rot=-4)

# ---------------------------------------------------------------- page 5: outro
pg = Page(5); S = SEC['outro']['start']
pg.text('HOMEWORK:', PW/2, 150, 96, BLUE, at=cue('outro', 0, 'class'), rot=-2)
s1, _ = fit('HOW MANY YEARS', 840, 150)
pg.text('HOW MANY YEARS', PW/2, 310, s1, RED, at=cue('outro', 1, 'how'), rot=-1.5)
s2, _ = fit('DID HE HICCUP?', 820, 150)
pg.text('DID HE HICCUP?', PW/2, 458, s2, RED, at=cue('outro', 1, 'hiccup'), rot=1)
u = pg.path(squiggle(200, 750, 492, 9, 10), RED, 9)
tc = cue('outro', 1, 'comment')
op('set', '#'+u, tc, {'opacity': 1}); op('to', '#'+u, tc, {'strokeDashoffset': 0, 'duration': 0.3, 'ease': 'none'})
pg.text('answer in the comments', PW/2, 596, 52, GREEN, at=tc + 0.1, rot=-1)
greg.append((cue('outro', 1, 'hiccup'), 'tap', (PX + 270, PY + 478)))
pages.append((pg, 'outro'))
