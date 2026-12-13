"""RaisedByTales Short (9:16, ~45 s): 'You were raised by wolves' hook + real case (Marcos Rodriguez Pantoja)."""
import sys, math, subprocess, numpy as np, cv2
import cairocffi as cairo
import render2 as R
import char2, wolf2
from char2 import Rig2
from wolf2 import WRig
from render import soft_dot, glow_text, pop, ease, lerp, nz

W, H, FPS = 1080, 1920, 24
R.W, R.H = W, H; R.PW, R.PH = int(W*1.18), int(H*1.18); R.YY = None
VO = 0.3
C1, C2, C3, C4, END = 8.8, 16.6, 30.4, 38.4, 45.0
plate_frame, depth_at, world, to_surface, tinted, shadow, flakes, motes, rays = R.plate_frame, R.depth_at, R.world, R.to_surface, R.tinted, R.shadow, R.flakes, R.motes, R.rays
breath, blink = R.breath, R.blink
ORANGE, GLOW, CREAM = (1, .63, .2), (1, .5, .1), (.98, .94, .86)

def T(x): return x + VO   # narration time -> video time

def hud(ctx, t, t0, t1, x, y, big, small=None, size=110, col=ORANGE, glow=GLOW, align=.5, small_first=False):
    p = pop(t, t0) * (1-ease((t-t1)/.3))
    if p <= 0: return
    ctx.save(); ctx.translate(x, y); ctx.scale(p, p)
    if small and small_first:
        glow_text(ctx, 0, -size*.62, small, 'Inter Display', size*.34, CREAM, (1, .85, .6), align=align, spacing=8)
    glow_text(ctx, 0, 0, big, 'Anton', size, col, glow, align=align, weight=cairo.FONT_WEIGHT_NORMAL, spacing=2)
    if small and not small_first:
        glow_text(ctx, 0, size*.5, small, 'Inter Display', size*.3, CREAM, (1, .85, .6), align=align, spacing=6)
    ctx.restore()

def rings(ctx, x, y, t, t0, dur=2.6, n=4, col=(1, .85, .55), rmax=900, a=.55):
    for i in range(n):
        u = (t-t0-i*.45)/dur
        if 0 < u < 1:
            ctx.set_source_rgba(*col, a*(1-u)); ctx.set_line_width(6*(1-u)+1.5)
            ctx.arc(x, y, 30+rmax*u, 0, 2*math.pi); ctx.stroke()

# ------------------------------------------------------------------ scenes
def s1(t):
    k = t/C1; e = ease(k)
    cam = dict(z=1+.03*e, zf=.10*e+.03, sx=0, sy=-20*e)
    sf = to_surface(plate_frame('v_forest', cam)); ctx = cairo.Context(sf)
    flakes(ctx, t, cam, dens=.5, near=False)
    gx, gy = W*.50, H*.89
    d0 = depth_at('v_forest', gx, gy)
    # glowing eyes in the dark trees
    ctx.save(); world(ctx, cam, d0*.3)
    for i, (x, y, d) in enumerate(((W*.16, H*.60, 0), (W*.86, H*.56, .35), (W*.10, H*.70, .7), (W*.92, H*.68, 1.0), (W*.30, H*.55, 1.3))):
        a = ease((t-T(3.0)-d)/.5)
        if a <= 0: continue
        bl = 1-blink(t, [T(5.2)+d, T(7.6)+d*.5])
        for s in (-1, 1):
            soft_dot(ctx, x+s*13, y, 24, (1, .72, .25), .35*a)
            ctx.save(); ctx.translate(x+s*13, y); ctx.scale(1, max(.05, .55*bl)); ctx.arc(0, 0, 7, 0, 2*math.pi); ctx.restore()
            ctx.set_source_rgba(1, .86, .4, a); ctx.fill()
    ctx.restore()
    ctx.save(); world(ctx, cam, d0)
    heard = ease((t-T(6.3))/.5)
    rig = Rig2(breath=breath(t), blink=blink(t, [1.6, 4.2]), turn=lerp(0, .55, heard), look=(lerp(.2, 1, heard), lerp(-.2, -.3, heard)),
               brow=(lerp(.0, .9, heard), lerp(.3, .6, heard)), mouth='o' if heard > .5 else 'flat', mouth_open=.4,
               arms={-1: (12, 8, 1, 'relax'), 1: (12, 8, 1, 'relax')}, rim=(.7, .82, 1), rim_side=1, rim_amt=.85)
    shadow(ctx, gx, gy, 170, .7, (.03, .05, .15))
    tinted(ctx, lambda: char2.draw(ctx, rig, gx, gy, 1.02), (.35, .45, .8), .22)
    for fx in (-38, 38):  # boots sink into the snow
        ctx.save(); ctx.translate(gx+fx*1.02, gy+2); ctx.scale(1, .30); soft_dot(ctx, 0, 0, 50, (.62, .72, .86), .95); ctx.restore()
    for n in range(3):
        d = t-(1.2+n*3.0)
        if 0 < d < 1.5: soft_dot(ctx, gx+30*d, gy-(570+40*d)*1.02, 20+70*d, (.92, .96, 1), .28*(1-d/1.5))
    ctx.restore()
    flakes(ctx, t, cam, dens=1)
    hud(ctx, t, T(0.2), T(7.0), W*.5, H*.17, 'AGE 7', 'ALONE IN THE FOREST', size=150)
    sf.flush(); return sf

def s2(t):
    lt = t-C1; e = ease(lt/(C2-C1))
    cam = dict(z=1.05-.05*e, zf=.10*(1-e)+.03, sx=0, sy=lerp(30, 0, e))
    sf = to_surface(plate_frame('v_ridge', cam)); ctx = cairo.Context(sf)
    flakes(ctx, t, cam, dens=.3, near=False)
    gy = H*.80; d0 = depth_at('v_ridge', W*.6, gy)
    ctx.save(); world(ctx, cam, d0)
    howl = ease((t-(C1+.3))/.5)*(1-ease((t-T(15.0))/.6))
    wr = WRig(pose='sit', breath=math.sin(t*3), howl=howl, tail=t*1.2, rim=(.8, .88, 1), rim_side=1, rim_amt=.9)
    mouth_x, mouth_y = W*.60+(52+75)*.95, gy+(-250-95)*.95
    shadow(ctx, W*.60, gy, 220, .45, (.05, .08, .2))
    tinted(ctx, lambda: wolf2.draw(ctx, wr, W*.60, gy, .95, 1), (.4, .5, .85), .2)
    ctx.restore()
    rings(ctx, mouth_x, mouth_y, t, C1+.6, rmax=1100)
    # far pack answering on the valley
    if t > T(13.0):
        for (x, y) in ((W*.22, H*.47), (W*.35, H*.50)):
            rings(ctx, x, y, t, T(13.0), dur=1.8, n=3, col=(1, .8, .5), rmax=260, a=.45)
            soft_dot(ctx, x, y, 10, (1, .85, .5), .6)
    p = pop(t, T(10.0))
    if p > 0:   # distance ruler
        ctx.set_source_rgba(1, .7, .3, .8*p); ctx.set_line_width(4); ctx.set_dash([18, 12])
        ctx.move_to(mouth_x, mouth_y); ctx.line_to(lerp(mouth_x, W*.18, p), lerp(mouth_y, H*.47, p)); ctx.stroke(); ctx.set_dash([])
    hud(ctx, t, T(10.0), C2-.2, W*.5, H*.15, 'UP TO 10 KM', 'ONE HOWL CARRIES THIS FAR', size=140)
    sf.flush(); return sf

def s3(t):
    lt = t-C2; e = ease(lt/(C3-C2))
    cam = dict(z=1+.04*e, zf=.10*e+.03, sx=lerp(-20, 20, e), sy=0)
    sf = to_surface(plate_frame('v_sierra', cam)); ctx = cairo.Context(sf)
    gy = H*.86; d0 = depth_at('v_sierra', W*.5, gy)
    ctx.save(); world(ctx, cam, d0)
    bh = ease((t-T(25.3))/.4)*(1-ease((t-T(28.0))/.5))          # boy howls
    wh = ease((t-T(27.4))/.5)
    for (x, s, fl, dl) in ((W*.80, .62, -1, 0), (W*.18, .52, 1, .25)):
        wr = WRig(pose='sit', breath=math.sin(t*3+x), howl=ease((t-T(27.4)-dl)/.5), tail=t*1.4+x, blink=blink(t, [T(20)+dl, T(24)]),
                  rim=(1, .75, .45), rim_side=-fl, rim_amt=.85)
        shadow(ctx, x, gy-6, 150, .35, (.2, .1, .15))
        tinted(ctx, lambda: wolf2.draw(ctx, wr, x, gy-8, s, fl), (1, .65, .45), .14)
    rig = Rig2(breath=breath(t), blink=blink(t, [T(18.5), T(22.2)]), tilt=lerp(0, -14, bh), look=(0, lerp(0, -1, bh)),
               mouth='o' if bh > .3 else 'smile', mouth_open=.6, smile=.45, brow=(lerp(0, .6, bh), 0),
               arms={-1: (14, 8, 1, 'relax'), 1: (lerp(14, 40, bh), lerp(8, -70, bh), 1, 'relax')},
               rim=(1, .75, .45), rim_side=1, rim_amt=.85, warm=.4)
    gx = W*.48
    shadow(ctx, gx, gy, 140, .45, (.2, .1, .15))
    tinted(ctx, lambda: char2.draw(ctx, rig, gx, gy, .88), (1, .65, .45), .12)
    ctx.restore()
    if bh > .2: rings(ctx, gx, gy-560*.88, t, T(25.4), dur=2.0, n=3, rmax=600)
    motes(ctx, t, (1, .8, .6))
    hud(ctx, t, T(16.9), T(21.0), W*.5, H*.16, 'SPAIN, 1954', 'REAL CASE · FOUND IN 1965', size=140)
    hud(ctx, t, T(21.3), C3-.3, W*.5, H*.16, '11 YEARS', 'AMONG WOLVES', size=170)
    # honest label: illustration, not a photo of the real person
    glow_text(ctx, W-40, H*.94, 'ILLUSTRATION', 'Inter Display', 26, (1, 1, 1), (0, 0, 0), align=1, spacing=4)
    sf.flush(); return sf

def s4(t):
    lt = t-C3; e = ease(lt/(C4-C3))
    cam = dict(z=1+.03*e, zf=.08*e+.03, sx=0, sy=-15*e)
    sf = to_surface(plate_frame('v_village', cam)); ctx = cairo.Context(sf)
    gy = H*.90; d0 = depth_at('v_village', W*.5, gy)
    ctx.save(); world(ctx, cam, d0)
    wr = WRig(pose='sit', breath=math.sin(t*3), head=.2, tail=t, blink=blink(t, [T(33), T(36.5)]), rim=(1, .78, .5), rim_side=-1, rim_amt=.7)
    shadow(ctx, W*.74, gy-4, 160, .35, (.05, .08, .2))
    tinted(ctx, lambda: wolf2.draw(ctx, wr, W*.74, gy-6, .62, -1), (.4, .5, .9), .18)
    sad = ease((t-T(35.8))/.6)
    rig = Rig2(breath=breath(t), blink=blink(t, [T(31.5), T(34.3), T(37.6)]), turn=-.45, look=(-.9, .6),
               brow=(lerp(.1, .3, sad), lerp(.4, 1.0, sad)), mouth='flat', smile=0, tilt=lerp(-2, 4, sad),
               arms={-1: (12, 8, 1, 'relax'), 1: (lerp(10, 28, sad), lerp(8, 70, sad), 1, 'relax')}, rim=(1, .78, .5), rim_side=-1, rim_amt=.8)
    gx = W*.40
    shadow(ctx, gx, gy, 140, .45, (.05, .08, .2))
    tinted(ctx, lambda: char2.draw(ctx, rig, gx, gy, .9), (.4, .5, .9), .16)
    ctx.restore()
    motes(ctx, t, (1, .85, .6))
    hud(ctx, t, T(30.8), T(35.6), W*.5, H*.15, 'MY HONEST TAKE', None, size=110, col=CREAM, glow=(1, .85, .6))
    hud(ctx, t, T(35.9), C4-.2, W*.5, H*.15, 'COMING BACK', 'WAS THE HARDEST PART', size=140)
    sf.flush(); return sf

def s5(t):
    lt = t-C4; e = ease(lt/(END-C4))
    cam = dict(z=1.04-.04*e, zf=.08*(1-e)+.03, sx=0, sy=0)
    sf = to_surface(plate_frame('v_split', cam)); ctx = cairo.Context(sf)
    gy = H*.88; d0 = depth_at('v_split', W*.5, gy)
    ctx.save(); world(ctx, cam, d0*.4)
    for i, (x, y) in enumerate(((W*.80, H*.58), (W*.92, H*.64), (W*.72, H*.67))):
        a = ease((t-T(41.5)-i*.2)/.4)
        for s in (-1, 1):
            soft_dot(ctx, x+s*12, y, 22, (1, .72, .25), .35*a)
            ctx.set_source_rgba(1, .86, .4, a); ctx.arc(x+s*12, y, 6, 0, 2*math.pi); ctx.fill()
    ctx.restore()
    ctx.save(); world(ctx, cam, d0)
    left = ease((t-T(40.0))/.5)*(1-ease((t-T(41.4))/.5)); right = ease((t-T(41.4))/.5)
    lk = -left + right
    rig = Rig2(breath=breath(t), blink=blink(t, [T(39.2), T(43.0)]), turn=.6*lk, look=(lk, .1), brow=(.4, .5), mouth='flat',
               arms={-1: (lerp(12, 60, left), lerp(8, -10, left), 1, 'point' if left > .5 else 'relax'), 1: (lerp(12, 60, right), lerp(8, -10, right), 1, 'point' if right > .5 else 'relax')},
               rim=(1, .8, .55), rim_side=-1, rim_amt=.8, warm=.3)
    gx = W*.50
    shadow(ctx, gx, gy, 140, .45, (.05, .08, .2))
    tinted(ctx, lambda: char2.draw(ctx, rig, gx, gy, .92), (.45, .5, .8), .14)
    ctx.restore()
    hud(ctx, t, T(40.0), END+1, W*.27, H*.22, 'GO BACK', None, size=120, col=CREAM, glow=(1, .85, .6))
    hud(ctx, t, T(41.5), END+1, W*.73, H*.31, 'OR STAY?', None, size=130)
    if t > T(42.6):
        hud(ctx, t, T(42.6), END+1, W*.5, H*.40, 'TELL ME IN THE COMMENTS', None, size=52, col=CREAM, glow=(1, .85, .6))
    sf.flush(); return sf

# ------------------------------------------------------------------ assemble
VIG = GRAIN = None
def post(img, t):
    global VIG, GRAIN
    if VIG is None:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
        d = np.sqrt(((xx-W/2)/(W/2))**2 + ((yy-H/2)/(H/2))**2)
        v = np.clip(1.0 - 0.45*np.clip(d-0.45, 0, None)**1.5, 0.45, 1)
        VIG = cv2.merge([(v*255).astype(np.uint8)]*3)
        r = np.random.default_rng(3); GRAIN = [cv2.merge([(r.normal(128, 22, (H, W)).clip(0, 255)).astype(np.uint8)]*3) for _ in range(4)]
    img = cv2.multiply(img, VIG, scale=1/255)
    return cv2.addWeighted(img, 1.0, GRAIN[int(t*FPS) % 4], .06, -128*.06)

def raw(t):
    f = s1 if t < C1 else s2 if t < C2 else s3 if t < C3 else s4 if t < C4 else s5
    sf = f(t); a = np.ndarray((H, W, 4), np.uint8, sf.get_data()); return np.ascontiguousarray(a[..., :3])

def frame(t):
    img = raw(t)
    if abs(t-C1) < .25:   # white flash on the howl
        a = 1-abs(t-C1)/.25; img = cv2.addWeighted(img, 1-a*.9, np.full_like(img, 255), a*.9, 0)
    if abs(t-C2) < .22:   # whip pan
        a = 1-abs(t-C2)/.22; k = int(2+50*a) | 1
        img = cv2.blur(img, (k, 1)); img = np.roll(img, int((1 if t < C2 else -1)*60*a), 1)
    if abs(t-C3) < .45:   # warm light leak
        a = (1-abs(t-C3)/.45)**1.5
        leak = np.zeros((H//4, W//4, 3), np.uint8); cv2.circle(leak, (W//5, H//7), 260, (90, 170, 255), -1)
        leak = cv2.resize(cv2.GaussianBlur(leak, (0, 0), 40), (W, H)); img = cv2.add(img, (leak*a*1.6).clip(0, 255).astype(np.uint8))
    if abs(t-C4) < .3:    # zoom dive
        a = 1-abs(t-C4)/.3; acc = img.astype(np.float32)
        for i in range(1, 6):
            M = cv2.getRotationMatrix2D((W/2, H/2), 0, 1+.05*a*i/5); acc += cv2.warpAffine(img, M, (W, H), borderMode=cv2.BORDER_REFLECT)
        img = (acc/6).astype(np.uint8)
    if t < .25: img = (img*(.4+.6*t/.25)).astype(np.uint8)
    return post(img, t)

if __name__ == '__main__':
    if sys.argv[1] == 'stills':
        ts = [float(x) for x in sys.argv[2].split(',')]
        ims = [cv2.resize(frame(t), (360, 640)) for t in ts]
        while len(ims) % 5: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite(sys.argv[3], np.vstack([np.hstack(ims[i:i+5]) for i in range(0, len(ims), 5)]), [cv2.IMWRITE_JPEG_QUALITY, 85])
    else:
        from multiprocessing import Pool
        n = int(END*FPS)
        ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                               '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', 'short_noaudio.mp4'], stdin=subprocess.PIPE)
        with Pool(2) as pool:
            for i, im in enumerate(pool.imap(frame, [i/FPS for i in range(n)], chunksize=4)):
                ff.stdin.write(im.tobytes())
                if i % 120 == 0: print(i, flush=True)
        ff.stdin.close(); ff.wait(); print('done')
