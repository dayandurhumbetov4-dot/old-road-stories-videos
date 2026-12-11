import sys; sys.path.insert(0, '/tmp/bear')
import sys, json, re, subprocess, numpy as np
from pocketsphinx import Decoder
from align_prep import toks
EXTRA = {'bearlike': ['B EH R L AY K'], "bloodhound's": ['B L AH D HH AW N D Z'], 'hibernated': ['HH AY B ER N EY T IH D'],
 'hibernating': ['HH AY B ER N EY T IH NG'], 'hoodie': ['HH UH D IY'], 'huckleberries': ['HH AH K AH L B EH R IY Z'],
 'hungriest': ['HH AH NG G R IY AH S T'], 'hyperphagia': ['HH AY P ER F EY JH IY AH', 'HH AY P ER F EY JH AH'], 'jzef': ['Y UW Z EH F', 'JH OW Z EH F'],
 "maya's": ['M AY AH Z'], 'mitsutaka': ['M IY T S UW T AA K AA'], 'rokko': ['R OW K OW', 'R AA K OW'], 'uchikoshi': ['UW CH IY K OW SH IY'], "walt's": ['W AO L T S'],
 '2006': ['T UW TH AW Z AH N D S IH K S', 'T UW TH AW Z AH N D AH N D S IH K S'],
 '2011': ['T W EH N T IY IH L EH V AH N', 'T UW TH AW Z AH N D IH L EH V AH N', 'T UW TH AW Z AH N D AH N D IH L EH V AH N']}
def run(part, wav):
    T = toks(part)
    al = []  # (index into T, alignword)
    for i, (who, w, n) in enumerate(T):
        for piece in re.split(r'-', re.sub(r"[^A-Za-z0-9'\-]", '', w.lower().replace('’', "'")).replace('ó', 'o')):
            piece = piece.strip("'")
            if piece: al.append((i, piece))
    pcm = subprocess.run(['ffmpeg', '-v', 'error', '-i', wav, '-ac', '1', '-ar', '16000', '-af', 'dynaudnorm=f=150:g=15', '-f', 's16le', '-'], capture_output=True).stdout
    x = np.frombuffer(pcm, np.int16).astype(np.float32)
    x = np.concatenate([x, np.random.default_rng(0).normal(0, 20, 16000 * 2)]).clip(-32768, 32767).astype(np.int16); pcm = x.tobytes()
    dec = Decoder(samprate=16000, lm=None, beam=1e-120, wbeam=1e-100, pbeam=1e-120)
    for wd, prs in EXTRA.items():
        for k, pr in enumerate(prs): dec.add_word(wd if k == 0 else f'{wd}({k + 1})', pr, k == len(prs) - 1)
    words = []
    for i, p in al:
        words.append(p)
    dec.set_align_text(' '.join(words))
    dec.start_utt(); dec.process_raw(pcm, full_utt=True); dec.end_utt()
    if dec.seg() is None: print(part, "FAIL"); return None
    segs = [(s.word, s.start_frame / 100, (s.end_frame + 1) / 100) for s in dec.seg() if s.word not in ('<sil>', '<s>', '</s>', '[NOISE]')]
    segs = [(re.sub(r'\(\d+\)$', '', w), a, b) for w, a, b in segs]
    import difflib
    sm = difflib.SequenceMatcher(a=[p for _, p in al], b=[w for w, _, _ in segs], autojunk=False)
    tm = [None] * len(al)
    for blk in sm.get_matching_blocks():
        for j in range(blk.size): tm[blk.a + j] = segs[blk.b + j][1:]
    miss = [al[j][1] for j in range(len(al)) if tm[j] is None]
    if miss: print(part, 'unaligned:', miss)
    # interpolate missing
    for j in range(len(al)):
        if tm[j] is None:
            pa = next((tm[x][1] for x in range(j - 1, -1, -1) if tm[x]), 0.0)
            nb = next((tm[x][0] for x in range(j + 1, len(al)) if tm[x]), pa + .3)
            tm[j] = (pa, max(pa + .05, min(nb, pa + .4)))
    out = []
    for (i, p), (a, b) in zip(al, tm):
        if out and out[-1]['i'] == i: out[-1]['end'] = b
        else: out.append(dict(i=i, who=T[i][0], word=T[i][1], start=a, end=b))
    return out
if __name__ == '__main__':
    res = {}
    for p in sys.argv[1:]:
        r = run(p, f'/tmp/bear/vofix/{p}.wav'); res[p] = r
        if r: print(p, len(r), r[0], r[-1])
    json.dump(res, open('/tmp/bear/words_raw.json', 'w'))
