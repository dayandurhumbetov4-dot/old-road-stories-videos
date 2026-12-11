"""Code-drawn 2.5D sets: helpers for cool mauve-blue-grey scenes with warm orange lights."""
import math, random, cairo
from core import W, H

def hx(h):
    h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))

def mixc(a, b, k): return tuple(a[i] + (b[i] - a[i]) * k for i in range(3))

# palette
NIGHT = [hx('#232338'), hx('#2e3150'), hx('#3d4266'), hx('#585a7e')]
DUSK = [hx('#2c2d48'), hx('#4a4a6e'), hx('#7a6e8e'), hx('#c9917a')]
DAY = [hx('#4d5f7e'), hx('#7189a6'), hx('#a3b4c8'), hx('#d7d2c6')]
WARM = hx('#f39a4a'); WARM2 = hx('#ffcf8a'); CREAM = hx('#f3e3c6')


def vgrad(g, cols, y0=0, y1=H, x0=-400, x1=W + 400):
    gr = cairo.LinearGradient(0, y0, 0, y1)
    for i, c in enumerate(cols): gr.add_color_stop_rgb(i / (len(cols) - 1), *c)
    g.set_source(gr); g.rectangle(x0, y0 - 400, x1 - x0, y1 - y0 + 800); g.fill()


def glow(g, x, y, r, col=WARM, a=0.8):
    gr = cairo.RadialGradient(x, y, 0, x, y, r)
    gr.add_color_stop_rgba(0, *col, a); gr.add_color_stop_rgba(.35, *col, a * .35); gr.add_color_stop_rgba(1, *col, 0)
    g.set_source(gr); g.arc(x, y, r, 0, 7); g.fill()


def ridge(g, y, amp, col, seed=1, step=60, x0=-400, x1=W + 400, rough=.5):
    r = random.Random(seed)
    g.set_source_rgb(*col); g.move_to(x0, H + 400)
    pts = []; x = x0; v = 0
    while x <= x1 + step:
        v = v * rough + (r.random() - .5) * amp
        pts.append((x, y + v + math.sin(x / 330 + seed) * amp * .6)); x += step
    g.line_to(*pts[0])
    for i in range(1, len(pts)):
        a, b = pts[i - 1], pts[i]; mx = (a[0] + b[0]) / 2
        g.curve_to(mx, a[1], mx, b[1], b[0], b[1])
    g.line_to(x1 + step, H + 400); g.close_path(); g.fill()


def pine(g, x, y, h, col, snow=None, w=None):
    w = w or h * .38
    g.set_source_rgb(*col)
    tiers = 5
    for i in range(tiers):
        ty = y - h * (i / tiers) * .92; tw = w * (1 - i / tiers * .82)
        g.move_to(x - tw / 2, ty - h * .02); g.line_to(x, ty - h * .34); g.line_to(x + tw / 2, ty - h * .02); g.close_path(); g.fill()
        if snow:
            g.set_source_rgba(*snow, .85); g.move_to(x - tw * .32, ty - h * .1); g.line_to(x, ty - h * .3); g.line_to(x + tw * .1, ty - h * .2); g.close_path(); g.fill()
            g.set_source_rgb(*col)
    g.rectangle(x - w * .05, y - h * .05, w * .1, h * .08); g.fill()


def forest(g, y, n, hmin, hmax, col, seed=3, snow=None, x0=-300, x1=W + 300):
    r = random.Random(seed)
    xs = sorted(r.uniform(x0, x1) for _ in range(n))
    for x in xs: pine(g, x, y + r.uniform(-12, 12), r.uniform(hmin, hmax), col, snow)


def stars(g, n=120, seed=5, ymax=H * .55):
    r = random.Random(seed)
    for _ in range(n):
        x, y = r.uniform(-200, W + 200), r.uniform(-200, ymax); a = r.uniform(.25, .9)
        g.set_source_rgba(1, .97, .9, a); g.arc(x, y, r.uniform(.8, 2.2), 0, 7); g.fill()


def moon(g, x, y, r, col=CREAM):
    glow(g, x, y, r * 5, hx('#c8c3e0'), .35)
    g.set_source_rgb(*col); g.arc(x, y, r, 0, 7); g.fill()


def snowfield(g, y, col, seed=9):
    ridge(g, y, 18, col, seed=seed, step=140, rough=.3)


def flakes(g, n, seed, size=(1.5, 4), a=(.3, .8)):
    r = random.Random(seed)
    for _ in range(n):
        g.set_source_rgba(1, 1, 1, r.uniform(*a)); g.arc(r.uniform(-200, W + 200), r.uniform(-200, H + 200), r.uniform(*size), 0, 7); g.fill()


def rock(g, x, y, w, h, col, seed=1):
    r = random.Random(seed); g.set_source_rgb(*col)
    n = 9; pts = []
    for i in range(n):
        a = math.pi + i / (n - 1) * math.pi
        rr = 1 + r.uniform(-.12, .12)
        pts.append((x + math.cos(a) * w / 2 * rr, y + math.sin(a) * h * rr))
    g.move_to(x - w / 2, y)
    for p in pts: g.line_to(*p)
    g.line_to(x + w / 2, y); g.close_path(); g.fill()


def cabin(g, x, y, w, h, col, roof, win=WARM, lit=True, chimney=True):
    g.set_source_rgb(*col); g.rectangle(x - w / 2, y - h, w, h); g.fill()
    g.set_source_rgb(*roof); g.move_to(x - w * .62, y - h); g.line_to(x, y - h * 1.75); g.line_to(x + w * .62, y - h); g.close_path(); g.fill()
    if chimney: g.rectangle(x + w * .22, y - h * 1.7, w * .1, h * .4); g.fill()
    # log lines
    g.set_source_rgba(0, 0, 0, .25); g.set_line_width(2)
    for i in range(1, 6):
        yy = y - h * i / 6; g.move_to(x - w / 2, yy); g.line_to(x + w / 2, yy); g.stroke()
    if lit:
        glow(g, x - w * .2, y - h * .5, w * .55, win, .55)
        g.set_source_rgb(*mixc(win, (1, 1, 1), .25)); g.rectangle(x - w * .3, y - h * .66, w * .2, h * .3); g.fill()
        g.set_source_rgba(0, 0, 0, .5); g.set_line_width(3); g.move_to(x - w * .2, y - h * .66); g.line_to(x - w * .2, y - h * .36); g.stroke()
    g.set_source_rgb(*mixc(col, (0, 0, 0), .4)); g.rectangle(x + w * .08, y - h * .62, w * .17, h * .62); g.fill()


def campfire(g, x, y, s=1.0, ph=0.0):
    glow(g, x, y - 30 * s, 260 * s, WARM, .75)
    g.set_source_rgb(.12, .09, .1); g.set_line_width(12 * s); g.set_line_cap(cairo.LINE_CAP_ROUND)
    g.move_to(x - 45 * s, y); g.line_to(x + 40 * s, y - 14 * s); g.stroke(); g.move_to(x + 45 * s, y); g.line_to(x - 40 * s, y - 14 * s); g.stroke()
    for i, (c, k) in enumerate(((WARM, 1.0), (WARM2, .62), ((1, .97, .85), .32))):
        f = 1 + .08 * math.sin(ph * 9 + i)
        g.set_source_rgb(*c); g.move_to(x - 32 * s * k, y - 8 * s)
        g.curve_to(x - 34 * s * k, y - 50 * s * k * f, x - 6 * s * k, y - 70 * s * k * f, x + 2 * s * k, y - 110 * s * k * f)
        g.curve_to(x + 10 * s * k, y - 70 * s * k * f, x + 36 * s * k, y - 50 * s * k * f, x + 32 * s * k, y - 8 * s); g.close_path(); g.fill()


def speedlines(g, col, n=40, seed=2, a=.12):
    r = random.Random(seed); g.set_line_cap(cairo.LINE_CAP_ROUND)
    for _ in range(n):
        y = r.uniform(0, H); x = r.uniform(-200, W); l = r.uniform(120, 600)
        g.set_source_rgba(*col, r.uniform(a * .4, a)); g.set_line_width(r.uniform(1, 3)); g.move_to(x, y); g.line_to(x + l, y); g.stroke()
