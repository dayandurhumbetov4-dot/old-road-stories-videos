"""Style-test renderer: puppet character + 3-layer parallax + particles + transitions.
python3 render.py stills t1,t2,...   |   python3 render.py video"""
import sys, math, random, subprocess, numpy as np, cv2
import cairocffi as cairo
import char
from char import Rig, smooth_closed
from bg import LW, LH, OX, OY

W, H, FPS = 1920, 1080, 24
T1, T2, TT, END = 8.0, 17.4, 21.1, 25.5     # cave cut, hill cut, title, end
EYES, FAMILY = 12.7, 16.1
BAR = 62

def ease(x): x = min(1, max(0, x)); return x*x*(3-2*x)
def lerp(a, b, x): return a+(b-a)*x
def nz(t, seed, f=1.0):  # smooth 1D noise
    return (math.sin(t*f*1.7+seed)*.5 + math.sin(t*f*2.9+seed*1.3)*.3 + math.sin(t*f*5.3+seed*2.1)*.2)

LAY = {}
def layer(name):
    if name not in LAY:
        a = cv2.imread(f'layers/{name}.png', cv2.IMREAD_UNCHANGED)
        a = np.ascontiguousarray(a)
        LAY[name] = (a, cairo.ImageSurface.create_for_data(bytearray(a.tobytes()) if False else memoryview(a.reshape(-1)), cairo.FORMAT_ARGB32, LW, LH, LW*4))
    return LAY[name][1]

class Cam:
    def __init__(s, z=1.0, px=0.0, py=0.0, rot=0.0): s.z, s.px, s.py, s.rot = z, px, py, rot
    def apply(s, ctx, p=1.0):
        ez = 1+(s.z-1)*p
        ctx.translate(W/2, H/2); ctx.rotate(s.rot*p); ctx.scale(ez, ez); ctx.translate(-W/2-s.px*p, -H/2-s.py*p)

def paint_layer(ctx, cam, name, p):
    ctx.save(); cam.apply(ctx, p); ctx.translate(-OX, -OY)
    pat = cairo.SurfacePattern(layer(name)); pat.set_filter(cairo.FILTER_BILINEAR)
    ctx.set_source(pat); ctx.paint(); ctx.restore()

def soft_dot(ctx, x, y, r, rgb, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, *rgb, a); g.add_color_stop_rgba(.5, *rgb, a*.6); g.add_color_stop_rgba(1, *rgb, 0)
    ctx.set_source(g); ctx.arc(x, y, r, 0, 2*math.pi); ctx.fill()

# ---------------------------------------------------------------- particles
RS = random.Random(5)
SNOW = [dict(x=RS.uniform(0, W*1.2), y=RS.uniform(0, H), d=d, r=RS.uniform(*rr), sp=RS.uniform(*sp), ph=RS.uniform(0, 6.28))
        for d, n, rr, sp in ((0.4, 220, (1.2, 2.4), (25, 45)), (0.8, 110, (2.6, 4.2), (50, 80)), (1.6, 22, (9, 16), (110, 160))) for _ in range(n)]
def snow(ctx, t, cam, dens=1.0, wind=40):
    for k, f in enumerate(SNOW):
        if k % 10 >= dens*10: continue
        y = (f['y'] + t*f['sp']) % (H+80) - 40
        x = (f['x'] + t*wind*f['d'] + 18*math.sin(t*1.1+f['ph'])) % (W*1.2) - W*.1
        x -= cam.px*f['d']*0.5; y -= cam.py*f['d']*0.5
        x = W/2 + (x-W/2)*(1+(cam.z-1)*f['d']); y = H/2 + (y-H/2)*(1+(cam.z-1)*f['d'])
        if f['d'] > 1: soft_dot(ctx, x, y, f['r'], (0.92, 0.96, 1), .55)
        else:
            ctx.set_source_rgba(.93, .96, 1, .55+.4*f['d']); ctx.arc(x, y, f['r'], 0, 2*math.pi); ctx.fill()

EMB = [dict(t0=RS.uniform(0, 3), life=RS.uniform(1.6, 3.0), dx=RS.uniform(-60, 60), sp=RS.uniform(90, 170), ph=RS.uniform(0, 6.28), r=RS.uniform(2, 4.5)) for _ in range(70)]
def embers(ctx, t, fx, fy):
    for e in EMB:
        a = ((t - e['t0']) % e['life'])/e['life']
        x = fx + e['dx']*(.3+a) + 30*math.sin(t*2+e['ph'])*a; y = fy - 40 - e['sp']*a*e['life']
        al = (1-a)*(.6+.4*math.sin(t*20+e['ph']))
        soft_dot(ctx, x, y, e['r']*3, (1, .55, .15), al*.5)
        ctx.set_source_rgba(1, .85, .45, al); ctx.arc(x, y, e['r']*.6, 0, 2*math.pi); ctx.fill()

MOTES = [dict(x=RS.uniform(0, W), y=RS.uniform(0, H), r=RS.uniform(1.5, 3.5), ph=RS.uniform(0, 6.28)) for _ in range(60)]
def motes(ctx, t):
    for m in MOTES:
        x = m['x'] + 20*math.sin(t*.4+m['ph']); y = m['y'] - t*8 + 15*math.cos(t*.3+m['ph'])
        soft_dot(ctx, x % W, y % H, m['r']*2.5, (1, .92, .8), .25+.15*math.sin(t*2+m['ph']))

# ---------------------------------------------------------------- fire
def fire(ctx, t, x, y, s=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    soft_dot(ctx, 0, -60, 420, (1, .5, .15), .22+.05*nz(t, 1, 6))
    # logs
    for ang, col in ((-0.35, (.22, .13, .09)), (0.4, (.18, .1, .07)), (0.05, (.26, .15, .1))):
        ctx.save(); ctx.rotate(ang); ctx.rectangle(-120, -18, 240, 36); ctx.set_source_rgb(*col); ctx.fill()
        ctx.set_source_rgba(.9, .4, .1, .5); ctx.rectangle(-30, -18, 60, 6); ctx.fill(); ctx.restore()
    ctx.set_operator(cairo.OPERATOR_ADD)
    for layer_i, (col, sc) in enumerate((((.85, .22, .05), 1.0), ((1, .55, .12), .72), ((1, .88, .45), .42))):
        for k in range(5):
            ph = k*1.7 + layer_i*.6
            bx = (k-2)*34*sc; h = (150+60*nz(t, ph, 5))*sc*(1.15 if k == 2 else .8)
            w = 46*sc
            sway = 18*nz(t, ph+3, 7)*sc
            pts = [(bx-w, 0), (bx-w*.8, -h*.35), (bx-w*.3+sway*.5, -h*.7), (bx+sway, -h), (bx+w*.35+sway*.5, -h*.65), (bx+w*.8, -h*.3), (bx+w, 0)]
            smooth_closed(ctx, pts, .45); ctx.set_source_rgba(*col, .55); ctx.fill()
    ctx.restore()

def fire_flicker(t): return .85 + .15*nz(t, 4, 9)

# ---------------------------------------------------------------- wolves (silhouette)
WBODY = [(-150, 0), (-175, -18), (-128, -22), (-112, -45), (-124, -112), (-98, -162), (-58, -188), (-18, -212), (22, -242), (52, -262),
         (78, -232), (80, -172), (64, -120), (68, -60), (64, 0), (40, 0), (42, -64), (28, -98), (20, -58), (18, 0), (-6, 0), (-12, -38), (-60, -22), (-104, -6)]
WHEAD = [(-26, 12), (-34, -26), (-24, -74), (-8, -40), (4, -80), (16, -42), (34, -44), (88, -30), (98, -22), (92, -10), (40, 6), (8, 22)]
def wolf(ctx, x, y, s, flip, howl, rim=(.98, .86, .66), rim_side=-1, eye=False):
    ctx.save(); ctx.translate(x, y); ctx.scale(s*flip, s)
    rs = rim_side*flip
    def body(): smooth_closed(ctx, WBODY, .3)
    def head():
        ctx.save(); ctx.translate(48, -258); ctx.rotate(math.radians(-50*howl));
        pts = [(px, py) for px, py in WHEAD]; smooth_closed(ctx, pts, .3); ctx.restore()
    ctx.restore()
    ctx.save(); ctx.translate(x, y); ctx.scale(s*flip, s)
    ctx.push_group()
    body(); ctx.set_source_rgba(.07, .06, .1, 1); ctx.fill()
    head(); ctx.fill()
    ctx.pop_group_to_source(); ctx.paint()
    for fn in (body, head):
        ctx.push_group(); fn(); ctx.set_source_rgba(*rim, .85); ctx.fill()
        ctx.set_operator(cairo.OPERATOR_CLEAR); ctx.translate(-rs*6, 3); fn(); ctx.fill()
        ctx.pop_group_to_source(); ctx.paint()
    if eye:
        ctx.save(); ctx.translate(48, -258); ctx.rotate(math.radians(-50*howl))
        ctx.set_source_rgba(1, .85, .4, 1); ctx.arc(40, -30, 5, 0, 2*math.pi); ctx.fill(); ctx.restore()
    ctx.restore()

# ---------------------------------------------------------------- text
def glow_text(ctx, x, y, txt, font, size, col, glow, align=.5, weight=cairo.FONT_WEIGHT_BOLD, spacing=0):
    ctx.select_font_face(font, cairo.FONT_SLANT_NORMAL, weight); ctx.set_font_size(size)
    ext = ctx.text_extents(txt); w = ext[4] + spacing*(len(txt)-1)
    def path():
        cx = x - w*align
        for ch in txt:
            ctx.move_to(cx, y); ctx.text_path(ch); cx += ctx.text_extents(ch)[4] + spacing
    for lw, a in ((size*.7, .10), (size*.45, .14), (size*.25, .2)):
        path(); ctx.set_line_width(lw); ctx.set_line_join(1); ctx.set_source_rgba(.03, .02, .06, a); ctx.stroke()
    for lw, a in ((size*.22, .05), (size*.12, .09), (size*.05, .18)):
        path(); ctx.set_line_width(lw); ctx.set_line_join(1); ctx.set_source_rgba(*glow, a); ctx.stroke()
    path(); ctx.set_source_rgba(*col, 1); ctx.fill()

def pop(t, t0, dur=.4):
    x = (t-t0)/dur
    if x <= 0: return 0
    if x >= 1: return 1
    return 1 + 0.12*math.sin(x*math.pi)*(1-x)*3 - (1-x)**3  # overshoot

# ---------------------------------------------------------------- scenes
def breath(t): return math.sin(t*2*math.pi/3.2)
def blink_at(t, times):
    for b in times:
        d = t-b
        if 0 <= d < .18: return 1-abs(d-.09)/.09
    return 0

def scene1(ctx, t):
    k = t/T1
    cam = Cam(z=lerp(1.0, 1.09, ease(k)), px=lerp(-30, 40, ease(k)), py=lerp(0, -10, ease(k)))
    cam.px += 3*nz(t, 2, .7); cam.py += 2*nz(t, 5, .6)
    paint_layer(ctx, cam, 's1_far', .2)
    paint_layer(ctx, cam, 's1_mid', .5)
    paint_layer(ctx, cam, 's1_ground', 1.0)
    snow(ctx, t, cam, dens=.4)
    # character
    ctx.save(); cam.apply(ctx, 1.0)
    cx, cy, sc = W*.47, H*.90, 1.08
    ctx.save(); ctx.translate(cx, cy); ctx.scale(1, .16); soft_dot(ctx, 0, 0, 160, (.1, .17, .3), .55); ctx.restore()
    b = breath(t)
    g = ease((t-4.2)/0.9) * (1-ease((t-7.0)/0.8))        # catch-snow gesture
    turn = lerp(.45, 0, ease((t-5.4)/0.8))
    rig = Rig(breath=b, blink=blink_at(t, [1.6, 4.0, 6.9]), turn=turn,
              look=(lerp(.7, 0, ease((t-5.4)/.8)), lerp(-.8, .1, ease((t-3.6)/1.2))),
              tilt=lerp(-6, 2, ease((t-5.4)/.8)) + 1.2*b, smile=lerp(.05, .55, ease((t-5.9)/.6)),
              rarm=(lerp(8, 38, g), lerp(6, 105, g)), larm=(8+2*b, 6),
              rim=(.72, .86, 1.0), rim_side=1, rim_amt=.85, brow=lerp(.4, 0, ease((t-5.4)/.8)))
    hand = char.draw(ctx, rig, cx, cy, sc)
    # breath vapour
    for n in range(4):
        t0 = 0.8 + n*3.2; d = t - t0
        if 0 < d < 1.6:
            mx, my = cx + (turn*14*1.15)*sc + 30*d, cy + (-505+36)*sc - 25*d
            soft_dot(ctx, mx, my, (18+60*d), (.92, .96, 1), .28*(1-d/1.6))
    # snowflakes landing on the palm
    if g > .6:
        for i in range(5):
            ph = (t*0.9+i*0.37) % 1.4
            if ph < 1:
                hx, hy = hand[0]*sc+cx, hand[1]*sc+cy
                ctx.set_source_rgba(1, 1, 1, .9*(1-ph)); ctx.arc(hx-20+i*10, hy-20-120*(1-ph)*(i % 2 == 0), 3, 0, 2*math.pi); ctx.fill()
    ctx.restore()
    paint_layer(ctx, cam, 's1_fg', 1.5)
    snow(ctx, t, cam, dens=1.0)
    # moon-light bloom
    soft_dot(ctx, W*.70-cam.px*.2, H*.24, 500, (.8, .9, 1), .10)
    # HUD label
    p = pop(t, 1.0) * (1-ease((t-4.6)/.4))
    if p > 0:
        ctx.save(); ctx.translate(150, H-170); ctx.scale(p, p)
        glow_text(ctx, 0, 0, 'AGE 7', 'Anton', 96, (1, .63, .2), (1, .5, .1), align=0, weight=cairo.FONT_WEIGHT_NORMAL)
        glow_text(ctx, 4, 50, 'THE FIRST WINTER', 'Inter Display', 30, (.97, .92, .82), (1, .8, .5), align=0, spacing=6)
        ctx.restore()
    return cam

def eyes_pairs(ctx, t, cam):
    ctx.save(); cam.apply(ctx, .3)
    pairs = [(W*.07, H*.50, 0), (W*.90, H*.62, .5), (W*.03, H*.74, 1.0), (W*.95, H*.40, 1.4)]
    for i, (x, y, d) in enumerate(pairs):
        a = ease((t-EYES-d)/.6)
        if a <= 0: continue
        bl = 1 - blink_at(t, [EYES+d+1.8, EYES+d+3.3])
        for s in (-1, 1):
            soft_dot(ctx, x+s*16, y, 26, (1, .7, .2), .35*a)
            ctx.save(); ctx.translate(x+s*16, y); ctx.scale(1, max(.05, bl*.55))
            ctx.arc(0, 0, 8, 0, 2*math.pi); ctx.restore(); ctx.set_source_rgba(1, .85, .35, a); ctx.fill()
    ctx.restore()

def scene2(ctx, t):
    lt = t-T1; k = lt/(T2-T1)
    cam = Cam(z=lerp(1.0, 1.07, ease(k)), px=lerp(0, 30, ease(k)) + 4*nz(t, 9, .8), py=3*nz(t, 3, .7))
    f = fire_flicker(t)
    paint_layer(ctx, cam, 's2_far', .3)
    # wolf eyes in the dark
    eyes_pairs(ctx, t, cam)
    paint_layer(ctx, cam, 's2_mid', .6)
    # warm light breathing on the walls
    ctx.save(); ctx.set_operator(cairo.OPERATOR_ADD)
    soft_dot(ctx, W*.12, H*.95, 1300, (.5, .2, .05), .16*f); ctx.restore()
    # character medium shot (waist up)
    ctx.save(); cam.apply(ctx, 1.0)
    cx, cy, sc = W*.62, H*1.40, 1.85
    b = breath(t)
    look_r = ease((t-(EYES+.6))/.7)
    fam = ease((t-FAMILY)/.5)
    rig = Rig(breath=b, blink=blink_at(t, [T1+1.4, T1+3.6, EYES+.3, T1+7.9]),
              turn=lerp(-.35, .35, look_r), look=(lerp(-.8, .9, look_r), lerp(.5, -.1, look_r)),
              tilt=lerp(4, -3, look_r)+1.0*b, smile=lerp(.15, .7, fam), brow=lerp(0, .5, look_r)*(1-fam),
              eye_glow=fam*(1-ease((t-FAMILY-1.0)/.4)), rim=(1, .62, .3), rim_side=-1, rim_amt=.55+.35*f,
              rarm=(10, 20), larm=(14, 30))
    char.draw(ctx, rig, cx, cy, sc, upper_only=True)
    # warm light wash on the character from the fire (left)
    ctx.restore()
    if rig.eye_glow > .05:
        for s in (-1, 1):
            ex = cx + (s*30 + rig.turn*14*1.1)*sc; ey = cy + (-505-14)*sc
            ex, ey = W/2+(ex-W/2-cam.px)*cam.z, H/2+(ey-H/2-cam.py)*cam.z
            soft_dot(ctx, ex, ey, 70, (1, .7, .2), .45*rig.eye_glow)
    fx, fy = W*.16 - cam.px*1.2, H*.99
    fire(ctx, t, fx, fy, 1.9)
    embers(ctx, t, fx, fy)
    paint_layer(ctx, cam, 's2_fg', 1.4)
    return cam

def scene3(ctx, t):
    lt = t-T2; k = min(1, lt/(END-T2))
    cam = Cam(z=lerp(1.16, 1.0, ease(k*1.15)), px=lerp(60, 0, ease(k)), py=lerp(30, 0, ease(k)))
    howl = ease((lt-1.2)/.6)
    if 1.2 < lt < 2.4: cam.px += 4*math.sin(lt*60)*(1-(lt-1.2)/1.2); cam.py += 3*math.cos(lt*70)*(1-(lt-1.2)/1.2)
    paint_layer(ctx, cam, 's3_sky', .1)
    for s in [0]: pass
    paint_layer(ctx, cam, 's3_mtn', .3)
    paint_layer(ctx, cam, 's3_ledge', 1.0)
    ctx.save(); cam.apply(ctx, 1.0)
    gy = H*.80 + 8
    wolf(ctx, W*.27, gy+6, 1.0, 1, howl, rim_side=1)
    wolf(ctx, W*.80, gy+2, .78, -1, ease((lt-1.5)/.6), rim_side=1)
    wolf(ctx, W*.68, gy+10, 1.05, -1, ease((lt-1.35)/.6), rim_side=1)
    rig = Rig(silhouette=True, breath=breath(t), blink=blink_at(t, [T2+3.0, T2+6.2]), look=(0, -.6),
              tilt=-4, smile=.6, rim=(.98, .86, .66), rim_side=-1, rim_amt=.9, rarm=(8, 6), larm=(8, 6))
    char.draw(ctx, rig, W*.48, gy+12, .62)
    ctx.restore()
    motes(ctx, t)
    paint_layer(ctx, cam, 's3_fg', 1.6)
    # title card
    p = pop(t, TT, .45)
    if p > 0:
        ctx.save(); ctx.translate(W/2, H*.30); ctx.scale(p, p)
        glow_text(ctx, 0, -70, 'WHAT IF YOU WERE', 'Inter Display', 46, (.97, .92, .82), (1, .85, .6), spacing=10)
        glow_text(ctx, 0, 70, 'RAISED BY WOLVES?', 'Anton', 150, (1, .62, .18), (1, .45, .08), weight=cairo.FONT_WEIGHT_NORMAL, spacing=4)
        ctx.restore()
    return cam

# ---------------------------------------------------------------- post
VIG = None; GRAIN = None
def post(img, t, scene):
    global VIG, GRAIN
    if VIG is None:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        d = np.sqrt(((xx-W/2)/(W/2))**2 + ((yy-H/2)/(H/2))**2)
        v = np.clip(1.0 - 0.55*np.clip(d-0.35, 0, None)**1.5, 0.32, 1)
        VIG = cv2.merge([(v*255).astype(np.uint8)]*3)
        r = np.random.default_rng(3); GRAIN = [cv2.merge([(r.normal(128, 22, (H, W)).clip(0, 255)).astype(np.uint8)]*3) for _ in range(4)]
    img = cv2.multiply(img, VIG, scale=1/255)
    g = GRAIN[int(t*FPS) % 4]
    img = cv2.addWeighted(img, 1.0, g, 0.07, -128*0.07)
    img[:BAR] = 0; img[H-BAR:] = 0
    return img

def surface_to_bgr(sf):
    a = np.ndarray((H, W, 4), np.uint8, sf.get_data())
    return np.ascontiguousarray(a[..., :3])

def raw_scene(t):
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); ctx = cairo.Context(sf)
    ctx.set_source_rgb(0, 0, 0); ctx.paint()
    if t < T1: scene1(ctx, t); sc = 1
    elif t < T2: scene2(ctx, t); sc = 2
    else: scene3(ctx, t); sc = 3
    sf.flush()
    return surface_to_bgr(sf), sc

# shatter transition data
_SH = None
def shards():
    global _SH
    if _SH is None:
        r = np.random.default_rng(11)
        pts = np.c_[r.uniform(0, W, 34), r.uniform(0, H, 34)].astype(np.float32)
        pts = np.vstack([pts, [[W*.47, H*.55]]])
        sw, sh = W//4, H//4
        yy, xx = np.mgrid[0:sh, 0:sw].astype(np.float32)*4
        d = np.stack([(xx-p[0])**2+(yy-p[1])**2 for p in pts]); lab = np.argmin(d, 0).astype(np.uint8)
        lab = cv2.resize(lab, (W, H), interpolation=cv2.INTER_NEAREST)
        edges = cv2.Canny(lab*7, 1, 2); edges = cv2.dilate(edges, np.ones((3, 3), np.uint8))
        glow = cv2.GaussianBlur(edges, (0, 0), 6)
        _SH = (pts, lab, edges, glow, r.uniform(-1, 1, (len(pts), 3)))
    return _SH

def frame(t):
    img, sc = raw_scene(t)
    # crack lines appear just before the cut
    if T1-0.35 < t < T1:
        pts, lab, edges, glow, rnd = shards()
        a = ease((t-(T1-.35))/.3)
        img = cv2.add(img, cv2.merge([(glow*a*1.5).clip(0, 255).astype(np.uint8)]*3))
        img = cv2.add(img, cv2.merge([(edges*a).astype(np.uint8)]*3))
    if T1 <= t < T1+0.7:  # shards of the frozen last frame fall away
        pts, lab, edges, glow, rnd = shards()
        old, _ = raw_scene(T1-1/FPS)
        old = cv2.add(old, cv2.merge([edges]*3))
        d = (t-T1)/0.7
        for i, p in enumerate(pts):
            m = (lab == i)
            if not m.any(): continue
            dist = math.hypot(p[0]-W*.47, p[1]-H*.55)/W
            dd = max(0, d - dist*.6)
            if dd <= 0:
                img[m] = old[m]; continue
            ang = rnd[i, 0]*40*dd; tx = (p[0]-W*.47)*1.2*dd + rnd[i, 1]*80*dd; ty = 900*dd*dd + (p[1]-H*.55)*.8*dd
            sc_ = 1 - .3*dd
            M = cv2.getRotationMatrix2D((float(p[0]), float(p[1])), ang, sc_); M[0, 2] += tx; M[1, 2] += ty
            mk = cv2.warpAffine(m.astype(np.uint8)*255, M, (W, H), flags=cv2.INTER_NEAREST)
            pc = cv2.warpAffine(old, M, (W, H))
            sel = mk > 0
            shade = 1 - .35*dd
            img[sel] = (pc[sel]*shade).astype(np.uint8)
    # white flash into scene 3
    fa = max(0, 1-abs(t-T2)/0.28) if abs(t-T2) < .28 else 0
    if fa > 0:
        img = cv2.addWeighted(img, 1-fa, np.full_like(img, 255), fa, 0)
    # fade in / out
    if t < .4: img = (img*(t/.4)).astype(np.uint8)
    if t > END-.7: img = (img*max(0, (END-t)/.7)).astype(np.uint8)
    return post(img, t, sc)

if __name__ == '__main__':
    if sys.argv[1] == 'stills':
        ts = [float(x) for x in sys.argv[2].split(',')]
        ims = [cv2.resize(frame(t), (960, 540)) for t in ts]
        rows = [np.hstack(ims[i:i+2]) if i+1 < len(ims) else np.hstack([ims[i], np.zeros_like(ims[i])]) for i in range(0, len(ims), 2)]
        cv2.imwrite(sys.argv[3] if len(sys.argv) > 3 else 'stills.jpg', np.vstack(rows), [cv2.IMWRITE_JPEG_QUALITY, 85])
    else:
        from multiprocessing import Pool
        n = int(END*FPS)
        ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                               '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', 'video_noaudio.mp4'], stdin=subprocess.PIPE)
        with Pool(2) as pool:
            for i, im in enumerate(pool.imap(frame, [i/FPS for i in range(n)], chunksize=4)):
                ff.stdin.write(im.tobytes())
                if i % 48 == 0: print(i, flush=True)
        ff.stdin.close(); ff.wait(); print('done')
