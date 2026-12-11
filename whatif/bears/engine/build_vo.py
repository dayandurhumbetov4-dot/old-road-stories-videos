import sys; sys.path.insert(0, '/tmp/bear')
import json, subprocess, numpy as np, os, soundfile as sf
import script as S
VO = '/tmp/bear/vofix'
R = json.load(open('/tmp/bear/words_raw.json'))
SR = 24000; LEAD = 0.6; GAP = 1.0
def load(p):
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f'{VO}/{p}.wav', '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True).stdout, np.float32).copy()
def lvl(x): return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
TARGET = -20.0
def ride(x, ws, cap=26.0, cut=12.0):
    """per-word gain so every voice and every stretch sits near one level (fixes the TTS fade and voice-to-voice jumps)."""
    L = np.array([lvl(x[int(w['start'] * SR):int(w['end'] * SR)]) if w['end'] - w['start'] > .05 else np.nan for w in ws])
    Ls = []
    for i in range(len(L)):
        idx = [j for j in range(max(0, i - 4), min(len(L), i + 5)) if ws[j]['who'] == ws[i]['who']]
        Ls.append(np.nanmedian(L[idx]))
    Ls = np.array(Ls)
    gdb = np.clip(TARGET - Ls, -cut, cap)
    tc = np.array([(w['start'] + w['end']) / 2 for w in ws])
    t = np.arange(len(x)) / SR
    g = np.interp(t, tc, gdb)
    k = int(.4 * SR); g = np.convolve(np.pad(g, k, mode='edge'), np.ones(k) / k, 'same')[k:-k]
    return x * 10 ** (g / 20), gdb
out = [np.zeros(int(LEAD * SR), np.float32)]; t = LEAD; words = []; parts = {}
for p in S.ORDER:
    x = load(p); ws = R[p]
    x, gdb = ride(x, ws, cap=26.0 if p == 'p3' else 12.0); print(p, 'gain %.1f..%.1f dB' % (gdb.min(), gdb.max()))
    pk = np.abs(x).max()
    if pk > .98: x = x * (.98 / pk)
    parts[p] = (round(t, 3), round(t + len(x) / SR, 3))
    for w in ws: words.append(dict(part=p, w=w['word'], sp=w['who'], t0=round(t + w['start'], 3), t1=round(t + w['end'], 3)))
    out += [x, np.zeros(int(GAP * SR), np.float32)]; t += len(x) / SR + GAP
y = np.concatenate(out)
sf.write('/tmp/bear/vo_full.wav', y, SR, subtype='FLOAT')
json.dump(dict(words=words, parts=parts, total=round(len(y) / SR + 1.5, 3)), open('/tmp/bear/words.json', 'w'))
print('total %.1f s' % (len(y) / SR), parts)
