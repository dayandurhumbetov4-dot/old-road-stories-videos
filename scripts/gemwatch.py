#!/usr/bin/env python3
"""Gemini watches a video FILE from the repo (Files API) and writes a QA report.
json: {"file": "whatif/x.mp4", "prompt": "..."} -> analysis/<name>.md"""
import json, os, sys, time, urllib.request, urllib.error
K = os.environ['GEMINI_API_KEY']; B = 'https://generativelanguage.googleapis.com'
spec = json.load(open(sys.argv[1])); name = os.path.splitext(os.path.basename(sys.argv[1]))[0]
data = open(spec['file'], 'rb').read()
r = urllib.request.Request(f'{B}/upload/v1beta/files?key={K}', data=json.dumps({'file': {'display_name': name}}).encode(),
    headers={'X-Goog-Upload-Protocol': 'resumable', 'X-Goog-Upload-Command': 'start', 'X-Goog-Upload-Header-Content-Length': str(len(data)),
             'X-Goog-Upload-Header-Content-Type': 'video/mp4', 'Content-Type': 'application/json'})
url = urllib.request.urlopen(r).headers['X-Goog-Upload-URL']
r = urllib.request.Request(url, data=data, headers={'X-Goog-Upload-Offset': '0', 'X-Goog-Upload-Command': 'upload, finalize'})
f = json.loads(urllib.request.urlopen(r, timeout=600).read())['file']
for _ in range(60):
    st = json.loads(urllib.request.urlopen(f"{B}/v1beta/{f['name']}?key={K}").read())
    if st.get('state') == 'ACTIVE': break
    time.sleep(5)
out = 'FAILED'
for m in ('gemini-3.8-flash', 'gemini-3.5-flash', 'gemini-flash-latest', 'gemini-3.8-flash', 'gemini-3.5-flash-lite'):
    time.sleep(3)
    try:
        body = {'contents': [{'parts': [{'file_data': {'file_uri': f['uri'], 'mime_type': 'video/mp4'}}, {'text': spec['prompt']}]}]}
        r = urllib.request.Request(f'{B}/v1beta/models/{m}:generateContent?key={K}', data=json.dumps(body).encode(), headers={'Content-Type': 'application/json'})
        res = json.loads(urllib.request.urlopen(r, timeout=600).read())
        out = f'<!-- {m} -->\n' + ''.join(p.get('text', '') for p in res['candidates'][0]['content']['parts']); break
    except urllib.error.HTTPError as e: out += f'\n{m}: {e.code} {e.read()[:300]}'
os.makedirs('analysis', exist_ok=True); open(f'analysis/{name}.md', 'w').write(out)
