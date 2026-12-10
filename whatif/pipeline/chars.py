"""Kodla çəkilən personajlar (Entropi üslubu): sadə, hər kadrda eyni görünən insanlar və canavarlar."""
import math, cairocffi as cairo

OUT = (0.13, 0.11, 0.10)          # kontur rəngi
SKIN = (0.97, 0.95, 0.92)

def _rgb(c):
    return tuple(int(c[i:i + 2], 16) / 255 for i in (1, 3, 5)) if isinstance(c, str) else c

def _fill_stroke(cx, fill, lw=3.0):
    cx.set_source_rgb(*_rgb(fill)); cx.fill_preserve()
    cx.set_source_rgb(*OUT); cx.set_line_width(lw); cx.stroke()

def _rrect(cx, x, y, w, h, r):
    cx.new_sub_path()
    cx.arc(x + w - r, y + r, r, -math.pi / 2, 0); cx.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    cx.arc(x + r, y + h - r, r, math.pi / 2, math.pi); cx.arc(x + r, y + r, r, math.pi, 1.5 * math.pi)
    cx.close_path()

def _limb(cx, x1, y1, x2, y2, w, col):
    cx.set_line_cap(cairo.LINE_CAP_ROUND)
    cx.set_source_rgb(*OUT); cx.set_line_width(w + 5); cx.move_to(x1, y1); cx.line_to(x2, y2); cx.stroke()
    cx.set_source_rgb(*_rgb(col)); cx.set_line_width(w); cx.move_to(x1, y1); cx.line_to(x2, y2); cx.stroke()

def _blink(t, seed=0.0):
    p = (t + seed * 1.7) % 4.0
    return p > 3.85

# ------------------------------------------------------------------ İNSAN
LOOKS = {
    # ad: (saç, köynək, şalvar, saç tipi, boy)
    'toddler': ('#5a3b26', '#8a5a34', '#4a4038', 'short', 0.45),
    'wildkid': ('#2e2420', '#6d5f52', '#6d5f52', 'wild', 0.62),
    'wildteen': ('#2e2420', '#6d5f52', '#6d5f52', 'wild', 0.8),
    'wildadult': ('#2e2420', '#6d5f52', '#6d5f52', 'wild', 0.97),
    'teen': ('#2e2420', '#7f8f6a', '#3d4450', 'messy', 0.8),
    'adult': ('#2e2420', '#c9b48a', '#3d4450', 'messy', 1.0),
    'father': ('#3b2a1e', '#5e6b4a', '#4b3f33', 'cap', 1.0),
    'oldman': ('#d9d6cf', '#6b5a48', '#4b3f33', 'bald', 0.95),
    'hunter1': ('#3b2a1e', '#7a4e2e', '#3f3a33', 'cap', 1.0),
    'hunter2': ('#1f1a17', '#3f5a3c', '#3f3a33', 'beanie', 1.0),
    'guard': ('#1f1a17', '#4f6b45', '#4f6b45', 'tricorn', 1.0),
    'doctor': ('#6e6a66', '#f2f2f0', '#55606b', 'side', 1.0),
    'professor': ('#9a9692', '#7b6a58', '#4a4a4a', 'side_glasses', 1.0),
    'biologist': ('#8a6a4a', '#6f7f5a', '#4a4a4a', 'beard', 1.0),
    'villager1': ('#3b2a1e', '#b85c4a', '#3d4450', 'short', 0.98),
    'villager2': ('#1f1a17', '#4a6a8a', '#3d4450', 'scarf', 0.95),
    'villager3': ('#7a5a3a', '#8a7a4a', '#3d4450', 'cap', 1.0),
}

def human(cx, x, y, s=1.0, look='adult', pose='stand', t=0.0, face=1, mood='calm', seed=0.0):
    hair, shirt, pants, htype, h = LOOKS[look]
    s = s * h
    cx.save(); cx.translate(x, y); cx.scale(s * face, s)
    sw = 2.6 / max(s, 0.3)
    bob = math.sin(t * 2.2 + seed) * 2.0
    walk = pose in ('walk', 'run')
    sp = 9 if pose == 'run' else 5
    ph = t * sp + seed
    if pose == 'allfours':
        cx.scale(1.35, 1.35)
        # dörd ayaq üstə (vəhşi uşaq)
        lg = math.sin(ph * 1.6) * 10 if pose == 'allfours' else 0
        _limb(cx, -40, -40, -55 + lg, 0, 16, pants); _limb(cx, -30, -40, -40 - lg, 0, 16, pants)
        cx.save(); cx.translate(0, -62 + bob * 0.5); cx.rotate(-0.12)
        _rrect(cx, -60, -22, 110, 46, 20); _fill_stroke(cx, shirt, sw)
        cx.restore()
        _limb(cx, 35, -50, 48 - lg, 0, 14, shirt); _limb(cx, 45, -50, 60 + lg, 0, 14, shirt)
        _head(cx, 70, -98 + bob * 0.5, 40, hair, htype, t, mood, seed, sw, tilt=0.1)
        cx.restore(); return
    if pose == 'crouch':
        _limb(cx, -12, -70, -30, -20, 17, pants); _limb(cx, -30, -20, -16, 0, 16, pants)
        _limb(cx, 12, -70, 26, -22, 17, pants); _limb(cx, 26, -22, 30, 0, 16, pants)
        _rrect(cx, -30, -150 + bob, 62, 85, 24); _fill_stroke(cx, shirt, sw)
        _limb(cx, 22, -130 + bob, 50, -60, 13, shirt); _limb(cx, -20, -130 + bob, 0, -62, 13, shirt)
        _head(cx, 6, -192 + bob, 46, hair, htype, t, mood, seed, sw)
        cx.restore(); return
    if pose == 'lie':
        cx.save(); cx.translate(0, -26); cx.rotate(-math.pi / 2 * 0.98)
        _rrect(cx, -10, -40, 80, 70, 26); _fill_stroke(cx, shirt, sw)
        _limb(cx, 0, -20, -70, -26, 16, pants); _limb(cx, 0, 10, -72, 4, 16, pants)
        cx.restore()
        _head(cx, 110, -36, 40, hair, htype, t, 'sleep', seed, sw, tilt=-1.4)
        cx.restore(); return
    if pose == 'sit':
        _limb(cx, -14, -95, 40, -95, 18, pants); _limb(cx, 40, -95, 44, 0, 17, pants)
        _limb(cx, 12, -95, 60, -92, 18, pants); _limb(cx, 60, -92, 62, 0, 17, pants)
        _rrect(cx, -36, -205 + bob, 64, 115, 26); _fill_stroke(cx, shirt, sw)
        _limb(cx, 18, -180 + bob, 50, -120, 13, shirt); _limb(cx, -26, -180 + bob, 10, -118, 13, shirt)
        _head(cx, -2, -250 + bob, 50, hair, htype, t, mood, seed, sw)
        cx.restore(); return
    # ayaq üstə / yerimək / qaçmaq
    sw_l = math.sin(ph) * (22 if walk else 0)
    _limb(cx, -12, -110, -12 + sw_l, 0, 18, pants); _limb(cx, 12, -110, 12 - sw_l, 0, 18, pants)
    _rrect(cx, -38, -225 + bob, 76, 125, 28); _fill_stroke(cx, shirt, sw)
    if look == 'doctor':
        cx.set_source_rgb(*OUT); cx.set_line_width(sw); cx.move_to(0, -222 + bob); cx.line_to(0, -105 + bob); cx.stroke()
    if look == 'guard':
        cx.set_source_rgb(0.25, 0.2, 0.12); cx.rectangle(-38, -145 + bob, 76, 10); cx.fill()
    aw = math.sin(ph) * (20 if walk else 3)
    if pose == 'point':
        _limb(cx, 30, -200 + bob, 95, -215 + bob, 13, shirt)
    elif pose == 'arms_up':
        _limb(cx, 30, -200 + bob, 60, -280 + bob, 13, shirt); _limb(cx, -30, -200 + bob, -60, -280 + bob, 13, shirt)
    elif pose == 'hold':
        _limb(cx, 30, -200 + bob, 62, -150 + bob, 13, shirt); _limb(cx, -30, -200 + bob, 40, -150 + bob, 13, shirt)
    elif pose == 'window':
        _limb(cx, 30, -200 + bob, 70, -170 + bob, 13, shirt); _limb(cx, -30, -200 + bob, -10, -135 + bob, 13, shirt)
    else:
        _limb(cx, 32, -200 + bob, 42 - aw, -115 + bob, 13, shirt); _limb(cx, -32, -200 + bob, -42 + aw, -115 + bob, 13, shirt)
    if pose not in ('point', 'arms_up', 'hold', 'window', 'walk', 'run') and look not in ('wildkid', 'wildteen'):
        pass
    _head(cx, 0, -272 + bob, 52, hair, htype, t, mood, seed, sw)
    cx.restore()

def _head(cx, x, y, r, hair, htype, t, mood, seed, sw, tilt=0.0):
    cx.save(); cx.translate(x, y); cx.rotate(tilt)
    hc = _rgb(hair)
    # arxa saç
    if htype in ('wild', 'messy'):
        cx.set_source_rgb(*hc)
        n = 11 if htype == 'wild' else 8
        for i in range(n):
            a = math.pi * (1.05 + i / (n - 1) * 0.9)
            L = r * (1.35 if htype == 'wild' else 1.18) + (6 if i % 2 else 0)
            cx.move_to(0, 0); cx.line_to(math.cos(a - 0.18) * r, math.sin(a - 0.18) * r)
            cx.line_to(math.cos(a) * L, math.sin(a) * L); cx.line_to(math.cos(a + 0.18) * r, math.sin(a + 0.18) * r); cx.close_path()
        cx.fill()
        if htype == 'wild':
            for sx in (-1, 1):
                cx.move_to(sx * r * 0.9, -r * 0.2); cx.line_to(sx * r * 1.25, r * 0.55); cx.line_to(sx * r * 0.75, r * 0.3); cx.close_path(); cx.fill()
    cx.arc(0, 0, r, 0, 2 * math.pi); _fill_stroke(cx, SKIN, sw)
    # ön saç / papaq
    cx.set_source_rgb(*hc)
    if htype in ('short', 'messy', 'wild', 'side', 'side_glasses', 'beard', 'scarf'):
        cx.arc(0, 0, r, math.pi * 1.08, math.pi * 1.92); cx.curve_to(r * 0.5, -r * 0.45, -r * 0.3, -r * 0.62, -r * 0.98, -r * 0.18); cx.close_path(); cx.fill()
    if htype == 'cap':
        cx.set_source_rgb(*hc); cx.arc(0, -r * 0.15, r * 1.02, math.pi, 2 * math.pi); cx.close_path(); cx.fill()
        cx.rectangle(0, -r * 0.2, r * 1.35, r * 0.18); cx.fill()
    if htype == 'beanie':
        cx.set_source_rgb(0.45, 0.18, 0.15); cx.arc(0, -r * 0.1, r * 1.03, math.pi, 2 * math.pi); cx.close_path(); cx.fill()
    if htype == 'tricorn':
        cx.set_source_rgb(0.08, 0.08, 0.08)
        cx.move_to(-r * 1.15, -r * 0.35); cx.curve_to(-r * 0.6, -r * 1.5, r * 0.6, -r * 1.5, r * 1.15, -r * 0.35)
        cx.curve_to(r * 0.4, -r * 0.6, -r * 0.4, -r * 0.6, -r * 1.15, -r * 0.35); cx.fill()
    if htype == 'bald':
        cx.set_source_rgb(*hc); cx.arc(-r * 0.75, 0, r * 0.3, 0, 2 * math.pi); cx.fill(); cx.arc(r * 0.75, 0, r * 0.3, 0, 2 * math.pi); cx.fill()
    if htype == 'beard':
        cx.set_source_rgb(*hc); cx.arc(0, r * 0.15, r * 0.95, 0.15 * math.pi, 0.85 * math.pi); cx.close_path(); cx.fill()
    if htype == 'scarf':
        cx.set_source_rgb(0.55, 0.25, 0.3); cx.arc(0, -r * 0.05, r * 1.04, math.pi * 1.05, math.pi * 1.95); cx.close_path(); cx.fill()
    if mood == 'back':
        cx.set_source_rgb(*hc); cx.arc(0, 0, r * 0.97, 0, 2 * math.pi); cx.fill(); cx.restore(); return
    # üz
    cx.set_source_rgb(*OUT)
    ex, ey = r * 0.38, -r * 0.02
    if mood == 'sleep' or _blink(t, seed):
        cx.set_line_width(sw * 0.9)
        for sx in (-1, 1):
            cx.move_to(sx * ex - r * 0.12, ey); cx.line_to(sx * ex + r * 0.12, ey); cx.stroke()
    else:
        er = r * (0.12 if mood in ('scared', 'surprised') else 0.09)
        for sx in (-1, 1):
            cx.arc(sx * ex + r * 0.08, ey, er, 0, 2 * math.pi); cx.fill()
    cx.set_line_width(sw * 0.9)
    by = -r * 0.3
    if mood in ('sad', 'scared'):
        for sx in (-1, 1):
            cx.move_to(sx * ex - r * 0.14, by + sx * -r * 0.0 - (r * 0.06 if sx < 0 else -r * 0.06) * 0); cx.line_to(sx * ex + r * 0.14, by - r * 0.08 * sx); cx.stroke()
    elif mood == 'angry':
        for sx in (-1, 1):
            cx.move_to(sx * ex - r * 0.14, by - r * 0.08 * sx); cx.line_to(sx * ex + r * 0.14, by + r * 0.06 * sx); cx.stroke()
    else:
        for sx in (-1, 1):
            cx.move_to(sx * ex - r * 0.13, by); cx.line_to(sx * ex + r * 0.13, by - r * 0.02); cx.stroke()
    my = r * 0.42
    if mood in ('happy',):
        cx.arc(r * 0.08, my - r * 0.12, r * 0.2, 0.15 * math.pi, 0.85 * math.pi); cx.stroke()
    elif mood in ('sad', 'scared'):
        cx.arc(r * 0.08, my + r * 0.1, r * 0.17, 1.15 * math.pi, 1.85 * math.pi); cx.stroke()
    elif mood == 'surprised':
        cx.arc(r * 0.08, my, r * 0.09, 0, 2 * math.pi); cx.stroke()
    elif mood != 'sleep':
        cx.move_to(-r * 0.08, my); cx.line_to(r * 0.24, my - r * 0.02); cx.stroke()
    if 'glasses' in (mood + '|' + str(htype)):
        cx.set_line_width(sw * 0.8)
        for sx in (-1, 1):
            cx.arc(sx * ex + r * 0.08, ey, r * 0.2, 0, 2 * math.pi); cx.stroke()
        cx.move_to(-ex + r * 0.28, ey); cx.line_to(ex - r * 0.12, ey); cx.stroke()
    cx.restore()

# ------------------------------------------------------------------ CANAVAR
FURS = {'gray': ('#8d8a86', '#d9d4cc'), 'dark': ('#5c5753', '#a7a099'), 'light': ('#b3ada5', '#ece7df'), 'brown': ('#8a7560', '#d4c6b3')}

def wolf(cx, x, y, s=1.0, fur='gray', pose='stand', t=0.0, face=1, seed=0.0):
    main, belly = FURS[fur]
    cx.save(); cx.translate(x, y); cx.scale(s * face, s)
    sw = 2.6 / max(s, 0.3)
    ph = t * (10 if pose == 'run' else 6) + seed
    mv = pose in ('run', 'trot')
    amp = 0.45 if pose == 'run' else (0.25 if mv else 0)
    breathe = math.sin(t * 2 + seed) * 1.5
    if pose == 'lie':
        # uzanmış canavar
        cx.move_to(-120, 0); cx.curve_to(-140, -50, -60, -70, 20, -62); cx.curve_to(70, -58, 95, -40, 95, 0); cx.close_path()
        _fill_stroke(cx, main, sw)
        _tail(cx, -118, -20, main, t, seed, sw, lying=True)
        for px in (40, 70):
            cx.save(); cx.translate(px + 25, -4); cx.scale(2.2, 0.7); cx.arc(0, 0, 10, 0, 2 * math.pi); cx.restore(); _fill_stroke(cx, main, sw)
        _wolf_head(cx, 95, -48 + breathe * 0.3, main, belly, sw, t, seed, 'rest')
        cx.restore(); return
    # quyruq
    _tail(cx, -95, -118, main, t, seed, sw)
    # arxa ayaqlar
    for i, off in enumerate((-70, -40)):
        a = math.sin(ph + i * math.pi) * amp
        _leg(cx, off, -95, a, main, sw, back=True)
    # bədən
    cx.move_to(-105, -110 + breathe); cx.curve_to(-115, -160, -20, -165, 60, -150)
    cx.curve_to(95, -142, 100, -100, 75, -88); cx.curve_to(20, -80, -60, -78, -95, -85); cx.close_path()
    _fill_stroke(cx, main, sw)
    cx.move_to(-60, -85); cx.curve_to(-10, -72, 40, -78, 72, -92); cx.curve_to(40, -95, -10, -92, -60, -85)
    cx.set_source_rgb(*_rgb(belly)); cx.fill()
    for i, off in enumerate((40, 65)):
        a = math.sin(ph + i * math.pi + 1.2) * amp
        _leg(cx, off, -100, a, main, sw)
    hp = {'howl': 'howl', 'sniff': 'sniff'}.get(pose, 'up')
    _wolf_head(cx, 82, -150 + breathe, main, belly, sw, t, seed, hp)
    cx.restore()

def _leg(cx, x, y, a, col, sw, back=False):
    c = _rgb(col) if not back else tuple(v * 0.85 for v in _rgb(col))
    cx.save(); cx.translate(x, y); cx.rotate(a)
    if back:
        # bud + əyilmiş baldır (diz arxaya)
        cx.move_to(-16, -10); cx.curve_to(-22, 25, 10, 45, 14, 40); cx.line_to(-2, 70); cx.line_to(2, 96)
        cx.line_to(-9, 96); cx.line_to(-12, 70); cx.curve_to(-20, 55, -28, 30, -16, -10); cx.close_path()
    else:
        cx.move_to(-12, -5); cx.line_to(10, -5); cx.line_to(6, 92); cx.line_to(-4, 92); cx.close_path()
    _fill_stroke(cx, c, sw)
    cx.save(); cx.translate(-2 if back else 3, 97); cx.scale(1.6, 0.8); cx.arc(0, 0, 7, 0, 2 * math.pi); cx.restore()
    _fill_stroke(cx, c, sw * 0.8)
    cx.restore()

def _tail(cx, x, y, col, t, seed, sw, lying=False):
    w = math.sin(t * 3 + seed) * (6 if not lying else 3)
    cx.move_to(x, y); cx.curve_to(x - 40, y + 5 + w, x - 70, y + 40 + w, x - 80, y + 70 + w)
    cx.curve_to(x - 55, y + 55 + w, x - 30, y + 30, x + 5, y + 18); cx.close_path()
    _fill_stroke(cx, col, sw)

def _wolf_head(cx, x, y, main, belly, sw, t, seed, mode):
    cx.save(); cx.translate(x, y)
    cx.rotate({'up': -0.05, 'howl': -0.85, 'sniff': 0.55, 'rest': 0.05}[mode])
    # qulaqlar
    for ex in (-18, 4):
        cx.move_to(ex - 4, -28); cx.line_to(ex + 4, -62); cx.line_to(ex + 16, -26); cx.close_path(); _fill_stroke(cx, main, sw)
    # baş + burun
    cx.move_to(-30, -10); cx.curve_to(-32, -40, 20, -42, 30, -20); cx.line_to(70, -8); cx.curve_to(76, -2, 72, 8, 64, 10)
    cx.line_to(20, 18); cx.curve_to(-10, 24, -32, 14, -30, -10); cx.close_path(); _fill_stroke(cx, main, sw)
    cx.move_to(22, 12); cx.line_to(64, 9); cx.curve_to(50, 18, 30, 22, 14, 18); cx.close_path(); cx.set_source_rgb(*_rgb(belly)); cx.fill()
    cx.set_source_rgb(*OUT); cx.arc(70, -4, 6, 0, 2 * math.pi); cx.fill()
    if mode == 'rest' or _blink(t, seed + 0.5):
        cx.set_line_width(sw); cx.move_to(8, -18); cx.line_to(22, -18); cx.stroke()
    else:
        cx.set_source_rgb(0.95, 0.78, 0.25); cx.arc(15, -18, 6, 0, 2 * math.pi); cx.fill()
        cx.set_source_rgb(*OUT); cx.arc(17, -18, 3, 0, 2 * math.pi); cx.fill()
    if mode == 'howl':
        cx.set_source_rgb(*OUT); cx.move_to(60, 10); cx.line_to(30, 22); cx.line_to(56, 18); cx.close_path(); cx.fill()
    cx.restore()

# ------------------------------------------------------------------ BAŞQA HEYVANLAR
def deer(cx, x, y, s=1.0, t=0.0, face=1):
    cx.save(); cx.translate(x, y); cx.scale(s * face, s)
    col = (0.66, 0.47, 0.30); light = (0.9, 0.82, 0.7); sw = 2.6 / max(s, 0.3)
    for off in (-55, -35, 40, 60):
        cx.move_to(off - 8, -95); cx.line_to(off + 8, -95); cx.line_to(off + 4, -4); cx.line_to(off - 4, -4); cx.close_path(); _fill_stroke(cx, col, sw)
        cx.rectangle(off - 5, -8, 10, 8); cx.set_source_rgb(*OUT); cx.fill()
    cx.move_to(-80, -120); cx.curve_to(-90, -175, 70, -180, 85, -135); cx.curve_to(90, -95, -75, -80, -80, -120); _fill_stroke(cx, col, sw)
    cx.move_to(-60, -100); cx.curve_to(-20, -88, 40, -90, 70, -102); cx.curve_to(30, -112, -20, -110, -60, -100); cx.set_source_rgb(*light); cx.fill()
    cx.move_to(-86, -150); cx.curve_to(-100, -160, -102, -140, -88, -132); cx.set_source_rgb(*light); cx.fill()
    lift = 22 * min(1, max(0, (t - 0.5) / 0.6))
    cx.move_to(52, -165); cx.curve_to(60, -200 - lift, 70, -215 - lift, 84, -222 - lift); cx.line_to(100, -212 - lift); cx.curve_to(92, -190, 86, -160, 80, -135); cx.close_path(); _fill_stroke(cx, col, sw)
    cx.move_to(74, -240 - lift); cx.curve_to(100, -248 - lift, 128, -236 - lift, 126, -222 - lift); cx.curve_to(118, -212 - lift, 96, -210 - lift, 78, -214 - lift); cx.close_path(); _fill_stroke(cx, col, sw)
    for ex in (78, 92):
        cx.move_to(ex, -240 - lift); cx.line_to(ex - 16, -262 - lift); cx.line_to(ex + 6, -246 - lift); cx.close_path(); _fill_stroke(cx, col, sw * 0.8)
    cx.set_source_rgb(*OUT); cx.arc(104, -232 - lift, 3.5, 0, 2 * math.pi); cx.fill(); cx.arc(125, -224 - lift, 4, 0, 2 * math.pi); cx.fill()
    cx.set_line_width(5); cx.set_line_cap(cairo.LINE_CAP_ROUND); cx.set_source_rgb(0.42, 0.32, 0.22)
    for sx in (-8, 8):
        cx.move_to(86 + sx, -244 - lift); cx.line_to(80 + sx * 2.2, -280 - lift); cx.line_to(66 + sx * 3, -298 - lift); cx.stroke()
        cx.move_to(81 + sx * 2, -268 - lift); cx.line_to(96 + sx * 2, -288 - lift); cx.stroke()
    cx.restore()

def coat(cx, x, y, s=1.0):
    cx.save(); cx.translate(x, y); cx.scale(s, s)
    cx.move_to(-90, 0); cx.curve_to(-100, -120, -40, -170, 0, -160); cx.curve_to(50, -170, 100, -120, 90, 0); cx.close_path()
    _fill_stroke(cx, '#5b4a3a', 3)
    cx.restore()
