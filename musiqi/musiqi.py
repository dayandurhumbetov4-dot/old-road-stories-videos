#!/usr/bin/env python3
"""Götür-Qoy musiqi kitabxanası.

  python3 musiqi.py siyahi [ÜSLUB]                       hazır trekləri göstərir
  python3 musiqi.py numune KOD[,KOD...] CIXIS.mp4 [--ses SES.wav]
                                                         nömrələnmiş 20 saniyəlik nümunələr (təsdiq üçün)
  python3 musiqi.py elave VIDEO.mp4 KOD CIXIS.mp4 [--seviyye bir_dis_asagi] [--diktor 100]
                                                         təsdiq olunan treki videoya qoyur
Səviyyələr: bir_dis_yuxari -16, standart -19, bir_dis_asagi -22, iki_dis_asagi -25 (diktora nisbətən dB).
--diktor 200: videodakı səs hələ 200% deyilsə yaz. Hazır videoda diktor artıq 200%-dirsə 100 saxla.
Standart qayda: diktor 200%, musiqi bir_dis_asagi.
Yoxlama avtomatikdir: danışıq olan hər yarım saniyədə musiqi diktordan ən azı 14 dB aşağıda qalır.
Lazımdır: ffmpeg, numpy, scipy. Yalnız ffmpeg-in oxuduğu fayllarla işləyir, internet tələb etmir.
"""
import argparse, json, os, re, subprocess, sys, tempfile
import numpy as np
from scipy.signal import butter, sosfilt

HERE = os.path.dirname(os.path.abspath(__file__))
KAT = json.load(open(os.path.join(HERE, 'kataloq.json'), encoding='utf-8'))
SR = 48000
SEV = {'bir_dis_yuxari': -16, 'standart': -19, 'bir_dis_asagi': -22, 'iki_dis_asagi': -25}
MIN_FERQ = 14    # ümumi səs: musiqi diktordan ən azı bu qədər aşağı
ZOL_FERQ = 14    # nitqin aydınlıq zolağı (900-4000 Hz): melodiya sözləri örtməsin
rms = lambda x: float(np.sqrt(np.mean(x.astype(np.float64) ** 2) + 1e-12))
db = lambda a, b: 20 * np.log10(a / b)


def tap(kod):
    for t in KAT['trekler']:
        if t['kod'].lower() == kod.strip().lower():
            return t
    sys.exit(f'Bu kod kitabxanada yoxdur: {kod}')


def oxu(f):
    ch = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'a:0', '-show_entries', 'stream=channels', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.strip().strip(',')
    if not ch: sys.exit(f'Faylda səs yoxdur: {f}')
    r = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-map', '0:a:0', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True)
    if r.returncode or not r.stdout:
        sys.exit(f'Səs oxunmadı: {f}\n{r.stderr.decode()[-300:]}')
    return np.frombuffer(r.stdout, np.float32).reshape(-1, int(ch)).mean(1)   # səviyyə dəyişmədən mono


def danisiq(v):
    """Danışıq olan nümunələr (True/False)."""
    e = np.sqrt(np.convolve(v[::16] ** 2, np.ones(600) / 600, 'same'))
    a = e > np.percentile(e, 90) * .16
    a = np.convolve(a, np.ones(450), 'same') > 0
    a = np.repeat(a, 16)[:len(v)]
    return np.pad(a, (0, len(v) - len(a)))


def musiqi(kod, v, seviyye, bas=None):
    """Treki v (diktor) üçün hazırlayır: uzunluq, səviyyə, danışıq zamanı yumşalma, qoruyucu."""
    t = tap(kod); n = len(v); x = oxu(os.path.join(HERE, 'trek', t['fayl']))
    x = x[int((t.get('basla', 0) if bas is None else bas) * SR):]
    k = 3 * SR
    while len(x) < n:                                  # qısa trek: 3 saniyəlik keçidlə təkrar
        y = x.copy(); f = np.linspace(0, 1, k)
        x = np.concatenate([x[:-k], x[-k:] * (1 - f) + y[:k] * f, y[k:]])
    x = x[:n].astype(np.float32); act = danisiq(v)
    ve = rms(v[act]) if act.any() else rms(v)
    e = np.sqrt(np.convolve(x[::480] ** 2, np.ones(300) / 300, 'same') + 1e-9)
    x = x / np.interp(np.arange(n), np.arange(len(e)) * 480, np.maximum(e, e.max() * .25))
    x = x - .45 * sosfilt(butter(1, [900, 3200], 'bandpass', fs=SR, output='sos'), x)   # diktorun tezliyində yer aç
    x *= ve * 10 ** (SEV[seviyye] / 20) / rms(x)
    env = np.convolve(act[::480].astype(float), np.ones(60) / 60, 'same')
    x *= 1.55 - .55 * np.interp(np.arange(n), np.arange(len(env)) * 480, env)
    H = SR // 2; g = np.ones(n // H + 2)
    for i in range(n // H):
        q = slice(i * H, (i + 1) * H)
        if act[q].mean() > .4:
            g[i] = min(1, 10 ** ((db(ve, rms(x[q])) - MIN_FERQ) / 20))
    g = np.minimum(np.minimum(g, np.roll(g, 1)), np.roll(g, -1))
    x *= np.interp(np.arange(n), np.arange(len(g)) * H + H / 2, g)
    zol = lambda y: sosfilt(butter(4, [900, 4000], 'bandpass', fs=SR, output='sos'), y)   # aydınlıq zolağı
    vz, xz = rms(zol(v)[act]) if act.any() else ve, zol(x); g = np.ones(n // H + 2)
    for i in range(n // H):
        q = slice(i * H, (i + 1) * H)
        if act[q].mean() > .4:
            g[i] = min(1, 10 ** ((db(vz, rms(xz[q])) - ZOL_FERQ) / 20))
    g = np.minimum(np.minimum(g, np.roll(g, 1)), np.roll(g, -1))
    x *= np.interp(np.arange(n), np.arange(len(g)) * H + H / 2, g)
    a = min(int(.4 * SR), n // 4); b = min(int(1.5 * SR), n // 4)
    x[:a] *= np.linspace(0, 1, a); x[n - b:] *= np.linspace(1, 0, b)
    f = [db(ve, rms(x[i * H:(i + 1) * H])) for i in range(n // H) if act[i * H:(i + 1) * H].mean() > .4]
    return x.astype(np.float32), (min(f) if f else 99.), (float(np.median(f)) if f else 99.)


def yaz(y, cixis, gucu=0.):
    y = y.astype(np.float32); f = tempfile.mktemp('.f32'); y.tofile(f)
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', f, '-af',
                    f'volume={gucu}dB,aresample=192000,alimiter=limit=0.70:attack=5:release=80:level=false,aresample=48000,pan=stereo|c0=c0|c1=c0',
                    '-c:a', 'pcm_s16le', cixis], check=True); os.remove(f)


def elave(a):
    v = oxu(a.video); m, mn, md = musiqi(a.kod, v, a.seviyye)
    w = tempfile.mktemp('.wav'); yaz(v + m, w, 20 * np.log10(a.diktor / 100))
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', a.video, '-i', w, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
                    '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', a.cixis], check=True); os.remove(w)
    t = tap(a.kod)
    print(f"{a.cixis}: {t['kod']} {t['ad']}, səviyyə {a.seviyye}. Diktor musiqidən ən az {mn:.1f} dB, adətən {md:.1f} dB yuxarı.")
    print('Təsvirə yaz:', t['istinad'])


CARD = '''<meta charset="utf-8"><style>body{margin:0;width:1080px;height:1080px;background:radial-gradient(circle at 50%% 35%%,#1d3f66,#070f1b);color:#fff;font-family:Inter,"Inter Display",Arial,sans-serif;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
.k{font-size:250px;font-weight:900;color:#ffc528;line-height:1}.a{font-size:78px;font-weight:800;margin:26px 60px 0}.u{font-size:44px;color:#a9bbd0;margin-top:28px}.q{font-size:38px;color:#dfe8f2;margin:22px 90px 0;line-height:1.35}</style>
<div class=k>%s</div><div class=a>%s</div><div class=u>%s</div><div class=q>%s</div>'''


def numune(a):
    from playwright.sync_api import sync_playwright
    ses = a.ses or os.path.join(HERE, 'numune_ses.mp3'); v = oxu(ses)[:int(a.saniye * SR)]; d = tempfile.mkdtemp(); L = []
    with sync_playwright() as p:
        ch = next((c for c in ('/usr/bin/google-chrome', '/usr/bin/chromium') if os.path.exists(c)), None)
        b = p.chromium.launch(executable_path=ch); g = b.new_page(viewport={'width': 1080, 'height': 1080})
        for i, kod in enumerate(a.kod.split(',')):
            t = tap(kod); m, mn, md = musiqi(kod, v, a.seviyye); yaz(v + m, f'{d}/{i}.wav', a.guc)
            g.set_content(CARD % (t['kod'], t['ad'], KAT['uslublar'][t['uslub']]['ad'], t['qeyd'])); g.screenshot(path=f'{d}/{i}.png')
            subprocess.run(['ffmpeg', '-y', '-v', 'error', '-framerate', '30', '-i', f'{d}/{i}.png', '-i', f'{d}/{i}.wav', '-vf', 'format=yuv420p,loop=-1:1',
                            '-t', str(len(v) / SR), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-c:a', 'aac', '-b:a', '192k', f'{d}/{i}.mp4'], check=True)
            L.append(f"file '{d}/{i}.mp4'"); print(t['kod'], t['ad'], f'ən az {mn:.1f} dB, adətən {md:.1f} dB aşağı')
    open(f'{d}/l.txt', 'w').write('\n'.join(L))
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', f'{d}/l.txt', '-c', 'copy', '-movflags', '+faststart', a.cixis], check=True)


def siyahi(a):
    for k, u in KAT['uslublar'].items():
        if a.uslub and a.uslub.upper() != k: continue
        print(f"\n{k} · {u['ad']}: {u['ne_vaxt']}")
        for t in KAT['trekler']:
            if t['uslub'] == k: print(f"  {t['kod']}  {t['ad']}  ({t['uzunluq']}): {t['qeyd']}")


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); s = p.add_subparsers(required=True)
    q = s.add_parser('siyahi'); q.add_argument('uslub', nargs='?'); q.set_defaults(f=siyahi)
    q = s.add_parser('numune'); q.add_argument('kod'); q.add_argument('cixis'); q.add_argument('--ses'); q.add_argument('--guc', type=float, default=0.); q.add_argument('--saniye', type=float, default=20); q.add_argument('--seviyye', choices=SEV, default='bir_dis_asagi'); q.set_defaults(f=numune)
    q = s.add_parser('elave'); q.add_argument('video'); q.add_argument('kod'); q.add_argument('cixis'); q.add_argument('--seviyye', choices=SEV, default='bir_dis_asagi'); q.add_argument('--diktor', type=float, default=100); q.set_defaults(f=elave)
    a = p.parse_args(); a.f(a)
