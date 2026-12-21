# Episode 24 boards. Runs inside engine/build.py (exec), so it uses the engine's helpers.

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
pg.text('(100% true. 0% useful.)', PW/2, 602, 50, GREEN, at=cue('intro', 0, 'accident'), rot=-1)
greg.append((cue('intro', 0, 'invaded'), 'tap', (PX + 300, PY + 500)))
pages.append((pg, 'intro'))

# ---------------------------------------------------------------- page 1: Swiss army invades Liechtenstein by accident
pg, S = fact_page(1, 'swiss', 'FACT #1', '2007: THE SWISS ARMY GOT LOST', 'AND INVADED LIECHTENSTEIN', cue('swiss', 0, 'swiss'), cue('swiss', 0, 'liechtenstein'))
pg.draw(G([('M30 400 L 200 150 L 290 260 L 420 110 L 560 300 L 640 210 L 760 330 L 840 200 L 910 290 L 910 400 Z', INK, 6, STONE, 1),
           ('M168 197 L 200 150 L 232 197 L 214 188 L 200 200 L 186 188 Z', INK, 4, SNOW, 0.2),
           ('M376 160 L 420 110 L 462 166 L 440 156 L 420 170 L 400 156 Z', INK, 4, SNOW, 0.2),
           ('M812 242 L 840 200 L 866 238 L 850 232 L 840 244 L 828 232 Z', INK, 4, SNOW, 0.2),
           ('M30 400 C 200 350, 700 350, 910 380 L 910 404 L 30 404 Z', INK, 5, GRASS, 0.5),
           ('M520 404 L 520 360 M520 340 L 520 300 M520 280 L 520 240', RED, 7, None, 0.3)], 0, 0), S + 0.1, 0.9)
pg.text('BORDER', 520, 226, 34, RED, at=S + 1.0, rot=-3, pop=False)
tm = cue('swiss', 0, 'marched')
def soldier(x, t):
    popin(pg, f'M{x-24} 392 L {x-14} 350 L {x+14} 350 L {x+26} 392', INK, 7, None, t)                    # legs mid-stride
    popin(pg, f'M{x-26} 352 C {x-30} 300, {x-20} 284, {x} 284 C {x+20} 284, {x+30} 300, {x+26} 352 Z', INK, 6, OLIVE, t + 0.02)
    popin(pg, ell(x, 262, 22), INK, 5, SKIN, t + 0.03)
    popin(pg, f'M{x-28} 256 C {x-26} 226, {x+26} 226, {x+28} 256 Z', INK, 5, OLIVE, t + 0.04)          # helmet
    popin(pg, f'M{x-14} 304 L {x+14} 304 L {x+14} 332 L {x-14} 332 Z', INK, 4, REDC, t + 0.05)        # red patch
    popin(pg, f'M{x} 309 L {x} 327 M{x-9} 318 L {x+9} 318', WHITE, 5, None, t + 0.06)
    popin(pg, f'M{x+6} 262 l 0 3', INK, 9, None, t + 0.06)
for k, x in enumerate((360, 440, 600)):
    soldier(x, tm + 0.08 * k)
tl = cue('swiss', 0, 'lost')
popin(pg, 'M232 300 L 316 292 L 320 352 L 236 360 Z', INK, 5, '#fff7d6', tl)                               # map, upside down
pg.text('dAM', 276, 336, 30, BLUE, at=tl + 0.02, rot=184, pop=False)
popin(pg, 'M316 320 L 340 316', INK, 8, None, tl + 0.03)
pg.text('?', 300, 266, 70, RED, at=tl + 0.05, rot=-8, pop=False)
tn = cue('swiss', 1, 'noticed')
popin(pg, 'M720 380 L 720 300 L 860 300 L 860 380 Z', INK, 6, '#e9dcc4', tn)                               # castle
popin(pg, 'M710 300 L 710 268 L 734 268 L 734 284 L 752 284 L 752 268 L 776 268 L 776 284 L 804 284 L 804 268 L 828 268 L 828 284 L 846 284 L 846 268 L 870 268 L 870 300 Z', INK, 6, '#e9dcc4', tn + 0.02)
popin(pg, 'M774 380 L 774 340 C 774 322, 806 322, 806 340 L 806 380 Z', INK, 5, BROWN, tn + 0.03)
pg.text('zzz', 800, 180, 56, BLUE, at=tn + 0.1, rot=-8, pop=False)
pg.text('nobody cared', 160, 140, 40, GREEN, at=cue('swiss', 1, 'invasion'), rot=-4, pop=False)

# ---------------------------------------------------------------- page 2: dung beetles steer by the Milky Way
pg, S = fact_page(2, 'beetle', 'FACT #2', 'DUNG BEETLES STEER BY', 'THE MILKY WAY', cue('beetle', 0, 'dung'), cue('beetle', 0, 'milky'))
pg.draw(G([('M30 96 L 910 96 L 910 404 L 30 404 Z', INK, 6, SKY, 1),
           ('M30 380 C 220 360, 700 360, 910 372 L 910 404 L 30 404 Z', INK, 5, '#c9a86a', 0.3)], 0, 0), S + 0.1, 0.5)
tw = cue('beetle', 0, 'milky')
popin(pg, 'M40 300 C 260 180, 560 130, 900 110 L 900 170 C 600 190, 300 250, 40 350 Z', '#c8b8ff', 3, '#6e63b8', tw - 0.15)
for x, y in ((120, 290), (230, 240), (330, 210), (420, 190), (520, 170), (610, 160), (700, 140), (800, 130), (180, 300), (470, 200), (660, 165), (860, 135)):
    popin(pg, f'M{x} {y} l 0 3', '#fff3b0', 9, None, tw)
tb = cue('beetle', 0, 'beetles')
popin(pg, ell(560, 322, 58), INK, 6, DUNG, tb)                                                           # dung ball
popin(pg, 'M526 300 C 540 296, 548 310, 560 304 M572 336 C 584 330, 590 344, 600 336', '#5a3a1e', 4, None, tb + 0.02)
popin(pg, 'M640 360 C 630 300, 680 270, 730 280 C 780 290, 800 330, 790 360 Z', INK, 6, BEETLE, tb + 0.04)  # beetle body
popin(pg, 'M712 284 L 714 358', INK, 4, None, tb + 0.05)
popin(pg, ell(806, 334, 26, 22), INK, 5, BEETLE, tb + 0.05)                                              # head
popin(pg, 'M650 360 L 616 380 M690 362 L 680 392 M760 362 L 772 392 M640 330 L 612 340', INK, 6, None, tb + 0.06)
popin(pg, 'M816 316 L 850 270 L 860 286', INK, 5, None, tb + 0.07)                                       # looking up
ts = cue('beetle', 1, 'stars')
popin(pg, 'M790 318 L 846 312 L 846 334 L 790 336 Z', INK, 4, INK, ts)                                   # tiny shades
pg.text('GPS: GALAXY', 300, 360, 40, '#ffe066', at=ts + 0.05, rot=-3, pop=False)
pg.text('you: lost in a parking lot', 300, 398, 28, GREEN, at=cue('beetle', 1, 'parking'), rot=0, pop=False)

# ---------------------------------------------------------------- page 3: pyramid builders paid in beer
pg, S = fact_page(3, 'beer', 'FACT #3', 'PYRAMID BUILDERS GOT', 'PAID IN BEER', cue('beer', 0, 'built'), cue('beer', 0, 'beer'))
pg.draw(G([('M60 400 L 300 120 L 540 400 Z', INK, 6, SAND, 1),
           ('M140 306 L 460 306 M100 354 L 500 354 M180 258 L 420 258 M220 210 L 380 210 M262 164 L 338 164', '#b98a2e', 4, None, 0.5),
           ('M200 354 L 200 400 M300 354 L 300 400 M400 354 L 400 400 M250 306 L 250 354 M350 306 L 350 354', '#b98a2e', 4, None, 0.3),
           (ell(140, 140, 36), INK, 5, GOLD, 0.3),
           ('M30 404 L 910 404', INK, 5, None, 0.2)], 0, 0), S + 0.1, 0.9)
tb = cue('beer', 0, 'paid')
popin(pg, 'M640 400 L 650 330 L 690 330 L 700 400', INK, 7, None, tb)                                    # worker
popin(pg, 'M630 332 C 626 280, 646 262, 670 262 C 694 262, 714 280, 710 332 Z', INK, 6, WHITE, tb + 0.02)
popin(pg, ell(670, 230, 30), INK, 5, '#c98d55', tb + 0.03)
popin(pg, 'M640 214 C 650 190, 690 190, 700 214 Z', INK, 5, '#4aa3e0', tb + 0.04)                         # headcloth
popin(pg, 'M656 240 C 664 250, 678 250, 686 240', INK, 4, None, tb + 0.05)
popin(pg, 'M708 290 L 744 270', INK, 14, None, tb + 0.05)
popin(pg, 'M740 220 L 820 220 L 814 330 L 746 330 Z', INK, 6, BEER, tb + 0.06)                          # giant mug
popin(pg, 'M736 226 C 726 196, 760 186, 776 200 C 790 182, 828 190, 824 226 Z', INK, 5, WHITE, tb + 0.07)
popin(pg, 'M816 240 C 860 240, 860 300, 812 300', INK, 7, None, tb + 0.08)
popin(pg, 'M760 250 l 0 50 M784 250 l 0 50', '#fff3b0', 4, None, tb + 0.09)
tj = cue('beer', 1, 'benefits')
popin(pg, 'M560 110 L 836 104 L 840 176 L 564 182 Z', INK, 5, '#fff7d6', tj)                             # payslip
pg.text('PAYSLIP: BEER', 697, 156, 34, BROWN, at=tj + 0.03, rot=-2, pop=False)
pg.text('dental: no', 850, 380, 30, GREEN, at=tj + 0.2, rot=-6, pop=False)

# ---------------------------------------------------------------- page 4: you can't breathe and swallow at the same time
pg, S = fact_page(4, 'swallow', 'FACT #4', "YOU CAN'T BREATHE AND", 'SWALLOW AT THE SAME TIME', cue('swallow', 0, 'breathe'), cue('swallow', 0, 'swallow'))
pg.draw(G([('M200 400 L 200 300 C 140 300, 110 250, 120 200 C 130 130, 190 96, 260 96 C 340 96, 380 150, 372 210 L 400 250 L 372 260 C 380 300, 350 320, 310 316 L 310 400 Z', INK, 6, SKIN, 1),
           ('M300 170 l 0 6', INK, 12, None, 0.1),
           ('M340 286 C 352 286, 360 280, 366 272', INK, 5, None, 0.1)], 0, 0), S + 0.1, 0.8)
tb = cue('swallow', 0, 'breathe')
popin(pg, 'M480 150 L 560 150 L 560 400 L 480 400 Z', INK, 6, '#9fd8e6', tb)                              # AIR pipe
pg.text('AIR', 520, 300, 34, BLUE, at=tb + 0.03, rot=-90, pop=False)
tw = cue('swallow', 0, 'swallow')
popin(pg, 'M620 150 L 700 150 L 700 400 L 620 400 Z', INK, 6, PINK, tw)                                  # FOOD pipe
pg.text('FOOD', 660, 300, 34, RED, at=tw + 0.03, rot=-90, pop=False)
ts = cue('swallow', 0, 'same')
popin(pg, 'M470 146 L 572 126 L 572 140 L 474 160 Z', INK, 5, REDC, ts)                                   # flap shuts the air pipe
popin(pg, 'M790 400 L 800 330 L 830 330 L 840 400', INK, 6, None, ts + 0.04)                             # tiny bouncer
popin(pg, 'M780 332 C 776 280, 796 266, 815 266 C 834 266, 854 280, 850 332 Z', INK, 6, INK, ts + 0.05)
popin(pg, ell(815, 240, 24), INK, 5, SKIN, ts + 0.06)
popin(pg, 'M796 234 L 834 234', INK, 9, None, ts + 0.07)
popin(pg, 'M730 120 L 900 120 L 900 196 L 730 196 Z', INK, 5, GOLD, ts + 0.08)
pg.text('ONE AT', 815, 152, 30, INK, at=ts + 0.1, pop=False)
pg.text('A TIME', 815, 186, 30, INK, at=ts + 0.1, pop=False)
pg.text('*gulp*', 420, 384, 32, GREEN, at=cue('swallow', 1, 'try'), rot=-6, pop=False)

# ---------------------------------------------------------------- page 5: outro
pg = Page(5); S = SEC['outro']['start']
pg.text('HOMEWORK:', PW/2, 150, 96, BLUE, at=cue('outro', 0, 'class'), rot=-2)
s1, _ = fit('HOW DO YOU INVADE', 840, 150)
pg.text('HOW DO YOU INVADE', PW/2, 310, s1, RED, at=cue('outro', 1, 'how'), rot=-1.5)
s2, _ = fit('BY ACCIDENT?', 820, 150)
pg.text('BY ACCIDENT?', PW/2, 458, s2, RED, at=cue('outro', 1, 'invade'), rot=1)
u = pg.path(squiggle(200, 750, 492, 9, 10), RED, 9)
tco = cue('outro', 1, 'comment')
op('set', '#'+u, tco, {'opacity': 1}); op('to', '#'+u, tco, {'strokeDashoffset': 0, 'duration': 0.3, 'ease': 'none'})
pg.text('answer in the comments', PW/2, 596, 52, GREEN, at=tco + 0.1, rot=-1)
greg.append((cue('outro', 1, 'invade'), 'tap', (PX + 270, PY + 478)))
pages.append((pg, 'outro'))
