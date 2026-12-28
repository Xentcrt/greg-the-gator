# Episode 28 boards. Runs inside engine/build.py (exec), so it uses the engine's helpers.

def popin(pg, d, color, w, fill, t, tr=''):
    i = pg.path(d, color, w, fill, tr)
    op('set', '#'+i, t, {'opacity': 1, 'strokeDashoffset': 0, 'fillOpacity': 1})
    op('fromTo', '#'+i, t, {'scale': 1, 'duration': 0.28, 'ease': 'back.out(3)'}, {'scale': 0.2, 'transformOrigin': '50% 50%'})
    return i


SKIN = '#f3c1a8'
GOLD = '#ffc928'
BEARD = '#8a5a2b'
FUR = '#5c3d1e'
HATR = '#c92a2a'
SHRIMP = '#ff8a5c'
SEA = '#a5d8ff'
BUBBLE = '#fff3bf'
SUNC = '#ffd43b'
BEAN = '#6b3e1f'
BUNNY = '#e9ecef'
EARS = '#ffc9d6'
OCEAN = '#a5d8ff'
LAND = '#8ce99a'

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
pg.text('(100% true. 0% useful.)', PW/2, 602, 50, GREEN, at=cue('intro', 0, 'beards'), rot=-1)
greg.append((cue('intro', 0, 'tax'), 'tap', (PX + 300, PY + 500)))
pages.append((pg, 'intro'))

# ---------------------------------------------------------------- page 1: beard tax
pg, S = fact_page(1, 'beard', 'FACT #1', '1698: RUSSIA TAXED BEARDS', 'PAYERS GOT A BEARD TOKEN', cue('beard', 0, 'taxed'), cue('beard', 1, 'token'))
pg.draw(G([('M220 130 C 220 70, 380 70, 380 130 L 380 150 L 220 150 Z', INK, 6, FUR, 0.6),          # fur hat
           ('M240 104 L 360 104 L 360 140 L 240 140 Z', INK, 4, HATR, 0.4),
           (ell(300, 200, 66, 60), INK, 6, SKIN, 0.8),                                              # face
           ('M240 210 C 210 300, 250 400, 300 400 C 350 400, 390 300, 360 210 C 340 240, 260 240, 240 210 Z', INK, 6, BEARD, 1),
           ('M262 190 l 0 4 M338 190 l 0 4', INK, 10, None, 0.1),
           ('M262 230 C 280 218, 300 226, 300 232 C 300 226, 320 218, 338 230', INK, 6, BEARD, 0.3),   # moustache
           ('M270 290 C 280 320, 300 340, 290 370 M330 290 C 320 320, 312 340, 316 370', '#5c3d1e', 4, None, 0.3)], 0, 0), S + 0.1, 1.0)
tb = cue('beard', 0, 'beards')
popin(pg, 'M400 300 L 470 270 L 520 290 L 520 330 L 470 350 Z', INK, 4, WHITE, tb)               # price tag on the beard
popin(pg, 'M360 310 L 400 310', INK, 3, None, tb)
pg.text('100', 474, 326, 38, RED, at=tb + 0.03, rot=-4, pop=False)
tt = cue('beard', 1, 'token')
popin(pg, ell(720, 220, 82), INK, 6, GOLD, tt)                                                     # the token
popin(pg, ell(720, 220, 64), '#c99a06', 4, None, tt + 0.02)
popin(pg, 'M690 200 C 680 250, 700 280, 720 280 C 740 280, 760 250, 750 200 C 740 215, 700 215, 690 200 Z', INK, 4, BEARD, tt + 0.04)
popin(pg, 'M690 196 l 0 3 M750 196 l 0 3', INK, 7, None, tt + 0.04)
pg.text('BEARD PASS', 720, 340, 36, BLUE, at=tt + 0.08, rot=-3, pop=False)
ts = cue('beard', 1, 'shave')
popin(pg, 'M540 120 L 610 170 M540 170 L 610 120', INK, 7, None, ts)                              # scissors
popin(pg, ell(528, 112, 14), INK, 5, RED, ts + 0.02)
popin(pg, ell(528, 178, 14), INK, 5, RED, ts + 0.02)
pg.text('SNIP?', 870, 120, 40, RED, at=ts + 0.05, rot=6, pop=True)

# ---------------------------------------------------------------- page 2: pistol shrimp
pg, S = fact_page(2, 'shrimp', 'FACT #2', 'PISTOL SHRIMP SNAP BUBBLES', 'HIT NEARLY SUN-SURFACE HEAT', cue('shrimp', 0, 'snaps'), cue('shrimp', 1, 'hot'))
pg.draw(G([('M30 390 C 140 370, 220 410, 330 390 C 440 370, 520 410, 630 390 C 740 370, 820 410, 910 390', SEA, 6, None, 0.5),
           ('M80 300 C 90 240, 170 220, 240 240 C 290 254, 310 290, 300 320 C 250 340, 150 340, 80 300 Z', INK, 6, SHRIMP, 1),   # body
           ('M120 252 L 130 320 M170 240 L 175 330 M220 244 L 220 330', '#d9480f', 4, None, 0.3),
           ('M80 300 L 40 270 L 50 310 L 40 340 Z', INK, 5, SHRIMP, 0.3),                       # tail
           ('M270 250 C 300 200, 360 190, 380 210', INK, 3, None, 0.2),                           # antennae
           ('M280 250 C 320 160, 400 150, 420 160', INK, 3, None, 0.2),
           ('M268 268 l 0 3', INK, 10, None, 0.1),
           ('M290 300 C 340 300, 360 280, 420 270 C 470 262, 500 280, 480 310 C 460 330, 360 330, 290 316 Z', INK, 6, SHRIMP, 0.8)], 0, 0), S + 0.1, 1.0)   # big claw
tb = cue('shrimp', 0, 'bubble')
popin(pg, ell(560, 290, 34), INK, 5, BUBBLE, tb)
popin(pg, 'M520 240 l -14 -16 M560 244 l 0 -22 M600 240 l 14 -16 M606 290 l 22 0', INK, 4, None, tb + 0.03)
pg.text('SNAP!', 560, 200, 44, RED, at=tb + 0.05, rot=-6, pop=True)
th = cue('shrimp', 1, 'sun')
popin(pg, ell(790, 200, 70), INK, 6, SUNC, th)                                                     # the sun
popin(pg, 'M790 110 l 0 -24 M870 200 l 24 0 M710 200 l -24 0 M846 144 l 16 -16 M734 144 l -16 -16 M846 256 l 16 16 M734 256 l -16 16', AMBER, 6, None, th + 0.02)
popin(pg, 'M770 190 l 0 3 M810 190 l 0 3', INK, 8, None, th + 0.03)
popin(pg, 'M770 226 C 785 214, 800 214, 812 226', INK, 4, None, th + 0.03)                       # worried sun
pg.text('=', 680, 310, 60, INK, at=th + 0.05, rot=0, pop=False)
pg.text('sun gun', 800, 350, 40, GREEN, at=cue('shrimp', 1, 'gun'), rot=-3, pop=False)

# ---------------------------------------------------------------- page 3: cocoa bean money
pg, S = fact_page(3, 'cocoa', 'FACT #3', 'AZTECS PAID IN COCOA BEANS', 'A RABBIT COST 30 BEANS', cue('cocoa', 0, 'paid'), cue('cocoa', 1, 'rabbit'))
beans = ''.join(ell(x, y, 22, 14) for x, y in [(120, 360), (170, 372), (220, 358), (145, 336), (195, 340), (170, 312)])
pg.draw(G([('M60 390 L 280 390 L 260 300 L 80 300 Z', INK, 6, '#c08a52', 0.8),                    # basket
           ('M90 330 L 250 330 M84 360 L 256 360', '#8a5a2b', 4, None, 0.3),
           (beans, INK, 4, BEAN, 1)], 0, 0), S + 0.1, 0.9)
tc = cue('cocoa', 0, 'cocoa')
pg.text('$$$', 170, 200, 54, GREEN, at=tc, rot=-5, pop=True)
tr = cue('cocoa', 1, 'rabbit')
popin(pg, ell(560, 310, 80, 62), INK, 6, BUNNY, tr)                                                # bunny body
popin(pg, ell(640, 240, 46, 40), INK, 6, BUNNY, tr + 0.02)                                        # head
popin(pg, 'M624 210 C 610 140, 630 110, 640 120 C 650 140, 644 180, 640 206 Z', INK, 5, EARS, tr + 0.03)
popin(pg, 'M650 206 C 660 140, 690 120, 694 134 C 696 160, 676 190, 662 212 Z', INK, 5, EARS, tr + 0.03)
popin(pg, 'M650 236 l 0 3', INK, 9, None, tr + 0.04)
popin(pg, ell(684, 250, 6), INK, 3, EARS, tr + 0.04)
popin(pg, 'M720 170 L 830 170 L 860 200 L 830 230 L 720 230 Z', INK, 4, WHITE, tr + 0.05)        # price tag
pg.text('30', 790, 218, 44, RED, at=tr + 0.07, rot=-3, pop=False)
popin(pg, ell(840, 280, 18, 12), INK, 3, BEAN, tr + 0.08)
pg.text('no refunds', 760, 360, 34, BLUE, at=cue('cocoa', 1, 'chocolate'), rot=-3, pop=False)

# ---------------------------------------------------------------- page 4: Kiribati, all four hemispheres
pg, S = fact_page(4, 'kiri', 'FACT #4', 'KIRIBATI SITS IN ALL FOUR', 'HEMISPHERES OF THE EARTH', cue('kiri', 0, 'kiribati'), cue('kiri', 1, 'north'))
pg.draw(G([(ell(300, 240, 150), INK, 7, OCEAN, 1),
           ('M150 240 L 450 240', RED, 5, None, 0.4),                                             # equator
           ('M300 90 L 300 390', BLUE, 5, None, 0.4),                                             # 180th meridian
           (ell(250, 170, 34, 20), INK, 4, LAND, 0.2), (ell(380, 320, 30, 16), INK, 4, LAND, 0.2)], 0, 0), S + 0.1, 1.0)
tk = cue('kiri', 0, 'hemispheres')
for k, (x, y) in enumerate([(280, 222), (322, 222), (280, 260), (322, 260)]):
    popin(pg, ell(x, y, 10, 7), INK, 3, GOLD, tk + 0.03 * k)                                     # islands in each quarter
popin(pg, 'M490 240 L 570 240 M550 220 L 570 240 L 550 260', INK, 6, None, tk + 0.12)
tn = cue('kiri', 1, 'north')
pg.text('N', 760, 120, 52, RED, at=tn, rot=-3, pop=True)
pg.text('S', 760, 380, 52, RED, at=cue('kiri', 1, 'south'), rot=3, pop=True)
pg.text('E', 880, 250, 52, BLUE, at=cue('kiri', 1, 'east'), rot=-3, pop=True)
pg.text('W', 640, 250, 52, BLUE, at=cue('kiri', 1, 'west'), rot=3, pop=True)
tg = cue('kiri', 1, 'greedy')
popin(pg, ell(760, 240, 46), INK, 5, GOLD, tg)
popin(pg, 'M742 230 l 0 3 M778 230 l 0 3', INK, 8, None, tg + 0.02)
popin(pg, 'M738 256 C 752 270, 768 270, 782 256', INK, 4, None, tg + 0.02)
pg.text('MINE', 880, 130, 30, GREEN, at=tg + 0.05, rot=-4, pop=False)

# ---------------------------------------------------------------- page 5: outro
pg = Page(5); S = SEC['outro']['start']
pg.text('HOMEWORK:', PW/2, 150, 96, BLUE, at=cue('outro', 0, 'class'), rot=-2)
s1, _ = fit('PAY THE BEARD', 840, 150)
pg.text('PAY THE BEARD', PW/2, 310, s1, RED, at=cue('outro', 1, 'pay'), rot=-1.5)
s2, _ = fit('TAX, OR SHAVE?', 820, 150)
pg.text('TAX, OR SHAVE?', PW/2, 458, s2, RED, at=cue('outro', 1, 'tax'), rot=1)
u = pg.path(squiggle(200, 750, 492, 9, 10), RED, 9)
tco = cue('outro', 1, 'comment')
op('set', '#'+u, tco, {'opacity': 1}); op('to', '#'+u, tco, {'strokeDashoffset': 0, 'duration': 0.3, 'ease': 'none'})
pg.text('answer in the comments', PW/2, 596, 52, GREEN, at=tco + 0.1, rot=-1)
greg.append((cue('outro', 1, 'tax'), 'tap', (PX + 270, PY + 478)))
pages.append((pg, 'outro'))
