"""Set painters. Each set returns a list of Layers. World = 1920x1080 at base framing, ground ~ y 930."""
import math, random, cairo
from core import W, H, Layer
from sets import *
from chars import Stick, Bear, INK, FACE

# ---- cast ----
KID = Stick(hood='#d4533a')                       # red hoodie
KID_RAG = Stick(hood='#a8584a', strings=False)    # worn, faded hoodie (older wild kid)
MAYA = Stick(hood='#6f7d58', hat='ranger', hat_color='#8a7a52', hair='pony', strings=False, hood_back=False)
WALT = Stick(hood='#8b5a3c', hat='beanie', hat_color='#5b6b7c', beard=True, strings=False, hood_back=False)
MOM = Stick(hood='#5d7fa8', hair='pony', strings=False)
DAD = Stick(hood='#6b8f6a', hat='cap', hat_color='#c8763c', strings=False)
HUNTER = Stick(hood='#6d5a44', hat='hunter', hat_color='#3d3328', strings=False, hood_back=False)
QUEEN = Stick(hood=None, dress='#7d5a8c', crown=True, hair='bun')
COURT = Stick(hood=None, dress='#4f6a7d', hair='bun')
JOZEF = Stick(hood='#8d7a62', strings=False, hood_back=False)
UCHI = Stick(hood='#4d6f9c', strings=False)
DOCTOR = Stick(hood='#e6e2d8', strings=False, hood_back=False)
TEACHER = Stick(hood='#b5715a', hair='bun', strings=False, hood_back=False)
SCI = Stick(hood='#dcdcd4', strings=False, hood_back=False, hat='beanie', hat_color='#4d6a8c')
BEAR = Bear(); CUB = Bear(cub=True); BLACKBEAR = Bear(hump=False)

GROUND = 930
SNOW = hx('#b7b6d0'); SNOW2 = hx('#9c9cbf')
GRASS_D = hx('#3d4a52'); GRASS = hx('#56656a')


def L(fn, z, **k): return Layer(fn, z=z, **k)


# ---------------- winter night (hook / den outside) ----------------
def set_winter_night(den=True, blizzard=False):
    def sky(g):
        vgrad(g, [hx('#1d1e34'), hx('#2b2e4d'), hx('#46496f'), hx('#625d84')], -220, H + 220)
        if not blizzard: stars(g, 140); moon(g, 1450, 210, 44)
    def far(g):
        ridge(g, 630, 70, hx('#3b3e64'), seed=2); forest(g, 690, 70, 80, 160, hx('#30325a'), seed=4, snow=hx('#8789ad'))
    def mid(g):
        ridge(g, 800, 30, hx('#8486ab'), seed=5, step=120); forest(g, 815, 16, 240, 400, hx('#242640'), seed=7, snow=hx('#a4a5c6'))
    def ground(g):
        snowfield(g, 905, SNOW, seed=11)
        if den:
            g.set_source_rgb(*SNOW2); g.save(); g.translate(1240, 930); g.scale(360, 200); g.arc(0, 0, 1, math.pi, 0); g.restore(); g.fill()
            # roots of a spruce over the den
            g.set_source_rgb(*hx('#2a2a40')); g.set_line_width(14); g.set_line_cap(cairo.LINE_CAP_ROUND)
            for a in (-.6, -.2, .25, .7):
                g.move_to(1240, 735); g.curve_to(1240 + a * 120, 780, 1240 + a * 260, 800, 1240 + a * 330, 880); g.stroke()
            pine(g, 1240, 760, 620, hx('#222440'), snow=hx('#a8a9c9'))
            g.set_source_rgb(*hx('#15152a')); g.save(); g.translate(1240, 930); g.scale(150, 104); g.arc(0, 0, 1, math.pi, 0); g.restore(); g.fill()
            glow(g, 1240, 905, 170, WARM, .42)
    def fg(g):
        rock(g, 160, H + 80, 540, 280, hx('#18182a'), 3)
        if blizzard: flakes(g, 260, 21, (2, 6), (.25, .7))
    def snowfall(g): flakes(g, 200, 13, (1.5, 3.5), (.25, .6))
    return [L(sky, 6), L(far, 3), L(mid, 1.6), L(ground, 1), L(snowfall, .8, blur=1.5), L(fg, .5)]


def set_den_inside(lit=0.6):
    """inside the den: earth walls, roots from the ceiling, faint warm light from the mouth"""
    def back(g):
        vgrad(g, [hx('#1c1a26'), hx('#2a2534'), hx('#3a3242')], -220, H + 220)
        glow(g, 1700, 520, 700, hx('#e9a066'), .35 * lit)
    def walls(g):
        g.set_source_rgb(*hx('#2f2a38'))
        g.move_to(-300, -300); g.line_to(W + 300, -300); g.line_to(W + 300, 250); g.curve_to(1400, 120, 600, 110, -300, 300); g.close_path(); g.fill()
        g.set_source_rgb(*hx('#3b3445')); g.move_to(-300, H + 300); g.line_to(-300, 900); g.curve_to(500, 820, 1400, 830, W + 300, 880); g.line_to(W + 300, H + 300); g.close_path(); g.fill()
        g.set_line_cap(cairo.LINE_CAP_ROUND)
        r = random.Random(4)
        for i in range(14):
            x = r.uniform(-100, W + 100); g.set_source_rgb(*hx('#1f1b28')); g.set_line_width(r.uniform(5, 14))
            g.move_to(x, 120 + r.uniform(-40, 40)); g.curve_to(x + r.uniform(-60, 60), 260, x + r.uniform(-80, 80), 330, x + r.uniform(-50, 50), 330 + r.uniform(40, 180)); g.stroke()
        # spruce needles bedding
        for i in range(60):
            x = r.uniform(-200, W + 200); y = r.uniform(880, 1000); g.set_source_rgba(*hx('#5a4a3e'), .6); g.set_line_width(3)
            g.move_to(x, y); g.line_to(x + r.uniform(-30, 30), y + r.uniform(-6, 6)); g.stroke()
    def fg(g):
        g.set_source_rgb(*hx('#14111b')); g.move_to(-300, -300); g.line_to(260, -300); g.curve_to(120, 300, 80, 700, 180, H + 300); g.line_to(-300, H + 300); g.close_path(); g.fill()
        r = random.Random(9); g.set_line_cap(cairo.LINE_CAP_ROUND)
        for i in range(5):
            g.set_source_rgb(*hx('#110e16')); g.set_line_width(r.uniform(14, 26)); x = r.uniform(300, W)
            g.move_to(x, -100); g.curve_to(x + 40, 100, x - 30, 170, x + 10, r.uniform(160, 260)); g.stroke()
    return [L(back, 4), L(walls, 1.15, blur=1.0), L(fg, .5)]


def set_spring_den():
    def sky(g):
        vgrad(g, [hx('#5a6788'), hx('#8692ad'), hx('#c3c2cc'), hx('#e3d3bf')], -220, H + 220)
        glow(g, 400, 380, 500, hx('#ffd9a8'), .5)
    def far(g): ridge(g, 620, 80, hx('#7a83a3'), seed=3); forest(g, 690, 60, 90, 170, hx('#5c6587'), seed=6)
    def mid(g):
        ridge(g, 820, 30, hx('#8fa0a3'), seed=8, step=120)
        r = random.Random(2)
        for i in range(40): g.set_source_rgba(*hx('#d9dbe6'), .8); g.save(); g.translate(r.uniform(-200, W + 200), r.uniform(850, 900)); g.scale(r.uniform(40, 130), 14); g.arc(0, 0, 1, 0, 7); g.restore(); g.fill()
        forest(g, 830, 14, 260, 420, hx('#3a4060'), seed=9)
    def ground(g):
        ridge(g, 905, 14, hx('#7d8f8a'), seed=12, step=150)
        g.set_source_rgb(*hx('#6d7d7a')); g.save(); g.translate(1330, 930); g.scale(380, 210); g.arc(0, 0, 1, math.pi, 0); g.restore(); g.fill()
        g.set_source_rgb(*hx('#2a2b3d')); g.set_line_width(14); g.set_line_cap(cairo.LINE_CAP_ROUND)
        for a in (-.6, -.2, .25, .7):
            g.move_to(1330, 735); g.curve_to(1330 + a * 120, 780, 1330 + a * 260, 800, 1330 + a * 340, 880); g.stroke()
        pine(g, 1330, 760, 620, hx('#2f3450'))
        g.set_source_rgb(*hx('#191826')); g.save(); g.translate(1330, 930); g.scale(150, 104); g.arc(0, 0, 1, math.pi, 0); g.restore(); g.fill()
    def fg(g): rock(g, 1820, H + 60, 420, 200, hx('#232434'), 5)
    return [L(sky, 6), L(far, 3), L(mid, 1.6), L(ground, 1), L(fg, .5)]


def set_camera_feed():
    """what the pole camera sees inside the den (grey night-vision look, drawn by overlay)"""
    def back(g):
        vgrad(g, [hx('#22242b'), hx('#3a3d45'), hx('#2a2c33')], -220, H + 220)
        glow(g, 960, 540, 900, hx('#c9d0d8'), .25)
    def roots(g):
        r = random.Random(3); g.set_line_cap(cairo.LINE_CAP_ROUND)
        for i in range(10):
            x = r.uniform(0, W); g.set_source_rgb(*hx('#1b1c22')); g.set_line_width(r.uniform(8, 20))
            g.move_to(x, -120); g.curve_to(x + 40, 80, x - 50, 160, x + r.uniform(-30, 30), r.uniform(160, 300)); g.stroke()
        g.set_source_rgb(*hx('#2b2d35')); g.move_to(-300, H + 300); g.line_to(-300, 880); g.curve_to(600, 820, 1300, 840, W + 300, 870); g.line_to(W + 300, H + 300); g.close_path(); g.fill()
    return [L(back, 4), L(roots, 1.1, blur=0.8)]


# ---------------- campsite / huckleberries (September dusk) ----------------
def set_campsite():
    def sky(g):
        vgrad(g, [hx('#2a2b47'), hx('#4b4a70'), hx('#86708a'), hx('#d39478')], -220, H + 220)
        stars(g, 40, 8, H * .3)
    def far(g): ridge(g, 600, 120, hx('#4f4b70'), seed=11, step=90); ridge(g, 680, 60, hx('#403f62'), seed=12)
    def mid(g): forest(g, 830, 26, 220, 420, hx('#262641'), seed=14)
    def ground(g):
        ridge(g, 905, 10, hx('#2f3044'), seed=15, step=160)
        # tent with warm glow
        glow(g, 520, 800, 360, WARM, .5)
        g.set_source_rgb(*hx('#e49a55')); g.move_to(340, 930); g.line_to(520, 650); g.line_to(700, 930); g.close_path(); g.fill()
        g.set_source_rgb(*hx('#ffcf8f')); g.move_to(480, 930); g.line_to(520, 760); g.line_to(560, 930); g.close_path(); g.fill()
        g.set_source_rgb(*hx('#2a2230')); g.set_line_width(4); g.move_to(340, 930); g.line_to(520, 650); g.line_to(700, 930); g.stroke()
        rock(g, 1180, 935, 90, 30, hx('#22212f'), 2)
    def fg(g): r = random.Random(4); [pine(g, x, H + 120, r.uniform(900, 1100), hx('#141424')) for x in (-60, 1960)]
    return [L(sky, 6), L(far, 3), L(mid, 1.6), L(ground, 1), L(fg, .45)]


def berrybush(g, x, y, s, col, berry, seed=1, n=14):
    r = random.Random(seed); g.set_source_rgb(*col)
    for i in range(7):
        g.arc(x + r.uniform(-60, 60) * s, y - r.uniform(20, 70) * s, r.uniform(35, 55) * s, 0, 7); g.fill()
    for i in range(n):
        bx, by = x + r.uniform(-75, 75) * s, y - r.uniform(15, 95) * s
        g.set_source_rgb(*berry); g.arc(bx, by, 7 * s, 0, 7); g.fill(); g.set_source_rgba(1, 1, 1, .35); g.arc(bx - 2 * s, by - 2 * s, 2.2 * s, 0, 7); g.fill(); g.set_source_rgb(*col)


def set_huckleberry(dark=0.0):
    def sky(g):
        c = [hx('#2d2d4a'), hx('#4d4a72'), hx('#8a7290'), hx('#c98d7c')]
        if dark: c = [mixc(x, hx('#1c1c30'), dark) for x in c]
        vgrad(g, c, -220, H + 220)
    def far(g): ridge(g, 560, 100, hx('#4a4768'), seed=21); forest(g, 640, 40, 120, 220, hx('#3a395c'), seed=22)
    def mid(g):
        ridge(g, 860, 60, hx('#353650'), seed=23, step=100)
        for i, x in enumerate(range(-100, W + 200, 230)): berrybush(g, x, 870 + (i % 2) * 20, .9, hx('#2c3048'), hx('#5a4f9a'), seed=i)
    def ground(g):
        ridge(g, 920, 18, hx('#2b2c40'), seed=24, step=120)
        for i, x in enumerate((180, 760, 1350, 1760)): berrybush(g, x, 945, 1.5, hx('#232538'), hx('#6c5fb8'), seed=30 + i, n=18)
    def fg(g): berrybush(g, 120, H + 140, 4.2, hx('#15151f'), hx('#4a4280'), seed=7, n=6)
    return [L(sky, 6), L(far, 3), L(mid, 1.6), L(ground, 1), L(fg, .45)]


# ---------------- forest day (bear life) ----------------
def set_forest_day(season='summer'):
    pal = {'summer': ([hx('#55678a'), hx('#7f93ad'), hx('#b8c1c9'), hx('#e2d2b8')], hx('#55607e'), hx('#3e4a5a'), hx('#5a6b66')),
           'autumn': ([hx('#4e5878'), hx('#7f7d9a'), hx('#c4a38c'), hx('#e8b98a')], hx('#6d5f7a'), hx('#4a3e52'), hx('#6b5d55'))}[season]
    def sky(g): vgrad(g, pal[0], -220, H + 220); glow(g, 1500, 300, 600, hx('#ffe3b0'), .45)
    def far(g): ridge(g, 600, 90, pal[1], seed=41); forest(g, 690, 60, 100, 200, mixc(pal[1], (0, 0, 0), .25), seed=42)
    def mid(g):
        ridge(g, 840, 30, pal[3], seed=43, step=120); forest(g, 850, 12, 300, 480, pal[2], seed=44)
    def ground(g):
        ridge(g, 915, 12, mixc(pal[3], (0, 0, 0), .2), seed=45, step=140)
        rock(g, 1400, 935, 220, 90, hx('#3c4150'), 6); rock(g, 300, 935, 140, 50, hx('#3c4150'), 8)
    def fg(g):
        r = random.Random(46)
        for i in range(14): g.set_source_rgb(*hx('#1b1d28')); g.move_to(r.uniform(-100, W + 100), H + 20); g.rel_line_to(r.uniform(-20, 20), -r.uniform(60, 160)); g.rel_line_to(10, 150); g.close_path(); g.fill()
    return [L(sky, 6), L(far, 3), L(mid, 1.6), L(ground, 1), L(fg, .5)]


def set_climb_tree():
    def sky(g): vgrad(g, [hx('#55678a'), hx('#8a9ab3'), hx('#c8c9cd')], -220, H + 220)
    def far(g): forest(g, 1100, 40, 500, 800, hx('#6a7591'), seed=51)
    def trunk(g):
        g.set_source_rgb(*hx('#2a2a38')); g.rectangle(880, -300, 170, H + 600); g.fill()
        g.set_source_rgba(0, 0, 0, .25)
        for y in range(-200, H + 200, 70): g.rectangle(900, y, 60, 8); g.fill()
        g.set_line_width(26); g.set_source_rgb(*hx('#2a2a38')); g.set_line_cap(cairo.LINE_CAP_ROUND)
        g.move_to(1000, 300); g.line_to(1400, 180); g.stroke(); g.move_to(920, 620); g.line_to(560, 520); g.stroke()
    return [L(sky, 6), L(far, 2.5), L(trunk, 1)]


# ---------------- Walt's cabin ----------------
def set_cabin_ext(time='morning'):
    skies = {'morning': [hx('#5d6a8d'), hx('#9197b3'), hx('#d6c4b9'), hx('#f0c99d')],
             'night': [hx('#1c1d33'), hx('#2b2d4b'), hx('#3e3f62'), hx('#4f4b6e')],
             'winter': [hx('#4a5274'), hx('#7a7f9e'), hx('#b8b6c8'), hx('#d8cfc8')]}
    sn = time == 'winter'
    def sky(g):
        vgrad(g, skies[time], -220, H + 220)
        if time == 'night': stars(g, 120); moon(g, 300, 200, 36)
        else: glow(g, 1600, 380, 500, hx('#ffd9a0'), .5)
    def far(g): ridge(g, 620, 90, hx('#6a6f92') if time != 'night' else hx('#34365a'), seed=61); forest(g, 700, 50, 100, 180, hx('#4f5577') if time != 'night' else hx('#2a2c4a'), seed=62, snow=hx('#c9c8da') if sn else None)
    def mid(g):
        gc = SNOW if sn else (hx('#5e6a6c') if time != 'night' else hx('#2f3346'))
        ridge(g, 860, 20, gc, seed=63, step=140)
        cabin(g, 1250, 900, 520, 260, hx('#4a3a3a') if time != 'night' else hx('#2b2430'), hx('#2c2633'), lit=True)
        # porch + trash can
        g.set_source_rgb(*hx('#2a2230')); g.rectangle(930, 885, 640, 18); g.fill()
        g.set_source_rgb(*hx('#5d6370')); g.rectangle(1560, 820, 60, 80); g.fill(); g.set_source_rgb(*hx('#454a56')); g.rectangle(1552, 812, 76, 14); g.fill()
    def ground(g):
        gc = mixc(SNOW, (0, 0, 0), .05) if sn else (hx('#4f5a5c') if time != 'night' else hx('#262a3a'))
        ridge(g, 925, 10, gc, seed=64, step=160)
        # fence
        g.set_source_rgb(*hx('#2e2632')); g.set_line_width(9)
        for x in range(120, 760, 110): g.rectangle(x, 800, 16, 135); g.fill()
        g.rectangle(100, 820, 660, 12); g.fill(); g.rectangle(100, 870, 660, 12); g.fill()
    def fg(g): pine(g, 1880, H + 100, 1000, hx('#151525'))
    return [L(sky, 6), L(far, 3), L(mid, 1.3), L(ground, 1), L(fg, .45)]


def set_cabin_int():
    def back(g):
        vgrad(g, [hx('#2a2230'), hx('#3a2e38'), hx('#46363d')], -220, H + 220)
        g.set_source_rgba(0, 0, 0, .25); g.set_line_width(3)
        for y in range(-100, H + 100, 60): g.move_to(-300, y); g.line_to(W + 300, y); g.stroke()
        # fireplace
        g.set_source_rgb(*hx('#2a2430')); g.rectangle(1300, 450, 420, 480); g.fill()
        g.set_source_rgb(*hx('#140f16')); g.rectangle(1380, 640, 260, 290); g.fill()
        campfire(g, 1510, 910, .9)
        # window with night
        g.set_source_rgb(*hx('#2b2e4c')); g.rectangle(300, 300, 280, 260); g.fill(); g.set_source_rgb(*hx('#1f1a22')); g.set_line_width(10); g.rectangle(300, 300, 280, 260); g.stroke(); g.move_to(440, 300); g.line_to(440, 560); g.stroke()
        # shelf with pan
        g.rectangle(700, 380, 360, 14); g.fill()
    def floor(g):
        g.set_source_rgb(*hx('#2e2328')); g.rectangle(-300, 930, W + 600, 400); g.fill()
        # table
        g.set_source_rgb(*hx('#4a3530')); g.rectangle(620, 790, 520, 26); g.fill(); g.rectangle(650, 816, 22, 120); g.fill(); g.rectangle(1090, 816, 22, 120); g.fill()
        g.set_source_rgb(*hx('#d9d2c2')); g.save(); g.translate(880, 788); g.scale(70, 10); g.arc(0, 0, 1, 0, 7); g.restore(); g.fill()
        g.set_source_rgb(*hx('#b25a3e')); g.rectangle(840, 776, 26, 8); g.fill(); g.rectangle(872, 774, 26, 8); g.fill()
    return [L(back, 2.2), L(floor, 1)]


# ---------------- November den digging ----------------
def set_spruce_dig():
    def sky(g): vgrad(g, [hx('#3d4262'), hx('#6a6d8c'), hx('#a59aa8'), hx('#c9a691')], -220, H + 220)
    def far(g): ridge(g, 620, 80, hx('#5a5a7c'), seed=71); forest(g, 700, 50, 100, 180, hx('#45476a'), seed=72)
    def mid(g):
        ridge(g, 870, 40, hx('#5e5a62'), seed=73, step=120)
        g.set_source_rgb(*hx('#252238')); g.set_line_width(20); g.set_line_cap(cairo.LINE_CAP_ROUND)
        for a in (-.7, -.3, .2, .6):
            g.move_to(1100, 700); g.curve_to(1100 + a * 140, 760, 1100 + a * 280, 780, 1100 + a * 380, 870); g.stroke()
        pine(g, 1100, 720, 700, hx('#252238'))
        g.set_source_rgb(*hx('#1a1724')); g.save(); g.translate(1100, 880); g.scale(130, 80); g.arc(0, 0, 1, math.pi, 0); g.restore(); g.fill()
    def ground(g):
        ridge(g, 925, 12, hx('#4b4450'), seed=74, step=160)
        r = random.Random(3)
        for i in range(30): g.set_source_rgb(*hx('#5a4a4c')); g.arc(1300 + r.uniform(-120, 160), 920 + r.uniform(-15, 10), r.uniform(6, 16), 0, 7); g.fill()
    def fg(g):
        r = random.Random(8)
        for i in range(30): g.set_source_rgba(*hx('#d98a4a'), .8); g.save(); g.translate(r.uniform(-100, W + 100), r.uniform(-100, H)); g.rotate(r.uniform(0, 6)); g.scale(12, 6); g.arc(0, 0, 1, 0, 7); g.restore(); g.fill()
    return [L(sky, 6), L(far, 3), L(mid, 1.3), L(ground, 1), L(fg, .6, blur=6)]


# ---------------- Alaska lab den (2011) ----------------
def set_lab_den():
    def back(g):
        vgrad(g, [hx('#1d2030'), hx('#262a3d'), hx('#30344a')], -220, H + 220)
        # wooden den box
        g.set_source_rgb(*hx('#3a3442')); g.rectangle(300, 380, 1100, 560); g.fill()
        g.set_source_rgb(*hx('#151520')); g.rectangle(340, 420, 1020, 500); g.fill()
        g.set_source_rgba(0, 0, 0, .3); g.set_line_width(3)
        for x in range(300, 1400, 90): g.move_to(x, 380); g.line_to(x, 940); g.stroke()
        # straw
        r = random.Random(2)
        for i in range(160): g.set_source_rgba(*hx('#8a7650'), .5); g.set_line_width(2); x = r.uniform(350, 1350); y = r.uniform(870, 915); g.move_to(x, y); g.line_to(x + r.uniform(-25, 25), y + r.uniform(-5, 5)); g.stroke()
        # camera & sensor
        g.set_source_rgb(*hx('#0d0d14')); g.rectangle(1240, 440, 80, 40); g.fill(); glow(g, 1312, 460, 30, (1, .25, .2), .9)
        # monitor on the right
        g.set_source_rgb(*hx('#121522')); g.rectangle(1480, 380, 360, 260); g.fill(); g.set_source_rgb(*hx('#1b2b33')); g.rectangle(1500, 400, 320, 220); g.fill()
        g.set_source_rgb(*hx('#2a2a3a')); g.rectangle(1640, 640, 40, 120); g.fill(); g.rectangle(1560, 760, 200, 16); g.fill()
        g.set_source_rgb(*hx('#262a3a')); g.rectangle(-300, 940, W + 600, 400); g.fill()
    return [L(back, 1.0, blur=2.0)]


# ---------------- Mount Rokko (2006) ----------------
def set_rokko(night=True):
    def sky(g):
        vgrad(g, [hx('#1d1f36'), hx('#2f3150'), hx('#4a4868'), hx('#6a5a74')] if night else [hx('#59688a'), hx('#8f9cb6'), hx('#cfc6c0')], -220, H + 220)
        if night: stars(g, 80, 3, H * .4)
    def city(g):
        ridge(g, 700, 20, hx('#2a2b45') if night else hx('#6d7595'), seed=81, step=200)
        r = random.Random(5)
        for i in range(260):
            x = r.uniform(-200, W + 200); y = r.uniform(705, 790)
            if night: g.set_source_rgba(*mixc(WARM2, WARM, r.random()), r.uniform(.5, 1)); g.arc(x, y, r.uniform(1.5, 3.5), 0, 7); g.fill()
        # sea line
        g.set_source_rgb(*hx('#252a48') if night else hx('#7d8db0')); g.rectangle(-300, 640, W + 600, 60); g.fill()
    def slope(g):
        g.set_source_rgb(*hx('#33384a') if night else hx('#6b7a6a'))
        g.move_to(-300, 760); g.curve_to(500, 800, 1200, 880, W + 300, 1000); g.line_to(W + 300, H + 300); g.line_to(-300, H + 300); g.close_path(); g.fill()
        r = random.Random(6); g.set_line_width(3)
        for i in range(220):
            x = r.uniform(-200, W + 200); y = 800 + (x + 300) / (W + 600) * 220 + r.uniform(0, 260)
            g.set_source_rgba(*hx('#4d5568') if night else hx('#8a9a7a'), .9); g.move_to(x, y); g.line_to(x + r.uniform(-8, 8), y - r.uniform(14, 34)); g.stroke()
    return [L(sky, 6), L(city, 3), L(slope, 1)]


def set_hospital():
    def back(g):
        vgrad(g, [hx('#3a4256'), hx('#4a5268'), hx('#596177')], -220, H + 220)
        g.set_source_rgb(*hx('#6d7a8f')); g.rectangle(1300, 250, 360, 300); g.fill(); g.set_source_rgb(*hx('#a9b7c8')); g.rectangle(1320, 270, 320, 260); g.fill()
        # bed
        g.set_source_rgb(*hx('#d7dbe2')); g.rectangle(450, 760, 820, 70); g.fill(); g.set_source_rgb(*hx('#8b95a8')); g.rectangle(430, 600, 30, 330); g.fill(); g.rectangle(1260, 700, 30, 230); g.fill()
        g.set_source_rgb(*hx('#e9ecf0')); g.save(); g.translate(560, 740); g.scale(90, 30); g.arc(0, 0, 1, 0, 7); g.restore(); g.fill()
        # monitor
        g.set_source_rgb(*hx('#1a1f2b')); g.rectangle(1400, 560, 250, 170); g.fill(); g.set_source_rgb(*hx('#2c3e44')); g.rectangle(1412, 572, 226, 146); g.fill()
        g.set_source_rgb(*hx('#2e3446')); g.rectangle(-300, 930, W + 600, 400); g.fill()
    return [L(back, 1.0, blur=2.0)]


def set_space():
    def sky(g):
        vgrad(g, [hx('#10111f'), hx('#1c1c33'), hx('#2b2440')], -220, H + 220); stars(g, 400, 9, H + 200)
        glow(g, 1500, 300, 260, hx('#e0784a'), .5); g.set_source_rgb(*hx('#c9623e')); g.arc(1500, 300, 90, 0, 7); g.fill()
        g.set_source_rgba(0, 0, 0, .25); g.arc(1470, 290, 90, 0, 7); g.fill()
    def ship(g):
        # sleeping pod window in a ship
        g.set_source_rgb(*hx('#3a3f55')); g.rectangle(-300, 620, W + 600, 600); g.fill()
        for x in (420, 960, 1500):
            g.set_source_rgb(*hx('#252a3c')); g.save(); g.translate(x, 860); g.scale(220, 150); g.arc(0, 0, 1, 0, 7); g.restore(); g.fill()
            glow(g, x, 860, 220, hx('#8ab4d8'), .5)
            g.set_source_rgb(*hx('#a9c6de')); g.save(); g.translate(x, 860); g.scale(190, 122); g.arc(0, 0, 1, 0, 7); g.restore(); g.set_source_rgba(*hx('#a9c6de'), .35); g.fill()
    return [L(sky, 5), L(ship, 1)]


# ---------------- 1660s ----------------
def set_old_forest():
    def sky(g): vgrad(g, [hx('#3d3a52'), hx('#5d5672'), hx('#9a8a92'), hx('#c8a88c')], -220, H + 220)
    def far(g): forest(g, 760, 70, 180, 360, hx('#4f4a66'), seed=91)
    def mid(g): ridge(g, 880, 20, hx('#3d3a4a'), seed=92, step=150); forest(g, 890, 16, 420, 620, hx('#2b2838'), seed=93)
    def ground(g): ridge(g, 925, 10, hx('#33303d'), seed=94, step=160)
    def fg(g): [pine(g, x, H + 140, 1100, hx('#16141e')) for x in (-40, 1980)]
    return [L(sky, 6), L(far, 3), L(mid, 1.6), L(ground, 1), L(fg, .45)]


def set_court():
    def back(g):
        vgrad(g, [hx('#2e2838'), hx('#3e3446'), hx('#4a3e4c')], -220, H + 220)
        # arches + windows
        for x in range(160, W, 420):
            g.set_source_rgb(*hx('#3a3044')); g.rectangle(x, 160, 260, 520); g.fill(); g.arc(x + 130, 160, 130, math.pi, 0); g.fill()
            glow(g, x + 130, 360, 300, hx('#f2b06a'), .35)
            g.set_source_rgb(*hx('#c9a27a')); g.rectangle(x + 40, 200, 180, 420); g.set_source_rgba(*hx('#d8b48a'), .55); g.fill(); g.arc(x + 130, 200, 90, math.pi, 0); g.fill()
            g.set_source_rgb(*hx('#2c2434')); g.set_line_width(8); g.move_to(x + 130, 110); g.line_to(x + 130, 620); g.stroke()
        # chandelier
        glow(g, 960, 120, 220, WARM2, .6)
        g.set_source_rgb(*hx('#2a2230')); g.rectangle(-300, 930, W + 600, 400); g.fill()
        # throne
        g.set_source_rgb(*hx('#5a2e3a')); g.rectangle(1450, 640, 200, 290); g.fill(); g.set_source_rgb(*hx('#d8a54a')); g.rectangle(1440, 620, 220, 24); g.fill()
        # carpet
        g.set_source_rgb(*hx('#6a2e3a')); g.move_to(900, 930); g.line_to(1100, 930); g.line_to(1250, H + 300); g.line_to(750, H + 300); g.close_path(); g.fill()
    return [L(back, 1.0, blur=2.0)]


def set_kitchen():
    def back(g):
        vgrad(g, [hx('#2c2530'), hx('#3d3238'), hx('#4a3c3e')], -220, H + 220)
        g.set_source_rgb(*hx('#2a2026')); g.rectangle(1250, 420, 520, 510); g.fill(); campfire(g, 1510, 910, 1.1)
        # pots
        for x in (400, 520, 640): g.set_source_rgb(*hx('#1d1a22')); g.arc(x, 520, 40, 0, math.pi); g.fill(); g.rectangle(x - 46, 500, 92, 14); g.fill()
        g.set_source_rgb(*hx('#3c2e2a')); g.rectangle(300, 560, 460, 12); g.fill()
        # small window showing the forest
        g.set_source_rgb(*hx('#5b6a84')); g.rectangle(860, 260, 220, 200); g.fill(); forest(g, 460, 6, 80, 140, hx('#33395a'), seed=7, x0=870, x1=1070)
        g.set_source_rgb(*hx('#1f191f')); g.set_line_width(12); g.rectangle(860, 260, 220, 200); g.stroke()
        g.set_source_rgb(*hx('#2a2026')); g.rectangle(-300, 930, W + 600, 400); g.fill()
    return [L(back, 1.0, blur=2.0)]


# ---------------- town ----------------
def set_town(time='day'):
    def sky(g):
        vgrad(g, [hx('#55658a'), hx('#8a96b2'), hx('#cbc3c0'), hx('#e8cba6')] if time == 'day' else [hx('#202238'), hx('#33355a'), hx('#4f4a6c')], -220, H + 220)
    def far(g): ridge(g, 560, 120, hx('#6c7495'), seed=101)
    def houses(g):
        r = random.Random(102)
        x = -200
        while x < W + 200:
            w = r.uniform(220, 320); h = r.uniform(200, 300); col = mixc(hx('#4a4a62'), hx('#6a5e6a'), r.random())
            g.set_source_rgb(*col); g.rectangle(x, 920 - h, w, h); g.fill()
            g.set_source_rgb(*mixc(col, (0, 0, 0), .3)); g.move_to(x - 15, 920 - h); g.line_to(x + w / 2, 920 - h - 110); g.line_to(x + w + 15, 920 - h); g.close_path(); g.fill()
            for k in range(2):
                wx = x + 40 + k * (w - 120); g.set_source_rgb(*(WARM2 if time != 'day' else hx('#b9c3d6'))); g.rectangle(wx, 920 - h + 60, 50, 60); g.fill()
            x += w + r.uniform(30, 90)
    def street(g):
        g.set_source_rgb(*hx('#3a3c4c')); g.rectangle(-300, 930, W + 600, 400); g.fill()
        g.set_source_rgb(*hx('#d8d2c2')); [g.rectangle(x, 1010, 90, 10) or g.fill() for x in range(-200, W + 200, 220)]
        # car
        g.set_source_rgb(*hx('#2a2c3a')); g.rectangle(1300, 860, 300, 70); g.fill(); g.rectangle(1360, 815, 170, 55); g.fill()
        g.set_source_rgb(*INK); g.arc(1360, 935, 26, 0, 7); g.fill(); g.arc(1540, 935, 26, 0, 7); g.fill()
    return [L(sky, 6), L(far, 3), L(houses, 1.4), L(street, 1)]


def set_classroom():
    def back(g):
        vgrad(g, [hx('#3d4560'), hx('#4c5470'), hx('#5c6078')], -220, H + 220)
        g.set_source_rgb(*hx('#2a3a36')); g.rectangle(300, 250, 900, 400); g.fill(); g.set_source_rgb(*hx('#8a6a4a')); g.set_line_width(14); g.rectangle(300, 250, 900, 400); g.stroke()
        g.set_source_rgba(1, 1, 1, .75); g.select_font_face('Inter', 0, 1); g.set_font_size(70); g.move_to(380, 380); g.show_text('A  B  C'); g.set_font_size(48); g.move_to(380, 470); g.show_text('bear  =  b-e-a-r')
        g.set_source_rgb(*hx('#9aa9c4')); g.rectangle(1400, 260, 300, 340); g.fill(); g.set_source_rgb(*hx('#2c3044')); g.set_line_width(12); g.rectangle(1400, 260, 300, 340); g.stroke()
        g.set_source_rgb(*hx('#363a4c')); g.rectangle(-300, 930, W + 600, 400); g.fill()
        for x in (500, 1000): g.set_source_rgb(*hx('#5a4438')); g.rectangle(x, 800, 260, 20); g.fill(); g.rectangle(x + 20, 820, 16, 110); g.fill(); g.rectangle(x + 224, 820, 16, 110); g.fill()
    return [L(back, 1.0, blur=2.0)]


def set_bedroom():
    def back(g):
        vgrad(g, [hx('#1f2134'), hx('#2b2d45'), hx('#3a3852')], -220, H + 220)
        g.set_source_rgb(*hx('#3c4266')); g.rectangle(1250, 260, 300, 300); g.fill(); moon(g, 1400, 360, 30)
        g.set_source_rgb(*hx('#1a1a2a')); g.set_line_width(12); g.rectangle(1250, 260, 300, 300); g.stroke()
        # calendar NOVEMBER
        g.set_source_rgb(*hx('#d8d0c0')); g.rectangle(320, 300, 200, 220); g.fill(); g.set_source_rgb(*hx('#c4563c')); g.rectangle(320, 300, 200, 50); g.fill()
        g.set_source_rgb(1, 1, 1); g.select_font_face('Inter', 0, 1); g.set_font_size(26); g.move_to(345, 336); g.show_text('NOVEMBER')
        g.set_source_rgb(*hx('#2a2c3e')); g.rectangle(-300, 930, W + 600, 400); g.fill()
        # bed (kid sleeps under it)
        g.set_source_rgb(*hx('#4a4f72')); g.rectangle(600, 720, 760, 90); g.fill(); g.set_source_rgba(0, 0, 0, .28); g.rectangle(630, 810, 700, 120); g.fill(); g.set_source_rgb(*hx('#5a6088')); g.rectangle(606, 810, 26, 120); g.fill(); g.rectangle(1328, 810, 26, 120); g.fill(); g.set_source_rgb(*hx('#5a6088')); g.rectangle(600, 640, 26, 170); g.fill()
        g.set_source_rgb(*hx('#d8d4e2')); g.save(); g.translate(700, 705); g.scale(80, 24); g.arc(0, 0, 1, 0, 7); g.restore(); g.fill()
    return [L(back, 1.0, blur=2.0)]


def set_green_slope():
    def sky(g): vgrad(g, [hx('#5a6c8e'), hx('#8fa0b8'), hx('#cfd0cc'), hx('#ecd8b8')], -220, H + 220); glow(g, 300, 260, 500, hx('#ffe1ad'), .5)
    def far(g): ridge(g, 520, 160, hx('#7a86a8'), seed=111, step=120); ridge(g, 600, 90, hx('#6d7d98'), seed=112)
    def mid(g):
        g.set_source_rgb(*hx('#6f8574')); g.move_to(-300, 760); g.curve_to(500, 640, 1200, 660, W + 300, 760); g.line_to(W + 300, H + 300); g.line_to(-300, H + 300); g.close_path(); g.fill()
        forest(g, 760, 10, 120, 200, hx('#465a5a'), seed=113, x0=-300, x1=500); forest(g, 760, 10, 120, 200, hx('#465a5a'), seed=114, x0=1500, x1=2200)
    def ground(g):
        g.set_source_rgb(*hx('#3f4a52')); g.rectangle(-300, 930, W + 600, 400); g.fill()
    return [L(sky, 6), L(far, 3), L(mid, 1.8), L(ground, 1)]


def set_forest_edge(time='morning'):
    def sky(g): vgrad(g, [hx('#4e5a7e'), hx('#8088a6'), hx('#c6b9b8'), hx('#eac4a0')], -220, H + 220)
    def far(g): ridge(g, 600, 90, hx('#6a7092'), seed=121)
    def forest_side(g): forest(g, 920, 22, 400, 700, hx('#252840'), seed=122, x0=-300, x1=820)
    def house_side(g):
        g.set_source_rgb(*hx('#4f5a5c')); g.rectangle(-300, 930, W + 600, 400); g.fill()
        cabin(g, 1500, 925, 420, 220, hx('#4a3a3a'), hx('#2c2633'))
        # ranger truck
        g.set_source_rgb(*hx('#5d6a52')); g.rectangle(1000, 850, 300, 80); g.fill(); g.rectangle(1180, 800, 120, 60); g.fill()
        g.set_source_rgb(*INK); g.arc(1060, 935, 28, 0, 7); g.fill(); g.arc(1250, 935, 28, 0, 7); g.fill()
    return [L(sky, 6), L(far, 3), L(forest_side, 1.4), L(house_side, 1)]


def set_meadow_spring():
    def sky(g): vgrad(g, [hx('#5c6c8e'), hx('#94a2ba'), hx('#d2cdc6'), hx('#ecd3ae')], -220, H + 220)
    def far(g): ridge(g, 600, 100, hx('#7c88a6'), seed=131); forest(g, 700, 60, 100, 180, hx('#5b6688'), seed=132)
    def mid(g): ridge(g, 860, 30, hx('#7d8e86'), seed=133, step=140)
    def ground(g):
        ridge(g, 925, 10, hx('#667868'), seed=134, step=160)
        r = random.Random(5)
        for i in range(60): g.set_source_rgb(*r.choice([hx('#e8d27a'), hx('#e6e0d8'), hx('#c890b8')])); g.arc(r.uniform(-200, W + 200), r.uniform(935, 1060), r.uniform(3, 6), 0, 7); g.fill()
    return [L(sky, 6), L(far, 3), L(mid, 1.6), L(ground, 1)]


# ---------------- graphic sets ----------------
CARD_BG = hx('#0f2422'); CARD_BG2 = hx('#163532'); CARD_FG = hx('#cfe8dc'); CARD_HI = hx('#ffa24c')


def set_card():
    def back(g):
        gr = cairo.RadialGradient(W / 2, H / 2, 100, W / 2, H / 2, 1300)
        gr.add_color_stop_rgb(0, *CARD_BG2); gr.add_color_stop_rgb(1, *CARD_BG); g.set_source(gr); g.paint()
        speedlines(g, CARD_FG, 46, 3, .09)
    return [L(back, 1.0, margin=120, blur=0)]


def set_title():
    def back(g):
        vgrad(g, [hx('#191a2e'), hx('#24263f'), hx('#2f2f4c')], -220, H + 220); stars(g, 160, 31)
        ridge(g, 820, 60, hx('#2a2c48'), seed=141); forest(g, 860, 40, 120, 260, hx('#1c1d33'), seed=142, snow=hx('#5c5e82'))
    return [L(back, 2.0)]
