#!/usr/bin/env python3
"""Pulsuz YouTube araşdırma aləti (vidIQ əvəzi).
  kw <açar söz> [dil] [ölkə]      açar söz: avtomatik tamamlama + tələb/rəqabət
  outliers <açar söz> [n_kanal]   nişdə "partlayan" videolar (kanal medianından neçə dəfə çox)
  channel <@handle> [say]         kanal: abunəçi, median, kanal daxili outlier-lər
  trend <açar söz>                son ayın ən çox baxılan videoları
  score <video_id>                başlıq + örtük qiymətləndirməsi (Gemini)
"""
import sys, json, subprocess, statistics, urllib.request, urllib.parse, os, base64, string

def ytdlp_json(url, n=30):
    r = subprocess.run(['yt-dlp', '-J', '--flat-playlist', '--playlist-end', str(n), url],
                       capture_output=True, text=True, timeout=180)
    if r.returncode or not r.stdout.strip():
        raise RuntimeError(r.stderr.strip().splitlines()[-1] if r.stderr.strip() else 'yt-dlp xətası')
    return json.loads(r.stdout)

def suggest(q, hl='tr', gl='TR'):
    u = ('https://suggestqueries-clients6.youtube.com/complete/search?client=youtube&ds=yt&'
         + urllib.parse.urlencode({'hl': hl, 'gl': gl, 'q': q}))
    raw = urllib.request.urlopen(u, timeout=15).read().decode('utf-8', 'replace')
    j = json.loads(raw[raw.index('(') + 1: raw.rindex(')')])
    return [x[0] for x in j[1]]

def fmt(n):
    if n is None: return '?'
    return f'{n/1e6:.1f}M' if n >= 1e6 else f'{n/1e3:.0f}K' if n >= 1e3 else str(n)

def search(q, n=20, sp=None):
    url = 'https://www.youtube.com/results?' + urllib.parse.urlencode({'search_query': q, **({'sp': sp} if sp else {})})
    d = ytdlp_json(url, n)
    return [e for e in d.get('entries', []) if e.get('ie_key') == 'Youtube' or 'watch' in (e.get('url') or '')]

def cmd_kw(q, hl='tr', gl='TR'):
    sugg = suggest(q, hl, gl)
    long_tail = []
    for ch in 'abcdefghijklmnoprstuvyz'[:12]:
        try: long_tail += [s for s in suggest(f'{q} {ch}', hl, gl) if s not in sugg and s not in long_tail][:2]
        except Exception: pass
    res = search(q, 20)
    month = search(q, 10, 'CAMSAggE')       # bu ay, baxışa görə
    views = [e['view_count'] for e in res if e.get('view_count')]
    mv = [e['view_count'] for e in month if e.get('view_count')]
    big = sum(v >= 100_000 for v in views)
    print(f'## Açar söz: {q}\n')
    print('Avtomatik tamamlama (YouTube-da insanların yazdığı, sıra = populyarlıq):')
    for s in sugg: print('  -', s)
    print('Uzun quyruq ideyalar:'); [print('  -', s) for s in long_tail[:20]]
    print(f'\nİlk 20 nəticə: median baxış {fmt(statistics.median(views) if views else None)}, 100K+ olan: {big}/20')
    print(f'Bu ay çıxan ən yaxşı 10: median {fmt(statistics.median(mv) if mv else None)}, ən yüksək {fmt(max(mv) if mv else None)}')
    chans = {}
    for e in res: chans[e.get('channel')] = chans.get(e.get('channel'), 0) + 1
    dom = max(chans.values()) if chans else 0
    print(f'Fərqli kanal sayı: {len(chans)} (bir kanal {dom} yer tutur)')
    print('\nBu ayın ən yaxşıları:')
    for e in month: print(f"  {fmt(e.get('view_count')):>6} | {e.get('channel')} | {e.get('title')} | {e['id']}")

def chan_stats(handle, n=30):
    h = handle if handle.startswith(('http', 'UC')) else '@' + handle.lstrip('@')
    url = h if h.startswith('http') else (f'https://www.youtube.com/channel/{h}/videos' if h.startswith('UC') else f'https://www.youtube.com/{h}/videos')
    d = ytdlp_json(url, n)
    es = [e for e in d.get('entries', []) if e.get('view_count')]
    med = statistics.median([e['view_count'] for e in es]) if es else 0
    return d, es, med

def cmd_channel(handle, n=30):
    d, es, med = chan_stats(handle, int(n))
    print(f"## {d.get('channel')} ({d.get('uploader_id')}) — abunəçi {fmt(d.get('channel_follower_count'))}")
    print(f'Son {len(es)} video: median {fmt(med)}, cəmi {fmt(sum(e["view_count"] for e in es))}, ortalama müddət {statistics.mean([e.get("duration") or 0 for e in es])/60:.1f} dəq')
    subs = d.get('channel_follower_count') or 0
    if subs: print(f'Baxış/abunəçi nisbəti (median): {med/subs:.2f}')
    print('\nKanal daxili outlier-lər (median-dan ≥2x):')
    for e in sorted(es, key=lambda e: -e['view_count']):
        r = e['view_count'] / med if med else 0
        if r >= 2: print(f"  {r:4.1f}x | {fmt(e['view_count'])} | {e['title']} | {e['id']}")
    print('\nZəif videolar (median-ın ≤0.3x):')
    for e in es:
        if med and e['view_count'] / med <= 0.3: print(f"  {e['view_count']/med:4.2f}x | {fmt(e['view_count'])} | {e['title']}")

def cmd_outliers(q, nch=8):
    res = search(q, 25)
    seen, out = [], []
    for e in res:
        cid = (e.get('channel_url') or '').rsplit('/', 1)[-1] or e.get('channel_id')
        if cid and cid not in seen: seen.append(cid)
    for cid in seen[:int(nch)]:
        try: d, es, med = chan_stats(cid, 30)
        except Exception as ex: print('  (keçildi)', cid, ex); continue
        for e in es:
            if med and e['view_count'] / med >= 3:
                out.append((e['view_count'] / med, e, d.get('channel'), d.get('channel_follower_count')))
    stop = {'the','and','for','with','how','why','what','from','that','this','you','ilə','və','bir','nə'}
    words = [w for w in q.lower().split() if len(w) >= 3 and w not in stop]
    rel = lambda t: any(w in t.lower() for w in words)
    out.sort(key=lambda x: -x[0])
    print(f'## "{q}" nişində outlier videolar (kanalın öz medianından ≥3x)\n')
    print('Mövzuya uyğun olanlar:')
    for r, e, ch, subs in [x for x in out if rel(x[1]['title'])][:20]:
        print(f"  {r:5.1f}x | {fmt(e['view_count'])} | {ch} ({fmt(subs)} abunəçi) | {e['title']} | {e['id']}")
    print('\nEyni kanallarda başqa mövzular:')
    for r, e, ch, subs in [x for x in out if not rel(x[1]['title'])][:10]:
        print(f"  {r:5.1f}x | {fmt(e['view_count'])} | {ch} | {e['title']} | {e['id']}")

def cmd_trend(q):
    for label, sp in [('Bu həftə', 'CAMSAggD'), ('Bu ay', 'CAMSAggE')]:
        print(f'## {label} — "{q}" (baxışa görə)')
        for e in search(q, 10, sp): print(f"  {fmt(e.get('view_count')):>6} | {e.get('channel')} | {e.get('title')} | {e['id']}")

def cmd_score(vid):
    key = os.environ.get('GEMINI_API_KEY')
    o = json.load(urllib.request.urlopen('https://www.youtube.com/oembed?format=json&url=' + urllib.parse.quote(f'https://www.youtube.com/watch?v={vid}'), timeout=20))
    title = o.get('title', '')
    img = urllib.request.urlopen(f'https://i.ytimg.com/vi/{vid}/hqdefault.jpg', timeout=20).read()
    prompt = (f'YouTube başlığı: "{title}". Şəkil isə örtükdür. Azərbaycan dilində qiymətləndir: '
              '1) Başlıq 1-10 (maraq/sual, aydınlıq, uzunluq, clickbait riski) 2) Örtük 1-10 (kiçik ekranda oxunaqlılıq, üz/emosiya, kontrast, yazı sayı, başlıqla uyğunluq) '
              '3) 3 konkret təkmilləşdirmə 4) 3 alternativ başlıq. Qısa yaz.')
    body = {'contents': [{'parts': [{'inline_data': {'mime_type': 'image/jpeg', 'data': base64.b64encode(img).decode()}}, {'text': prompt}]}]}
    for m in ['gemini-flash-latest', 'gemini-3.5-flash', 'gemini-3.8-flash']:
        req = urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent',
                                     data=json.dumps(body).encode(), headers={'x-goog-api-key': key, 'Content-Type': 'application/json'})
        try:
            r = json.load(urllib.request.urlopen(req, timeout=180)); print(r['candidates'][0]['content']['parts'][0]['text']); return
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 503): print(e.code, e.read().decode()[:300]); return
    print('Gemini hazırda məşğuldur, sonra yenidən cəhd et.')

# ---------------- Təxmini qazanc (vidIQ "earnings" əvəzi) ----------------
# Creator RPM ($ / 1000 baxış, uzun video). Mənbə: Dynamoi 2026 (ölkə), AIR/vidIQ 2026 (niş nisbəti).
COUNTRY_RPM = {'US': 6.33, 'TR': 0.35, 'AZ': 0.30, 'RU': 0.0, 'GLOBAL_EN': 3.0, 'GLOBAL': 1.12}  # TR/AZ: Dynamoi creator RPM (0.17/0.16) aşağı sərhəd, CPM mənbələrinə görə yuxarı
NICHE_X = {'finance': 2.0, 'business': 1.7, 'tech': 1.2, 'education': 1.2, 'history': 1.2, 'documentary': 1.2,
           'entertainment': 1.0, 'story': 1.0, 'gaming': 0.85, 'music': 0.5, 'kids': 0.15}

def guess_country(titles):
    t = ' '.join(titles)
    if 'ə' in t or 'Ə' in t: return 'AZ'
    if any(c in t for c in 'ışğİŞĞ'): return 'TR'
    if any('Ѐ' <= c <= 'ӿ' for c in t): return 'RU'
    return 'GLOBAL_EN'

def cmd_earn(handle, niche='entertainment', country=None, n=12):
    import datetime
    d, es, med = chan_stats(handle, 50)
    subs = d.get('channel_follower_count') or 0
    h = '@' + handle.lstrip('@') if not handle.startswith(('http', 'UC')) else handle
    url = h if h.startswith('http') else f'https://www.youtube.com/{h}/videos'
    import time
    out = ''
    for attempt in range(2):   # YouTube bəzən "bot" yoxlaması edir — bir dəfə gözləyib təkrarla
        r = subprocess.run(['yt-dlp', '--playlist-end', str(n), '--print', '%(upload_date)s\t%(view_count)s\t%(duration)s\t%(title)s', url],
                           capture_output=True, text=True, timeout=400)
        out = r.stdout
        if out.strip(): break
        time.sleep(30)
    recent = []
    for line in out.splitlines():
        p = line.split('\t')
        if len(p) == 4 and p[0].isdigit() and p[1].isdigit():
            recent.append((datetime.datetime.strptime(p[0], '%Y%m%d'), int(p[1]), float(p[2] or 0), p[3]))
    cc = country or guess_country([x[3] for x in recent] or [e['title'] for e in es])
    base = COUNTRY_RPM.get(cc, 1.12) * NICHE_X.get(niche, 1.0)
    lo, hi = base * 0.5, base * 1.6
    now = datetime.datetime.now()
    last30 = [x for x in recent if (now - x[0]).days <= 30]
    # aylıq baxış: son 30 gündə çıxan videolar + köhnə videoların quyruğu (təxminən 15%)
    month_views = sum(x[1] for x in last30) + 0.15 * sum(e['view_count'] for e in es)
    hours = sum(e['view_count'] * (e.get('duration') or 0) * 0.35 for e in es) / 3600  # ~35% izləmə
    print(f"## {d.get('channel')} — təxmini qazanc\n")
    print(f'Auditoriya: {cc} | Niş: {niche} | RPM (1000 baxışa yaradıcıya düşən): ${lo:.2f}–${hi:.2f}')
    print(f'Abunəçi: {fmt(subs)} | son {len(es)} video median {fmt(med)}')
    print(f'Bir orta video: ${med/1000*lo:,.0f}–${med/1000*hi:,.0f}')
    print(f'Son 30 gündə {len(last30)} video çıxıb; təxmini aylıq baxış ≈ {fmt(int(month_views))}')
    print(f'Təxmini aylıq qazanc (reklam): ${month_views/1000*lo:,.0f}–${month_views/1000*hi:,.0f}')
    print('\nYPP şərtləri (reklam üçün):')
    print(f"  Abunəçi ≥1000: {'✅' if subs >= 1000 else '❌'} ({fmt(subs)})")
    print(f"  İzləmə saatı ≥4000 (son 50 video üzrə təxmin): {'✅' if hours >= 4000 else '❌'} (≈{hours:,.0f} saat)")
    if cc == 'RU': print('  ⚠️ Rusiyada YPP-yə yeni qəbul dayandırılıb.')
    print('\nQeyd: rəqəmlər təxminidir (±50%). Sponsor, üzvlük, məhsul satışı daxil deyil. Shorts sayılmır.')

if __name__ == '__main__':
    c, *a = sys.argv[1:]
    {'kw': cmd_kw, 'outliers': cmd_outliers, 'channel': cmd_channel, 'trend': cmd_trend, 'score': cmd_score, 'earn': cmd_earn}[c](*a)
