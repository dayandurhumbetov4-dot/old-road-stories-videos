"""Word timeline for the script. Estimated now (no voice yet); later replaced by real alignment (words.json)."""
import re, json, os, sys
sys.path.insert(0, '/tmp/bear'); import script as S
RATE = {'Narrator': 2.25, 'Maya': 2.6, 'Walt': 2.2, 'Kid': 1.6}
PART_GAP = 0.9; LEAD = 0.6

def tokens(text):
    return re.findall(r"\{b:[\d.]+\}|[^\s]+", text)

def build(real=None):
    """returns list of words: dict(part, i, w, speaker, t0, t1) and part spans"""
    words = []; parts = {}; t = LEAD
    for p in S.ORDER:
        p0 = t; prev = None
        for sp, text in S.PARTS[p]:
            if prev and prev != sp: t += 0.45
            elif prev: t += 0.3
            prev = sp
            for tok in tokens(text):
                m = re.match(r"\{b:([\d.]+)\}", tok)
                if m: t += float(m.group(1)); continue
                d = (0.25 + 0.07 * len(re.sub(r'\W', '', tok))) / RATE[sp] * 1.62
                words.append(dict(part=p, w=tok, sp=sp, t0=round(t, 3), t1=round(t + d * .9, 3)))
                t += d
                if re.search(r'[.!?]["\']?$', tok): t += 0.32
                elif re.search(r'[,;:]$', tok): t += 0.12
                elif tok.endswith('...'): t += 0.4
        parts[p] = (round(p0, 3), round(t, 3)); t += PART_GAP
    return words, parts, t

def norm(s): return re.sub(r"[^a-z0-9']", '', s.lower())

class Anchors:
    def __init__(self, words):
        self.words = words
    def find(self, part, phrase, after=0.0):
        ph = [norm(x) for x in phrase.split()]
        W = self.words
        for i, w in enumerate(W):
            if w['part'] != part or w['t0'] < after - 1e-6: continue
            if all(i + k < len(W) and norm(W[i + k]['w']) == ph[k] for k in range(len(ph))):
                return w['t0']
        raise KeyError(f'{part}: "{phrase}" after {after}')

if __name__ == '__main__':
    w, p, T = build()
    for k, v in p.items(): print(k, v, round(v[1] - v[0], 1))
    print('total', round(T, 1), 's =', int(T // 60), 'min', round(T % 60), 's')
