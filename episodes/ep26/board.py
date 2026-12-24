# Episode 26 boards. Runs inside engine/build.py (exec), so it uses the engine's helpers.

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
pg.text('(100% true. 0% useful.)', PW/2, 602, 50, GREEN, at=cue('intro', 0, 'soccer'), rot=-1)
greg.append((cue('intro', 0, 'stopped'), 'tap', (PX + 300, PY + 500)))
pages.append((pg, 'intro'))



KHAKI = '#b5a36a'
FELD = '#7d8a7a'
BALLW = '#ffffff'
ROAD = '#5c636a'
CRAB = '#e03131'
CARROT = '#ff8c1a'
LEAF = '#37b24d'
NIGHT = '#1d2350'
MOON = '#ffe066'
DISH = '#ced4da'
FUZZ = '#c9a27a'

def soldier(pg, x, coat, helmet, t, face=1):
    popin(pg, f'M{x-18} 398 L {x-12} 330 L {x+12} 330 L {x+18} 398', INK, 7, None, t)
    popin(pg, f'M{x-30} 334 C {x-34} 282, {x-16} 262, {x} 262 C {x+16} 262, {x+34} 282, {x+30} 334 Z', INK, 6, coat, t + 0.02)
    popin(pg, ell(x, 232, 26), INK, 5, SKIN, t + 0.03)
    if helmet == 'brodie':
        popin(pg, f'M{x-40} 222 L {x+40} 222 C {x+30} 190, {x-30} 190, {x-40} 222 Z', INK, 5, KHAKI, t + 0.04)
    else:
        popin(pg, f'M{x-28} 222 C {x-28} 196, {x+28} 196, {x+28} 222 Z M{x} 198 L {x} 176', INK, 5, FELD, t + 0.04)
    popin(pg, f'M{x-10} 244 C {x-4} 252, {x+4} 252, {x+10} 244', INK, 4, None, t + 0.05)       # smile
    popin(pg, f'M{x-9} 230 l 0 3 M{x+9} 230 l 0 3', INK, 8, None, t + 0.05)

# ---------------------------------------------------------------- page 1: Christmas truce soccer
pg, S = fact_page(1, 'truce', 'FACT #1', '1914: WWI ENEMIES CALLED', 'A TRUCE AND PLAYED SOCCER', cue('truce', 0, 'truce'), cue('truce', 1, 'soccer'))
pg.draw(G([('M30 400 L 910 400', INK, 5, None, 0.2),
           ('M40 360 L 40 300 M140 360 L 140 300 M40 320 C 60 300, 80 340, 100 316 C 116 300, 130 330, 140 320 M40 344 C 60 324, 80 364, 100 340 C 116 324, 130 354, 140 344', INK, 5, None, 0.5),
           ('M800 360 L 800 300 M900 360 L 900 300 M800 320 C 820 300, 840 340, 860 316 C 876 300, 890 330, 900 320 M800 344 C 820 324, 840 364, 860 340 C 876 324, 890 354, 900 344', INK, 5, None, 0.5),
           ('M440 130 L 500 130 L 470 90 Z M440 160 L 500 160 L 470 116 Z', INK, 4, LEAF, 0.4),
           ('M462 160 L 478 160 L 478 176 L 462 176 Z', INK, 3, BROWN, 0.1)], 0, 0), S + 0.1, 0.8)
soldier(pg, 260, KHAKI, 'brodie', cue('truce', 0, 'british'))
soldier(pg, 680, FELD, 'pickel', cue('truce', 0, 'german'))
tb = cue('truce', 1, 'soccer')
popin(pg, ell(470, 370, 26), INK, 5, BALLW, tb)
popin(pg, 'M460 358 l 10 -6 l 10 6 l -3 12 l -14 0 Z', INK, 3, INK, tb + 0.02)
popin(pg, 'M290 300 L 340 270 M650 300 L 600 270', INK, 8, None, tb + 0.04)                              # arms up
tm = cue('truce', 1, 'merry')
popin(pg, 'M560 96 L 900 96 L 900 170 L 560 170 Z', INK, 5, WHITE, tm)
pg.text('SCORE: ? - ?', 730, 150, 44, RED, at=tm + 0.03, rot=-2, pop=False)

# ---------------------------------------------------------------- page 2: red crabs shut roads
pg, S = fact_page(2, 'crab', 'FACT #2', 'MILLIONS OF RED CRABS', 'SHUT ROADS ON CHRISTMAS ISLAND', cue('crab', 0, 'millions'), cue('crab', 1, 'shut'))
pg.draw(G([('M30 300 L 910 300 L 910 400 L 30 400 Z', INK, 5, ROAD, 1),
           ('M60 350 L 130 350 M200 350 L 270 350 M340 350 L 410 350 M480 350 L 550 350 M620 350 L 690 350 M760 350 L 830 350', MOON, 7, None, 0.4)], 0, 0), S + 0.1, 0.7)
tc = cue('crab', 0, 'crabs')
for k, (x, y, s) in enumerate(((140, 250, 1.0), (300, 230, 1.3), (470, 260, 0.9), (120, 340, 0.8), (420, 345, 0.8))):
    popin(pg, ell(x, y, 40 * s, 26 * s), INK, 5, CRAB, tc + 0.05 * k)
    popin(pg, f'M{x-30*s} {y-20*s} L {x-50*s} {y-46*s} M{x+30*s} {y-20*s} L {x+50*s} {y-46*s}', INK, 5, None, tc + 0.05 * k + 0.01)
    popin(pg, ell(x - 52 * s, y - 52 * s, 11 * s), INK, 4, CRAB, tc + 0.05 * k + 0.02)
    popin(pg, ell(x + 52 * s, y - 52 * s, 11 * s), INK, 4, CRAB, tc + 0.05 * k + 0.02)
    popin(pg, f'M{x-10*s} {y-8*s} l 0 3 M{x+10*s} {y-8*s} l 0 3', INK, 7, None, tc + 0.05 * k + 0.03)
tr = cue('crab', 1, 'roads')
popin(pg, 'M640 296 L 650 250 L 700 230 L 780 230 L 820 256 L 860 262 L 864 296 Z', INK, 6, '#4dabf7', tr)   # stopped car
popin(pg, ell(690, 300, 18), INK, 5, INK, tr + 0.02)
popin(pg, ell(820, 300, 18), INK, 5, INK, tr + 0.02)
pg.text('...', 880, 220, 50, INK, at=tr + 0.05, rot=0, pop=False)
tw = cue('crab', 1, 'way')
popin(pg, 'M560 120 L 540 140 L 540 170 L 560 190 L 590 190 L 610 170 L 610 140 L 590 120 Z', INK, 5, CRAB, tw)  # stop sign
popin(pg, 'M575 190 L 575 250', INK, 6, None, tw + 0.02)
pg.text('STOP', 575, 166, 22, WHITE, at=tw + 0.04, rot=0, pop=False)
pg.text('crabs first', 760, 140, 40, GREEN, at=tw + 0.06, rot=-3, pop=False)

# ---------------------------------------------------------------- page 3: carrot night vision myth
pg, S = fact_page(3, 'carrot', 'FACT #3', 'WWII BRITAIN CLAIMED CARROTS', 'GAVE PILOTS NIGHT VISION', cue('carrot', 0, 'britain'), cue('carrot', 0, 'night'))
pg.draw(G([('M40 90 L 420 90 L 420 400 L 40 400 Z', INK, 5, NIGHT, 1),
           ('M340 130 C 300 140, 300 200, 340 210 C 310 220, 270 180, 290 150 C 300 135, 320 128, 340 130 Z', INK, 3, MOON, 0.3),
           ('M90 130 l 0 3 M160 170 l 0 3 M230 120 l 0 3 M110 250 l 0 3 M380 260 l 0 3', MOON, 9, None, 0.2),
           ('M160 180 C 200 170, 260 170, 300 180 L 236 386 L 224 386 Z', INK, 6, CARROT, 0.9),
           ('M190 270 L 214 276 M250 300 L 272 294 M222 340 L 240 344', '#c25a00', 4, None, 0.2),
           ('M230 180 C 210 150, 200 130, 210 110 M230 180 C 230 150, 236 120, 250 104 M230 180 C 250 160, 270 150, 286 150', LEAF, 7, None, 0.3)], 0, 0), S + 0.1, 0.9)
tp = cue('carrot', 0, 'pilots')
popin(pg, ell(200, 230, 22, 16), INK, 5, LEAF, tp)                                                       # night goggles
popin(pg, ell(262, 230, 22, 16), INK, 5, LEAF, tp + 0.02)
popin(pg, 'M222 230 L 240 230', INK, 5, None, tp + 0.02)
popin(pg, ell(200, 230, 9), INK, 2, MOON, tp + 0.03)
popin(pg, ell(262, 230, 9), INK, 2, MOON, tp + 0.03)
tb = cue('carrot', 1, 'bullshit')
pg.text('FAKE!', 230, 330, 64, RED, at=tb, rot=-10, pop=True)
tr = cue('carrot', 1, 'radar')
popin(pg, 'M560 390 L 600 300 L 640 390 Z', INK, 6, DISH, tr)                                             # radar dish
popin(pg, 'M520 250 C 540 330, 650 340, 690 270 Z', INK, 6, DISH, tr + 0.02)
popin(pg, 'M605 300 L 640 240', INK, 5, None, tr + 0.03)
popin(pg, 'M700 220 C 720 236, 720 260, 704 276 M730 196 C 760 224, 760 272, 734 300 M760 172 C 800 212, 800 284, 764 324', GREEN, 6, None, tr + 0.05)
pg.text('SECRET', 640, 140, 44, BLUE, at=tr + 0.06, rot=-3, pop=False)
pg.text('mom lied', 820, 380, 34, RED, at=cue('carrot', 1, 'lied'), rot=-4, pop=False)

# ---------------------------------------------------------------- page 4: goosebumps fluff fur you don't have
pg, S = fact_page(4, 'goose', 'FACT #4', 'GOOSEBUMPS TRY TO FLUFF UP', "FUR YOU DON'T EVEN HAVE", cue('goose', 0, 'goosebumps'), cue('goose', 1, 'fur'))
pg.draw(G([('M40 300 C 120 250, 300 240, 420 250 L 420 350 C 300 360, 120 360, 40 330 Z', INK, 7, SKIN, 1),
           ('M420 250 C 470 250, 490 290, 470 320 C 460 345, 440 350, 420 350', INK, 7, SKIN, 0.4)], 0, 0), S + 0.1, 0.8)
tg = cue('goose', 0, 'body')
for k, (x, y) in enumerate(((90, 300), (140, 290), (190, 296), (240, 286), (290, 296), (340, 284), (380, 300), (120, 320), (220, 318), (320, 320))):
    popin(pg, ell(x, y, 7), INK, 3, '#e9a58a', tg + 0.02 * k)
tf = cue('goose', 0, 'fluff')
popin(pg, 'M190 286 L 186 236 M240 276 L 244 226 M290 286 L 288 238', INK, 5, None, tf)                  # three sad hairs
pg.text('3 hairs', 240, 200, 36, GREEN, at=tf + 0.04, rot=-3, pop=False)
tc = cue('goose', 1, 'have')
popin(pg, 'M560 390 C 520 380, 520 300, 560 270 C 530 240, 560 200, 600 220 C 620 180, 680 180, 700 220 C 740 200, 770 240, 740 270 C 780 300, 780 380, 740 390 Z', INK, 6, FUZZ, tc)   # puffed cat
popin(pg, 'M600 230 L 590 170 L 630 210 M700 230 L 710 170 L 670 210', INK, 5, FUZZ, tc + 0.02)
popin(pg, ell(625, 260, 12), INK, 4, WHITE, tc + 0.03)
popin(pg, ell(675, 260, 12), INK, 4, WHITE, tc + 0.03)
popin(pg, 'M625 262 l 0 3 M675 262 l 0 3', INK, 8, None, tc + 0.04)
popin(pg, 'M640 300 C 646 292, 654 292, 660 300', INK, 4, None, tc + 0.04)
pg.text('like this', 820, 200, 36, BLUE, at=tc + 0.05, rot=4, pop=False)
pg.text('DUMBASS', 240, 140, 52, RED, at=cue('goose', 1, 'dumbass'), rot=-5, pop=False)

# ---------------------------------------------------------------- page 5: outro
pg = Page(5); S = SEC['outro']['start']
pg.text('HOMEWORK:', PW/2, 150, 96, BLUE, at=cue('outro', 0, 'class'), rot=-2)
s1, _ = fit('WHO WON THE', 840, 150)
pg.text('WHO WON THE', PW/2, 310, s1, RED, at=cue('outro', 1, 'who'), rot=-1.5)
s2, _ = fit('SOCCER GAME?', 820, 150)
pg.text('SOCCER GAME?', PW/2, 458, s2, RED, at=cue('outro', 1, 'soccer'), rot=1)
u = pg.path(squiggle(200, 750, 492, 9, 10), RED, 9)
tco = cue('outro', 1, 'comment')
op('set', '#'+u, tco, {'opacity': 1}); op('to', '#'+u, tco, {'strokeDashoffset': 0, 'duration': 0.3, 'ease': 'none'})
pg.text('answer in the comments', PW/2, 596, 52, GREEN, at=tco + 0.1, rot=-1)
greg.append((cue('outro', 1, 'soccer'), 'tap', (PX + 270, PY + 478)))
pages.append((pg, 'outro'))
