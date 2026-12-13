"""Character v2: more detailed puppet rig (knees, elbows, hands with thumbs, expressions, walk/crouch/kneel)."""
import math
from char import smooth_closed, hexc
OUT = (0.08, 0.06, 0.10)

PAL = dict(skin='#e6ab82', skin_sh='#bd7a5c', skin_lt='#f5c9a4', hair='#2a1c19', hair_lt='#5b3d31',
           tunic='#5f7041', tunic_sh='#3e4a2a', tunic_lt='#7f9157', pants='#6e4c34', pants_sh='#4b3224',
           fur='#8f8b86', fur_sh='#5d5955', fur_lt='#d2ccc2', boot='#4e3b2e', belt='#3b2a20', buckle='#c89b4a',
           eye='#f6f1e8', iris='#b9782a', lid='#c98e6c', mouth='#6e2f2a', tongue='#c45b52', cheek=(.86, .42, .38))

class Rig2:
    def __init__(self, **kw):
        self.breath = 0.0; self.blink = 0.0; self.turn = 0.0; self.look = (0.0, 0.0); self.tilt = 0.0
        self.brow = (0.0, 0.0)          # (raise, angle): raise>0 surprise; angle>0 worried, <0 determined
        self.mouth = 'smile'            # smile | open | o | flat | grin
        self.smile = 0.3; self.mouth_open = 0.0
        self.eye_squint = 0.0; self.eye_glow = 0.0
        self.lean = 0.0                 # torso lean deg
        self.drop = 0.0                 # body lowered by (units) - crouch/kneel
        self.legs = {-1: (4, 1.0, 0, 1.0), 1: (4, 1.0, 0, 1.0)}     # thigh ang, thigh fs, shin ang(rel), shin fs
        self.arms = {-1: (10, 8, 1.0, 'relax'), 1: (10, 8, 1.0, 'relax')}  # upper ang, fore ang(rel), fore fs, hand
        self.rim = (.75, .88, 1.0); self.rim_side = 1; self.rim_amt = .8
        self.warm = 0.0                 # warm bounce light on the shadow side
        self.__dict__.update(kw)

def part(ctx, rig, path_fn, col, col_sh, lw=4.0, rim=7, lt=None):
    ls = rig.rim_side
    ctx.save(); path_fn(); ctx.clip()
    ctx.set_source_rgba(*hexc(col_sh or col)); ctx.paint()
    ctx.save(); ctx.translate(ls*15, -7); path_fn(); ctx.set_source_rgba(*hexc(col)); ctx.fill(); ctx.restore()
    if lt:  # soft highlight towards the light
        ctx.save(); ctx.translate(ls*30, -16); path_fn(); ctx.set_source_rgba(*hexc(lt, .45)); ctx.fill(); ctx.restore()
    if rig.warm > 0:  # warm bounce on shadow side
        ctx.push_group(); path_fn(); ctx.set_source_rgba(1, .55, .25, .25*rig.warm); ctx.fill()
        ctx.set_operator(0); ctx.translate(ls*10, 0); path_fn(); ctx.fill(); ctx.pop_group_to_source(); ctx.paint()
    if rig.rim_amt > 0 and rim:
        r, g, b = rig.rim
        ctx.push_group(); path_fn(); ctx.set_source_rgba(r, g, b, rig.rim_amt); ctx.fill()
        ctx.set_operator(0); ctx.translate(-ls*rim, rim*.35); path_fn(); ctx.fill()
        ctx.pop_group_to_source(); ctx.paint()
    ctx.restore()
    if lw:
        path_fn(); ctx.set_source_rgb(*OUT); ctx.set_line_width(lw); ctx.set_line_join(1); ctx.stroke()

def seg(ctx, rig, x0, y0, ang, L, w0, w1, col, sh, lt=None, lw=4.0):
    a = math.radians(ang); dx, dy = math.sin(a), math.cos(a)
    x1, y1 = x0+dx*L, y0+dy*L; nx, ny = dy, -dx
    def p():
        ctx.move_to(x0+nx*w0, y0+ny*w0); ctx.line_to(x1+nx*w1, y1+ny*w1)
        ctx.arc(x1, y1, w1, math.atan2(ny, nx), math.atan2(ny, nx)+math.pi)
        ctx.line_to(x0-nx*w0, y0-ny*w0)
        ctx.arc(x0, y0, w0, math.atan2(-ny, -nx), math.atan2(-ny, -nx)+math.pi); ctx.close_path()
    part(ctx, rig, p, col, sh, lw=lw, lt=lt)
    return x1, y1

def hand(ctx, rig, x, y, ang, side, pose):
    a = math.radians(ang)
    ctx.save(); ctx.translate(x, y); ctx.rotate(-a)
    s = side
    def palm():
        if pose == 'open':
            smooth_closed(ctx, [(-16, -4), (-19, 16), (-14, 34), (-5, 38), (4, 39), (12, 35), (18, 18), (16, -4)], .5)
        elif pose == 'point':
            smooth_closed(ctx, [(-15, -4), (-17, 18), (-6, 26), (-3, 52), (5, 52), (8, 26), (16, 16), (14, -4)], .4)
        else:
            smooth_closed(ctx, [(-16, -4), (-18, 18), (-8, 30), (8, 30), (17, 16), (15, -4)], .5)
    def thumb():
        ctx.save(); ctx.translate(-s*15, 8); ctx.rotate(s*.6); ctx.scale(.55, 1)
        ctx.arc(0, 0, 13, 0, 2*math.pi); ctx.restore()
    part(ctx, rig, thumb, PAL['skin'], PAL['skin_sh'], lw=3, rim=4)
    part(ctx, rig, palm, PAL['skin'], PAL['skin_sh'], lw=3.5, rim=5, lt=PAL['skin_lt'])
    if pose == 'open':
        ctx.set_source_rgba(*hexc(PAL['skin_sh'])); ctx.set_line_width(2.2)
        for fx in (-7, 1, 9):
            ctx.move_to(fx, 26); ctx.line_to(fx+.5, 37); ctx.stroke()
    elif pose != 'point':
        ctx.set_source_rgba(*hexc(PAL['skin_sh'])); ctx.set_line_width(2.2)
        ctx.move_to(-10, 18); ctx.line_to(10, 18); ctx.stroke()
    # fur cuff
    ctx.move_to(-20, -8);
    for i in range(7): ctx.line_to(-20+i*6.6, -8+(5 if i % 2 else -1))
    ctx.line_to(20, -16); ctx.line_to(-20, -16); ctx.close_path()
    ctx.set_source_rgba(*hexc(PAL['fur_lt'])); ctx.fill_preserve(); ctx.set_source_rgb(*OUT); ctx.set_line_width(2.5); ctx.stroke()
    ctx.restore()

def arm(ctx, rig, sx, sy, side):
    up, fo, ffs, pose = rig.arms[side]
    ex, ey = seg(ctx, rig, sx, sy, side*up, 98, 21, 17, PAL['tunic'], PAL['tunic_sh'], PAL['tunic_lt'])
    # sleeve fold
    ctx.set_source_rgba(*hexc(PAL['tunic_sh'])); ctx.set_line_width(2.5)
    a = math.radians(side*up); ctx.move_to(sx+math.sin(a)*55-8, sy+math.cos(a)*55); ctx.line_to(sx+math.sin(a)*65+8, sy+math.cos(a)*62); ctx.stroke()
    hx, hy = seg(ctx, rig, ex, ey, side*(up+fo), 90*ffs, 17, 14, PAL['tunic'], PAL['tunic_sh'], PAL['tunic_lt'])
    hand(ctx, rig, hx, hy, side*(up+fo), side, pose)
    return hx, hy

def leg(ctx, rig, hx, hy, side):
    ta, tfs, sa, sfs = rig.legs[side]
    kx, ky = seg(ctx, rig, hx, hy, side*ta, 112*tfs, 31, 26, PAL['pants'], PAL['pants_sh'])
    fx, fy = seg(ctx, rig, kx, ky, side*(ta+sa), 104*sfs, 26, 22, PAL['pants'], PAL['pants_sh'])
    # leg wraps (fur strips)
    for k in range(3):
        t = .35+k*.2; wx, wy = kx+(fx-kx)*t, ky+(fy-ky)*t
        ctx.set_source_rgba(*hexc(PAL['fur_lt'], .8)); ctx.set_line_width(4)
        ctx.move_to(wx-22, wy-4); ctx.curve_to(wx-8, wy+3, wx+8, wy-6, wx+22, wy+1); ctx.stroke()
    if sfs < .25:   # kneeling: knee pad on the ground instead of a boot
        def knee(): 
            ctx.save(); ctx.translate(fx, fy+6); ctx.scale(1, .55); ctx.arc(0, 0, 30, 0, 2*math.pi); ctx.restore()
        part(ctx, rig, knee, PAL['pants'], PAL['pants_sh'])
        return fx, fy
    def boot():
        smooth_closed(ctx, [(fx-28, fy-30), (fx+26, fy-32), (fx+30+side*12, fy+2), (fx+28+side*16, fy+16), (fx-28, fy+16), (fx-33, fy-6)], .4)
    part(ctx, rig, boot, PAL['fur'], PAL['fur_sh'], lt=PAL['fur_lt'])
    ctx.set_source_rgba(*hexc(PAL['fur_sh'])); ctx.set_line_width(2.5)
    for k in range(3):
        ctx.move_to(fx-24, fy-20+k*11); ctx.curve_to(fx-5, fy-14+k*11, fx+10, fy-22+k*11, fx+26, fy-18+k*11); ctx.stroke()
    return fx, fy

def head(ctx, rig, hx, hy):
    t = rig.turn; fx = t*16
    ctx.save(); ctx.translate(hx, hy+75); ctx.rotate(math.radians(rig.tilt)); ctx.translate(-hx, -(hy+75))
    def hood():
        smooth_closed(ctx, [(-100+fx*.2, hy+42), (-108+fx*.2, hy-38), (-84, hy-98), (fx*.3, hy-124), (84, hy-98), (108+fx*.2, hy-38), (100+fx*.2, hy+42), (62, hy+74), (-62, hy+74)], .4)
    for s in (-1, 1):
        def ear(s=s):
            ex = s*60 + fx*.5
            smooth_closed(ctx, [(ex-s*32, hy-90), (ex+s*8, hy-150), (ex+s*24, hy-176), (ex+s*36, hy-130), (ex+s*38, hy-80)], .25)
        part(ctx, rig, ear, PAL['fur'], PAL['fur_sh'], lt=PAL['fur_lt'])
        ex = s*60+fx*.5
        smooth_closed(ctx, [(ex-s*14, hy-96), (ex+s*14, hy-150), (ex+s*24, hy-128), (ex+s*26, hy-92)], .25)
        ctx.set_source_rgba(*hexc('#7a5650')); ctx.fill()
    part(ctx, rig, hood, PAL['fur'], PAL['fur_sh'], lt=PAL['fur_lt'])
    # fur strands on the hood
    ctx.set_source_rgba(*hexc(PAL['fur_sh'], .7)); ctx.set_line_width(2.5); ctx.set_line_cap(1)
    for i in range(14):
        a = math.radians(200+i*10); r0 = 96
        ctx.move_to(fx*.2+math.cos(a)*r0, hy-10+math.sin(a)*r0*1.05); ctx.line_to(fx*.2+math.cos(a)*(r0-16), hy-10+math.sin(a)*(r0-16)*1.05); ctx.stroke()
    # hood inner shadow
    smooth_closed(ctx, [(-80+fx*.4, hy+40), (-84+fx*.4, hy-40), (-64+fx*.6, hy-88), (fx, hy-100), (64+fx*.6, hy-88), (84+fx*.4, hy-40), (80+fx*.4, hy+40), (50, hy+64), (-50, hy+64)], .4)
    ctx.set_source_rgba(.22, .17, .18, 1); ctx.fill()
    def face():
        smooth_closed(ctx, [(-70+fx*.5, hy-40), (-60+fx*.7, hy-78), (fx, hy-88), (60+fx*.7, hy-78), (70+fx*.5, hy-40), (64+fx*.6, hy+16), (36+fx, hy+54), (fx, hy+63), (-36+fx, hy+54), (-64+fx*.6, hy+16)], .45)
    part(ctx, rig, face, PAL['skin'], PAL['skin_sh'], rim=6, lt=PAL['skin_lt'])
    def hair():
        pts = [(-68+fx*.5, hy-46), (-62+fx*.6, hy-84), (fx, hy-96), (62+fx*.6, hy-84), (68+fx*.5, hy-46)]
        fr = [(60+fx, hy-36), (46+fx, hy-60), (36+fx, hy-30), (18+fx, hy-62), (6+fx, hy-24), (-12+fx, hy-58), (-26+fx, hy-26), (-40+fx, hy-56), (-56+fx, hy-32)]
        smooth_closed(ctx, pts+fr, .25)
    part(ctx, rig, hair, PAL['hair'], None, rim=5)
    ctx.set_source_rgba(*hexc(PAL['hair_lt'], .8)); ctx.set_line_width(3); ctx.set_line_cap(1)
    for x0, x1 in ((-40, -28), (-5, 8), (30, 42)):
        ctx.move_to(x0+fx, hy-80); ctx.curve_to(x0+fx+4, hy-66, x1+fx-2, hy-58, x1+fx, hy-48); ctx.stroke()
    # cheeks
    for s in (-1, 1):
        ctx.save(); ctx.translate(s*40+fx, hy+20); ctx.scale(1, .6); ctx.arc(0, 0, 14, 0, 2*math.pi); ctx.restore()
        ctx.set_source_rgba(*PAL['cheek'], .3); ctx.fill()
    # eyes
    raise_, bang = rig.brow
    for s in (-1, 1):
        ex, ey = s*30+fx*1.1, hy-14
        w = 17*(1-.25*max(0, s*t)); hh = 20*(1-.35*rig.eye_squint)*(1+.12*max(0, raise_))
        def eyeshape():
            ctx.save(); ctx.translate(ex, ey); ctx.scale(w/20, hh/20); ctx.arc(0, 0, 20, 0, 2*math.pi); ctx.restore()
        eyeshape(); ctx.set_source_rgba(*hexc(PAL['eye'])); ctx.fill()
        ctx.save(); eyeshape(); ctx.clip()
        px, py = ex+rig.look[0]*7+t*3, ey+rig.look[1]*6+2
        if rig.eye_glow > 0: ctx.set_source_rgba(1, .75+.2*rig.eye_glow, .25, 1)
        else: ctx.set_source_rgba(*hexc(PAL['iris']))
        ctx.arc(px, py, 11.5, 0, 2*math.pi); ctx.fill()
        ctx.set_source_rgba(.45, .25, .08, .6); ctx.arc(px, py+3, 8, 0, math.pi); ctx.fill()
        ctx.set_source_rgba(.07, .04, .04, 1); ctx.arc(px, py, 5.5, 0, 2*math.pi); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, .95); ctx.arc(px-4, py-4, 3.2, 0, 2*math.pi); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, .6); ctx.arc(px+4, py+4, 1.4, 0, 2*math.pi); ctx.fill()
        # upper lid shadow
        ctx.set_source_rgba(.4, .25, .2, .25); ctx.rectangle(ex-25, ey-hh, 50, 6); ctx.fill()
        if rig.blink > 0:
            ctx.set_source_rgba(*hexc(PAL['lid'])); ctx.rectangle(ex-25, ey-hh-2, 50, (2*hh+4)*rig.blink); ctx.fill()
            ctx.set_source_rgb(*OUT); ctx.set_line_width(3); ctx.move_to(ex-22, ey-hh+(2*hh)*rig.blink); ctx.line_to(ex+22, ey-hh+(2*hh)*rig.blink); ctx.stroke()
        ctx.restore()
        eyeshape(); ctx.set_source_rgb(*OUT); ctx.set_line_width(3); ctx.stroke()
        # upper lash line thicker
        ctx.save(); ctx.translate(ex, ey); ctx.scale(w/20, hh/20); ctx.arc(0, 0, 20, math.radians(195), math.radians(345)); ctx.restore()
        ctx.set_line_width(5); ctx.set_line_cap(1); ctx.stroke()
        # brow: inner end at the nose side
        by = ey-hh-14-raise_*8
        inner_dy = bang*9   # +: inner end up (worried), -: inner end down (determined)
        ox, ix = ex+s*17, ex-s*15
        ctx.set_source_rgba(*hexc(PAL['hair'])); ctx.set_line_width(7); ctx.set_line_cap(1)
        ctx.move_to(ox, by+3); ctx.curve_to(ex+s*6, by-5, ex-s*4, by-5-inner_dy*.5, ix, by-inner_dy); ctx.stroke()
    # nose
    ctx.set_source_rgba(*hexc(PAL['skin_sh'])); ctx.set_line_width(3.5); ctx.set_line_cap(1)
    nx = fx*1.25
    ctx.move_to(nx+2, hy+2); ctx.curve_to(nx-7, hy+13, nx-3, hy+20, nx+6, hy+19); ctx.stroke()
    ctx.set_source_rgba(1, .9, .8, .6); ctx.arc(nx-2, hy+8, 2.5, 0, 2*math.pi); ctx.fill()
    # mouth
    mx, my = fx*1.15, hy+37; m = rig.mouth
    ctx.set_line_cap(1)
    if m in ('open', 'o', 'grin') or rig.mouth_open > .05:
        o = max(rig.mouth_open, .5 if m == 'o' else .35)
        ctx.save(); ctx.translate(mx, my+3)
        if m == 'o': ctx.scale(.7, o*1.1); ctx.arc(0, 0, 13, 0, 2*math.pi)
        else:
            ctx.move_to(-16, -3); ctx.curve_to(-8, 4+10*o, 8, 4+10*o, 16, -3-3*rig.smile); ctx.curve_to(8, -1, -8, -1, -16, -3)
        ctx.restore()
        ctx.set_source_rgba(*hexc(PAL['mouth'])); ctx.fill_preserve(); ctx.save(); ctx.clip()
        ctx.set_source_rgba(*hexc(PAL['tongue'])); ctx.arc(mx, my+14, 9, 0, 2*math.pi); ctx.fill()
        if m == 'grin': ctx.set_source_rgba(1, 1, 1, 1); ctx.rectangle(mx-14, my-6, 28, 6); ctx.fill()
        ctx.restore(); ctx.set_source_rgb(*OUT); ctx.set_line_width(3); ctx.stroke()
    elif m == 'flat':
        ctx.set_source_rgb(*OUT); ctx.set_line_width(3.5); ctx.move_to(mx-12, my); ctx.curve_to(mx-4, my+1, mx+4, my+1, mx+12, my-1); ctx.stroke()
    else:
        sm = rig.smile
        ctx.set_source_rgb(*OUT); ctx.set_line_width(3.5)
        ctx.move_to(mx-16, my-2); ctx.curve_to(mx-6, my+9*sm, mx+6, my+9*sm, mx+16, my-2-4*sm); ctx.stroke()
        if sm > .4:
            for s in (-1, 1):
                ctx.move_to(mx+s*16, my-2-(4*sm if s > 0 else 0)); ctx.line_to(mx+s*19, my-6); ctx.stroke()
    ctx.restore()

def draw(ctx, rig, x, y, scale, upper_only=False):
    b = rig.breath; d = rig.drop
    ctx.save(); ctx.translate(x, y); ctx.scale(scale, scale)
    hipx, hipy = 0, -250 + d
    if not upper_only:
        for s in (-1, 1): leg(ctx, rig, s*32, hipy, s)
    ctx.save(); ctx.translate(0, hipy); ctx.rotate(math.radians(rig.lean)); ctx.translate(0, -hipy)
    sh_y = hipy - 158 - 3*b
    def torso():
        smooth_closed(ctx, [(-70, sh_y+8), (0, sh_y-6), (70, sh_y+8), (64, sh_y+80), (58, hipy+8), (0, hipy+16), (-58, hipy+8), (-64, sh_y+80)], .35)
    ctx.save(); ctx.translate(0, hipy); ctx.scale(1, 1+.012*b); ctx.translate(0, -hipy)
    part(ctx, rig, torso, PAL['tunic'], PAL['tunic_sh'], lt=PAL['tunic_lt'])
    # tunic folds + lacing
    ctx.set_source_rgba(*hexc(PAL['tunic_sh'])); ctx.set_line_width(3); ctx.set_line_cap(1)
    for fxx, l in ((-34, 40), (30, 34), (-10, 26)):
        ctx.move_to(fxx, hipy-50); ctx.curve_to(fxx+4, hipy-40, fxx-2, hipy-30, fxx+2, hipy-50+l); ctx.stroke()
    ctx.set_source_rgba(*hexc(PAL['belt'])); ctx.set_line_width(2.5)
    for k in range(4):
        yy = sh_y+50+k*16; ctx.move_to(-7, yy); ctx.line_to(7, yy+8); ctx.move_to(7, yy); ctx.line_to(-7, yy+8); ctx.stroke()
    def belt(): ctx.rectangle(-60, hipy-22, 120, 22)
    part(ctx, rig, belt, PAL['belt'], None, lw=3, rim=3)
    ctx.rectangle(-10, hipy-24, 20, 26); ctx.set_source_rgba(*hexc(PAL['buckle'])); ctx.fill_preserve(); ctx.set_source_rgb(*OUT); ctx.set_line_width(2.5); ctx.stroke()
    def pouch(): smooth_closed(ctx, [(30, hipy-14), (54, hipy-14), (56, hipy+24), (42, hipy+32), (28, hipy+22)], .4)
    part(ctx, rig, pouch, '#7b5a3c', '#553d28', lw=3, rim=3)
    ctx.restore()
    # pelt cloak
    def pelt():
        pts = [(-96, sh_y+34), (-74, sh_y-20), (-30, sh_y-36), (30, sh_y-36), (74, sh_y-20), (96, sh_y+34)]
        jag = [(96-192*i/12, sh_y+44+(16 if i % 2 else 0)) for i in range(13)]
        smooth_closed(ctx, pts+jag, .22)
    part(ctx, rig, pelt, PAL['fur'], PAL['fur_sh'], lt=PAL['fur_lt'])
    ctx.set_source_rgba(*hexc(PAL['fur_lt'], .6)); ctx.set_line_width(2.5); ctx.set_line_cap(1)
    for i in range(12):
        xx = -80+i*14.5; ctx.move_to(xx, sh_y-12+abs(i-5.5)*3); ctx.curve_to(xx+3, sh_y, xx+2, sh_y+10, xx+6, sh_y+22); ctx.stroke()
    # bone necklace
    ctx.set_source_rgba(.25, .18, .14, 1); ctx.set_line_width(2)
    ctx.move_to(-34, sh_y-14); ctx.curve_to(-20, sh_y+22, 20, sh_y+22, 34, sh_y-14); ctx.stroke()
    ctx.save(); ctx.translate(0, sh_y+14); ctx.rotate(.2)
    smooth_closed(ctx, [(-5, -4), (5, -4), (3, 18), (0, 24), (-3, 18)], .4); ctx.set_source_rgba(.95, .9, .8, 1); ctx.fill_preserve()
    ctx.set_source_rgb(*OUT); ctx.set_line_width(2); ctx.stroke(); ctx.restore()
    # neck shadow + head
    hx, hy = 0, sh_y - 100 - 2.5*b
    head(ctx, rig, hx, hy)
    hands = {s: arm(ctx, rig, s*66, sh_y+10, s) for s in (-1, 1)}
    ctx.restore(); ctx.restore()
    return hands
