import math
"""Render shots to video. usage:
  python3 render.py stills OUTDIR [every_sec]     -> jpg every N sec (contact checks)
  python3 render.py video OUT.mp4 [workers]       -> full render (parallel chunks, concat)
  python3 render.py shot IDX OUTDIR               -> 3 stills of one shot
"""
import sys, os, math, json, subprocess, functools, numpy as np, cairo, cv2
sys.path.insert(0, os.path.dirname(__file__))
from core import *
import scenes, gfx, timing
import shots as SH

WORDS_JSON = '/tmp/bear/words.json'  # real alignment once the voice exists


def build_timeline():
    if os.path.exists(WORDS_JSON):
        d = json.load(open(WORDS_JSON)); words, parts, total = d['words'], d['parts'], d['total']
    else:
        words, parts, total = timing.build()
    A = timing.Anchors(words)
    T = []; last = {}
    for i, s in enumerate(SH.SHOTS):
        if s.at is None: t0 = T[-1][1] + s.after if T else 0.0
        elif s.at == '@start': t0 = parts[s.part][0] + s.off
        elif s.at == '@end': t0 = parts[s.part][1] + s.off
        else: t0 = A.find(s.part, s.at, after=last.get(s.part, 0.0) - 0.01) + s.off
        last[s.part] = max(last.get(s.part, 0.0), t0 if s.at not in (None, '@start', '@end') else 0)
        T.append([t0, None])
    for i in range(len(T)):
        T[i][1] = T[i + 1][0] if i + 1 < len(T) else total + 3.0
        assert T[i][1] > T[i][0] + 0.3, (i, SH.SHOTS[i].name, T[i])
    FR = framing(T)
    spans = []
    for (a, b), s in zip(T, SH.SHOTS):
        for la, lb in s.tight_spans(b - a): spans.append((a + la, a + lb))
    return T, spans, total + 3.0, FR


FCACHE = '/tmp/bear/frame_cache.json'


def actor_bbox(s, d):
    """union alpha bbox of the shot's actors at a few times, identity camera."""
    bb = None; SH.BBOX[0] = True
    for t in (min(.1, d / 3), d / 2, max(d - .1, d * 2 / 3)):
        sf = surf(); g = cairo.Context(sf)
        try:
            s.act(g, t, d)
        except Exception:
            continue
        _, al = to_np(sf)
        ys, xs = np.nonzero(al[..., 0] > .2)
        if len(xs) < 50: continue
        b = (np.percentile(xs, .5), np.percentile(ys, .5), np.percentile(xs, 99.5), np.percentile(ys, 99.5))
        bb = b if bb is None else (min(bb[0], b[0]), min(bb[1], b[1]), max(bb[2], b[2]), max(bb[3], b[3]))
    SH.BBOX[0] = False
    return bb


def framing(T):
    """per shot (Z, fx, fy): zoom so the actors fill ~half the frame height, focus on them."""
    key = 'v2' + str(os.path.getmtime(SH.__file__)) + str(os.path.getmtime(os.path.join(os.path.dirname(SH.__file__), 'chars.py')))
    cache = {}
    if os.path.exists(FCACHE):
        try:
            c = json.load(open(FCACHE))
            if c.get('key') == key: cache = c['v']
        except Exception: pass
    out = []; changed = False
    for (a, b), s in zip(T, SH.SHOTS):
        d = b - a; ck = f'{s.name}|{d:.2f}'
        if not s.act or not s.frame or (isinstance(s.set, str) and s.set in ('card', 'title')):
            out.append((1.0, W / 2, H / 2, None)); continue
        if ck not in cache:
            bb = actor_bbox(s, d)
            if bb is None: cache[ck] = (1.0, W / 2, H / 2, None)
            else:
                bw, bh = max(40, bb[2] - bb[0]), max(40, bb[3] - bb[1])
                Z = max(1.0, min(s.zmax, .5 * H / bh, .72 * W / bw))
                dseg = d if d <= 8.5 else d / math.ceil(d / 7.0)
                kmin = 1 - .010 * dseg
                Z = max(Z, .9 / kmin)
                kend = 1 + .018 * dseg
                Z = max(1.0, min(Z, (H / 2 - 75) / ((bh / 2 + 24) * kend), (W / 2 - 40) / ((bw / 2 + 24) * kend)))
                w = min(1.0, (Z - 1) / .4)
                cx, cy = (bb[0] + bb[2]) / 2, (bb[1] + bb[3]) / 2 - .05 * H / Z
                fx, fy = W / 2 + (cx - W / 2) * w, H / 2 + (cy - H / 2) * w
                hv = (H / 2 - 75) / (Z * kend); hw = (W / 2 - 40) / (Z * kend)
                lo, hi = bb[3] + 24 - hv, bb[1] - 24 + hv
                if lo <= hi: fy = min(max(fy, lo), hi)
                lo, hi = bb[2] + 24 - hw, bb[0] - 24 + hw
                if lo <= hi: fx = min(max(fx, lo), hi)
                cache[ck] = (Z, fx, fy, [float(x) for x in bb])
            changed = True
        out.append(tuple(cache[ck]))
    if changed:
        json.dump({'key': key, 'v': cache}, open(FCACHE, 'w'))
    return out


@functools.lru_cache(maxsize=3)
def layers_for(key):
    name, args = key
    return getattr(scenes, 'set_' + name)(**dict(args))


def nsegs(k, T):
    s = SH.SHOTS[k]; a, b = T[k]; d = b - a
    if s.set == 'card' or getattr(s, 'cam_fn', None) or not getattr(s, 'cuts', True): return 1
    hook_end = next(T[j][0] for j, x in enumerate(SH.SHOTS) if x.part != 'p1')
    if a < hook_end: return max(1, round(d / 2.5))
    return 1 if d <= 8.5 else int(math.ceil(d / 7.0))


_PLAN = {}
def cam_plan(T):
    """per (shot, segment): (push, pan_scale). Hits the style's camera mix: still ~35%, slow push ~42%, pull ~23%."""
    key = tuple(round(x[0], 3) for x in T)
    if key in _PLAN: return _PLAN[key]
    tgt = {'still': .35, 'push': .42, 'pull': .23}; got = dict(still=0., push=0., pull=0.); el = 0.; plan = {}
    for k, (a, b) in enumerate(T):
        s = SH.SHOTS[k]; n = nsegs(k, T); sd = (b - a) / n
        for seg in range(n):
            if s.cam_fn: plan[k, seg] = (s.push, 1.0); continue
            pref = 'pull' if s.push < -.003 else ('still' if abs(s.push) <= .003 and not any(s.pan) else 'push')
            el += sd
            deficit = {m: tgt[m] * el - got[m] for m in tgt}
            m = pref if deficit[pref] > -1.5 else max(deficit, key=deficit.get)
            if n > 1 and seg > 0 and m == plan[k, seg - 1][2]:
                alt = max((x for x in tgt if x != m), key=lambda x: deficit[x]); m = alt if deficit[alt] > -1.5 else m
            got[m] += sd
            mag = min(max(abs(s.push), .012), .018) if s.set != 'card' else min(abs(s.push), .012)
            plan[k, seg] = ({'still': 0.0, 'push': mag, 'pull': -.010}[m], 0.0 if m == 'still' else 1.0, m)
    _PLAN[key] = plan
    return plan


def render_frame(i, T, spans, fi, FR=None):
    t = i / FPS
    k = 0 if t < T[0][0] else (next((j for j, (a, b) in enumerate(T) if a <= t < b), len(T) - 1) if t < T[-1][1] else len(T) - 1)
    a, b = T[k]; s = SH.SHOTS[k]; lt = t - a; d = b - a
    sf = surf(); g = cairo.Context(sf)
    Z, fx, fy = FR[k][:3] if FR else (1.0, W / 2, H / 2); bb = FR[k][3] if FR and len(FR[k]) > 3 else None
    n = nsegs(k, T); PL = cam_plan(T)
    sd = d / n; seg = min(n - 1, int(lt / sd)); tc = lt - seg * sd; v = seg % 3
    pu, ps = PL[k, seg][:2]; pan = (s.pan[0] * ps, s.pan[1] * ps)
    if n > 1:  # coverage cuts: same action, new camera angle every segment
        if s.set == 'title': Z2, fy2 = (1.12, fy) if v == 1 else (1.0, fy)
        elif v == 1 and bb:
            bw, bh = max(40, bb[2] - bb[0]), max(40, bb[3] - bb[1]); ke = 1 + max(0, pu) * sd
            Z2 = max(Z, min(Z * 1.32, (H / 2 - 75) / ((bh / 2 + 24) * ke), (W / 2 - 40) / ((bw / 2 + 24) * ke)))
            hv = (H / 2 - 75) / (Z2 * ke); hw = (W / 2 - 40) / (Z2 * ke)
            fy2 = (bb[1] + bb[3]) / 2 - .05 * H / Z2; lo, hi = bb[3] + 24 - hv, bb[1] - 24 + hv
            fy2 = min(max(fy2, lo), hi) if lo <= hi else fy
            fx2 = (bb[0] + bb[2]) / 2; lo, hi = bb[2] + 24 - hw, bb[0] - 24 + hw
            fx = min(max(fx2, lo), hi) if lo <= hi else fx
        elif v == 1: Z2 = Z * 1.32; fy2 = fy - .06 * H / Z2
        elif v == 2: Z2 = max(1.0, Z * .82); fy2 = fy
        else: Z2, fy2 = Z, fy
        cam = Cam(t=tc, push=pu, pan=pan, shake=s.shake, Z=Z2, f=(fx, fy2))
    else:
        cam = Cam(t=lt, push=pu, pan=pan, shake=s.shake, Z=Z, f=(fx, fy))
    if s.cam_fn: cam = s.cam_fn(cam, lt, d)
    Ls = layers_for(s.set_key()) if s.set else []
    back = [L for L in Ls if L.z >= .95]; front = [L for L in Ls if L.z < .95]
    if not Ls: g.set_source_rgb(.05, .05, .08); g.paint()
    for L in back: L.draw(g, cam)
    if s.act:
        g.save(); cam.apply(g, 1.0); s.act(g, lt, d); g.restore()
    for L in front: L.draw(g, cam)
    if s.over: s.over(g, lt, d)
    rgb, _ = to_np(sf)
    bars, tk = bars_at(t, spans)
    out = post(rgb, fi=fi, tight=tk * .9, bars=bars, **s.post)
    # transitions at the start of a shot
    f = int(round(lt * FPS))
    if s.trans == 'flash' and f < 6: out = out + (1 - out) * (1 - f / 6) ** 1.5
    if s.trans == 'glitch' and f < 4:
        sh = [36, -24, 14, 0][f]; out = out.copy(); out[..., 0] = np.roll(out[..., 0], sh, 1); out[..., 2] = np.roll(out[..., 2], -sh, 1)
        r = np.random.default_rng(i)
        for _ in range(6):
            y = r.integers(0, H - 60); h = r.integers(8, 50); out[y:y + h] = np.roll(out[y:y + h], r.integers(-80, 80), 1)
    if s.trans == 'fade' and lt < .5: out = out * (lt / .5)
    nxt = SH.SHOTS[k + 1] if k + 1 < len(SH.SHOTS) else None
    if (nxt and nxt.trans == 'fade' and b - t < .5) or (nxt is None and b - t < 1.5): out = out * max(0, (b - t) / (.5 if nxt else 1.5))
    return np.clip(out, 0, 1)


def to_bgr8(x): return (x[..., ::-1] * 255 + .5).astype(np.uint8)


def chunk(args):
    f0, f1, path = args
    T, spans, total, FR = build_timeline()
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', path], stdin=subprocess.PIPE)
    for i in range(f0, f1):
        p.stdin.write(to_bgr8(render_frame(i, T, spans, i, FR)).tobytes())
    p.stdin.close(); p.wait(); return path


if __name__ == '__main__':
    mode = sys.argv[1]
    T, spans, total, FR = build_timeline()
    if mode == 'info':
        hook_end = T[[s.name for s in SH.SHOTS].index('title')][1]
        hook_tight = sum(min(b, hook_end) - a for a, b in spans if a < hook_end)
        print('shots', len(T), 'total', round(total, 1), 'hook', round(hook_end, 1), 'tight in hook %', round(100 * hook_tight / hook_end, 1))
        for (a, b), s in zip(T, SH.SHOTS): print(f'{a:7.2f} {b - a:5.2f} {s.part} {s.name}')
    elif mode == 'stills':
        od = sys.argv[2]; ev = float(sys.argv[3]) if len(sys.argv) > 3 else 3.0; os.makedirs(od, exist_ok=True)
        lo = float(sys.argv[4]) if len(sys.argv) > 4 else 0; hi = float(sys.argv[5]) if len(sys.argv) > 5 else total
        t = lo
        while t < hi:
            i = int(t * FPS); cv2.imwrite(f'{od}/{i:06d}.jpg', to_bgr8(render_frame(i, T, spans, i, FR)), [cv2.IMWRITE_JPEG_QUALITY, 80]); t += ev
    elif mode == 'shot':
        idx = [s.name for s in SH.SHOTS].index(sys.argv[2]) if not sys.argv[2].isdigit() else int(sys.argv[2])
        od = sys.argv[3]; os.makedirs(od, exist_ok=True); a, b = T[idx]
        for q, tt in enumerate((a + .05, (a + b) / 2, b - .08)):
            i = int(tt * FPS); cv2.imwrite(f'{od}/{SH.SHOTS[idx].name}_{q}.jpg', to_bgr8(render_frame(i, T, spans, i, FR)), [cv2.IMWRITE_JPEG_QUALITY, 82])
    elif mode == 'video':
        out = sys.argv[2]; nw = int(sys.argv[3]) if len(sys.argv) > 3 else 4
        nf = int(total * FPS); step = 24 * 30
        jobs = [(f, min(nf, f + step), f'/tmp/bear/chunks/c{f:07d}.mp4') for f in range(0, nf, step)]
        os.makedirs('/tmp/bear/chunks', exist_ok=True)
        jobs = [j for j in jobs if not os.path.exists(j[2])]
        from multiprocessing import Pool
        with Pool(nw) as P:
            for pth in P.imap_unordered(chunk, jobs): print('done', pth, flush=True)
        allc = sorted(os.listdir('/tmp/bear/chunks'))
        open('/tmp/bear/chunks/list.txt', 'w').write(''.join(f"file '{c}'\n" for c in allc if c.endswith('.mp4')))
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', '/tmp/bear/chunks/list.txt', '-c', 'copy', out], check=True)
        print('video', out)


def _mid(args):
    idx, od, q = args
    T, spans, total, FR = build_timeline(); a, b = T[idx]
    tt = a + (b - a) * q; i = int(tt * FPS)
    try:
        img = to_bgr8(render_frame(i, T, spans, i, FR))
    except Exception as e:
        import traceback; return f'ERR {idx} {SH.SHOTS[idx].name}: {traceback.format_exc().splitlines()[-3:]}'
    cv2.imwrite(f'{od}/{idx:03d}_{SH.SHOTS[idx].name}_{int(q*100)}.jpg', img, [cv2.IMWRITE_JPEG_QUALITY, 80]); return None


if __name__ == '__main__' and sys.argv[1] == 'mids':
    od = sys.argv[2]; os.makedirs(od, exist_ok=True)
    qs = [float(x) for x in (sys.argv[3].split(',') if len(sys.argv) > 3 else ['0.5'])]
    sel = range(len(SH.SHOTS)) if len(sys.argv) <= 4 else [int(x) if x.isdigit() else [s.name for s in SH.SHOTS].index(x) for x in sys.argv[4].split(',')]
    from multiprocessing import Pool
    with Pool(int(os.environ.get('NW', '8'))) as P:
        for r in P.imap_unordered(_mid, [(i, od, q) for i in sel for q in qs]):
            if r: print(r, flush=True)
    print('ok')
