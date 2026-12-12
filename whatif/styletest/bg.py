"""Code-painted background layers (painterly) for the style test. Saves RGBA PNGs to layers/."""
import numpy as np, cv2, math, random, os
import cairocffi as cairo
from char import smooth_closed
W, H = 1920, 1080
LW, LH = int(W*1.3), int(H*1.3)          # layer canvas (margin for camera moves)
OX, OY = (LW-W)//2, (LH-H)//2           # frame origin inside layer
os.makedirs('layers', exist_ok=True)
rng = np.random.default_rng(7); random.seed(7)

def hx(h, a=1.0):
    h = h.lstrip('#'); return (int(h[0:2], 16)/255, int(h[2:4], 16)/255, int(h[4:6], 16)/255, a)

def surf():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, LW, LH); return s, cairo.Context(s)

def to_np(s):
    a = np.ndarray((LH, LW, 4), np.uint8, s.get_data()).copy(); return a   # BGRA premultiplied

def save(a, name, blur=0):
    if blur:
        small = cv2.resize(a, (LW//2, LH//2), interpolation=cv2.INTER_AREA)
        small = cv2.GaussianBlur(small, (0, 0), blur/2)
        a = cv2.resize(small, (LW, LH), interpolation=cv2.INTER_LINEAR)
    cv2.imwrite(f'layers/{name}.png', a)

def noise(scale, h=LH, w=LW, seed=None):
    r = np.random.default_rng(seed)
    n = r.random((max(2, h//scale), max(2, w//scale))).astype(np.float32)
    return cv2.resize(n, (w, h), interpolation=cv2.INTER_CUBIC)

def paint_texture(a, amt=0.07, seed=1):
    """painterly: multi-scale value noise + directional brush streaks, applied inside alpha"""
    n = noise(90, seed=seed)*0.55 + noise(24, seed=seed+1)*0.3 + noise(6, seed=seed+2)*0.15
    streak = cv2.GaussianBlur(noise(4, seed=seed+3), (0, 0), sigmaX=9, sigmaY=1.2)
    n = (n - n.mean())*1.0 + (streak-streak.mean())*0.8
    f = 1 + amt*2*n
    out = a.astype(np.float32)
    out[..., :3] *= f[..., None]
    return np.clip(out, 0, 255).astype(np.uint8)

def brush_strokes(ctx, n, region, cols, lw=(6, 22), alpha=(0.05, 0.14), ang=0.0):
    x0, y0, x1, y1 = region
    for _ in range(n):
        x, y = random.uniform(x0, x1), random.uniform(y0, y1)
        L = random.uniform(30, 120); a = ang + random.uniform(-0.35, 0.35)
        c = random.choice(cols); ctx.set_source_rgba(*hx(c, random.uniform(*alpha)))
        ctx.set_line_width(random.uniform(*lw)); ctx.set_line_cap(1)
        ctx.move_to(x, y); ctx.curve_to(x+L*.3*math.cos(a), y+L*.3*math.sin(a)-4, x+L*.7*math.cos(a), y+L*.7*math.sin(a)+4, x+L*math.cos(a), y+L*math.sin(a)); ctx.stroke()

def vgrad(ctx, stops, y0=0, y1=LH):
    g = cairo.LinearGradient(0, y0, 0, y1)
    for o, c in stops: g.add_color_stop_rgba(o, *hx(c))
    ctx.set_source(g); ctx.paint()

def ridge(ctx, base, amp, seed, col, rough=0.5, x0=-50, x1=LW+50, step=14):
    r = np.random.default_rng(seed)
    xs = np.arange(x0, x1, step); n = len(xs)
    y = np.zeros(n)
    for k, a in ((3, 1), (7, .5), (17, .25), (41, .12)):
        ph = r.random()*6.28; y += a*np.sin(xs/LW*k*math.pi+ph)
    y += rough*cv2.GaussianBlur(r.standard_normal((1, n)).astype(np.float32), (0, 0), 1.5)[0]*0.4
    y = base - amp*(y - y.min())/(y.max()-y.min())
    ctx.move_to(x0, LH+10)
    for xx, yy in zip(xs, y): ctx.line_to(xx, yy)
    ctx.line_to(x1, LH+10); ctx.close_path()
    ctx.set_source_rgba(*hx(col)) if isinstance(col, str) else ctx.set_source(col)
    return list(zip(xs, y))

def glow_circle(ctx, x, y, r, col, a=0.6):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    c = hx(col); g.add_color_stop_rgba(0, c[0], c[1], c[2], a); g.add_color_stop_rgba(1, c[0], c[1], c[2], 0)
    ctx.set_source(g); ctx.arc(x, y, r, 0, 2*math.pi); ctx.fill()

def stars(ctx, n, ymax, seed=3):
    r = random.Random(seed)
    for _ in range(n):
        x, y = r.uniform(0, LW), r.uniform(0, ymax); s = r.choice([1, 1, 1.4, 2, 2.6])
        ctx.set_source_rgba(1, 1, .95, r.uniform(.3, .9)); ctx.arc(x, y, s, 0, 2*math.pi); ctx.fill()

def pine(ctx, x, base, h, col, snow, rim=None, tiers=6, seed=0):
    r = random.Random(seed); w = h*0.42
    ctx.set_source_rgba(*hx('#1b1a1f')); ctx.rectangle(x-w*.05, base-h*.15, w*.1, h*.15+4); ctx.fill()
    for i in range(tiers):
        t = i/tiers; ty = base - h*.12 - (h*.88)*t; tw = w*(1-t*0.85)
        th = h*0.3
        pts = [(x, ty-th)]
        for k in range(7):
            u = k/6; pts.append((x+tw*u, ty - th*(1-u)*0.15 + r.uniform(-6, 6)))
        pts += [(x+tw*.6, ty+8), (x, ty+12), (x-tw*.6, ty+8)]
        for k in range(6, -1, -1):
            u = k/6; pts.append((x-tw*u, ty - th*(1-u)*0.15 + r.uniform(-6, 6)))
        ctx.move_to(*pts[0])
        for p in pts[1:]: ctx.line_to(*p)
        ctx.close_path(); ctx.set_source_rgba(*hx(col)); ctx.fill()
        if snow:  # snow cap on the upper-right of each tier
            ctx.move_to(x, ty-th+6)
            for k in range(1, 6):
                u = k/6; ctx.line_to(x+tw*u*.9, ty-th*(1-u)*0.15 - 4 + r.uniform(-3, 3))
            for k in range(5, 0, -1):
                u = k/6; ctx.line_to(x+tw*u*.85, ty-th*(1-u)*0.15 + 6 + r.uniform(0, 8))
            ctx.line_to(x-tw*.35, ty - th*.2); ctx.close_path()
            ctx.set_source_rgba(*hx(snow)); ctx.fill()

# ===================== SCENE 1: snowy forest at night =====================
def scene1():
    MX, MY = OX+int(W*.70), OY+int(H*.24)
    s, c = surf()
    vgrad(c, [(0, '#060c1f'), (.45, '#13284a'), (.72, '#2c5070'), (1, '#3c6684')])
    stars(c, 260, LH*.55)
    brush_strokes(c, 500, (0, 0, LW, LH*.6), ['#1d3a5e', '#0d1a33', '#3a6488'], ang=0.1)
    glow_circle(c, MX, MY, 620, '#7fb2d9', .35); glow_circle(c, MX, MY, 300, '#cfe6f5', .35)
    c.arc(MX, MY, 128, 0, 2*math.pi); g = cairo.RadialGradient(MX-30, MY-30, 10, MX, MY, 128)
    g.add_color_stop_rgb(0, 1, 1, .97); g.add_color_stop_rgb(1, .84, .9, .95); c.set_source(g); c.fill()
    for (dx, dy, rr) in ((-30, -20, 26), (40, 30, 18), (10, 50, 12), (-50, 40, 14)):
        c.arc(MX+dx, MY+dy, rr, 0, 2*math.pi); c.set_source_rgba(.6, .68, .78, .13); c.fill()
    pts = ridge(c, OY+H*.60, 300, 11, '#5f7e9b'); c.fill()
    # snow highlight on far peaks
    c.save(); ridge(c, OY+H*.60, 300, 11, '#000000'); c.clip()
    g = cairo.LinearGradient(0, OY+H*.60-300, 0, OY+H*.60); g.add_color_stop_rgba(0, .86, .93, .98, .9); g.add_color_stop_rgba(.35, .55, .7, .82, .3); g.add_color_stop_rgba(1, .3, .45, .6, 0)
    c.set_source(g); c.paint(); c.restore()
    ridge(c, OY+H*.68, 200, 12, '#3b5a78'); c.fill()
    g = cairo.LinearGradient(0, OY+H*.55, 0, OY+H*.8); g.add_color_stop_rgba(0, .6, .75, .88, 0); g.add_color_stop_rgba(.6, .62, .77, .9, .45); g.add_color_stop_rgba(1, .6, .75, .88, .2)
    c.set_source(g); c.rectangle(0, OY+H*.55, LW, H*.4); c.fill()
    c.rectangle(0, OY+H*.70, LW, LH); c.set_source_rgba(*hx('#3b5a78')); c.fill()
    a = paint_texture(to_np(s), .06, 1); save(a, 's1_far', blur=2)
    # mid: pine row
    s, c = surf()
    xs = sorted(random.uniform(-60, LW+60) for _ in range(34))
    for i, x in enumerate(xs):
        if OX+W*.38 < x < OX+W*.62 and random.random() < .7: continue   # clearing in the middle
        h = random.uniform(330, 560); base = OY+H*.74 + random.uniform(-10, 14)
        if abs(x-(OX+W*.70)) < 230: h = random.uniform(200, 280)
        pine(c, x, base, h, random.choice(['#0c2230', '#10293a', '#0a1d29']), '#6f90a8', seed=i)
    c.rectangle(0, OY+H*.735, LW, LH); c.set_source_rgba(*hx('#7d9fb8')); c.fill()
    a = paint_texture(to_np(s), .05, 2); save(a, 's1_mid', blur=4)
    # ground: snow field
    s, c = surf()
    pts = ridge(c, OY+H*.80, 40, 21, '#000000', x0=-50, x1=LW+50)
    g = cairo.LinearGradient(0, OY+H*.74, 0, LH); g.add_color_stop_rgb(0, .74, .84, .92); g.add_color_stop_rgb(.4, .58, .71, .83); g.add_color_stop_rgb(1, .36, .5, .66)
    c.set_source(g); c.fill()
    # moonlit sheen + blue shadows
    c.save(); ridge(c, OY+H*.80, 40, 21, '#000000'); c.clip()
    glow_circle(c, OX+W*.62, OY+H*.83, 700, '#e8f4ff', .35)
    for _ in range(14):
        x, y = random.uniform(0, LW), random.uniform(OY+H*.83, LH)
        c.save(); c.translate(x, y); c.scale(1, .12); c.arc(0, 0, random.uniform(150, 400), 0, 2*math.pi); c.restore()
        c.set_source_rgba(.22, .33, .52, .16); c.fill()
    brush_strokes(c, 420, (0, OY+H*.76, LW, LH), ['#e3eef7', '#9db7cc', '#6e8eab'], lw=(4, 14), alpha=(.06, .16), ang=0)
    for _ in range(300):
        x, y = random.uniform(0, LW), random.uniform(OY+H*.79, LH)
        c.set_source_rgba(1, 1, 1, random.uniform(.3, .9)); c.arc(x, y, random.uniform(.8, 2.2), 0, 2*math.pi); c.fill()
    c.restore()
    a = paint_texture(to_np(s), .04, 3); save(a, 's1_ground')
    # foreground: blurred pine branch top-left + snow drift bottom-right
    s, c = surf()
    c.set_line_cap(1)
    def branch(x0, y0, x1, y1, w):
        c.set_source_rgba(*hx('#0b1418')); c.set_line_width(w); c.move_to(x0, y0); c.curve_to(x0+(x1-x0)*.4, y0+40, x0+(x1-x0)*.7, y1-30, x1, y1); c.stroke()
        for k in range(46):
            t = k/45; px = x0+(x1-x0)*t; py = y0+(y1-y0)*t+math.sin(t*3)*20
            for sgn in (-1, 1):
                L = 70*(1-t*.6); a = math.radians(55)*sgn + math.atan2(y1-y0, x1-x0)
                c.set_line_width(9*(1-t*.5)); c.set_source_rgba(*hx('#0a1a1f'))
                c.move_to(px, py); c.line_to(px+L*math.cos(a+math.pi/2*.3), py+L*math.sin(a)); c.stroke()
            if k % 3 == 0:
                c.set_source_rgba(*hx('#a8c4d8', .85)); c.arc(px+6, py-10, 18*(1-t*.5), 0, 2*math.pi); c.fill()
    branch(-80, OY+30, OX+520, OY+250, 22)
    branch(-60, OY+260, OX+300, OY+330, 14)
    smooth_closed(c, [(OX+W*.78, LH+20), (OX+W*.84, OY+H*.90), (OX+W*.95, OY+H*.86), (LW+40, OY+H*.84), (LW+40, LH+20)])
    c.set_source_rgba(*hx('#2a4560')); c.fill()
    a = to_np(s); save(a, 's1_fg', blur=22)

# ===================== SCENE 2: cave with campfire =====================
def scene2():
    s, c = surf()
    CX, CY = OX+W*.40, OY+H*.42   # cave mouth centre
    vgrad(c, [(0, '#0a1430'), (.5, '#1a3256'), (1, '#28466a')])
    stars(c, 120, LH*.6, seed=8)
    ridge(c, OY+H*.62, 160, 31, '#0f2238'); c.fill()
    for i in range(18):
        pine(c, random.uniform(OX, OX+W*.85), OY+H*.66, random.uniform(160, 280), '#0b1a2a', '#5f7d96', seed=100+i, tiers=5)
    c.rectangle(0, OY+H*.655, LW, LH); c.set_source_rgba(*hx('#4c6a86')); c.fill()
    # rock wall with an opening
    c.rectangle(0, 0, LW, LH)
    mouth = [(CX-470, OY+H*.80), (CX-430, CY+80), (CX-380, CY-150), (CX-220, CY-300), (CX-40, CY-330), (CX+170, CY-310), (CX+360, CY-190), (CX+460, CY+60), (CX+500, OY+H*.80)]
    c.new_sub_path(); smooth_closed(c, mouth[::-1], .5)
    c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
    g = cairo.RadialGradient(OX+W*.14, OY+H*.95, 50, OX+W*.14, OY+H*.95, 1700)
    g.add_color_stop_rgb(0, .55, .28, .14); g.add_color_stop_rgb(.35, .27, .14, .10); g.add_color_stop_rgb(.7, .12, .07, .08); g.add_color_stop_rgb(1, .06, .04, .06)
    c.set_source(g); c.fill_preserve()
    c.save(); c.clip()
    for k in range(900):
        brush_strokes(c, 1, (0, 0, LW, LH), ['#3a2018', '#1a0f10', '#6a3820', '#2a1a22'], lw=(8, 30), alpha=(.06, .16), ang=random.uniform(0, 3.14))
    for _ in range(60):   # rock cracks/ledges
        x, y = random.uniform(0, LW), random.uniform(0, LH); L = random.uniform(40, 160)
        c.set_source_rgba(.03, .02, .03, .5); c.set_line_width(random.uniform(2, 5)); c.move_to(x, y)
        c.curve_to(x+L*.3, y+random.uniform(-20, 20), x+L*.6, y+random.uniform(-20, 20), x+L, y+random.uniform(-30, 30)); c.stroke()
    c.restore(); c.new_path()
    # edge light on mouth rim (cold moonlight)
    smooth_closed(c, mouth, .5); c.set_source_rgba(.45, .6, .8, .35); c.set_line_width(10); c.stroke()
    # floor
    c.set_fill_rule(cairo.FILL_RULE_WINDING)
    ridge(c, OY+H*.80, 30, 41, '#000000'); g = cairo.LinearGradient(0, OY+H*.76, 0, LH)
    g.add_color_stop_rgb(0, .30, .17, .12); g.add_color_stop_rgb(1, .12, .07, .07); c.set_source(g); c.fill()
    a = paint_texture(to_np(s), .07, 5); save(a, 's2_far', blur=3)
    # mid: rock pillar on the right + hanging rocks
    s, c = surf()
    smooth_closed(c, [(OX+W*.80, LH), (OX+W*.79, OY+H*.5), (OX+W*.83, OY+H*.2), (OX+W*.9, -20), (LW+40, -20), (LW+40, LH)], .4)
    g = cairo.LinearGradient(OX+W*.78, 0, LW, 0); g.add_color_stop_rgb(0, .32, .17, .12); g.add_color_stop_rgb(.25, .14, .08, .08); g.add_color_stop_rgb(1, .05, .03, .05)
    c.set_source(g); c.fill()
    for i in range(7):
        x = OX+W*(.05+i*.12)+random.uniform(-40, 40); L = random.uniform(60, 180)
        c.move_to(x-50, OY-60); c.line_to(x+50, OY-60); c.line_to(x+random.uniform(-8, 8), OY-60+L); c.close_path()
        c.set_source_rgba(.10, .06, .07, 1); c.fill()
    c.rectangle(0, -20, LW, OY-50); c.set_source_rgba(.07, .04, .05, 1); c.fill()
    a = paint_texture(to_np(s), .07, 6); save(a, 's2_mid', blur=6)
    # fg: blurred rock bottom-right
    s, c = surf()
    smooth_closed(c, [(OX+W*.70, LH+30), (OX+W*.76, OY+H*.93), (OX+W*.9, OY+H*.86), (LW+30, OY+H*.88), (LW+30, LH+30)])
    c.set_source_rgba(.07, .04, .05, 1); c.fill()
    save(to_np(s), 's2_fg', blur=26)

# ===================== SCENE 3: moonlit hilltop =====================
def scene3():
    MX, MY = OX+W*.40, OY+H*.40
    s, c = surf()
    vgrad(c, [(0, '#0b0a24'), (.5, '#28245a'), (.8, '#4a3f7a'), (1, '#7a5f86')])
    stars(c, 420, LH*.75, seed=12)
    brush_strokes(c, 500, (0, 0, LW, LH*.7), ['#2c2860', '#14123a', '#5a4b8a'], ang=0.05)
    glow_circle(c, MX, MY, 900, '#b9a9e0', .30); glow_circle(c, MX, MY, 480, '#f3e9d6', .40)
    c.arc(MX, MY, 330, 0, 2*math.pi); g = cairo.RadialGradient(MX-90, MY-90, 30, MX, MY, 330)
    g.add_color_stop_rgb(0, 1, .99, .95); g.add_color_stop_rgb(1, .93, .9, .84); c.set_source(g); c.fill()
    for (dx, dy, rr) in ((-80, -60, 70), (110, 40, 50), (20, 150, 35), (-140, 110, 40), (150, -130, 30)):
        c.arc(MX+dx, MY+dy, rr, 0, 2*math.pi); c.set_source_rgba(.68, .66, .66, .12); c.fill()
    a = paint_texture(to_np(s), .05, 7); save(a, 's3_sky', blur=2)
    s, c = surf()
    ridge(c, OY+H*.78, 260, 51, '#4a3f72'); c.fill()
    ridge(c, OY+H*.86, 200, 52, '#2c2650'); c.fill()
    g = cairo.LinearGradient(0, OY+H*.6, 0, OY+H*.9); g.add_color_stop_rgba(0, .7, .6, .8, 0); g.add_color_stop_rgba(1, .7, .6, .8, .35)
    c.set_source(g); c.rectangle(0, OY+H*.6, LW, H*.4); c.fill()
    a = paint_texture(to_np(s), .05, 8); save(a, 's3_mtn', blur=4)
    # ledge (sharp) with moon rim light on top edge
    s, c = surf()
    pts = [(-50, LH+20), (-50, OY+H*.86)]
    for i in range(90):
        x = i/89*(LW+100)-50; u = i/89
        y = OY+H*.80 + 14*math.sin(u*17) + 6*math.sin(u*53) + 40*max(0, abs(u-.5)-.28)*6
        pts.append((x, y))
    pts.append((LW+50, LH+20))
    c.move_to(*pts[0])
    for p in pts[1:]: c.line_to(*p)
    c.close_path(); c.set_source_rgba(.07, .06, .11, 1); c.fill()
    c.move_to(*pts[1])
    for p in pts[2:-1]: c.line_to(*p)
    c.set_source_rgba(.98, .86, .66, .7); c.set_line_width(3); c.stroke()
    save(to_np(s), 's3_ledge')
    # fg grass blades blurred
    s, c = surf()
    for side in (0, 1):
        for k in range(70):
            x = (OX-40+random.uniform(0, 330)) if side == 0 else (OX+W-300+random.uniform(0, 360))
            h = random.uniform(120, 330); b = random.uniform(-60, 60)
            c.move_to(x-7, LH); c.curve_to(x, LH-h*.5, x+b*.5, LH-h*.8, x+b, LH-h-OY*.0); c.line_to(x+7, LH); c.close_path()
            c.set_source_rgba(.04, .03, .07, 1); c.fill()
    save(to_np(s), 's3_fg', blur=16)

if __name__ == '__main__':
    scene1(); scene2(); scene3(); print('layers ok')
