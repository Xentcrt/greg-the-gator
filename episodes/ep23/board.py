# Episode 23 boards. Runs inside engine/build.py (exec), so it uses the engine's helpers.
import math

def popin(pg, d, color, w, fill, t, tr=''):
    i = pg.path(d, color, w, fill, tr)
    op('set', '#'+i, t, {'opacity': 1, 'strokeDashoffset': 0, 'fillOpacity': 1})
    op('fromTo', '#'+i, t, {'scale': 1, 'duration': 0.28, 'ease': 'back.out(3)'}, {'scale': 0.2, 'transformOrigin': '50% 50%'})
    return i


BONE = '#f4efdc'
GOLD = '#ffc928'
THRONE = '#b23a48'
SKIN = '#f3c1a8'
PINK = '#ff8fa3'
REDC = '#e5484d'
SKY = '#27326b'
WOOD = '#c98d55'
STEEL = '#c9cdd6'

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
pg.text('(100% true. 0% useful.)', PW/2, 602, 50, GREEN, at=cue('intro', 0, 'sued'), rot=-1)
greg.append((cue('intro', 0, 'dug'), 'tap', (PX + 300, PY + 500)))
pages.append((pg, 'intro'))

# ---------------------------------------------------------------- page 1: the Cadaver Synod
pg, S = fact_page(1, 'pope', 'FACT #1', '897 AD: DEAD POPE ON TRIAL', 'VERDICT: GUILTY', cue('pope', 0, 'pope'), cue('pope', 1, 'guilty'))
pg.draw(G([('M120 400 L 120 150 C 120 96, 340 96, 340 150 L 340 400 Z', INK, 6, THRONE, 1),                      # throne
           (ell(120, 138, 15), INK, 5, GOLD, 0.2), (ell(340, 138, 15), INK, 5, GOLD, 0.2),
           ('M168 400 C 160 320, 176 278, 230 274 C 284 278, 300 320, 292 400 Z', INK, 6, WHITE, 0.6),            # robe
           ('M218 276 L 218 400 L 242 400 L 242 276 Z', INK, 4, GOLD, 0.3),
           ('M92 318 L 168 318 L 168 340 L 92 340 Z M292 318 L 368 318 L 368 340 L 292 340 Z', INK, 5, GOLD, 0.3)], 0, 0), S + 0.1, 0.9)
tc = cue('pope', 0, 'corpse')
popin(pg, 'M184 214 C 184 164, 276 164, 276 214 C 276 238, 264 246, 258 250 L 256 274 L 204 274 L 202 250 C 196 246, 184 238, 184 214 Z', INK, 6, BONE, tc)
popin(pg, ell(211, 219, 12, 14), INK, 4, INK, tc + 0.03); popin(pg, ell(249, 219, 12, 14), INK, 4, INK, tc + 0.03)
popin(pg, 'M230 234 l -6 12 l 12 0 Z M217 258 l 0 14 M230 258 l 0 14 M243 258 l 0 14', INK, 4, None, tc + 0.04)
popin(pg, 'M186 186 C 184 140, 206 112, 230 92 C 254 112, 276 140, 274 186 Z', INK, 6, WHITE, tc + 0.06)             # mitre
popin(pg, 'M230 108 L 230 168 M212 134 L 248 134', GOLD, 8, None, tc + 0.08)
tt = cue('pope', 0, 'trial')
popin(pg, 'M560 400 L 560 296 L 880 296 L 880 400 Z', INK, 6, WOOD, tt)                                                # judge's bench
popin(pg, 'M540 280 L 900 280 L 900 302 L 540 302 Z', INK, 6, BROWN, tt + 0.02)
popin(pg, 'M646 280 C 646 238, 680 226, 716 226 C 752 226, 786 238, 786 280 Z', INK, 6, WHITE, tt + 0.03)
popin(pg, ell(716, 190, 40, 42), INK, 6, SKIN, tt + 0.04)
popin(pg, 'M678 168 C 676 128, 694 104, 716 86 C 738 104, 756 128, 754 168 Z', INK, 6, WHITE, tt + 0.05)
popin(pg, 'M716 102 L 716 154 M702 124 L 730 124', GOLD, 7, None, tt + 0.06)
popin(pg, 'M688 176 L 708 186 M744 176 L 724 186 M702 216 C 710 206, 722 206, 730 216', INK, 5, None, tt + 0.06)      # angry brows
popin(pg, 'M700 196 l 0 2 M732 196 l 0 2', INK, 9, None, tt + 0.06)
popin(pg, 'M664 262 L 590 232', INK, 18, None, tt + 0.07); popin(pg, 'M664 262 L 590 232', SKIN, 9, None, tt + 0.08)  # accusing arm
pg.text('THE JUDGE', 720, 362, 44, WHITE, at=tt + 0.1, rot=-1, pop=False)
tg = cue('pope', 1, 'guilty')
popin(pg, 'M392 106 L 560 100 L 562 176 L 470 180 L 400 214 L 426 180 L 394 180 Z', INK, 5, '#fff7d6', tg)
pg.text('...', 478, 152, 72, INK, at=tg + 0.04, pop=False)
pg.text('no comment', 462, 250, 36, GREEN, at=cue('pope', 1, 'lawyer'), rot=-4, pop=False)

# ---------------------------------------------------------------- page 2: woodpecker tongue
pg, S = fact_page(2, 'bird', 'FACT #2', "A WOODPECKER'S TONGUE", 'WRAPS AROUND ITS SKULL', cue('bird', 0, "woodpecker"), cue('bird', 0, 'wraps'))
pg.draw(G([('M810 84 L 900 84 L 900 404 L 810 404 C 820 340, 800 280, 814 220 C 820 170, 802 130, 810 84 Z', INK, 6, WOOD, 0.8),
           ('M838 120 l 0 60 M868 160 l 0 80 M840 300 l 0 70 M872 310 l 0 50', BROWN, 5, None, 0.3),
           ('M330 402 C 300 330, 300 300, 318 260 L 500 290 C 490 330, 500 370, 520 402 Z', INK, 6, WHITE, 0.6),   # neck
           ('M300 250 C 280 150, 350 100, 430 104 C 510 108, 548 160, 548 214 C 548 280, 500 316, 430 316 C 360 316, 312 300, 300 250 Z', INK, 6, WHITE, 1),
           ('M312 190 C 270 180, 240 150, 226 106 C 270 118, 290 110, 320 84 C 400 60, 490 96, 520 148 C 450 130, 380 150, 312 190 Z', INK, 6, REDC, 0.7),
           ('M542 188 L 744 226 L 544 232 Z', INK, 6, '#5a5f6b', 0.4), ('M544 240 L 716 236 L 536 262 Z', INK, 6, '#7b818e', 0.4)], 0, 0), S + 0.1, 0.9)
popin(pg, ell(486, 192, 24), INK, 5, WHITE, S + 0.75); popin(pg, ell(492, 192, 9), INK, 4, INK, S + 0.78)
tt = cue('bird', 0, 'tongue'); tw = cue('bird', 0, 'wraps')
d = 'M806 234 L 560 237 C 520 292, 440 304, 380 290 C 310 270, 296 190, 350 150 C 400 114, 480 116, 540 176'
a = pg.path(d, INK, 24); b = pg.path(d, PINK, 14)
for i in (a, b):
    op('set', '#'+i, tw - 0.1, {'opacity': 1}); op('to', '#'+i, tw - 0.1, {'strokeDashoffset': 0, 'duration': 0.7, 'ease': 'none'})
pg.text('TONGUE', 650, 320, 46, RED, at=tt, rot=-3, pop=False)
popin(pg, 'M640 278 L 622 252 M618 272 L 620 250 L 642 256', RED, 6, None, tt + 0.04)
pg.text('SKULL', 130, 220, 46, BLUE, at=cue('bird', 0, 'skull'), rot=-5, pop=False)
popin(pg, 'M200 210 L 276 214 M256 198 L 278 214 L 256 230', BLUE, 6, None, cue('bird', 0, 'skull') + 0.04)
pg.text('built-in scarf', 160, 350, 38, GREEN, at=cue('bird', 1, 'wraps'), rot=-4, pop=False)

# ---------------------------------------------------------------- page 3: Jingle Bells in space
pg, S = fact_page(3, 'song', 'FACT #3', 'FIRST INSTRUMENTS IN SPACE', 'PLAYED JINGLE BELLS', cue('song', 0, 'first'), cue('song', 0, 'jingle'))
pg.draw(G([('M30 96 L 910 96 L 910 404 L 30 404 Z', INK, 6, SKY, 1),
           ('M250 404 C 380 340, 600 340, 730 404 Z', INK, 5, '#4aa3e0', 0.4)], 0, 0), S + 0.1, 0.5)
pg.draw(G([(f'M{x} {y} l 0 3', '#fff3b0', 8, None, 0.1) for x, y in ((70, 130), (420, 130), (560, 160), (880, 130), (90, 370), (470, 300), (860, 370), (330, 180), (640, 120), (520, 220))], 0, 0), S + 0.5, 0.3)
ti = cue('song', 0, 'instruments')
def astro(cx, t):
    popin(pg, f'M{cx-62} 392 C {cx-66} 320, {cx-40} 296, {cx} 296 C {cx+40} 296, {cx+66} 320, {cx+62} 392 Z', INK, 6, STEEL, t)
    popin(pg, ell(cx, 226, 76, 74), INK, 6, WHITE, t + 0.02)
    popin(pg, ell(cx, 228, 56, 52), INK, 5, SKIN, t + 0.03)
    popin(pg, f'M{cx-20} 214 l 0 4 M{cx+20} 214 l 0 4', INK, 11, None, t + 0.04)
astro(200, ti); astro(730, ti + 0.08)
popin(pg, 'M152 240 L 248 240 L 248 268 L 152 268 Z', INK, 5, GOLD, ti + 0.12)                                         # harmonica
popin(pg, 'M170 250 l 0 8 M185 250 l 0 8 M200 250 l 0 8 M215 250 l 0 8 M230 250 l 0 8', INK, 5, None, ti + 0.14)
popin(pg, 'M706 248 C 718 264, 742 264, 754 248', INK, 5, None, ti + 0.14)
popin(pg, 'M796 330 L 846 290', INK, 20, None, ti + 0.14); popin(pg, 'M796 330 L 846 290', STEEL, 11, None, ti + 0.15)
tj = cue('song', 0, 'bells')
for x, y in ((838, 276), (866, 250), (866, 296)):
    popin(pg, ell(x, y, 17), INK, 5, GOLD, tj); popin(pg, f'M{x-8} {y+4} l 16 0', INK, 4, None, tj + 0.03)
for x, y, c in ((310, 250, '#ffe066'), (350, 170, '#8ff0b0'), (610, 190, '#ffe066')):
    popin(pg, f'M{x} {y} l 0 -44 l 30 -8 l 0 44', c, 6, None, tj + 0.05)
    popin(pg, ell(x-8, y, 10, 8), c, 4, c, tj + 0.05); popin(pg, ell(x+22, y-8, 10, 8), c, 4, c, tj + 0.05)
ts = cue('song', 1, 'santa')
for cx in (200, 730):
    popin(pg, f'M{cx-62} 176 C {cx-40} 116, {cx+20} 96, {cx+84} 138 C {cx+60} 138, {cx+56} 150, {cx+62} 176 Z', INK, 6, REDC, ts)
    popin(pg, f'M{cx-66} 168 L {cx+66} 168 L {cx+66} 192 L {cx-66} 192 Z', INK, 5, WHITE, ts + 0.02)
    popin(pg, ell(cx+88, 142, 14), INK, 5, WHITE, ts + 0.03)
pg.text('ho ho ho', 480, 270, 48, WHITE, at=ts + 0.1, rot=-5, pop=False)

# ---------------------------------------------------------------- page 4: brain can't feel pain
pg, S = fact_page(4, 'brain', 'FACT #4', "YOUR BRAIN CAN'T FEEL PAIN", 'GUITAR MID-SURGERY', cue('brain', 0, 'brain'), cue('brain', 0, 'guitar'))
pg.draw(G([('M250 402 C 246 350, 280 330, 330 330 L 430 330 C 480 330, 514 350, 510 402 Z', INK, 6, '#9fd8e6', 0.7),  # gown
           ('M286 196 C 284 290, 320 340, 380 340 C 440 340, 476 290, 474 196 Z', INK, 6, SKIN, 0.8),
           ('M286 196 C 270 130, 310 92, 348 100 C 362 80, 400 80, 412 100 C 452 90, 490 130, 474 196 Z', INK, 6, PINK, 0.8),
           ('M380 92 L 380 194 M312 150 C 326 134, 344 140, 346 158 M324 186 C 334 168, 356 170, 360 184 M414 140 C 428 126, 446 136, 442 152 M404 182 C 416 164, 440 168, 446 184', '#c2496a', 5, None, 0.5)], 0, 0), S + 0.1, 0.9)
tp = cue('brain', 0, 'pain')
popin(pg, 'M336 234 l 0 4 M424 234 l 0 4', INK, 13, None, S + 0.7)
popin(pg, 'M342 278 C 360 306, 400 306, 418 278 Z', INK, 5, WHITE, tp)
pg.text('OUCH?', 150, 180, 54, BLUE, at=tp, rot=-6, pop=False)
pg.text('nope.', 150, 240, 46, GREEN, at=tp + 0.15, rot=-3, pop=False)
tg = cue('brain', 0, 'guitar')
popin(pg, 'M470 316 L 716 226 L 724 246 L 478 340 Z', INK, 5, BROWN, tg)
popin(pg, 'M712 214 L 752 200 L 764 236 L 724 252 Z', INK, 5, WOOD, tg + 0.02)
popin(pg, 'M300 372 C 290 330, 340 312, 374 330 C 396 318, 400 300, 440 296 C 490 292, 506 340, 474 366 C 450 384, 426 372, 408 384 C 380 412, 312 412, 300 372 Z', INK, 6, '#f2a541', tg + 0.03)
popin(pg, ell(414, 346, 17), INK, 5, INK, tg + 0.05)
popin(pg, 'M340 372 L 736 226', WHITE, 3, None, tg + 0.06)
ts = cue('brain', 0, 'surgery')
popin(pg, 'M690 120 L 560 130', INK, 16, None, ts); popin(pg, 'M690 120 L 560 130', STEEL, 8, None, ts + 0.01)         # scalpel
popin(pg, 'M562 120 L 492 136 L 560 142 Z', INK, 5, WHITE, ts + 0.02)
popin(pg, 'M680 92 L 800 86 C 830 86, 830 150, 800 150 L 690 146 C 668 140, 668 100, 680 92 Z', INK, 6, '#7fd6b0', ts + 0.03)  # glove
popin(pg, 'M800 80 L 900 76 L 900 162 L 800 156 Z', INK, 6, '#4aa889', ts + 0.04)
pg.text('SOLO!', 830, 320, 56, RED, at=ts + 0.1, rot=-6, pop=False)

# ---------------------------------------------------------------- page 5: outro
pg = Page(5); S = SEC['outro']['start']
pg.text('HOMEWORK:', PW/2, 150, 96, BLUE, at=cue('outro', 0, 'class'), rot=-2)
s1, _ = fit('WHAT DID THE', 840, 150)
pg.text('WHAT DID THE', PW/2, 310, s1, RED, at=cue('outro', 1, 'what'), rot=-1.5)
s2, _ = fit('DEAD POPE DO?', 820, 150)
pg.text('DEAD POPE DO?', PW/2, 458, s2, RED, at=cue('outro', 1, 'dead'), rot=1)
u = pg.path(squiggle(200, 750, 492, 9, 10), RED, 9)
tco = cue('outro', 1, 'comment')
op('set', '#'+u, tco, {'opacity': 1}); op('to', '#'+u, tco, {'strokeDashoffset': 0, 'duration': 0.3, 'ease': 'none'})
pg.text('answer in the comments', PW/2, 596, 52, GREEN, at=tco + 0.1, rot=-1)
greg.append((cue('outro', 1, 'dead'), 'tap', (PX + 270, PY + 478)))
pages.append((pg, 'outro'))
