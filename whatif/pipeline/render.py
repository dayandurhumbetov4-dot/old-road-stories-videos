#!/usr/bin/env python3
"""Kadrları çəkir və ffmpeg-ə ötürür.  python3 render.py timeline.json out.mp4 [--stills dir]"""
import sys, json, math, subprocess, random
import numpy as np, cv2, cairocffi as cairo
sys.path.insert(0, '/tmp/wolf')
from chars import human, wolf, deer, coat, OUT
import shots as S

WID, HEI, FPS = 1280, 720, 24
from collections import namedtuple
TE = namedtuple('TE', 'x_bearing y_bearing width height x_advance y_advance')
def ext(cx, s):
    return TE(*cx.text_extents(s))
BGCACHE = {}

def bg_img(k):
    if k not in BGCACHE:
        im = cv2.imread(f'/tmp/wolf/bg/{k}.jpg'); im = cv2.resize(im, (WID, HEI))
        BGCACHE[k] = im
    return BGCACHE[k]

def font(cx, size, bold=True):
    cx.select_font_face('DejaVu Sans', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    cx.set_font_size(size)

def text_c(cx, s, x, y, size, col=(1, 1, 1), bold=True, shadow=True):
    font(cx, size, bold)
    e = ext(cx, s)
    if shadow:
        cx.set_source_rgba(0, 0, 0, 0.55); cx.move_to(x - e.width / 2 - e.x_bearing + 3, y + 3); cx.show_text(s)
    cx.set_source_rgb(*col); cx.move_to(x - e.width / 2 - e.x_bearing, y); cx.show_text(s)
    return e.width

def text_l(cx, s, x, y, size, col=(1, 1, 1), bold=False):
    font(cx, size, bold); cx.set_source_rgb(*col); cx.move_to(x, y); cx.show_text(s)

def wrap(cx, s, size, maxw, bold=False):
    font(cx, size, bold); out, cur = [], ''
    for w in s.split():
        t = (cur + ' ' + w).strip()
        if ext(cx, t).x_advance > maxw and cur: out.append(cur); cur = w
        else: cur = t
    if cur: out.append(cur)
    return out

def ease(a):
    a = max(0.0, min(1.0, a)); return a * a * (3 - 2 * a)

CUR_DUR = 8.0
AMBER = (0.97, 0.73, 0.25); NAVY = (0.11, 0.14, 0.19); PAPER = (0.93, 0.9, 0.84); RED = (0.85, 0.25, 0.2)

def label(cx, s, a):
    font(cx, 24, True); e = ext(cx, s)
    x, y = 40 - (1 - ease(a * 3)) * 60, 640
    cx.set_source_rgba(0.08, 0.08, 0.1, 0.82); cx.rectangle(x - 14, y - 34, e.x_advance + 28, 48); cx.fill()
    cx.set_source_rgb(*AMBER); cx.rectangle(x - 14, y - 34, 6, 48); cx.fill()
    cx.set_source_rgb(1, 1, 1); cx.move_to(x + 2, y); cx.show_text(s)

def title(cx, s, a):
    al = ease(a * 2.5)
    lines = s.split('\n'); y0 = (330 if len(lines) > 1 else 150) - (len(lines) - 1) * 40
    cx.push_group()
    for i, ln in enumerate(lines):
        text_c(cx, ln, WID / 2, y0 + i * 84, 66, (1, 1, 1))
    cx.pop_group_to_source(); cx.paint_with_alpha(al)

def fx(cx, kind, t, frame):
    if kind == 'deepnight':
        cx.set_source_rgba(0.02, 0.03, 0.12, 0.62); cx.paint()
    if kind == 'night':
        cx.set_source_rgba(0.02, 0.04, 0.12, 0.18); cx.paint()
    if kind in ('rain',):
        rnd = random.Random(7); cx.set_source_rgba(0.8, 0.85, 0.95, 0.45); cx.set_line_width(2)
        for i in range(160):
            x = (rnd.random() * 1500 + frame * 6) % 1500 - 100; y = (rnd.random() * 820 + frame * 38) % 820 - 60
            cx.move_to(x, y); cx.line_to(x - 8, y + 34); cx.stroke()
        cx.set_source_rgba(0.05, 0.07, 0.1, 0.25); cx.paint()
    if kind == 'snow':
        rnd = random.Random(3); cx.set_source_rgba(1, 1, 1, 0.85)
        for i in range(140):
            r = 1.5 + rnd.random() * 3
            x = (rnd.random() * 1400 + math.sin(t * 1.3 + i) * 20 + frame * 0.8) % 1400 - 60
            y = (rnd.random() * 800 + frame * (1.2 + r * 0.5)) % 800 - 40
            cx.arc(x, y, r, 0, 2 * math.pi); cx.fill()
    if kind == 'howl_text':
        a = (t % 2.5) / 2.5
        for k in range(3):
            r = 40 + ((a + k / 3) % 1) * 260
            cx.set_source_rgba(0.9, 0.93, 1, 0.55 * (1 - ((a + k / 3) % 1))); cx.set_line_width(3)
            cx.arc(640, 330, r, math.pi * 1.1, math.pi * 1.9); cx.stroke()

def actor(cx, kind, p, t, dur):
    x = p.get('x', 640) + p.get('vx', 0) * t; y = p.get('y', 700); s = p.get('s', 1.0); face = p.get('face', 1); seed = p.get('seed', 0.0)
    if kind == 'human':
        s *= 1.45
        human(cx, x, y, s, p.get('look', 'adult'), p.get('pose', 'stand'), t, face, p.get('mood', 'calm'), seed)
    elif kind == 'wolf':
        s *= 1.2
        wolf(cx, x, y, s, p.get('fur', 'gray'), p.get('pose', 'stand'), t, face, seed)
    elif kind == 'deer':
        deer(cx, x, y, s * 1.6, t if p.get('lift') else 0, face)

# ------------------------------------------------------------------ İNFO KARTLARI
def card_bg(cx, col=NAVY):
    cx.set_source_rgb(*col); cx.paint()
    cx.set_source_rgba(1, 1, 1, 0.03)
    for i in range(0, WID, 40): cx.rectangle(i, 0, 20, HEI); cx.fill()

def heading(cx, s, y=120, col=AMBER, size=54):
    text_c(cx, s, WID / 2, y, size, col)

def bullets(cx, items, t, y0=250, dt=None, size=36, x=220, maxw=860):
    if dt is None: dt = max(1.2, min(6.0, (CUR_DUR - 2.0) / len(items)))
    y = y0
    for i, s in enumerate(items):
        a = ease((t - 0.6 - i * dt) * 2)
        if a <= 0: break
        cx.push_group()
        cx.set_source_rgb(*AMBER); cx.arc(x - 30, y - 12, 9, 0, 2 * math.pi); cx.fill()
        for j, ln in enumerate(wrap(cx, s, size, maxw)):
            text_l(cx, ln, x, y + j * (size + 10), size, (1, 1, 1));
        n = len(wrap(cx, s, size, maxw))
        cx.pop_group_to_source(); cx.paint_with_alpha(a)
        y += n * (size + 10) + 34

def stamp(cx, s, x, y, a, rot=-0.18):
    if a <= 0: return
    cx.save(); cx.translate(x, y); cx.rotate(rot); sc = 1 + (1 - ease(a * 3)) * 1.2; cx.scale(sc, sc)
    font(cx, 70, True); e = ext(cx, s)
    cx.set_source_rgba(*RED, min(1, a * 3)); cx.set_line_width(6)
    cx.rectangle(-e.width / 2 - 24, -e.height / 2 - 22, e.width + 48, e.height + 44); cx.stroke()
    cx.move_to(-e.width / 2 - e.x_bearing, e.height / 2); cx.show_text(s)
    cx.restore()

def card(cx, kind, t, dur):
    global CUR_DUR; CUR_DUR = dur
    if kind == 'skeptic':
        card_bg(cx); heading(cx, 'MOST "RAISED BY WOLVES" STORIES...')
        bullets(cx, ['...were legends retold for centuries', '...were misunderstandings', '...were children abandoned only days before they were found'], t)
    elif kind == 'adoption':
        card_bg(cx, (0.16, 0.13, 0.12)); heading(cx, 'BUT THIS DOES REALLY HAPPEN', col=AMBER)
        text_c(cx, 'Grieving mother animals have been seen caring for', WID / 2, 200, 30, (1, 1, 1), False)
        text_c(cx, 'the young of another species: dogs, cats, even wild animals.', WID / 2, 242, 30, (1, 1, 1), False)
        wolf(cx, 760, 570, 1.3, 'light', 'lie', t); human(cx, 430, 600, 1.4, 'toddler', 'crouch', t, mood='sleep')
        a = ease((t - 2.5) * 2)
        if a > 0:
            cx.push_group(); text_c(cx, 'OUR STORY\'S ONE ASSUMPTION', WID / 2, 660, 34, AMBER); cx.pop_group_to_source(); cx.paint_with_alpha(a)
    elif kind == 'alpha':
        card_bg(cx); heading(cx, 'THE "ALPHA WOLF"')
        wolf(cx, 640, 470, 1.25, 'dark', 'stand', t)
        stamp(cx, 'MYTH', 900, 300, t - 1.6)
        a = ease((t - 2.6) * 2)
        if a > 0:
            cx.push_group()
            text_c(cx, 'Based on unrelated wolves forced together in captivity.', WID / 2, 580, 28, (1, 1, 1), False)
            text_c(cx, 'Biologist David Mech later asked people to stop using the term.', WID / 2, 622, 28, (1, 1, 1), False)
            cx.pop_group_to_source(); cx.paint_with_alpha(a)
    elif kind == 'family':
        card_bg(cx, (0.13, 0.17, 0.14)); heading(cx, 'A WILD PACK IS A FAMILY')
        wolf(cx, 470, 330, 0.75, 'dark', 'stand', t); wolf(cx, 830, 330, 0.75, 'gray', 'stand', t, face=-1, seed=1)
        text_c(cx, 'MOTHER', 470, 370, 26, AMBER); text_c(cx, 'FATHER', 830, 370, 26, AMBER)
        cx.set_source_rgb(*AMBER); cx.set_line_width(4); cx.move_to(640, 300); cx.line_to(640, 420); cx.stroke()
        a = ease((t - 1.5) * 2)
        if a > 0:
            cx.push_group()
            for i, (fx_, fu) in enumerate([(330, 'light'), (560, 'brown'), (790, 'gray')]):
                wolf(cx, fx_, 610, 0.5, fu, 'stand', t, seed=i)
            human(cx, 1000, 615, 0.55, 'wildkid', 'allfours', t)
            text_c(cx, 'THEIR YOUNG FROM THE LAST FEW YEARS  (+ YOU)', WID / 2, 680, 26, (1, 1, 1))
            cx.pop_group_to_source(); cx.paint_with_alpha(a)
    elif kind == 'marcos_claim':
        card_bg(cx, (0.2, 0.15, 0.1)); heading(cx, "MARCOS'S OWN ACCOUNT")
        bullets(cx, ['A wolf pack accepted him', 'He played with the cubs', 'He shared food with the adult wolves'], t, y0=260)
        human(cx, 1080, 640, 0.8, 'teen', 'crouch', t, mood='happy', face=-1); wolf(cx, 1150, 470, 0.45, 'gray', 'stand', t, face=-1)
    elif kind == 'verify':
        card_bg(cx); heading(cx, 'CAN IT BE VERIFIED?')
        bullets(cx, ['Some researchers think the wolves tolerated him rather than adopted him', 'His story can never be fully confirmed', 'Anthropologist Gabriel Janer Manila studied him and wrote his doctoral thesis about him'], t, y0=250, size=32)
    elif kind == 'film':
        card_bg(cx, (0.08, 0.08, 0.09))
        cx.set_source_rgb(0.25, 0.25, 0.27)
        for y in (150, 520):
            cx.rectangle(0, y, WID, 60); cx.fill()
        cx.set_source_rgb(0.08, 0.08, 0.09)
        for i in range(0, WID, 50):
            off = (t * 120) % 50
            for y in (165, 535): cx.rectangle(i + 15 - off, y, 22, 30); cx.fill()
        text_c(cx, 'HIS LIFE INSPIRED THE FILM', WID / 2, 320, 40, (1, 1, 1))
        text_c(cx, 'ENTRELOBOS  (2010)', WID / 2, 400, 62, AMBER)
        text_c(cx, '"Among Wolves"', WID / 2, 460, 30, (0.85, 0.85, 0.85), False)
    elif kind == 'newspaper':
        cx.set_source_rgba(0, 0, 0, 0.25); cx.paint()
        cx.save(); cx.translate(640, 380); cx.rotate(-0.04 + 0.01 * math.sin(t)); sc = 0.9 + 0.08 * ease(t / 4); cx.scale(sc, sc)
        cx.set_source_rgb(*PAPER); cx.rectangle(-420, -300, 840, 600); cx.fill()
        cx.set_source_rgb(0.15, 0.15, 0.15); cx.set_line_width(3); cx.move_to(-390, -200); cx.line_to(390, -200); cx.stroke()
        font(cx, 44, True); cx.select_font_face('DejaVu Serif', cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD); cx.set_font_size(44)
        e = ext(cx, 'THE MOUNTAIN GAZETTE'); cx.move_to(-e.width / 2, -225); cx.show_text('THE MOUNTAIN GAZETTE')
        cx.set_font_size(46);
        for i, ln in enumerate(['"THE WOLF CHILD', 'OF THE MOUNTAINS"']):
            e = ext(cx, ln); cx.move_to(-e.width / 2, -130 + i * 56); cx.show_text(ln)
        cx.set_source_rgb(0.75, 0.72, 0.66); cx.rectangle(-380, -40, 360, 300); cx.fill()
        human(cx, -200, 255, 1.15, 'wildkid', 'crouch', t, mood='scared')
        cx.set_source_rgb(0.55, 0.53, 0.5)
        for r in range(14): cx.rectangle(20, -30 + r * 20, 350 - (r % 4) * 30, 8); cx.fill()
        cx.restore()
    elif kind == 'critical':
        card_bg(cx); heading(cx, 'THE CRITICAL PERIOD HYPOTHESIS')
        text_c(cx, 'Eric Lenneberg, 1960s', WID / 2, 175, 28, (0.85, 0.85, 0.85), False)
        x0, x1, y = 140, 1140, 400
        sx = lambda age: x0 + (x1 - x0) * age / 20
        a = ease((t - 0.8) * 1.2)
        cx.set_source_rgba(*AMBER, 0.85); cx.rectangle(sx(0), y - 40, (sx(12) - sx(0)) * a, 80); cx.fill()
        cx.set_source_rgb(1, 1, 1); cx.set_line_width(4); cx.move_to(x0, y + 40); cx.line_to(x1, y + 40); cx.stroke()
        for age in range(0, 21, 2):
            cx.move_to(sx(age), y + 40); cx.line_to(sx(age), y + 52); cx.stroke(); text_c(cx, str(age), sx(age), y + 82, 22, (1, 1, 1), False, False)
        text_c(cx, 'AGE', x1 + 40, y + 82, 22, (0.8, 0.8, 0.8), True, False)
        if a > 0.6: text_c(cx, 'FIRST-LANGUAGE WINDOW (approx.)', sx(6), y + 10, 24, NAVY, True, False)
        marks = [(3, 'LOST', 1.8), (12, 'FOUND', 2.6)]
        for age, s, tt in marks:
            b = ease((t - tt) * 2)
            if b > 0:
                cx.push_group(); cx.set_source_rgb(*RED); cx.set_line_width(4); cx.move_to(sx(age), y - 110); cx.line_to(sx(age), y - 40); cx.stroke()
                text_c(cx, s, sx(age), y - 125, 30, RED); cx.pop_group_to_source(); cx.paint_with_alpha(b)
        b = ease((t - 3.6) * 2)
        if b > 0:
            cx.push_group(); text_c(cx, 'No language heard in the window  →  full grammar becomes very hard to learn', WID / 2, 600, 28, (1, 1, 1), False); cx.pop_group_to_source(); cx.paint_with_alpha(b)
    elif kind == 'three_lives':
        card_bg(cx, (0.14, 0.13, 0.12)); heading(cx, '"I HAVE LIVED THREE LIVES"', size=48)
        text_c(cx, '— Marcos Rodríguez Pantoja (paraphrased)', WID / 2, 170, 24, (0.8, 0.8, 0.8), False)
        panels = [('1', 'With his father', 'father'), ('2', 'In the mountains, with the animals', 'wolf'), ('3', 'With people', 'villager1')]
        for i, (n, s, who) in enumerate(panels):
            a = ease((t - 0.6 - i * 1.3) * 2)
            if a <= 0: continue
            x = 250 + i * 390
            cx.push_group()
            hi = (i == 1 and t > 4.5)
            cx.set_source_rgb(*(AMBER if hi else (0.25, 0.24, 0.22))); cx.rectangle(x - 170, 230, 340, 380); cx.fill()
            if who == 'wolf': wolf(cx, x, 500, 0.7, 'gray', 'stand', t)
            else: human(cx, x, 515, 0.7, who, 'stand', t)
            for j, ln in enumerate(wrap(cx, s, 26, 300, True)):
                text_c(cx, ln, x, 545 + j * 32, 26, NAVY if hi else (1, 1, 1), True, False)
            text_c(cx, n, x, 278, 40, NAVY if hi else AMBER, True, False)
            cx.pop_group_to_source(); cx.paint_with_alpha(a)
        if t > 4.5: text_c(cx, '"THE MOST BEAUTIFUL"', 640, 680, 34, AMBER)
    elif kind == 'marcos_end':
        card_bg(cx, (0.1, 0.11, 0.14)); heading(cx, 'MARCOS RODRÍGUEZ PANTOJA')
        bullets(cx, ['2018: said he was disappointed with human life', 'Wished he could go back to the mountains', 'By his own account, the wolves no longer accepted him', 'Died in August 2026, aged 80'], t, y0=240, size=33)
    elif kind == 'endcard':
        card_bg(cx, (0.06, 0.07, 0.09))
        text_c(cx, 'WOULD YOU GO BACK?', WID / 2, 200, 58, AMBER)
        text_c(cx, 'Tell us in the comments', WID / 2, 260, 30, (1, 1, 1), False)
        cx.set_source_rgb(0.2, 0.22, 0.27); cx.rectangle(390, 330, 500, 280); cx.fill()
        text_c(cx, 'NEXT:', 640, 390, 30, AMBER); text_c(cx, 'WHAT IF YOU WERE', 640, 450, 36, (1, 1, 1)); text_c(cx, 'RAISED BY BEARS?', 640, 500, 36, (1, 1, 1))
        human(cx, 1040, 700, 1.0, 'wildkid', 'crouch', t); wolf(cx, 240, 700, 0.8, 'gray', 'howl', t)
    elif kind == 'signals':
        items = [('FLATTENED EARS', 'fear'), ('RAISED TAIL', 'confidence'), ('A LICK ON THE FACE', 'everything is fine')]
        for i, (a1, b1) in enumerate(items):
            a = ease((t - 0.5 - i * 1.4) * 2)
            if a <= 0: continue
            x = 80 + i * 395
            cx.push_group()
            cx.set_source_rgba(0.08, 0.08, 0.1, 0.85); cx.rectangle(x, 40, 360, 96); cx.fill()
            cx.set_source_rgb(*AMBER); cx.rectangle(x, 40, 6, 96); cx.fill()
            text_l(cx, a1, x + 22, 80, 24, AMBER, True); text_l(cx, '= ' + b1, x + 22, 116, 26, (1, 1, 1))
            cx.pop_group_to_source(); cx.paint_with_alpha(a)

def words_overlay(cx, t):
    for i, w in enumerate(['BREAD', 'WATER', 'COLD', 'NO']):
        a = ease((t - 0.4 - i * 0.9) * 2)
        if a <= 0: continue
        cx.push_group(); text_c(cx, w, 300 + i * 230, 170 + (i % 2) * 60 - a * 10, 46, AMBER); cx.pop_group_to_source(); cx.paint_with_alpha(a)

# ------------------------------------------------------------------ ƏSAS DÖVRƏ
def frame_for(shot, t, dur, frame):
    if 'card' in shot:
        img = np.zeros((HEI, WID, 4), np.uint8)
        if shot['card'] == 'newspaper':
            img[:, :, :3] = bg_img('newspaper_desk'); img[:, :, 3] = 255
    else:
        b = bg_img(shot['bg']); z0, z1 = shot.get('z', (1.0, 1.06)); z = z0 + (z1 - z0) * (t / max(dur, 0.01))
        M = cv2.getRotationMatrix2D((WID / 2, HEI / 2), 0, z)
        b2 = cv2.warpAffine(b, M, (WID, HEI), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        img = cv2.cvtColor(b2, cv2.COLOR_BGR2BGRA)
    surf = cairo.ImageSurface.create_for_data(memoryview(img.reshape(-1)), cairo.FORMAT_ARGB32, WID, HEI)
    cx = cairo.Context(surf); cx.set_antialias(cairo.ANTIALIAS_BEST)
    if 'card' in shot:
        card(cx, shot['card'], t, dur)
    else:
        for kind, p in sorted(shot.get('actors', []), key=lambda a: a[1].get('y', 700)):
            actor(cx, kind, p, t, dur)
        if shot.get('fx'): fx(cx, shot['fx'], t, frame)
        if shot.get('card_over'): card(cx, shot['card_over'], t, dur)
        if shot.get('words'): words_overlay(cx, t)
        if shot.get('label'): label(cx, shot['label'], t)
        if shot.get('title'): title(cx, shot['title'], t)
    # kadr başında qısa qaralma keçidi
    if t < 0.25:
        cx.set_source_rgba(0, 0, 0, 0.6 * (1 - t / 0.25)); cx.paint()
    surf.flush()
    return img

def main():
    tl = json.load(open(sys.argv[1])); out = sys.argv[2]
    stills = sys.argv[4] if len(sys.argv) > 3 and sys.argv[3] == '--stills' else None
    if stills:
        import os; os.makedirs(stills, exist_ok=True)
        for i, sh in enumerate(tl):
            shot = S.P[sh['part']][sh['i']]
            for f in (0.3, 0.7):
                t = sh['dur'] * f
                cv2.imwrite(f'{stills}/{i:03d}_{sh["part"]}_{sh["i"]}_{int(f*10)}.jpg', frame_for(shot, t, sh['dur'], int(t * FPS))[:, :, :3])
        return
    p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{WID}x{HEI}', '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    total = 0
    for sh in tl:
        shot = S.P[sh['part']][sh['i']]
        n = int(round(sh['end'] * FPS)) - int(round(sh['start'] * FPS))
        for k in range(n):
            t = k / FPS
            p.stdin.write(frame_for(shot, t, sh['dur'], total + k).tobytes())
        total += n
    p.stdin.close(); p.wait()
    print('frames', total)

if __name__ == '__main__':
    main()
