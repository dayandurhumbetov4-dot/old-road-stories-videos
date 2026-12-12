"""Puppet-rigged 2D character (boy raised by wolves) drawn with cairo.
Local coords: feet at y=0, up is negative y. Height ~600 units."""
import math
OUT = (0.09, 0.07, 0.11)

def hexc(h, a=1.0):
    h = h.lstrip('#'); return (int(h[0:2], 16)/255, int(h[2:4], 16)/255, int(h[4:6], 16)/255, a)

def smooth_closed(ctx, pts, t=0.5):
    n = len(pts); ctx.move_to(*pts[0])
    for i in range(n):
        p0, p1, p2, p3 = pts[i-1], pts[i], pts[(i+1) % n], pts[(i+2) % n]
        c1 = (p1[0]+(p2[0]-p0[0])*t/3, p1[1]+(p2[1]-p0[1])*t/3)
        c2 = (p2[0]-(p3[0]-p1[0])*t/3, p2[1]-(p3[1]-p1[1])*t/3)
        ctx.curve_to(*c1, *c2, *p2)
    ctx.close_path()

PAL = dict(skin='#e2a77f', skin_sh='#b97558', hair='#2b1d1a', tunic='#5d6b3f', tunic_sh='#3d4729',
           pants='#6b4a33', pants_sh='#4a3122', fur='#8d8a86', fur_sh='#5b5853', fur_lt='#c9c4bb',
           boot='#5a4636', belt='#3a2a20', eye='#f4efe6', iris='#c8862b', lid='#c98d6b', mouth='#7a3b33')

class Rig:
    def __init__(self, **kw):
        self.breath = 0.0      # -1..1
        self.blink = 0.0       # 0 open .. 1 closed
        self.turn = 0.0        # -1 left .. 1 right (face features shift)
        self.look = (0.0, 0.0) # pupil offset -1..1
        self.tilt = 0.0        # head tilt degrees
        self.smile = 0.3
        self.mouth_open = 0.0
        self.brow = 0.0        # +up (surprise) / - frown
        self.rarm = (8, 6)     # (upper deg from down, outward +), (forearm relative deg)
        self.larm = (8, 6)
        self.eye_glow = 0.0
        self.rim = (0.75, 0.88, 1.0)  # rim light colour
        self.rim_side = -1     # -1 light from left, +1 from right
        self.rim_amt = 0.8
        self.silhouette = False
        self.__dict__.update(kw)

def part(ctx, rig, path_fn, col, col_sh, lw=4.5, rim=7):
    ls = rig.rim_side
    # base + shadow
    ctx.save(); path_fn(); ctx.clip()
    if rig.silhouette:
        ctx.set_source_rgba(0.07, 0.06, 0.10, 1); ctx.paint()
    else:
        ctx.set_source_rgba(*hexc(col_sh or col)); ctx.paint()
        ctx.save(); ctx.translate(ls*16, -8); path_fn(); ctx.set_source_rgba(*hexc(col)); ctx.fill(); ctx.restore()
    # rim: band on light side = part minus (part shifted toward the shadow side)
    if rig.rim_amt > 0 and rim:
        r, g, b = rig.rim
        ctx.push_group()
        path_fn(); ctx.set_source_rgba(r, g, b, rig.rim_amt); ctx.fill()
        ctx.set_operator(0)  # CLEAR
        ctx.translate(-ls*rim, rim*0.3); path_fn(); ctx.fill()
        ctx.pop_group_to_source(); ctx.paint()
    ctx.restore()
    if not rig.silhouette and lw:
        path_fn(); ctx.set_source_rgb(*OUT); ctx.set_line_width(lw); ctx.set_line_join(1); ctx.stroke()
    else:
        ctx.new_path()

def limb(ctx, rig, x0, y0, ang, L, w0, w1, col, col_sh):
    """tapered limb from (x0,y0), ang in degrees from straight down (positive = toward +x)"""
    a = math.radians(ang); dx, dy = math.sin(a), math.cos(a)
    x1, y1 = x0+dx*L, y0+dy*L
    nx, ny = dy, -dx
    def p():
        ctx.move_to(x0+nx*w0, y0+ny*w0); ctx.line_to(x1+nx*w1, y1+ny*w1)
        ctx.arc(x1, y1, w1, math.atan2(ny, nx), math.atan2(ny, nx)+math.pi)
        ctx.line_to(x0-nx*w0, y0-ny*w0)
        ctx.arc(x0, y0, w0, math.atan2(-ny, -nx), math.atan2(-ny, -nx)+math.pi)
        ctx.close_path()
    part(ctx, rig, p, col, col_sh)
    return x1, y1

def arm(ctx, rig, sx, sy, side, ang):
    up, fo = ang
    s = side
    ex, ey = limb(ctx, rig, sx, sy, s*up, 100, 20, 17, PAL['tunic'], PAL['tunic_sh'])
    hx, hy = limb(ctx, rig, ex, ey, s*(up+fo), 92, 16, 13, PAL['tunic'], PAL['tunic_sh'])
    # cuff of fur + hand
    def hand():
        ctx.arc(hx, hy+4, 19, 0, 2*math.pi)
    part(ctx, rig, hand, PAL['skin'], PAL['skin_sh'], rim=5)
    return hx, hy

def draw(ctx, rig, x, y, scale, upper_only=False):
    b = rig.breath
    ctx.save(); ctx.translate(x, y); ctx.scale(scale, scale)
    sh_y = -405 - 3*b
    # ---- legs
    if not upper_only:
        for s in (-1, 1):
            limb(ctx, rig, s*30, -250, s*4, 215, 30, 24, PAL['pants'], PAL['pants_sh'])
            def boot(s=s):
                smooth_closed(ctx, [(s*36-30, -52), (s*36+26, -55), (s*36+34+s*14, -8), (s*36+30+s*18, 4), (s*36-30, 4), (s*36-36, -20)])
            part(ctx, rig, boot, PAL['fur'], PAL['fur_sh'])
            # fur wraps
            if not rig.silhouette:
                ctx.set_source_rgba(*hexc(PAL['fur_lt'], .7)); ctx.set_line_width(3)
                for k in range(3):
                    ctx.move_to(s*36-26, -46+k*12); ctx.curve_to(s*36-5, -40+k*12, s*36+10, -48+k*12, s*36+28, -44+k*12); ctx.stroke()
    # ---- back arm (left, side=-1) drawn before torso
    arm(ctx, rig, -64, sh_y+8, -1, rig.larm)
    # ---- torso
    def torso():
        smooth_closed(ctx, [(-66, sh_y+6), (0, sh_y-6), (66, sh_y+6), (60, -330), (52, -248), (0, -238), (-52, -248), (-60, -330)], 0.35)
    ctx.save(); ctx.translate(0, -240); ctx.scale(1, 1+0.012*b); ctx.translate(0, 240)
    part(ctx, rig, torso, PAL['tunic'], PAL['tunic_sh'])
    def belt():
        ctx.rectangle(-55, -262, 110, 20)
    part(ctx, rig, belt, PAL['belt'], None, lw=3, rim=0)
    if not rig.silhouette:  # stitches
        ctx.set_source_rgba(0, 0, 0, .25); ctx.set_line_width(2.5)
        ctx.move_to(0, sh_y+20); ctx.line_to(0, -265); ctx.stroke()
    ctx.restore()
    # ---- wolf pelt cloak over shoulders (jagged fur collar)
    def pelt():
        pts = [(-92, sh_y+30), (-70, sh_y-18), (-30, sh_y-34), (30, sh_y-34), (70, sh_y-18), (92, sh_y+30)]
        jag = []
        for i in range(11):
            t = i/10; xx = 92-184*t
            jag.append((xx, sh_y+42+(14 if i % 2 else 0)+math.sin(t*9)*4))
        smooth_closed(ctx, pts+jag, 0.25)
    part(ctx, rig, pelt, PAL['fur'], PAL['fur_sh'])
    if not rig.silhouette:
        ctx.set_source_rgba(*hexc(PAL['fur_lt'], .55)); ctx.set_line_width(3)
        for i in range(9):
            xx = -70+i*17; ctx.move_to(xx, sh_y-10+abs(i-4)*3); ctx.line_to(xx+6, sh_y+18); ctx.stroke()
    # ---- head (with hood)
    hx, hy = 0, -505 - 2.5*b
    ctx.save(); ctx.translate(hx, hy+70); ctx.rotate(math.radians(rig.tilt)); ctx.translate(-hx, -(hy+70))
    t = rig.turn
    # hood back + ears
    def hood():
        smooth_closed(ctx, [(-98, hy+40), (-104, hy-40), (-80, hy-96), (0, hy-120), (80, hy-96), (104, hy-40), (98, hy+40), (60, hy+70), (-60, hy+70)], 0.4)
    for s in (-1, 1):
        def ear(s=s):
            ex = s*62 + t*6
            ctx.move_to(ex-s*30, hy-92); ctx.line_to(ex+s*22, hy-170); ctx.line_to(ex+s*34, hy-78); ctx.close_path()
        part(ctx, rig, ear, PAL['fur'], PAL['fur_sh'], lw=4)
        if not rig.silhouette:
            ctx.move_to(s*62+t*6-s*14, hy-96); ctx.line_to(s*62+t*6+s*19, hy-146); ctx.line_to(s*62+t*6+s*24, hy-90); ctx.close_path()
            ctx.set_source_rgba(*hexc('#6e4f4a')); ctx.fill()
    part(ctx, rig, hood, PAL['fur'], PAL['fur_sh'])
    # face
    fx = t*14
    def face():
        smooth_closed(ctx, [(-70+fx*.5, hy-40), (-60+fx*.7, hy-78), (0+fx, hy-88), (60+fx*.7, hy-78), (70+fx*.5, hy-40), (64+fx*.6, hy+18), (34+fx, hy+56), (0+fx, hy+64), (-34+fx, hy+56), (-64+fx*.6, hy+18)], 0.45)
    part(ctx, rig, face, PAL['skin'], PAL['skin_sh'], rim=6)
    # hair fringe
    def hair():
        pts = [(-68+fx*.5, hy-44), (-62+fx*.6, hy-82), (0+fx, hy-94), (62+fx*.6, hy-82), (68+fx*.5, hy-44)]
        fr = [(58+fx, hy-38), (40+fx, hy-58), (30+fx, hy-30), (10+fx, hy-56), (-6+fx, hy-26), (-24+fx, hy-54), (-36+fx, hy-28), (-50+fx, hy-52)]
        smooth_closed(ctx, pts+fr, 0.2)
    part(ctx, rig, hair, PAL['hair'], None, rim=5)
    # cheeks
    if not rig.silhouette:
        for s in (-1, 1):
            ctx.save(); ctx.translate(s*40+fx, hy+20); ctx.scale(1, .6)
            ctx.arc(0, 0, 13, 0, 2*math.pi); ctx.restore(); ctx.set_source_rgba(.85, .42, .38, .28); ctx.fill()
    # eyes
    for s in (-1, 1):
        ex, ey = s*30+fx*1.1, hy-14
        w = 17*(1-0.25*max(0, s*t)); hgt = 20
        ctx.save(); ctx.translate(ex, ey); ctx.scale(w/20, 1)
        ctx.arc(0, 0, 20, 0, 2*math.pi); ctx.restore()
        if rig.silhouette:
            ctx.set_source_rgba(.95, .93, .88, 1); ctx.fill(); continue
        ctx.set_source_rgba(*hexc(PAL['eye'])); ctx.fill_preserve(); ctx.save(); ctx.clip()
        px, py = ex+rig.look[0]*7+t*3, ey+rig.look[1]*5+2
        if rig.eye_glow > 0:
            g = rig.eye_glow
            ctx.set_source_rgba(1, .72+.2*g, .25, 1)
        else:
            ctx.set_source_rgba(*hexc(PAL['iris']))
        ctx.arc(px, py, 11, 0, 2*math.pi); ctx.fill()
        ctx.set_source_rgba(.08, .05, .05, 1); ctx.arc(px, py, 5.5, 0, 2*math.pi); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, .95); ctx.arc(px-4, py-4, 3, 0, 2*math.pi); ctx.fill()
        # eyelid
        if rig.blink > 0:
            ctx.set_source_rgba(*hexc(PAL['lid'])); ctx.rectangle(ex-25, ey-24, 50, 46*rig.blink); ctx.fill()
            ctx.set_source_rgb(*OUT); ctx.set_line_width(3)
            ctx.move_to(ex-22, ey-22+44*rig.blink); ctx.line_to(ex+22, ey-22+44*rig.blink); ctx.stroke()
        ctx.restore()
        ctx.save(); ctx.translate(ex, ey); ctx.scale(w/20, 1); ctx.arc(0, 0, 20, 0, 2*math.pi); ctx.restore()
        ctx.set_source_rgb(*OUT); ctx.set_line_width(3.2); ctx.stroke()
        # brows
        ctx.set_line_width(6); ctx.set_line_cap(1); ctx.set_source_rgba(*hexc(PAL['hair']))
        by = ey-30-rig.brow*6
        ctx.move_to(ex-16, by+2+(3*s if rig.brow<0 else 0)); ctx.curve_to(ex-6, by-6, ex+6, by-6, ex+16, by+2-(3*s if rig.brow<0 else 0))
        ctx.stroke()
    # nose
    if not rig.silhouette:
        ctx.set_source_rgba(*hexc(PAL['skin_sh'])); ctx.set_line_width(3.5); ctx.set_line_cap(1)
        ctx.move_to(fx*1.2+2, hy+4); ctx.curve_to(fx*1.2-6, hy+14, fx*1.2-2, hy+20, fx*1.2+6, hy+19); ctx.stroke()
    # mouth
    mx, my = fx*1.15, hy+36
    if rig.silhouette:
        ctx.set_source_rgba(.95, .93, .88, 1); ctx.set_line_width(4); ctx.set_line_cap(1)
        ctx.move_to(mx-14, my-2); ctx.curve_to(mx-5, my+6*rig.smile, mx+5, my+6*rig.smile, mx+14, my-2); ctx.stroke()
    elif rig.mouth_open > 0.05:
        ctx.save(); ctx.translate(mx, my+4); ctx.scale(1, max(.2, rig.mouth_open))
        ctx.arc(0, 0, 11, 0, 2*math.pi); ctx.restore()
        ctx.set_source_rgba(*hexc(PAL['mouth'])); ctx.fill_preserve(); ctx.set_source_rgb(*OUT); ctx.set_line_width(3); ctx.stroke()
    else:
        ctx.set_source_rgb(*OUT); ctx.set_line_width(3.5); ctx.set_line_cap(1)
        ctx.move_to(mx-15, my-1); ctx.curve_to(mx-6, my+8*rig.smile, mx+6, my+8*rig.smile, mx+15, my-1-4*rig.smile); ctx.stroke()
    ctx.restore()  # head tilt
    # ---- front arm (right, side=+1)
    hand = arm(ctx, rig, 64, sh_y+8, 1, rig.rarm)
    ctx.restore()
    return hand
