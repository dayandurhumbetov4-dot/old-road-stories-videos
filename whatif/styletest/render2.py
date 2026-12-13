"""Style test 2 (30 s): AI plates + depth 2.5D parallax + detailed puppet boy + colored wolves."""
import sys, math, random, subprocess, numpy as np, cv2
import cairocffi as cairo, onnxruntime as ort
import char2, wolf2
from char2 import Rig2
from wolf2 import WRig
from render import soft_dot, glow_text, pop, ease, lerp, nz

W, H, FPS = 1920, 1080, 24
VO = 0.4
C1, C2, C3, TT, END = 6.4, 13.1, 21.7, 27.5, 31.5
BAR = 62
PW, PH = int(W*1.18), int(H*1.18)

# ------------------------------------------------------------ plates + depth
_SESS = None
def depth(img):
    global _SESS
    if _SESS is None: _SESS = ort.InferenceSession('/tmp/midas.onnx', providers=['CPUExecutionProvider'])
    x = cv2.resize(img, (256, 256))[:, :, ::-1].astype(np.float32)/255.
    x = (x-[0.485, 0.456, 0.406])/[0.229, 0.224, 0.225]
    d = _SESS.run(None, {_SESS.get_inputs()[0].name: x.transpose(2, 0, 1)[None].astype(np.float32)})[0][0]
    d = cv2.resize(d, (img.shape[1], img.shape[0])); d = (d-d.min())/(d.max()-d.min()+1e-6)
    return cv2.GaussianBlur(d, (0, 0), 8).astype(np.float32)

PL = {}
def plate(name):
    if name not in PL:
        im = cv2.imread(f'bg/{name}.jpg')
        im = cv2.resize(im, (PW, PH), interpolation=cv2.INTER_CUBIC)
        bl = cv2.GaussianBlur(im, (0, 0), 1.2); im = cv2.addWeighted(im, 1.4, bl, -.4, 0)   # mild sharpen
        d = depth(im)
        PL[name] = (im, d)
    return PL[name]
YY, XX = None, None
def plate_frame(name, cam):
    """2.5D: near pixels (d=1) zoom/move more than far pixels."""
    global YY, XX
    im, d = plate(name)
    if YY is None: YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)
    ox, oy = (PW-W)/2, (PH-H)/2
    dd = cv2.resize(d, (W, H)) if d.shape != (H, W) else d
    dd = d[int(oy):int(oy)+H, int(ox):int(ox)+W]
    zz = cam['z'] + cam['zf']*dd
    mx = (XX-W/2)/zz + W/2 - cam['sx']*dd + ox
    my = (YY-H/2)/zz + H/2 - cam['sy']*dd + oy
    return cv2.remap(im, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

def depth_at(name, x, y):
    im, d = plate(name); ox, oy = (PW-W)/2, (PH-H)/2
    return float(d[int(min(PH-1, max(0, y+oy))), int(min(PW-1, max(0, x+ox)))])

def world(ctx, cam, d0):
    """cairo transform that puts plate-space coords where the remapped plate shows depth d0"""
    z = cam['z'] + cam['zf']*d0
    ctx.translate(W/2, H/2); ctx.scale(z, z); ctx.translate(-W/2 + cam['sx']*d0, -H/2 + cam['sy']*d0)

def to_surface(bgr):
    a = np.dstack([bgr, np.full(bgr.shape[:2], 255, np.uint8)])
    a = np.ascontiguousarray(a)
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    np.ndarray((H, W, 4), np.uint8, sf.get_data())[:] = a
    sf.mark_dirty(); return sf

def tinted(ctx, fn, tint, amt):
    """draw a character into a group and pull it toward the scene light colour"""
    ctx.push_group(); fn()
    ctx.set_operator(cairo.OPERATOR_ATOP); ctx.set_source_rgba(*tint, amt); ctx.paint()
    ctx.pop_group_to_source(); ctx.paint()

def shadow(ctx, x, y, w, a=.45, col=(.12, .16, .3)):
    ctx.save(); ctx.translate(x, y); ctx.scale(1, .18); soft_dot(ctx, 0, 0, w, col, a); ctx.restore()

# ------------------------------------------------------------ particles
RS = random.Random(9)
FLAKES = [dict(x=RS.uniform(0, W*1.2), y=RS.uniform(0, H), d=d, r=RS.uniform(*rr), sp=RS.uniform(*sp), ph=RS.uniform(0, 6.28))
          for d, n, rr, sp in ((.4, 160, (1.2, 2.2), (20, 40)), (.9, 80, (2.4, 3.8), (45, 70)), (1.8, 16, (9, 15), (100, 150))) for _ in range(n)]
def flakes(ctx, t, cam, col=(.95, .97, 1), dens=1.0, wind=25, near=True):
    for k, f in enumerate(FLAKES):
        if k % 10 >= dens*10 or (f['d'] > 1 and not near): continue
        y = (f['y'] + t*f['sp']) % (H+80) - 40
        x = (f['x'] + t*wind*f['d'] + 16*math.sin(t*1.1+f['ph'])) % (W*1.2) - W*.1
        z = cam['z']+cam['zf']*min(1, f['d']*.6); x = W/2+(x-W/2)*z - cam['sx']*f['d']*.6; y = H/2+(y-H/2)*z
        if f['d'] > 1: soft_dot(ctx, x, y, f['r'], col, .5)
        else: ctx.set_source_rgba(*col, .5+.35*f['d']); ctx.arc(x, y, f['r'], 0, 2*math.pi); ctx.fill()

MOTES = [dict(x=RS.uniform(0, W), y=RS.uniform(0, H), r=RS.uniform(1.5, 4), ph=RS.uniform(0, 6.28)) for _ in range(70)]
def motes(ctx, t, col=(1, .9, .7)):
    for m in MOTES:
        x = (m['x'] + 25*math.sin(t*.35+m['ph']) + t*6) % W; y = (m['y'] - t*10 + 14*math.cos(t*.3+m['ph'])) % H
        soft_dot(ctx, x, y, m['r']*2.6, col, .22+.14*math.sin(t*2.2+m['ph']))

def rays(ctx, t, sx, sy, col, a=.12, n=7):
    ctx.save(); ctx.set_operator(cairo.OPERATOR_ADD)
    for i in range(n):
        ang = math.radians(60+i*9 + 2*math.sin(t*.4+i))
        L = 1700; w = math.radians(2.2+1.2*math.sin(i*1.7))
        g = cairo.RadialGradient(sx, sy, 0, sx, sy, L)
        al = a*(.6+.4*math.sin(t*.7+i*1.3))
        g.add_color_stop_rgba(0, *col, al); g.add_color_stop_rgba(1, *col, 0)
        ctx.move_to(sx, sy); ctx.arc(sx, sy, L, ang-w, ang+w); ctx.close_path(); ctx.set_source(g); ctx.fill()
    ctx.restore()

def paw_print(ctx, x, y, s, a=.55):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s*.45)
    col = (.33, .42, .6)
    ctx.set_source_rgba(*col, a); ctx.save(); ctx.scale(1.1, 1); ctx.arc(0, 0, 14, 0, 2*math.pi); ctx.restore(); ctx.fill()
    for dx, dy in ((-16, -18), (-6, -26), (6, -26), (16, -18)):
        ctx.arc(dx, dy, 6, 0, 2*math.pi); ctx.fill()
    ctx.restore()

# ------------------------------------------------------------ helpers
def breath(t): return math.sin(t*2*math.pi/3.0)
def blink(t, ts):
    for b in ts:
        d = t-b
        if 0 <= d < .18: return 1-abs(d-.09)/.09
    return 0
def hud(ctx, t, t0, t1, x, y, big, small, col=(1, .63, .2), glow=(1, .5, .1)):
    p = pop(t, t0) * (1-ease((t-t1)/.35))
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(p, p)
    glow_text(ctx, 0, 0, big, 'Anton', 92, col, glow, align=0, weight=cairo.FONT_WEIGHT_NORMAL)
    if small: glow_text(ctx, 4, 48, small, 'Inter Display', 28, (.97, .92, .82), (1, .8, .5), align=0, spacing=6)
    ctx.restore()

# ------------------------------------------------------------ scenes
def walk_pose(t, amp=1.0):
    ph = t*2*math.pi*0.85
    s = math.sin(ph)
    lift_l, lift_r = max(0, s)*amp, max(0, -s)*amp
    legs = {-1: (4, 1-.25*lift_l, 22*lift_l, 1.0), 1: (4, 1-.25*lift_r, 22*lift_r, 1.0)}
    arms = {-1: (12-6*s*amp, 10+8*max(0, s)*amp, 1, 'relax'), 1: (12+6*s*amp, 10+8*max(0, -s)*amp, 1, 'relax')}
    bob = abs(math.cos(ph))*7*amp
    return legs, arms, bob

def scene1(t):
    k = t/C1; e = ease(k)
    cam = dict(z=1.0+.02*e, zf=.10*e+.02, sx=lerp(-20, 25, e), sy=-10*e)
    if t > C1-.35: cam['zf'] += ((t-(C1-.35))/.35)**2*.6   # dive into the ground
    bg = plate_frame('forest', cam)
    sf = to_surface(bg); ctx = cairo.Context(sf)
    ctx.save(); ctx.set_operator(cairo.OPERATOR_ADD); soft_dot(ctx, W*.48, H*.30, 700, (1, .6, .5), .10); ctx.restore()
    flakes(ctx, t, cam, dens=.5, near=False)
    # walking toward camera along the path
    wk = min(1, t/(C1-.2))
    gx, gy = lerp(W*.50, W*.46, wk), lerp(H*.80, H*.94, ease(wk))
    sc = lerp(.52, .80, ease(wk))
    d0 = depth_at('forest', gx, gy)
    ctx.save(); world(ctx, cam, d0)
    # wolf tracks along the path (ahead/behind)
    for i in range(10):
        py = H*.60 + i*i*5.2; px = W*.505 + (8 if i % 2 else -8)*(1+i*.3)
        paw_print(ctx, px, py, .25+i*.09, .45)
    legs, arms, bob = walk_pose(t)
    rig = Rig2(breath=breath(t), blink=blink(t, [1.9, 4.6]), legs=legs, arms=arms, drop=bob, look=(0, -.2+.3*math.sin(t*.8)),
               turn=.25*math.sin(t*.6), mouth='flat', brow=(0, -.4), rim=(1, .78, .7), rim_side=1, rim_amt=.75)
    shadow(ctx, gx, gy-2, 120*sc, .5)
    tinted(ctx, lambda: char2.draw(ctx, rig, gx, gy, sc), (.55, .62, .85), .16)
    # breath vapour
    for n in range(3):
        d = t-(1.0+n*3.0)
        if 0 < d < 1.5:
            soft_dot(ctx, gx+20*d*sc*3, gy-(560+30*d*3)*sc, (20+70*d)*sc*1.4, (.95, .97, 1), .3*(1-d/1.5))
    ctx.restore()
    flakes(ctx, t, cam, dens=1.0)
    hud(ctx, t, VO+.3, 5.3, 140, H-170, 'DAY 300', 'NO ONE IS COUNTING')
    sf.flush(); return sf

def scene2(t):
    lt = t-C1; k = lt/(C2-C1); e = ease(k)
    cam = dict(z=1.0+.03*e, zf=.08*e+.02, sx=lerp(10, -20, e), sy=0)
    if lt < .35: cam['zf'] += (1-lt/.35)**2*.5
    bg = plate_frame('closeup', cam)
    sf = to_surface(bg); ctx = cairo.Context(sf)
    flakes(ctx, t, cam, dens=.4, near=False)
    gx, gy, sc = W*.36, H*1.02, 1.32
    d0 = depth_at('closeup', gx, H*.95)
    ctx.save(); world(ctx, cam, d0)
    # big fresh paw prints in the foreground snow
    for i, (px, py, s) in enumerate(((W*.62, H*.80, 1.5), (W*.74, H*.72, 1.2), (W*.83, H*.65, 1.0), (W*.90, H*.59, .85), (W*.57, H*.92, 1.8))):
        paw_print(ctx, px, py, s*3.2, .55)
    touch = ease((t-7.4)/.6)*(1-ease((t-8.7)/.5))
    alert = ease((t-8.8)/.4)
    rig = Rig2(breath=breath(t), blink=blink(t, [7.0, 10.9, 12.3]), drop=95,
               legs={-1: (50, .7, -62, .9), 1: (50, .7, -62, .9)},
               arms={-1: (20, 10, 1, 'relax'), 1: (lerp(25, 48, touch), lerp(-20, -25, touch), 1, 'open' if touch > .3 else 'relax')},
               turn=lerp(.55, -.1, alert), look=(lerp(.8, .2, alert), lerp(.9, -.2, alert)), tilt=lerp(8, -2, alert),
               brow=(lerp(0, .9, alert), lerp(0, .7, alert)), mouth='o' if 8.9 < t < 10.0 else 'flat', mouth_open=.4,
               rim=(1, .8, .78), rim_side=1, rim_amt=.7)
    shadow(ctx, gx, gy-8, 260*sc*.8, .35)
    tinted(ctx, lambda: char2.draw(ctx, rig, gx, gy, sc), (.7, .6, .85), .12)
    ctx.restore()
    flakes(ctx, t, cam, dens=.8)
    # counter HUD: 4 paws pop in one by one, then "1 LIMPING"
    for i in range(4):
        p = pop(t, 8.9+i*.18)
        if p > 0:
            ctx.save(); ctx.translate(W*.62+i*80, H*.20); ctx.scale(p, p); paw_print(ctx, 0, 0, 1.3, .0)
            ctx.set_source_rgba(1, .63, .2, 1)
            ctx.save(); ctx.scale(1, 1); ctx.arc(0, 0, 18, 0, 2*math.pi); ctx.fill()
            for dx, dy in ((-20, -22), (-7, -32), (7, -32), (20, -22)): ctx.arc(dx, dy, 8, 0, 2*math.pi); ctx.fill()
            ctx.restore(); ctx.restore()
    hud(ctx, t, 8.9, C2-.3, W*.62-10, H*.20+110, '4 WOLVES', None)
    hud(ctx, t, 10.6, C2-.3, W*.62-10, H*.20+200, '1 LIMPING', None, col=(1, .35, .25), glow=(1, .2, .1))
    sf.flush(); return sf

def scene3(t):
    lt = t-C2; k = lt/(C3-C2); e = ease(k)
    cam = dict(z=1.0+.02*e, zf=.09*e+.03, sx=lerp(-15, 30, e), sy=-6*e)
    bg = plate_frame('clearing', cam)
    sf = to_surface(bg); ctx = cairo.Context(sf)
    rays(ctx, t, W*.27, H*.05, (1, .85, .55), .10)
    gy = H*.90
    d0 = depth_at('clearing', W*.5, gy)
    ctx.save(); world(ctx, cam, d0)
    # injured wolf, lying, facing left
    lift = ease((t-20.1)/.8)
    wr = WRig(pose='lie', breath=math.sin(t*2*math.pi/2.2), head=lift, eye_open=lerp(.35, 1, lift), blink=blink(t, [15.0, 18.0, 21.0]),
              ear=ease((t-19.6)/.3)*(1-ease((t-20.2)/.3)), tail=math.sin(t*.8)*.3, rim=(1, .86, .6), rim_side=-1, rim_amt=.75)
    shadow(ctx, W*.70, gy+4, 320, .4)
    tinted(ctx, lambda: wolf2.draw(ctx, wr, W*.70, gy, .82, -1), (.9, .8, .6), .10)
    # boy: stands, kneels at 16, reaches at 19.3
    kn = ease((t-16.0)/.8); reach = ease((t-19.3)/.8); sm = ease((t-20.7)/.5)
    rig = Rig2(breath=breath(t), blink=blink(t, [14.2, 17.6, 20.5]), drop=lerp(0, 150, kn),
               legs={s: (lerp(4, 10, kn), lerp(1, .55, kn), 0, lerp(1, .12, kn)) for s in (-1, 1)},
               arms={-1: (12, 10, 1, 'relax'), 1: (lerp(12, 82, reach), lerp(10, 2, reach), 1, 'open' if reach > .3 else 'relax')},
               turn=lerp(.4, .6, kn), look=(1, lerp(.0, .3, kn)), tilt=lerp(0, 5, reach), smile=lerp(.1, .6, sm),
               mouth='smile', brow=(lerp(.2, 0, sm), lerp(.6, .1, sm)), rim=(1, .86, .6), rim_side=1, rim_amt=.8)
    gx = W*.30
    shadow(ctx, gx, gy+2, 150, .4)
    tinted(ctx, lambda: char2.draw(ctx, rig, gx, gy, .78), (.9, .8, .6), .10)
    ctx.restore()
    motes(ctx, t)
    sf.flush(); return sf

def scene4(t):
    lt = t-C3; k = min(1, lt/(END-C3)); e = ease(k)
    cam = dict(z=1.0+.03*(1-e), zf=.12*(1-e)+.02, sx=lerp(30, -10, e), sy=lerp(12, 0, e))
    bg = plate_frame('ridge', cam)
    sf = to_surface(bg); ctx = cairo.Context(sf)
    sunx, suny = W*.80, H*.34
    ctx.save(); ctx.set_operator(cairo.OPERATOR_ADD); soft_dot(ctx, sunx, suny, 600, (1, .7, .35), .22+.03*math.sin(t*2)); ctx.restore()
    gy = H*.86
    d0 = depth_at('ridge', W*.45, gy)
    ctx.save(); world(ctx, cam, d0)
    howl = ease((t-25.8)/.6)
    fam = ease((t-23.2)/.7)
    wolves = [(W*.82, gy-34, .48, -1, howl*0, 0, 'sit'), (W*.70, gy-14, .60, -1, ease((t-26.0)/.6), 0, 'sit'),
              (W*.18, gy-6, .62, 1, ease((t-25.9)/.6), 0, 'sit')]
    for (x, y, s, fl, hw, hd, pose) in wolves:
        wr = WRig(pose=pose, breath=math.sin(t*3+x), howl=hw, head=hd, tail=t*1.5+x, blink=blink(t, [22.5+x/900, 26.9]), rim=(1, .78, .45), rim_side=-fl, rim_amt=.85)
        shadow(ctx, x, y+4, 150*s*1.6, .35, (.3, .2, .3))
        tinted(ctx, lambda: wolf2.draw(ctx, wr, x, y, s, fl), (1, .7, .5), .12)
    # the injured wolf lying next to the boy, head lifts, then boy rests his hand on it
    wr = WRig(pose='lie', breath=math.sin(t*2.6), head=.8, eye_open=lerp(1, .55, fam), rim=(1, .78, .45), rim_side=-1, rim_amt=.85, tail=math.sin(t)*.3)
    shadow(ctx, W*.55, gy+2, 260, .35, (.3, .2, .3))
    tinted(ctx, lambda: wolf2.draw(ctx, wr, W*.58, gy, .62, -1), (1, .7, .5), .12)
    rig = Rig2(breath=breath(t), blink=blink(t, [22.8, 25.0, 28.6]), smile=lerp(.25, .75, fam), eye_squint=.4*fam,
               arms={-1: (12, 10, 1, 'relax'), 1: (lerp(12, 48, fam), lerp(10, -10, fam), 1, 'open' if fam > .4 else 'relax')},
               turn=lerp(.0, .45, fam)*(1-ease((t-27.3)/.6)), look=(lerp(0, .8, fam)*(1-ease((t-27.3)/.6)), lerp(0, .5, fam)*(1-ease((t-27.3)/.6))),
               tilt=lerp(0, 5, fam), rim=(1, .78, .45), rim_side=1, rim_amt=.9, warm=.6)
    gx = W*.40
    shadow(ctx, gx, gy+2, 130, .4, (.3, .2, .3))
    tinted(ctx, lambda: char2.draw(ctx, rig, gx, gy, .66), (1, .7, .5), .12)
    ctx.restore()
    motes(ctx, t, (1, .85, .6))
    # lens flare
    ctx.save(); ctx.set_operator(cairo.OPERATOR_ADD)
    for i, (f, r, a) in enumerate(((-.35, 60, .10), (-.7, 26, .14), (-1.1, 90, .06))):
        fx, fy = sunx + (sunx-W/2)*f, suny + (suny-H/2)*f
        soft_dot(ctx, fx, fy, r, (1, .75, .5), a)
    ctx.restore()
    p = pop(t, TT, .45)
    if p > 0:
        ctx.save(); ctx.translate(W/2, H*.24); ctx.scale(p, p)
        glow_text(ctx, 0, -62, 'WHAT IF YOU WERE', 'Inter Display', 44, (.98, .94, .86), (1, .85, .6), spacing=10)
        glow_text(ctx, 0, 72, 'RAISED BY WOLVES?', 'Anton', 150, (1, .62, .18), (1, .45, .08), weight=cairo.FONT_WEIGHT_NORMAL, spacing=4)
        ctx.restore()
    sf.flush(); return sf

# ------------------------------------------------------------ post
VIG = GRAIN = None
def post(img, t):
    global VIG, GRAIN
    if VIG is None:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        d = np.sqrt(((xx-W/2)/(W/2))**2 + ((yy-H/2)/(H/2))**2)
        v = np.clip(1.0 - 0.5*np.clip(d-0.4, 0, None)**1.5, 0.4, 1)
        VIG = cv2.merge([(v*255).astype(np.uint8)]*3)
        r = np.random.default_rng(3); GRAIN = [cv2.merge([(r.normal(128, 22, (H, W)).clip(0, 255)).astype(np.uint8)]*3) for _ in range(4)]
    img = cv2.multiply(img, VIG, scale=1/255)
    img = cv2.addWeighted(img, 1.0, GRAIN[int(t*FPS) % 4], .06, -128*.06)
    img[:BAR] = 0; img[H-BAR:] = 0
    return img

def raw(t):
    sf = scene1(t) if t < C1 else scene2(t) if t < C2 else scene3(t) if t < C3 else scene4(t)
    a = np.ndarray((H, W, 4), np.uint8, sf.get_data())
    return np.ascontiguousarray(a[..., :3])

def zoom_blur(img, amt):
    acc = img.astype(np.float32)
    for i in range(1, 6):
        s = 1+amt*i/5; M = cv2.getRotationMatrix2D((W/2, H/2), 0, s)
        acc += cv2.warpAffine(img, M, (W, H), borderMode=cv2.BORDER_REFLECT)
    return (acc/6).astype(np.uint8)

def frame(t):
    img = raw(t)
    # T1: zoom-blur dive + whoosh
    d1 = abs(t-C1)
    if d1 < .3: img = zoom_blur(img, .12*(1-d1/.3))
    # T2: glitch
    if abs(t-C2) < .2:
        a = 1-abs(t-C2)/.2; r = np.random.default_rng(int(t*FPS))
        b, g, rr = cv2.split(img); sh = int(26*a)
        rr = np.roll(rr, sh, 1); b = np.roll(b, -sh, 1); img = cv2.merge([b, g, rr])
        for _ in range(int(8*a)):
            y0 = r.integers(0, H-60); hh = r.integers(10, 60); img[y0:y0+hh] = np.roll(img[y0:y0+hh], r.integers(-90, 90), 1)
    # T3: warm light leak
    if abs(t-C3) < .45:
        a = (1-abs(t-C3)/.45)**1.5
        leak = np.zeros_like(img); cv2.circle(leak, (int(W*.75), int(H*.35)), 900, (90, 170, 255), -1)
        leak = cv2.GaussianBlur(cv2.resize(leak, (W//4, H//4)), (0, 0), 40); leak = cv2.resize(leak, (W, H))
        img = cv2.add(img, (leak*a*1.6).clip(0, 255).astype(np.uint8))
    if t < .35: img = (img*(t/.35)).astype(np.uint8)
    if t > END-.8: img = (img*max(0, (END-t)/.8)).astype(np.uint8)
    return post(img, t)

if __name__ == '__main__':
    if sys.argv[1] == 'stills':
        ts = [float(x) for x in sys.argv[2].split(',')]
        ims = [cv2.resize(frame(t), (960, 540)) for t in ts]
        if len(ims) % 2: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite(sys.argv[3], np.vstack([np.hstack(ims[i:i+2]) for i in range(0, len(ims), 2)]), [cv2.IMWRITE_JPEG_QUALITY, 85])
    else:
        from multiprocessing import Pool
        n = int(END*FPS)
        ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                               '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', 'video2_noaudio.mp4'], stdin=subprocess.PIPE)
        with Pool(2) as pool:
            for i, im in enumerate(pool.imap(frame, [i/FPS for i in range(n)], chunksize=4)):
                ff.stdin.write(im.tobytes())
                if i % 96 == 0: print(i, flush=True)
        ff.stdin.close(); ff.wait(); print('done')
