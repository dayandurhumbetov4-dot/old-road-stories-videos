"""On-screen graphics: glowing HUD numbers, labels, title card, info-card figures, REC frame, heartbeat."""
import math, cairo
from core import W, H
from sets import hx, mixc, glow
from chars import Stick, Bear, INK, FACE

ORANGE = hx('#ffa24c'); CREAMT = hx('#f6e7cc'); TEAL = hx('#cfe8dc')
FONT_B = 'Inter Display Black'; FONT_M = 'Inter'


def ease(x): x = max(0, min(1, x)); return x * x * (3 - 2 * x)


def gtext(g, txt, x, y, size, col=ORANGE, font=FONT_B, a=1.0, glow_r=None, align='center', track=0.0):
    """text with a soft glow drawn by stacked translucent strokes"""
    g.save(); g.select_font_face(font, 0, 1); g.set_font_size(size)
    w = g.text_extents(txt).x_advance + track * size * (len(txt) - 1)
    x0 = {'center': x - w / 2, 'left': x, 'right': x - w}[align]

    def path():
        if not track: g.move_to(x0, y); g.text_path(txt); return
        cx = x0
        for ch in txt:
            g.move_to(cx, y); g.text_path(ch); cx += g.text_extents(ch).x_advance + track * size
    gr = glow_r if glow_r is not None else size * .22
    path(); g.set_source_rgba(.02, .02, .05, .38 * a); g.set_line_width(size * .16); g.set_line_join(cairo.LINE_JOIN_ROUND); g.stroke()
    for k, al in ((1.0, .05), (.7, .07), (.45, .1), (.25, .14)):
        path(); g.set_source_rgba(*col, al * a); g.set_line_width(gr * k * 2); g.set_line_join(cairo.LINE_JOIN_ROUND); g.stroke()
    path(); g.set_source_rgba(*mixc(col, (1, 1, 1), .12), a); g.fill()
    g.restore(); return w


def label(g, txt, t, x=120, y=150, size=34, dur=None):
    """small cream location label, fades in"""
    a = ease(t / .5) * (1 if dur is None else ease((dur - t) / .5))
    g.save(); g.set_source_rgba(*ORANGE, .9 * a); g.rectangle(x - 26, y - size * .78, 7, size * 1.0); g.fill(); g.restore()
    gtext(g, txt, x, y, size, CREAMT, FONT_M, a, glow_r=size * .12, align='left', track=.12)


def hud(g, txt, x, y, size, t, sub=None, sub_size=None, pop=True):
    a = ease(t / .25); s = size * (1 + (.12 * (1 - ease(t / .35)) if pop else 0))
    gtext(g, txt, x, y, s, ORANGE, FONT_B, a)
    if sub: gtext(g, sub, x, y + (sub_size or size * .32) * 1.6, sub_size or size * .32, CREAMT, FONT_M, a * .95, glow_r=6, track=.1)


def title_card(g, t, top='WHAT IF YOU WERE', bottom='RAISED BY BEARS?'):
    a1 = ease(t / .6); a2 = ease((t - .35) / .6)
    gtext(g, top, W / 2, 470, 62, CREAMT, FONT_B, a1, glow_r=14, track=.08)
    gtext(g, bottom, W / 2, 640, 150, ORANGE, FONT_B, a2, glow_r=34)


def rec_frame(g, t, txt='DEN CAM 03'):
    g.save(); g.set_source_rgba(1, 1, 1, .75); g.set_line_width(5)
    for (x, y, dx, dy) in ((110, 140, 1, 1), (W - 110, 140, -1, 1), (110, H - 140, 1, -1), (W - 110, H - 140, -1, -1)):
        g.move_to(x, y + dy * 70); g.line_to(x, y); g.line_to(x + dx * 70, y); g.stroke()
    if int(t * 2) % 2 == 0: g.set_source_rgb(.95, .2, .2); g.arc(170, 200, 14, 0, 7); g.fill()
    g.restore()
    gtext(g, 'REC', 200, 212, 34, (1, 1, 1), FONT_M, .9, glow_r=4, align='left')
    gtext(g, txt, W - 170, 212, 30, (1, 1, 1), FONT_M, .8, glow_r=4, align='right', track=.1)
    gtext(g, 'APR 14  06:12', W - 170, H - 170, 30, (1, 1, 1), FONT_M, .8, glow_r=4, align='right', track=.1)


def heartbeat(g, t, x0, y0, w, h, bpm=10, col=ORANGE, pause=False, a=1.0):
    """scrolling ECG line; slow beats"""
    g.save(); g.rectangle(x0, y0 - h, w, 2 * h); g.clip()
    period = 60 / bpm; speed = w / 6.0
    g.set_line_width(5); g.set_line_join(cairo.LINE_JOIN_ROUND)
    pts = []
    for i in range(0, int(w) + 1, 4):
        tt = t - (w - i) / speed
        ph = (tt % period) / period if not pause else 1
        if pause and tt > t - 3: ph = .99
        y = 0
        if .00 < ph < .02: y = -h * .9 * math.sin(ph / .02 * math.pi)
        elif .02 < ph < .04: y = h * .5 * math.sin((ph - .02) / .02 * math.pi)
        pts.append((x0 + i, y0 + y))
    for k, al in ((14, .08), (8, .14), (3, 1)):
        g.set_source_rgba(*col, al * a); g.set_line_width(k); g.move_to(*pts[0]); [g.line_to(*p) for p in pts[1:]]; g.stroke()
    g.restore()


def flash(g, k):
    if k <= 0: return
    g.set_source_rgba(1, .98, .95, k); g.paint()


def fade_black(g, k):
    if k <= 0: return
    g.set_source_rgba(0.02, 0.02, 0.04, k); g.paint()


def figure_row(g, n, x0, y, gap, u, col, hi=0, hicol=ORANGE, kind='person', a=1.0, ph=0.0):
    """row of small icons for info cards"""
    for i in range(n):
        c = hicol if i < hi else col
        x = x0 + i * gap
        if kind == 'person':
            g.set_source_rgba(*c, a); g.arc(x, y - u * 2.2, u * .55, 0, 7); g.fill()
            g.set_line_width(u * .3); g.set_line_cap(cairo.LINE_CAP_ROUND)
            g.move_to(x, y - u * 1.6); g.line_to(x, y - u * .7); g.stroke(); g.move_to(x, y - u * .7); g.line_to(x - u * .35, y); g.stroke(); g.move_to(x, y - u * .7); g.line_to(x + u * .35, y); g.stroke()
            g.move_to(x - u * .45, y - u * 1.3); g.line_to(x + u * .45, y - u * 1.3); g.stroke()
        elif kind == 'burger':
            g.set_source_rgba(*c, a); g.arc(x, y - u * .5, u * .55, math.pi, 0); g.fill(); g.rectangle(x - u * .6, y - u * .42, u * 1.2, u * .2); g.fill(); g.rectangle(x - u * .55, y - u * .17, u * 1.1, u * .25); g.fill()
        elif kind == 'drop':
            g.set_source_rgba(*c, a); g.move_to(x, y - u * 1.1); g.curve_to(x + u * .6, y - u * .3, x + u * .5, y, x, y); g.curve_to(x - u * .5, y, x - u * .6, y - u * .3, x, y - u * 1.1); g.fill()
        elif kind == 'day':
            g.set_source_rgba(*c, a); g.rectangle(x - u * .4, y - u * .8, u * .8, u * .8); g.fill()


def bar(g, x, y, w, h, k, col, label_txt=None, val=None, size=40):
    g.set_source_rgba(*col, .18); g.rectangle(x, y, w, h); g.fill()
    g.set_source_rgba(*col, .95); g.rectangle(x, y, w * k, h); g.fill()
    if label_txt: gtext(g, label_txt, x, y - 16, size * .7, TEAL, FONT_M, 1, glow_r=4, align='left', track=.08)
    if val: gtext(g, val, x + w * k + 20, y + h * .78, size, ORANGE, FONT_B, 1, align='left')
