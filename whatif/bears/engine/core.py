"""2.5D layered compositor + post (bloom, grade, vignette, grain, letterbox) in numpy/cairo."""
import math, numpy as np, cairo, cv2

W, H = 1920, 1080
FPS = 24


def surf(w=W, h=H):
    return cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)


def to_np(s):
    """premultiplied BGRA uint8 -> float RGB (premult) + alpha"""
    s.flush()
    a = np.ndarray((s.get_height(), s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :s.get_width()]
    f = a.astype(np.float32) / 255.0
    return f[..., [2, 1, 0]], f[..., 3:4]


def from_np(rgb, alpha=None):
    h, w = rgb.shape[:2]
    s = surf(w, h)
    a = np.ndarray((h, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :w]
    al = np.ones((h, w, 1), np.float32) if alpha is None else alpha
    a[..., 0] = np.clip(rgb[..., 2] * 255, 0, 255); a[..., 1] = np.clip(rgb[..., 1] * 255, 0, 255)
    a[..., 2] = np.clip(rgb[..., 0] * 255, 0, 255); a[..., 3] = np.clip(al[..., 0] * 255, 0, 255)
    s.mark_dirty(); return s


def blur_surface(s, sigma):
    if sigma < 0.4: return s
    s.flush(); h, w = s.get_height(), s.get_width()
    a = np.ndarray((h, s.get_stride() // 4, 4), np.uint8, s.get_data())[:, :w].copy()
    k = int(sigma * 3) * 2 + 1
    if sigma > 6:  # downscale for speed
        f = max(1, int(sigma / 3))
        sm = cv2.resize(a, (w // f, h // f), interpolation=cv2.INTER_AREA)
        sm = cv2.GaussianBlur(sm, (0, 0), sigma / f)
        a = cv2.resize(sm, (w, h), interpolation=cv2.INTER_LINEAR)
    else:
        a = cv2.GaussianBlur(a, (k, k), sigma)
    o = surf(w, h)
    b = np.ndarray((h, o.get_stride() // 4, 4), np.uint8, o.get_data())[:, :w]
    b[:] = a; o.mark_dirty(); return o


class Layer:
    """A static picture painted once at (W+2m)x(H+2m), placed at depth z (1 = action plane)."""
    def __init__(self, paint, z=1.0, margin=220, blur=None, Bs=14.0, Bf=22.0):
        self.z, self.m = z, margin
        s = surf(W + 2 * margin, H + 2 * margin)
        g = cairo.Context(s); g.translate(margin, margin); paint(g)
        if blur is None:
            blur = (Bs * (1 - 1 / z) if z >= 1 else Bf * (1 / z - 1))
        self.s = blur_surface(s, blur)

    def draw(self, g, cam):
        sc, ox, oy = cam.view(self.z)
        g.save(); g.translate(W / 2, H / 2); g.scale(sc, sc); g.translate(-W / 2 + ox, -H / 2 + oy)
        g.set_source_surface(self.s, -self.m, -self.m)
        g.get_source().set_filter(cairo.FILTER_BILINEAR); g.paint(); g.restore()


class Cam:
    """push: zoom factor per second (0.012 = slow push), pan in px/s at depth 1, parallax by 1/z.
    Z, f: framing zoom and focus point (world px at depth 1) set by auto-framing."""
    def __init__(self, t=0.0, dur=3.0, push=0.0, pan=(0, 0), shake=0.0, z0=1.0, Z=1.0, f=None, M=200):
        self.t, self.dur, self.push, self.pan, self.shake, self.z0 = t, dur, push, pan, shake, z0
        self.Z, self.f, self.M = Z, f or (W / 2, H / 2), M

    def view(self, z):
        t = self.t
        k = 1 + self.push * t  # push>0 zoom in, <0 pull out
        par = 1.0 / z
        sc = 1 + (k - 1) * (0.55 + 0.45 * par) if z > 1 else k * (1 + (k - 1) * (1 / z - 1) * .5)
        pf = min(par, 1.2)
        Ze = 1 + (self.Z - 1) * pf
        sc *= Ze
        ox = -self.pan[0] * t * par; oy = -self.pan[1] * t * par
        ox += -(self.f[0] - W / 2) * pf; oy += -(self.f[1] - H / 2) * pf
        if self.shake:
            ox += math.sin(t * 13.1) * self.shake * par; oy += math.cos(t * 9.7) * self.shake * par
        mx = W / 2 * (1 - 1 / sc) + self.M; my = H / 2 * (1 - 1 / sc) + self.M
        if mx > 0: ox = max(-mx, min(mx, ox))
        if my > 0: oy = max(-my, min(my, oy))
        return sc, ox, oy

    def apply(self, g, z=1.0):
        sc, ox, oy = self.view(z)
        g.translate(W / 2, H / 2); g.scale(sc, sc); g.translate(-W / 2 + ox, -H / 2 + oy)


# ---------- post ----------
_yy, _xx = np.mgrid[0:H, 0:W].astype(np.float32)
_r = np.sqrt(((_xx - W / 2) / (W / 2)) ** 2 + ((_yy - H / 2) / (H / 2)) ** 2)
VIGN = np.clip(1 - 0.95 * np.clip(_r - 0.45, 0, 2) ** 1.5, 0.15, 1)[..., None].astype(np.float32)
del _yy, _xx, _r
_rng = np.random.default_rng(7)
GRAIN = [(_rng.normal(0, 1, (H // 2, W // 2)).astype(np.float32)) for _ in range(8)]
GRAIN = [cv2.resize(gq, (W, H), interpolation=cv2.INTER_LINEAR)[..., None] for gq in GRAIN]


def depurple(x):
    # night palette leans blue, not violet: rotate violet hues (HSV 238-305) toward blue by up to 16 deg
    hsv = cv2.cvtColor(np.clip(x, 0, 1).astype(np.float32), cv2.COLOR_RGB2HSV)
    h = hsv[..., 0]
    w = np.clip((h - 236) / 14, 0, 1) * np.clip((308 - h) / 14, 0, 1)
    if w.max() <= 0: return x
    hsv[..., 0] = h - 16 * w
    y = cv2.cvtColor(hsv, cv2.COLOR_HSV2RGB)
    return np.where(x.max(axis=2, keepdims=True) > 1, x, y)


def post(rgb, fi=0, tight=0.0, bloom=0.55, lift=0.035, tint=(0.96, 0.97, 1.04), bars=62, grain=0.022):
    """rgb float HxWx3 (0..1). tight 0..1 = cold grade amount."""
    # bloom
    sm = cv2.resize(rgb, (W // 4, H // 4), interpolation=cv2.INTER_AREA)
    lum = sm.max(axis=2, keepdims=True)
    hi = sm * np.clip((lum - 0.55) / 0.45, 0, 1)
    b1 = cv2.GaussianBlur(hi, (0, 0), 6); b2 = cv2.GaussianBlur(hi, (0, 0), 22)
    bl = cv2.resize(b1 * .6 + b2 * .9, (W, H), interpolation=cv2.INTER_LINEAR)
    x = rgb + bl * bloom
    x = x * np.array(tint, np.float32)
    if tight > 0:
        g = x.mean(axis=2, keepdims=True)
        cold = (x * .55 + g * .45) * np.array([0.86, 0.9, 1.12], np.float32) * 0.9
        x = x * (1 - tight) + cold * tight
    x = x * VIGN
    x = np.maximum(x - 0.035, 0) / 0.965   # black point: ink lands near 0.045 after lift
    x = lift + x * (1 - lift)
    x = x + GRAIN[fi % len(GRAIN)] * grain
    x = np.clip(x, 0, 1)
    if bars:
        b = int(round(bars)); x[:b] = 0.02; x[H - b:] = 0.02
    return x


def bars_at(t, tight_spans):
    """62 px at rest, 128 px inside spans; 4 frames to close, 5 to open (eased)."""
    best = 0.0
    for a, b in tight_spans:
        if t < a or t > b + 5 / FPS: continue
        k = min(1, (t - a) * FPS / 4) if t < b else max(0, 1 - (t - b) * FPS / 5)
        k = k * k * (3 - 2 * k); best = max(best, k)
    return 62 + (128 - 62) * best, best


def text_glow(g, txt, x, y, size, col, font='Inter', weight=cairo.FONT_WEIGHT_BOLD, glow=(1, .55, .2), glow_a=.55, align='center', ls=0):
    g.select_font_face(font, cairo.FONT_SLANT_NORMAL, weight); g.set_font_size(size)
    ext = g.text_extents(txt)
    w = ext.x_advance + ls * (len(txt) - 1)
    x0 = x - w / 2 if align == 'center' else (x - w if align == 'right' else x)
    # glow pass via several blurred strokes drawn into a group
    g.push_group()
    g.move_to(x0, y); g.text_path(txt); g.set_source_rgba(*glow, glow_a); g.set_line_width(size * .16); g.set_line_join(cairo.LINE_JOIN_ROUND); g.stroke()
    pat = g.pop_group()
    return pat, (x0, y, w)


def paint_text(target, items, fi=0):
    """items: list of dicts {txt,x,y,size,col,glow,font} drawn with real gaussian glow. Returns surface."""
    s = surf(); g = cairo.Context(s)
    gl = surf(); gg = cairo.Context(gl)
    for it in items:
        for c in (g, gg):
            c.select_font_face(it.get('font', 'Inter'), cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
            c.set_font_size(it['size'])
        ext = g.text_extents(it['txt'])
        x0 = it['x'] - (ext.x_advance / 2 if it.get('align', 'center') == 'center' else 0)
        a = it.get('alpha', 1)
        gg.move_to(x0, it['y']); gg.text_path(it['txt']); gg.set_source_rgba(*it.get('glow', (1, .55, .2)), a)
        gg.fill_preserve(); gg.set_line_width(it['size'] * .08); gg.stroke()
        g.move_to(x0, it['y']); g.text_path(it['txt']); g.set_source_rgba(*it['col'], a); g.fill()
    glb = blur_surface(gl, 14)
    o = cairo.Context(target)
    o.set_source_surface(glb); o.paint_with_alpha(.85)
    o.set_source_surface(glb); o.paint_with_alpha(.5)
    o.set_source_surface(s); o.paint()
