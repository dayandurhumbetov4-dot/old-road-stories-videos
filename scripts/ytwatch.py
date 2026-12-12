#!/usr/bin/env python3
"""Gemini ilə YouTube videosunu "izləyir" və texniki təhlil yazır.
usage: python scripts/ytwatch.py requests/ytwatch/<name>.json   ->  analysis/<name>.md
json: {"url": "...", "prompt": "..."}"""
import json, os, sys, time, urllib.request, urllib.error
K = os.environ['GEMINI_API_KEY']; B = 'https://generativelanguage.googleapis.com/v1beta'
def req(url, body=None):
    r = urllib.request.Request(url + ('&' if '?' in url else '?') + 'key=' + K,
        data=json.dumps(body).encode() if body else None, headers={'Content-Type': 'application/json'})
    return json.loads(urllib.request.urlopen(r, timeout=600).read())
def models():
    ms = [m['name'].split('/')[-1] for m in req(B + '/models?pageSize=200')['models'] if 'generateContent' in m.get('supportedGenerationMethods', [])]
    print('models:', ms, flush=True)
    out = []
    for pref in ('gemini-2.5-pro', 'gemini-3-pro', 'gemini-3-flash', 'gemini-2.5-flash', 'gemini-flash-latest'):
        out += [m for m in ms if m.startswith(pref) and not any(x in m for x in ('lite', 'image', 'tts', 'live', 'audio')) and m not in out]
    return out
spec = json.load(open(sys.argv[1])); name = os.path.splitext(os.path.basename(sys.argv[1]))[0]
os.makedirs('analysis', exist_ok=True); log = []
for m in models():
    body = {'contents': [{'parts': [{'file_data': {'file_uri': spec['url'], 'mime_type': 'video/*'}}, {'text': spec['prompt']}]}],
            'generationConfig': {'temperature': 0.3, 'maxOutputTokens': 16000}}
    for attempt in range(2):
        try:
            r = req(f'{B}/models/{m}:generateContent', body)
            txt = ''.join(p.get('text', '') for p in r['candidates'][0]['content']['parts'])
            open(f'analysis/{name}.md', 'w').write(f'<!-- model: {m} -->\n' + txt); print('OK', m); sys.exit(0)
        except urllib.error.HTTPError as e:
            msg = e.read().decode()[:400]; log.append(f'{m}: {e.code} {msg}'); print(log[-1], flush=True)
            if e.code in (429, 503): time.sleep(20); continue
            break
        except Exception as e:
            log.append(f'{m}: {e}'); print(log[-1], flush=True); break
open(f'analysis/{name}.md', 'w').write('FAILED\n' + '\n'.join(log)); sys.exit(0)
