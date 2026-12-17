# Episode 22 boards. Runs inside engine/build.py (exec), so it uses the engine's helpers:
# Page, fact_page, G, GX, ell, squiggle, cue, op, sfx, greg, pages, SEC, fit and the colour constants.
import math

def popin(pg, d, color, w, fill, t, tr=''):
    i = pg.path(d, color, w, fill, tr)
    op('set', '#'+i, t, {'opacity': 1, 'strokeDashoffset': 0, 'fillOpacity': 1})
    op('fromTo', '#'+i, t, {'scale': 1, 'duration': 0.28, 'ease': 'back.out(3)'}, {'scale': 0.2, 'transformOrigin': '50% 50%'})
    return i

MOOSE = '#a8754a'
ANTLER = '#e8c48a'
BEER = '#ffcf3f'
STONE = '#c9cdd6'
DEER = '#c08a5c'
GOLD = '#ffc928'
ICE = '#3f8cff'
SAND = '#f0c86e'
SAND2 = '#f7e3ae'
SEA = '#bfe6fb'
SKIN = '#f3c1a8'

def moose_head(cx, cy, s):
    """front-facing moose head, (path, stroke, width, fill, weight) items around (cx, cy)"""
    tr = lambda pts: ' '.join('%.1f %.1f' % (cx + x*s, cy + y*s) for x, y in pts)
    def antler(m):
        return ('M' + tr([(m*22, -50)]) + ' C ' + tr([(m*50, -60), (m*60, -70), (m*66, -84)]) + ' L ' + tr([(m*62, -124)]) + ' L ' + tr([(m*84, -100)])
                + ' L ' + tr([(m*96, -134)]) + ' L ' + tr([(m*110, -102)]) + ' L ' + tr([(m*136, -122)]) + ' L ' + tr([(m*134, -84)])
                + ' C ' + tr([(m*120, -44), (m*70, -30), (m*26, -34)]) + ' Z')
    return [(antler(-1), INK, 5, ANTLER, 0.5), (antler(1), INK, 5, ANTLER, 0.5),
            ('M' + tr([(-30, -30)]) + ' L ' + tr([(-68, -22)]) + ' L ' + tr([(-34, -8)]) + ' Z', INK, 5, MOOSE, 0.2),
            ('M' + tr([(30, -30)]) + ' L ' + tr([(68, -22)]) + ' L ' + tr([(34, -8)]) + ' Z', INK, 5, MOOSE, 0.2),
            ('M' + tr([(-32, -44)]) + ' C ' + tr([(-20, -62), (20, -62), (32, -44)]) + ' L ' + tr([(34, 20)]) + ' C ' + tr([(62, 50), (46, 88), (0, 88)])
             + ' C ' + tr([(-46, 88), (-62, 50), (-34, 20)]) + ' Z', INK, 6, MOOSE, 0.8),
            ('M' + tr([(-18, 50)]) + ' l 0 7 M' + tr([(18, 50)]) + ' l 0 7', INK, 10, None, 0.1)]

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
pg.text('(100% true. 0% useful.)', PW/2, 602, 50, GREEN, at=cue('intro', 0, 'died'), rot=-1)
greg.append((cue('intro', 0, 'drunk'), 'tap', (PX + 300, PY + 500)))
pages.append((pg, 'intro'))

# ---------------------------------------------------------------- page 1: Tycho Brahe's drunk moose
pg, S = fact_page(1, 'moose', 'FACT #1', "TYCHO BRAHE'S PET MOOSE", 'GOT DRUNK, FELL, DIED', cue('moose', 0, 'tycho'), cue('moose', 1, 'fell'))
pg.draw(G(moose_head(200, 255, 1.15), 0, 0), S + 0.15, 1.0)
tm = cue('moose', 0, 'moose')
popin(pg, ell(183, 236, 10), INK, 4, WHITE, tm); popin(pg, ell(217, 236, 10), INK, 4, WHITE, tm)
popin(pg, 'M184 237 l 0 2 M216 235 l 0 2', INK, 8, None, tm + 0.02)
tb = cue('moose', 1, 'chugged')
popin(pg, 'M330 270 L 410 270 L 404 380 L 336 380 Z', INK, 6, BEER, tb)                                       # beer mug
popin(pg, 'M408 292 C 448 290, 446 356, 405 354', INK, 7, None, tb + 0.02)
popin(pg, 'M324 272 C 316 244, 346 236, 356 250 C 364 230, 390 232, 392 250 C 416 240, 426 266, 412 274 Z', INK, 5, WHITE, tb + 0.05)
popin(pg, 'M353 300 l -2 58 M372 300 l 0 58 M390 300 l 2 58', '#c98a12', 5, None, tb + 0.05)
pg.text('hic!', 420, 232, 40, GREEN, at=tb + 0.2, rot=-8, pop=False)
tc = cue('moose', 1, 'castle')
popin(pg, 'M490 400 L 490 130 L 570 130 L 570 190 L 650 190 L 650 250 L 730 250 L 730 310 L 810 310 L 810 360 L 900 360 L 900 400 Z', INK, 6, STONE, tc)
tf = cue('moose', 1, 'stairs')
K = 0.62                                                                                                       # upside-down moose mid-tumble
for d, c, w, f, wt, _ in G(moose_head(0, 0, K)):
    popin(pg, d, c, 4 if w < 8 else 7, f, tf, 'translate(752 190) rotate(150)')
popin(pg, 'M-16 -22 l 12 12 m 0 -12 l -12 12 M4 -22 l 12 12 m 0 -12 l -12 12', INK, 5, None, tf + 0.05, 'translate(752 190) rotate(150)')
popin(pg, 'M590 110 Q 640 84 676 108 M610 140 Q 640 122 664 138', BLUE, 5, None, tf + 0.1)
pg.text('R.I.P.', 862, 120, 44, RED, at=cue('moose', 1, 'died'), rot=-5, pop=False)

# ---------------------------------------------------------------- page 2: reindeer eyes
pg, S = fact_page(2, 'eyes', 'FACT #2', 'REINDEER EYES: GOLD IN SUMMER', 'BLUE IN WINTER', cue('eyes', 0, 'gold'), cue('eyes', 0, 'blue'))
def deer(cx):
    return [(f'M{cx-26} 190 C {cx-40} 160, {cx-84} 150, {cx-92} 96 M{cx-72} 146 L {cx-112} 136 M{cx-52} 162 L {cx-48} 112', BROWN, 10, None, 0.6),
            (f'M{cx+26} 190 C {cx+40} 160, {cx+84} 150, {cx+92} 96 M{cx+72} 146 L {cx+112} 136 M{cx+52} 162 L {cx+48} 112', BROWN, 10, None, 0.6),
            (f'M{cx-62} 214 L {cx-112} 204 L {cx-66} 240 Z', INK, 5, DEER, 0.2), (f'M{cx+62} 214 L {cx+112} 204 L {cx+66} 240 Z', INK, 5, DEER, 0.2),
            (f'M{cx-66} 220 C {cx-60} 176, {cx+60} 176, {cx+66} 220 C {cx+66} 290, {cx+48} 390, {cx} 392 C {cx-48} 390, {cx-66} 290, {cx-66} 220 Z', INK, 6, DEER, 0.8),
            (ell(cx, 358, 22, 15), INK, 4, '#3a2a22', 0.1)]
def eyes_(cx, col, t):
    for m in (-1, 1):
        popin(pg, ell(cx + m*32, 256, 25), INK, 5, col, t)
        popin(pg, ell(cx + m*32, 256, 7), INK, 4, INK, t + 0.03)
pg.draw(G(deer(250) + deer(680), 0, 0), S + 0.12, 1.0)
tg = cue('eyes', 0, 'gold'); tb = cue('eyes', 0, 'blue')
eyes_(250, GOLD, tg); eyes_(680, ICE, tb)
ts = cue('eyes', 0, 'summer')
popin(pg, ell(440, 190, 32), INK, 5, GOLD, ts)
popin(pg, 'M440 142 l 0 -16 M440 238 l 0 16 M392 190 l -16 0 M488 190 l 16 0 M406 156 l -11 -11 M474 156 l 11 -11 M406 224 l -11 11 M474 224 l 11 11', AMBER, 7, None, ts + 0.03)
tw = cue('eyes', 0, 'winter')
for x, y, r in ((860, 130, 24), (880, 270, 18), (520, 330, 20), (548, 120, 16)):
    popin(pg, f'M{x-r} {y} L {x+r} {y} M{x-r*.5:.1f} {y-r*.87:.1f} L {x+r*.5:.1f} {y+r*.87:.1f} M{x-r*.5:.1f} {y+r*.87:.1f} L {x+r*.5:.1f} {y-r*.87:.1f}', ICE, 5, None, tw)
popin(pg, 'M622 372 C 650 396, 712 396, 740 372 L 746 398 C 712 420, 650 420, 616 398 Z', INK, 5, RED, tw + 0.06)   # scarf
pg.text('you: odd socks', 465, 392, 34, GREEN, at=cue('eyes', 1, 'socks'), rot=-4, pop=False)

# ---------------------------------------------------------------- page 3: Bir Tawil
pg, S = fact_page(3, 'land', 'FACT #3', 'BIR TAWIL: EGYPT & SUDAN', 'BOTH SAY NO THANKS', cue('land', 0, 'egypt'), cue('land', 0, 'neither'))
pg.draw(G([('M40 100 L 800 100 C 830 160, 850 200, 880 240 L 40 240 Z', INK, 6, SAND, 1),
           ('M40 240 L 880 240 C 900 300, 896 350, 910 400 L 40 400 Z', INK, 6, SAND2, 1)], 0, 0), S + 0.12, 0.8)
pg.text('EGYPT', 170, 186, 54, INK, at=cue('land', 0, 'egypt'), rot=-2, pop=False)
pg.text('SUDAN', 170, 350, 54, INK, at=cue('land', 0, 'sudan'), rot=-2, pop=False)
tn = cue('land', 0, 'neither')
popin(pg, 'M400 240 L 640 240 L 606 300 L 520 318 L 436 296 Z', INK, 6, WHITE, tn)
pg.text('BIR TAWIL', 522, 280, 32, RED, at=tn + 0.04, rot=0, pop=False)
popin(pg, 'M330 150 C 380 150, 420 180, 440 226 M418 214 L 442 230 L 450 202', BLUE, 7, None, cue('land', 0, 'claims'))
popin(pg, 'M330 350 C 380 356, 420 346, 446 318 M418 322 L 448 314 L 450 342', BLUE, 7, None, cue('land', 0, 'claims'))
pg.text('yours!', 400, 140, 36, BLUE, at=cue('land', 0, 'claims'), rot=-4, pop=False)
pg.text('no, YOURS!', 420, 386, 36, BLUE, at=cue('land', 0, 'claims'), rot=-2, pop=False)
tw = cue('land', 1, 'nobody')
popin(pg, 'M690 372 L 690 296', BROWN, 10, None, tw)
popin(pg, 'M646 262 L 826 254 L 830 318 L 650 324 Z', INK, 5, '#ffe9b8', tw + 0.03)
pg.text('FREE. PLS?', 738, 300, 28, RED, at=tw + 0.06, rot=-3, pop=False)
popin(pg, 'M664 190 C 640 190, 636 176, 636 160 M696 178 C 720 178, 724 164, 724 148', '#2f8f4d', 14, None, cue('land', 1, 'wants'))
popin(pg, 'M664 224 L 664 140 C 664 116, 696 116, 696 140 L 696 224 Z', INK, 5, '#4db36b', cue('land', 1, 'wants'))  # lonely cactus

# ---------------------------------------------------------------- page 4: nasal cycle
pg, S = fact_page(4, 'nose', 'FACT #4', 'YOUR NOSTRILS TAKE TURNS', 'ONE WORKS, ONE RESTS', cue('nose', 0, 'nostrils'), cue('nose', 0, 'one'))
pg.draw(G([('M420 92 C 412 180, 392 230, 350 270 C 300 300, 306 370, 366 376 C 396 378, 410 362, 424 366 C 452 392, 496 392, 524 366 '
            'C 538 362, 552 378, 582 376 C 642 370, 648 300, 598 270 C 556 230, 536 180, 528 92', INK, 7, SKIN, 1)], 0, 0), S + 0.1, 0.7)
tn = cue('nose', 0, 'nostrils')
popin(pg, ell(384, 340, 34, 20), INK, 5, '#7a3b34', tn); popin(pg, ell(564, 340, 34, 20), INK, 5, '#7a3b34', tn)
tr_ = cue('nose', 0, 'rests')
popin(pg, 'M348 338 C 362 354, 406 354, 420 338 L 420 330 C 400 316, 368 316, 348 330 Z', INK, 5, SKIN, tr_)       # closed eyelid-style nostril
popin(pg, 'M90 300 L 260 300 L 260 340 L 90 340 Z M90 270 L 90 376 M260 320 L 260 376', INK, 6, '#b9d3ff', tr_ + 0.03)
popin(pg, 'M102 300 C 102 272, 152 272, 152 300 Z', INK, 5, WHITE, tr_ + 0.05)
pg.text('Z', 200, 260, 44, BLUE, at=tr_ + 0.06, rot=-8, pop=False); pg.text('Z', 238, 214, 58, BLUE, at=tr_ + 0.12, rot=6, pop=False); pg.text('Z', 286, 160, 72, BLUE, at=tr_ + 0.18, rot=-4, pop=False)
tw = cue('nose', 0, 'works')
popin(pg, 'M668 340 C 720 320, 760 360, 820 336 M664 372 C 710 360, 750 392, 800 376 M660 306 C 704 284, 744 316, 786 300', ICE, 8, None, tw)
popin(pg, 'M690 220 C 690 140, 810 140, 810 220 Z M670 222 L 834 222', INK, 6, '#ffd02e', tw + 0.04)                # hard hat
popin(pg, 'M736 160 L 736 220 M764 160 L 764 220', INK, 4, None, tw + 0.06)
pg.text('ON SHIFT', 756, 268, 38, GREEN, at=tw + 0.08, rot=-3, pop=False)

# ---------------------------------------------------------------- page 5: outro
pg = Page(5); S = SEC['outro']['start']
pg.text('HOMEWORK:', PW/2, 150, 96, BLUE, at=cue('outro', 0, 'class'), rot=-2)
s1, _ = fit('HOW DID THE', 840, 150)
pg.text('HOW DID THE', PW/2, 310, s1, RED, at=cue('outro', 1, 'how'), rot=-1.5)
s2, _ = fit('MOOSE DIE?', 820, 150)
pg.text('MOOSE DIE?', PW/2, 458, s2, RED, at=cue('outro', 1, 'moose'), rot=1)
u = pg.path(squiggle(200, 750, 492, 9, 10), RED, 9)
tco = cue('outro', 1, 'comment')
op('set', '#'+u, tco, {'opacity': 1}); op('to', '#'+u, tco, {'strokeDashoffset': 0, 'duration': 0.3, 'ease': 'none'})
pg.text('answer in the comments', PW/2, 596, 52, GREEN, at=tco + 0.1, rot=-1)
greg.append((cue('outro', 1, 'moose'), 'tap', (PX + 270, PY + 478)))
pages.append((pg, 'outro'))
