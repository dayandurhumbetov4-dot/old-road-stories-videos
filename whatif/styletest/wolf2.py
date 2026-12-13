"""Colored puppet wolf, side view (facing right). Poses: lie (injured), sit, stand."""
import math
from char import smooth_closed, hexc
from char2 import part, OUT
P = dict(fur='#8e9299', fur_sh='#5e626a', fur_lt='#d8d4cc', dark='#3e4148', nose='#1d1b1e', eye='#e9a43a', ear_in='#7a5a55')

def tufts(ctx, pts, col, n=1):
    ctx.set_source_rgba(*hexc(col, .75)); ctx.set_line_width(2.5); ctx.set_line_cap(1)
    for (x0, y0), (x1, y1) in zip(pts[:-1], pts[1:]):
        mx, my = (x0+x1)/2, (y0+y1)/2; dx, dy = x1-x0, y1-y0; L = math.hypot(dx, dy)+1e-6
        nx, ny = -dy/L, dx/L
        ctx.move_to(mx, my); ctx.line_to(mx+nx*10+dx/L*6, my+ny*10+dy/L*6); ctx.stroke()

class WRig:
    def __init__(s, **kw):
        s.pose = 'sit'; s.breath = 0.0; s.head = 0.0; s.howl = 0.0; s.ear = 0.0; s.tail = 0.0; s.blink = 0.0
        s.eye_open = 1.0; s.rim = (1, .85, .6); s.rim_side = -1; s.rim_amt = .8; s.warm = 0
        s.__dict__.update(kw)

def head(ctx, r, hx, hy, ang, hs=1.18):
    ctx.save(); ctx.translate(hx, hy); ctx.rotate(math.radians(ang)); ctx.scale(hs, hs)
    for k, ex in ((0, 6), (1, 34)):
        def ear(ex=ex):
            smooth_closed(ctx, [(ex-14, -40), (ex+2-r.ear*6, -100), (ex+22, -44)], .2)
        part(ctx, r, ear, P['fur'] if k else P['fur_sh'], P['fur_sh'], lw=3.5)
        if k:
            smooth_closed(ctx, [(ex-6, -46), (ex+2-r.ear*6, -86), (ex+14, -48)], .2); ctx.set_source_rgba(*hexc(P['ear_in'])); ctx.fill()
    def skull():
        smooth_closed(ctx, [(-34, 30), (-40, -10), (-20, -44), (20, -52), (52, -40), (88, -22), (120, -14), (128, -4), (122, 8), (90, 14), (60, 30), (20, 44), (-14, 46)], .35)
    part(ctx, r, skull, P['fur'], P['fur_sh'], lt=P['fur_lt'])
    # light muzzle + cheek ruff
    smooth_closed(ctx, [(52, -6), (118, -8), (122, 6), (90, 16), (56, 26), (30, 40), (0, 46), (20, 20)], .4)
    ctx.set_source_rgba(*hexc(P['fur_lt'])); ctx.fill()
    ctx.set_source_rgba(*hexc(P['dark'])); ctx.set_line_width(2.5)
    ctx.move_to(60, -34); ctx.curve_to(80, -26, 100, -18, 118, -14); ctx.stroke()
    ctx.save(); ctx.translate(124, -8); ctx.scale(1, .75); ctx.arc(0, 0, 9, 0, 2*math.pi); ctx.restore(); ctx.set_source_rgba(*hexc(P['nose'])); ctx.fill()
    # mouth line (opens when howling)
    if r.howl > .1:
        smooth_closed(ctx, [(70, 10), (118, 6), (112, 10+16*r.howl), (80, 18+8*r.howl)], .3); ctx.set_source_rgba(.35, .12, .12, 1); ctx.fill()
    ctx.set_source_rgb(*OUT); ctx.set_line_width(2.5); ctx.move_to(70, 12); ctx.curve_to(90, 14, 105, 10, 118, 6); ctx.stroke()
    # eye
    ex, ey = 40, -22
    if r.eye_open*(1-r.blink) > .15:
        ctx.save(); ctx.translate(ex, ey); ctx.scale(1, .65*r.eye_open*(1-r.blink)); ctx.arc(0, 0, 9, 0, 2*math.pi); ctx.restore()
        ctx.set_source_rgba(*hexc(P['eye'])); ctx.fill_preserve(); ctx.set_source_rgb(*OUT); ctx.set_line_width(2.5); ctx.stroke()
        ctx.set_source_rgba(.05, .03, .03, 1); ctx.arc(ex+2, ey, 3.5*r.eye_open, 0, 2*math.pi); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, .9); ctx.arc(ex-1, ey-2, 1.6, 0, 2*math.pi); ctx.fill()
    else:
        ctx.set_source_rgb(*OUT); ctx.set_line_width(3); ctx.move_to(ex-9, ey); ctx.curve_to(ex-3, ey+4, ex+3, ey+4, ex+9, ey); ctx.stroke()
    ctx.set_source_rgba(*hexc(P['dark'])); ctx.set_line_width(4); ctx.set_line_cap(1)
    ctx.move_to(ex-12, ey-14); ctx.line_to(ex+10, ey-11); ctx.stroke()
    ctx.restore()

def draw(ctx, r, x, y, s, flip=1):
    ctx.save(); ctx.translate(x, y); ctx.scale(s*flip, s)
    b = r.breath
    if r.pose == 'lie':
        ctx.save(); ctx.translate(-250, -70); ctx.rotate(math.radians(150 + 10*r.tail))
        def tail(): smooth_closed(ctx, [(0, -16), (60, -26), (140, -20), (190, 0), (140, 22), (60, 22), (0, 16)], .45)
        part(ctx, r, tail, P['fur'], P['fur_sh'], lt=P['fur_lt']); ctx.restore()
        def body():
            smooth_closed(ctx, [(-262, -40), (-250, -112-4*b), (-170, -150-5*b), (-40, -146-6*b), (60, -168-5*b), (120, -150), (150, -100), (150, -40), (100, -8), (-60, -4), (-220, -6)], .4)
        part(ctx, r, body, P['fur'], P['fur_sh'], lt=P['fur_lt'])
        # belly light
        smooth_closed(ctx, [(-200, -30), (-60, -24), (100, -26), (130, -60), (140, -30), (90, -8), (-60, -6), (-210, -10)], .4)
        ctx.set_source_rgba(*hexc(P['fur_lt'], .9)); ctx.fill()
        # back saddle dark
        smooth_closed(ctx, [(-230, -110-4*b), (-160, -146-5*b), (-40, -142-6*b), (40, -160-5*b), (30, -130), (-60, -118), (-180, -112)], .4)
        ctx.set_source_rgba(*hexc(P['dark'], .55)); ctx.fill()
        def haunch(): ctx.save(); ctx.translate(-180, -70); ctx.scale(1.15, 1); ctx.arc(0, 0, 66, 0, 2*math.pi); ctx.restore()
        part(ctx, r, haunch, P['fur'], P['fur_sh'], lt=P['fur_lt'])
        for px in (0, 26):
            def paw(px=px): smooth_closed(ctx, [(110+px, -40), (270+px, -34), (290+px, -18), (284+px, 2), (110+px, 2)], .35)
            part(ctx, r, paw, P['fur'] if px else P['fur_sh'], P['fur_sh'], lw=3.5)
            ctx.set_source_rgb(*OUT); ctx.set_line_width(2)
            for tx in (258, 270): ctx.move_to(tx+px, -6); ctx.line_to(tx+px+4, 2); ctx.stroke()
        def hpaw(): smooth_closed(ctx, [(-160, -24), (-60, -22), (-50, -6), (-60, 2), (-160, 2)], .35)
        part(ctx, r, hpaw, P['fur'], P['fur_sh'], lw=3.5)
        # bandage-like wound mark on the hind leg (limping wolf)
        ctx.set_source_rgba(.55, .18, .16, .8); ctx.set_line_width(4); ctx.move_to(-100, -16); ctx.line_to(-86, -8); ctx.stroke()
        head(ctx, r, 120, -160+10*(1-r.head), -18*(1-r.head) - 30*r.howl)
    else:  # sit
        ctx.save(); ctx.translate(-120, -16); ctx.rotate(math.radians(178+8*math.sin(r.tail)))
        def tail(): smooth_closed(ctx, [(0, -16), (60, -24), (130, -18), (170, 0), (130, 20), (60, 20), (0, 14)], .45)
        part(ctx, r, tail, P['fur'], P['fur_sh'], lt=P['fur_lt']); ctx.restore()
        def body():
            smooth_closed(ctx, [(-150, 0), (-128, -40), (-124, -112), (-96, -164), (-52, -192-3*b), (6, -228-3*b), (46, -262), (84, -236), (84, -170), (66, -110), (60, -40), (40, 0)], .35)
        part(ctx, r, body, P['fur'], P['fur_sh'], lt=P['fur_lt'])
        smooth_closed(ctx, [(46, -250), (80, -232), (78, -170), (60, -110), (40, -140), (30, -200)], .4)
        ctx.set_source_rgba(*hexc(P['fur_lt'])); ctx.fill()
        # chest ruff
        ctx.move_to(84, -230)
        for i in range(7): ctx.line_to(84+(8 if i % 2 else -2), -220+i*16)
        ctx.line_to(60, -120); ctx.line_to(70, -230); ctx.close_path(); ctx.set_source_rgba(*hexc(P['fur_lt'])); ctx.fill()
        def haunch(): ctx.save(); ctx.translate(-90, -60); ctx.scale(1, 1.05); ctx.arc(0, 0, 58, 0, 2*math.pi); ctx.restore()
        part(ctx, r, haunch, P['fur'], P['fur_sh'], lt=P['fur_lt'])
        for lx, c in ((22, P['fur_sh']), (52, P['fur'])):
            def fleg(lx=lx): smooth_closed(ctx, [(lx-14, -140), (lx+14, -140), (lx+12, -12), (lx+26, -8), (lx+26, 4), (lx-16, 4)], .25)
            part(ctx, r, fleg, c, P['fur_sh'], lw=3.5)
        def hpaw(): smooth_closed(ctx, [(-110, -18), (-40, -18), (-30, -4), (-36, 4), (-112, 4)], .3)
        part(ctx, r, hpaw, P['fur'], P['fur_sh'], lw=3.5)
        head(ctx, r, 52, -250, -12*r.head - 48*r.howl)
    ctx.restore()
