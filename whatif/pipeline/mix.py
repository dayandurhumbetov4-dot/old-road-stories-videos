#!/usr/bin/env python3
"""Səs miksi: diktor 200%, musiqi (diktor danışanda azalır, amma eşidilir), səhnəyə uyğun fon səsləri."""
import json, subprocess, numpy as np, sys
sys.path.insert(0, '/tmp/wolf'); import shots as S
SR = 44100
M, X = '/tmp/wolf/music/', '/tmp/wolf/sfx/'

def movavg(x, k):
    c = np.cumsum(np.concatenate([[0.0], x.astype(np.float64)]))
    k = max(1, int(k)); h = k // 2
    idx = np.arange(len(x)); lo = np.clip(idx - h, 0, len(x)); hi = np.clip(idx - h + k, 0, len(x))
    return ((c[hi] - c[lo]) / np.maximum(hi - lo, 1)).astype(np.float32)

def load(f, ss=0.0):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(ss), '-i', f, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()

def place(buf, clip, start, gain=1.0, fade=1.0, length=None, loop=False):
    s = int(start * SR)
    if s >= len(buf): return
    n = len(buf) - s if length is None else min(int(length * SR), len(buf) - s)
    if loop and len(clip) < n: clip = np.tile(clip, int(np.ceil(n / len(clip))))
    c = clip[:n].copy() * gain
    f = int(fade * SR)
    if f and len(c) > 2 * f:
        c[:f] *= np.linspace(0, 1, f); c[-f:] *= np.linspace(1, 0, f)
    buf[s:s + len(c)] += c

def main():
    tl = json.load(open('/tmp/wolf/timeline.json')); parts = json.load(open('/tmp/wolf/parts.json'))
    total = tl[-1]['end'] + 0.5
    N = int(total * SR)
    vo = np.zeros(N, np.float32); mus = np.zeros(N, np.float32); amb = np.zeros(N, np.float32)
    for k, start, d in parts:
        v = load(f'/tmp/wolf/vo/{k}.wav')
        v = v[:len(v) - int(0.3 * SR)].copy()   # TTS faylının sonundakı xışıltını kəs
        f = int(0.06 * SR); v[-f:] *= np.linspace(1, 0, f)
        place(vo, v, start + 0.25, 1.0, fade=0)
    # diktor 200% + yumşaq məhdudlaşdırıcı
    vo = vo * 2.0
    vo = np.tanh(vo * 1.1) / np.tanh(1.1)
    # musiqi: hər hissəyə öz trek (əhvala görə)
    tracks = {'p1': ('Echoes of Time v2', 0), 'p2': ('Midnight Tale', 0), 'p3': ('Heartwarming', 0), 'p4': ('Dreams Become Real', 0),
              'p5': ('Ossuary 6 - Air', 0), 'p6': ('Unseen Horrors', 0), 'p7': ('Despair and Triumph', 0), 'p8': ('Sad Trio', 0), 'p4b': ('Lightless Dawn', 0), 'p6b': ('Long Note Four', 0)}
    for k, start, d in parts:
        name, ss = tracks[k]
        tr = load(M + name + '.mp3', ss)
        tr = tr / (np.sqrt(np.mean(tr[:SR * 60] ** 2)) + 1e-9) * 0.1   # hər trek eyni orta səviyyəyə (-20 dBFS)
        place(mus, tr, max(0, start - 0.6), 1.0, fade=3.0, length=d + 2.4, loop=True)
    # diktor danışanda musiqini endir (ducking), amma tam batırma
    env = movavg(np.abs(vo), 0.3 * SR)
    duck = np.where(env > 0.02, 0.5, 0.72).astype(np.float32)
    duck = movavg(duck, 1.2 * SR)
    mus = mus * 0.9 * duck
    # fon səsləri
    BGAMB = {'forest_moon': ('forest_night', .35), 'clearing_moon': ('forest_night', .35), 'fallen_tree': ('forest_night', .35), 'den_entrance': ('forest_night', .3),
             'howl_night': ('forest_night', .25), 'storm': ('rain', .5), 'deep_pines': ('rain', .18), 'snow_ridge': ('wind2', .4), 'mountain_path': ('wind2', .35),
             'spring_forest': ('birds_day', .35), 'berries': ('birds_day', .3), 'hut_pasture': ('birds_day', .3), 'sierra': ('wind1', .3), 'village': ('village', .3),
             'galicia': ('rain', .12), 'window_night': ('wind1', .2), 'room_night': ('village', .08)}
    cache = {}
    for sh in tl:
        shot = S.P[sh['part']][sh['i']]
        bg = shot.get('bg')
        if bg in BGAMB:
            nm, g = BGAMB[bg]
            if nm not in cache: cache[nm] = load(X + nm + '.mp3')
            off = (sh['start'] * 7.3) % max(1.0, len(cache[nm]) / SR - 1)
            clip = cache[nm][int(off * SR):]
            place(amb, clip, sh['start'], g, fade=0.4, length=sh['dur'], loop=True)
        c = shot.get('card')
        if c == 'newspaper': place(amb, load(X + 'paper.mp3'), sh['start'] + 0.2, 0.6, fade=0.05)
        if c == 'film': place(amb, load(X + 'projector.mp3'), sh['start'], 0.25, fade=0.5, length=sh['dur'])
        ev = (sh['part'], sh['i'])
        if ev in {('p1', 6), ('p4', 8)}: place(amb, load(X + 'howl_pack.mp3'), sh['start'] + 0.5, 0.45, fade=1.0, length=min(sh['dur'], 12))
        if ev in {('p6', 4), ('p8', 5)}: place(amb, load(X + 'howl2.mp3'), sh['start'] + 0.3, 0.5, fade=0.5)
        if ev in {('p6', 0), ('p6', 3)}: place(amb, load(X + 'steps_snow.mp3'), sh['start'], 0.35, fade=0.3, length=sh['dur'], loop=True)
    # fon səsi diktorun altında qalsın
    amb = amb * np.where(env > 0.02, 0.75, 1.0).astype(np.float32)
    bed = mus + amb
    win = int(0.4 * SR)
    def env_of(x):
        e = np.sqrt(movavg(x.astype(np.float64) ** 2, win)) + 1e-7
        return e
    ev, eb = env_of(vo), env_of(bed)
    speaking = movavg((ev > 0.03).astype(np.float32), 3.0 * SR) > 0   # cümlə arasındakı qısa fasilələr də danışıq sayılır
    ref = np.maximum(movavg(ev, 1.5 * SR), 0.03)                   # diktorun yaxın 1.5 s orta səviyyəsi
    limit = ref * 10 ** (-15 / 20)                    # fon diktordan ən azı 15 dB aşağı
    g = np.ones_like(eb)
    m = speaking & (eb > limit)
    g[m] = limit[m] / eb[m]
    gap_lim = 0.08                                    # danışıq olmayan anlarda da fon çox yüksəlməsin
    m2 = (~speaking) & (eb > gap_lim)
    g[m2] = gap_lim / eb[m2]
    g = movavg(g, 0.3 * SR)
    bed = (bed * g).astype(np.float32)
    # yoxlama hesabatı
    eb2 = env_of(bed); sp2 = ev > 0.03; diff = 20 * np.log10(eb2[sp2] / ev[sp2])
    print('QA: danışıq zamanı fon/diktor fərqi: median %.1f dB, ən pis %.1f dB' % (np.median(diff), np.percentile(diff, 99.9)))
    bad = []
    for t in range(int(len(vo) / SR)):
        a = vo[t * SR:(t + 1) * SR]; b = bed[t * SR:(t + 1) * SR]
        rv = np.sqrt(np.mean(a ** 2)); rb = np.sqrt(np.mean(b ** 2)) + 1e-9
        if rv > 0.05 and 20 * np.log10(rb / rv) > -10: bad.append((t, round(float(20 * np.log10(rb / rv)), 1)))
    print('QA: fonun diktordan 10 dB-dən az aşağı olduğu saniyələr:', len(bad), bad[:10])
    mix = vo + bed
    peak = np.max(np.abs(mix))
    if peak > 0.98: mix = mix / peak * 0.98
    st = np.repeat(mix[:, None], 2, axis=1).astype(np.float32)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'aac', '-b:a', '160k', '/tmp/wolf/mix.m4a'], input=st.tobytes(), check=True)
    print('mix', round(total, 1), 's')

if __name__ == '__main__':
    main()
