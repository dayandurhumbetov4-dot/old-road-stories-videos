#!/usr/bin/env python3
"""Bears mix: diktor 200%, musiqi + fon səsləri diktordan >=15 dB aşağı, dar zolaqlarda <150 Hz gurultu."""
import sys, json, subprocess, numpy as np, cv2
def minimum_filter1d(x, k): return cv2.erode(np.ascontiguousarray(x, np.float32).reshape(1, -1), np.ones((1, int(k)), np.uint8), borderType=cv2.BORDER_REPLICATE).ravel()
sys.path.insert(0, '/tmp/bear/eng')
import render as R, shots as SH
SR = 44100; M = '/tmp/bear/music/m_'; X = '/tmp/bear/sfx/'

def movavg(x, k):
    c = np.cumsum(np.concatenate([[0.0], x.astype(np.float64)])); k = max(1, int(k)); h = k // 2
    idx = np.arange(len(x)); lo = np.clip(idx - h, 0, len(x)); hi = np.clip(idx - h + k, 0, len(x))
    return ((c[hi] - c[lo]) / np.maximum(hi - lo, 1)).astype(np.float32)
def load(f, ss=0.0, af=None):
    cmd = ['ffmpeg', '-v', 'error', '-ss', str(ss), '-i', f, '-ac', '1', '-ar', str(SR)] + (['-af', af] if af else []) + ['-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).copy()
def place(buf, clip, start, gain=1.0, fade=1.0, length=None, loop=False):
    s = int(start * SR)
    if s >= len(buf): return
    n = len(buf) - s if length is None else min(int(length * SR), len(buf) - s)
    if loop and len(clip) < n: clip = np.tile(clip, int(np.ceil(n / len(clip))))
    c = clip[:n].copy() * gain; f = int(fade * SR)
    if f and len(c) > 2 * f: c[:f] *= np.linspace(0, 1, f); c[-f:] *= np.linspace(1, 0, f)
    buf[s:s + len(c)] += c
def lowpass(x, fc):
    X_ = np.fft.rfft(x); fr = np.fft.rfftfreq(len(x), 1 / SR); X_[fr > fc] = 0; return np.fft.irfft(X_, len(x)).astype(np.float32)

TRACKS = {'p1': 'Darkling', 'p2': 'Long_Note_Two', 'p3': 'Wholesome', 'p4': 'Lost_Frontier', 'p5': 'Investigations',
          'p6': 'Ghost_Story', 'p7': 'Ascending_the_Vale', 'p8': 'Stormfront', 'p9': 'Ever_Mindful'}
AMB = {'winter_night': ('wind', .5), 'den_inside': ('wind', .14), 'rokko': ('wind', .3), 'campsite': ('fire', .45), 'town': ('crowd', .3),
       'forest_day': ('birds', .35), 'old_forest': ('birds', .3), 'huckleberry': ('birds', .35), 'forest_edge': ('birds', .3), 'green_slope': ('birds', .3),
       'meadow_spring': ('birds', .4), 'spring_den': ('birds', .3), 'climb_tree': ('birds', .35), 'spruce_dig': ('birds', .25), 'cabin_ext': ('birds', .2)}

def main():
    T, spans, total, FR = R.build_timeline(); D = json.load(open('/tmp/bear/words.json')); parts = D['parts']
    N = int(total * SR)
    vo = np.zeros(N, np.float32); v = load('/tmp/bear/vo_full.wav'); vo[:min(N, len(v))] = v[:N]
    vo *= 0.1 / (np.sqrt(np.mean(vo[np.abs(vo) > 1e-4] ** 2)) + 1e-9)        # diktor -20 dBFS
    vo = vo * 2.0; vo = np.tanh(vo * 1.1) / np.tanh(1.1)                       # 200% + yumşaq limiter
    mus = np.zeros(N, np.float32); amb = np.zeros(N, np.float32); rum = np.zeros(N, np.float32)
    keys = list(parts)
    for j, k in enumerate(keys):
        a, b = parts[k]; end = parts[keys[j + 1]][0] if j + 1 < len(keys) else total
        tr = load(M + TRACKS[k] + '.mp3'); tr = tr / (np.sqrt(np.mean(tr[:SR * 60] ** 2)) + 1e-9) * 0.1
        place(mus, tr, max(0, a - 0.6), 1.0, fade=2.5, length=end - a + 2.6, loop=True)
    cache = {}
    for (a, b), s in zip(T, SH.SHOTS):
        nm = s.set[0] if isinstance(s.set, tuple) else s.set
        if nm in AMB:
            f, g = AMB[nm]
            if f not in cache: cache[f] = load(X + f + '.mp3')
            off = (a * 7.3) % max(1.0, len(cache[f]) / SR - 1)
            place(amb, cache[f][int(off * SR):], a, g * 0.12, fade=0.4, length=b - a, loop=True)
    # dar zolaqlar: <150 Hz gurultu
    noise = lowpass(np.cumsum(np.random.default_rng(3).standard_normal(SR * 20)).astype(np.float32), 120)
    noise -= movavg(noise, SR // 10); noise /= np.sqrt(np.mean(noise ** 2)) + 1e-9
    for a, b in spans:
        L = b - a + 0.6; n = int(L * SR); env = np.ones(n, np.float32); f = min(int(.25 * SR), n // 2)
        env[:f] = np.linspace(0, 1, f); env[-f:] = np.linspace(1, 0, f)
        t = np.arange(n) / SR; sig = (0.6 * noise[np.arange(n) % len(noise)] + 0.8 * np.sin(2 * np.pi * 48 * t)) * env
        place(rum, sig.astype(np.float32), a, 0.05, fade=0)
    win = int(0.4 * SR); env_of = lambda x: np.sqrt(movavg(x.astype(np.float64) ** 2, win)) + 1e-7
    ev = env_of(vo); env = movavg(np.abs(vo), 0.3 * SR)
    duck = movavg(np.where(env > 0.02, 0.55, 0.8).astype(np.float32), 1.2 * SR)
    bed = mus * 0.9 * duck + amb * np.where(env > 0.02, 0.8, 1.0)
    inspan = np.zeros(N, bool)
    for a, b in spans: inspan[int(a * SR):int((b + .3) * SR)] = True
    bed = (bed * np.where(inspan, 0.7, 1.0)).astype(np.float32)
    # gurultu: fonun <150 Hz zolağını +6 dB qaldırır (enerji x3)
    bedlow = lowpass(bed, 150); rlow = lowpass(rum, 150)
    for a, b in spans:
        i0, i1 = int(a * SR), int((b + .6) * SR)
        lb = np.sqrt(np.mean(bedlow[i0:i1] ** 2)) + 1e-6; lr = np.sqrt(np.mean(rlow[i0:i1] ** 2)) + 1e-9
        rum[i0:i1] *= lb * np.sqrt(10 ** 0.6 - 1) / lr
    rum *= inspan; base = bed.copy(); sc = np.ones(len(spans))
    speaking = movavg((ev > 0.02).astype(np.float32), 3.0 * SR) > 0
    ref = np.maximum(movavg(ev, 1.0 * SR), 0.03); limit = ref * 10 ** (-18 / 20)
    lref = np.maximum(movavg(ev, 6.0 * SR), 0.03); gl = lref * 10 ** (-14 / 20)
    for it in range(4):
        r2 = rum.copy()
        for j, (a, b) in enumerate(spans): r2[int(a * SR):int((b + .6) * SR)] *= sc[j]
        bed = base + r2; eb = env_of(bed)
        g = np.ones_like(eb); m = speaking & (eb > limit); g[m] = limit[m] / eb[m]
        m2 = (~speaking) & (eb > gl); g[m2] = gl[m2] / eb[m2]
        g = movavg(minimum_filter1d(g, int(.5 * SR)), 0.3 * SR)
        bl0 = lowpass(base * g, 150); bl1 = lowpass(r2 * g, 150); sw = []
        for j, (a, b) in enumerate(spans):
            i0, i1 = int(a * SR), int(b * SR); e0 = np.mean(bl0[i0:i1] ** 2) + 1e-12; e1 = np.mean(bl1[i0:i1] ** 2) + 1e-12
            sw.append(10 * np.log10(1 + e1 / e0)); sc[j] *= np.sqrt((10 ** 0.65 - 1) / (e1 / e0))
    bed = (bed * g).astype(np.float32)
    print('QA: dar zolaqlarda fonun <150 Hz artımı (dB):', [round(float(x), 1) for x in sw])
    # QA
    eb2 = env_of(bed); sp2 = ev > 0.03; diff = 20 * np.log10(eb2[sp2] / ev[sp2])
    print('QA: danışıq zamanı fon/diktor: median %.1f dB, 99.9%% ən pis %.1f dB' % (np.median(diff), np.percentile(diff, 99.9)))
    bad = []
    for t in range(int(N / SR)):
        a_ = vo[t * SR:(t + 1) * SR]; b_ = bed[t * SR:(t + 1) * SR]; rv = np.sqrt(np.mean(a_ ** 2)); rb = np.sqrt(np.mean(b_ ** 2)) + 1e-9
        if rv > 0.05 and 20 * np.log10(rb / rv) > -15: bad.append((t, round(float(20 * np.log10(rb / rv)), 1)))
    print('QA: fonun diktordan 15 dB-dən az aşağı olduğu saniyələr:', len(bad), bad[:10])
    mlev = 20 * np.log10(np.sqrt(np.mean((mus * 0.9 * duck * g)[sp2[:N]] ** 2)) + 1e-9)
    print('QA: musiqinin danışıq altında orta səviyyəsi %.1f dBFS (diktor %.1f dBFS)' % (mlev, 20 * np.log10(np.sqrt(np.mean(vo[sp2] ** 2)))))
    mix = vo + bed
    lowmix = lowpass(mix, 150); ups = []
    for a, b in spans:
        i0, i1 = int(a * SR), int(b * SR); p0 = max(0, i0 - int(2 * SR))
        if i1 - i0 < SR // 4: continue
        ups.append(20 * np.log10((np.sqrt(np.mean(lowmix[i0:i1] ** 2)) + 1e-9) / (np.sqrt(np.mean(lowmix[p0:i0] ** 2)) + 1e-9)))
    print('QA (məlumat): bütün miksin <150 Hz artımı: median %.1f dB, min %.1f, max %.1f (n=%d)' % (np.median(ups), min(ups), max(ups), len(ups)))
    pk = np.abs(mix).max(); mix = mix / pk * 0.98 if pk > 0.98 else mix
    st = np.repeat(mix[:, None], 2, axis=1).astype(np.float32)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'aac', '-b:a', '160k', '/tmp/bear/mix.m4a'], input=st.tobytes(), check=True)
    print('mix', round(total, 1), 's')
main()
