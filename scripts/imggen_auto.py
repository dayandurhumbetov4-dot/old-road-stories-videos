"""Şəkil yaratma: ƏVVƏL Cloudflare (gündə ~90 pulsuz), limit bitəndə QALANI avtomatik Modal-a.
usage: python3 scripts/imggen_auto.py <project> [prompts.json] [out_dir=img] [--cf-max N]
- prompts json = [{"name","prompt","seed"}]; nəticə projects/<p>/<out>/<name>.jpg
- artıq mövcud şəkilləri ötürür (təkrar işə salmaq olar)
- Cloudflare 429/4006/quota xətası verəndə dayanır, qalan promptları prompts_rest.json-a yazıb
  imagegen_modal workflow-u işə salır, bitməsini gözləyir, nəticəni <out>-a köçürür.
Açarlar: ~/.ors/cf_account, ~/.ors/cf_ai_token. Modal: GitHub secrets (gh CLI ilə dispatch)."""
import base64, json, os, sys, time, shutil, subprocess, pathlib, concurrent.futures as cf, requests
a = [x for x in sys.argv[1:] if not x.startswith('--')]
proj = a[0]; pfile = a[1] if len(a) > 1 else 'prompts.json'; out = a[2] if len(a) > 2 else 'img'
cfmax = int(sys.argv[sys.argv.index('--cf-max') + 1]) if '--cf-max' in sys.argv else 10**9
R = 'dayandurhumbetov4-dot/old-road-stories-videos'
d = pathlib.Path('projects') / proj; o = d / out; o.mkdir(parents=True, exist_ok=True)
items = [it for it in json.load(open(d / pfile)) if not (o / f"{it['name']}.jpg").exists()]
print(f'{len(items)} şəkil lazımdır', flush=True)
A = open(os.path.expanduser('~/.ors/cf_account')).read().strip(); T = open(os.path.expanduser('~/.ors/cf_ai_token')).read().strip()
U = f'https://api.cloudflare.com/client/v4/accounts/{A}/ai/run/@cf/black-forest-labs/flux-2-klein-4b'
import threading
stop = {'v': False}; done = []; taken = [0]; lk = threading.Lock()
def cfgen(it):
    with lk:
        if stop['v'] or taken[0] >= cfmax: return None
        taken[0] += 1
    for k in range(3):
        try:
            r = requests.post(U, headers={'Authorization': 'Bearer ' + T}, timeout=180,
                files={'prompt': (None, it['prompt']), 'width': (None, '1280'), 'height': (None, '720'), 'seed': (None, str(it.get('seed', 7)))})
            j = r.json()
        except Exception as e:
            time.sleep(3); continue
        if r.status_code == 200 and j.get('success'):
            (o / f"{it['name']}.jpg").write_bytes(base64.b64decode(j['result']['image'])); done.append(it['name']); return it['name']
        msg = json.dumps(j.get('errors', j))[:200]
        if r.status_code == 429 or '4006' in msg or 'quota' in msg.lower() or 'allocation' in msg.lower() or 'neuron' in msg.lower():
            print('Cloudflare limiti bitdi:', msg, flush=True); stop['v'] = True; return None
        time.sleep(3)
    return None
with cf.ThreadPoolExecutor(3) as ex: list(ex.map(cfgen, items))
rest = [it for it in items if not (o / f"{it['name']}.jpg").exists()]
print(f'Cloudflare: {len(done)} şəkil; qalan {len(rest)} → Modal', flush=True)
if rest:
    rf = 'prompts_rest.json'; json.dump(rest, open(d / rf, 'w'), indent=1); mo = out + '_modal'
    subprocess.run(['git', 'add', str(d / rf)]); subprocess.run(['git', 'commit', '-qm', f'imggen_auto: {proj} rest {len(rest)} → Modal'])
    subprocess.run(['git', 'push', '-q'], check=True)
    t0 = time.time()
    subprocess.run(['gh', 'api', '-X', 'POST', f'repos/{R}/actions/workflows/imagegen_modal.yml/dispatches', '-f', 'ref=main',
                    '-f', f'inputs[project]={proj}', '-f', f'inputs[prompts]={rf}', '-f', f'inputs[out]={mo}'], check=True)
    time.sleep(20)
    while True:
        r = json.loads(subprocess.run(['gh', 'run', 'list', '-R', R, '--workflow', 'imagegen_modal.yml', '-L', '1', '--json', 'status,conclusion,createdAt'], capture_output=True, text=True).stdout)[0]
        if r['status'] == 'completed': break
        time.sleep(30)
    print('Modal run:', r['conclusion'], f'{time.time()-t0:.0f}s', flush=True)
    subprocess.run(['git', 'pull', '-q', '--rebase'])
    for f in (d / mo).glob('*.jpg'): shutil.copy(f, o / f.name)
left = [it['name'] for it in json.load(open(d / pfile)) if not (o / f"{it['name']}.jpg").exists()]
print('HAZIR.' if not left else f'ÇATIŞMAYAN {len(left)}: {left[:10]}', flush=True)
