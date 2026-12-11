import json, textwrap
D = json.load(open('/tmp/bear/words.json')); W = D['words']
def ts(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f'{h:02d}:{m:02d}:{int(s):02d},{int(round((s - int(s)) * 1000)) % 1000:03d}'
cues = []; cur = []
def flush():
    global cur
    if cur: cues.append(cur); cur = []
for i, w in enumerate(W):
    if cur:
        prev = cur[-1]; txt = ' '.join(x['w'] for x in cur + [w])
        if (w['sp'] != prev['sp'] or w['part'] != prev['part'] or w['t0'] - prev['t1'] > .6 or len(txt) > 84
                or w['t1'] - cur[0]['t0'] > 5.5 or (prev['w'][-1] in '.?!' and len(' '.join(x['w'] for x in cur)) > 28)):
            flush()
    cur.append(w)
flush()
out = []; Q = []
for c in cues:
    a, b = c[0]['t0'], c[-1]['t1']; txt = ' '.join(x['w'] for x in c)
    lines = textwrap.wrap(txt, 44)
    if len(lines) > 2: lines = textwrap.wrap(txt, 46)
    Q.append([a, b, lines])
for i in range(len(Q)):
    nxt = Q[i + 1][0] if i + 1 < len(Q) else Q[i][1] + 2
    Q[i][1] = min(max(Q[i][1] + .15, Q[i][0] + .8), nxt - .04)
    if i + 1 < len(Q) and Q[i][1] > Q[i + 1][0]: Q[i][1] = Q[i + 1][0] - .04
for n, (a, b, L) in enumerate(Q, 1): out.append(f'{n}\n{ts(a)} --> {ts(b)}\n' + '\n'.join(L) + '\n')
open('/tmp/bear/bears.srt', 'w').write('\n'.join(out))
bad = [(n, a, b) for n, (a, b, L) in enumerate(Q, 1) if b <= a or b - a < .6]
ov = [n for n in range(1, len(Q)) if Q[n - 1][1] > Q[n][0]]
long = [(n, L) for n, (a, b, L) in enumerate(Q, 1) if len(L) > 2 or max(map(len, L)) > 46]
print('cues', len(Q), 'too short/neg', bad[:5], len(bad), 'overlaps', len(ov), 'long', long[:3], len(long))
print('max line', max(len(l) for _, _, L in Q for l in L))
