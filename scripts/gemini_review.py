"""Gemini ilə şəkil namizədlərinin ilkin yoxlaması (Claude yoxlayıcılarından əvvəl, Claude limitinə qənaət).
usage: python scripts/gemini_review.py --project <p> --dirs img_modal,img_r2 [--scenes scenes.json] [--out gemini_review.json] [--model auto]
Hər şəkli tam ölçüdə Gemini-yə göndərir, {name, verdict OK/BAD, issue} JSON yazır. GEMINI_API_KEY env-dən.
"""
import os, sys, json, time, base64, glob, argparse, urllib.request, urllib.error
K = os.environ['GEMINI_API_KEY']; B = 'https://generativelanguage.googleapis.com/v1beta'
def req(url, data=None):
    r = urllib.request.Request(url, data=json.dumps(data).encode() if data else None, headers={'Content-Type': 'application/json', 'x-goog-api-key': K})
    return json.load(urllib.request.urlopen(r, timeout=120))
def pick_model():
    ms = [m['name'] for m in req(B + '/models?pageSize=200')['models'] if 'generateContent' in m.get('supportedGenerationMethods', [])]
    print('models:', ', '.join(m.split('/')[-1] for m in ms), flush=True)
    for pref in ('gemini-3-flash', 'gemini-2.5-flash', 'gemini-flash-latest', 'gemini-2.0-flash'):
        c = [m for m in ms if m.split('/')[-1] == pref] or [m for m in ms if m.split('/')[-1].startswith(pref) and 'lite' not in m and 'image' not in m and 'tts' not in m and 'live' not in m]
        if c: return sorted(c)[0]
    return ms[0]
CRIT = """You are a strict quality reviewer for an AI-generated illustration that will appear in a YouTube history video (1920s-1950s, cars, WW2).
Judge ONLY what an ordinary viewer would notice within a few seconds. Mark BAD if ANY of these is true:
- a person with more or fewer than one head, two arms, two legs; melted/distorted face; extra or missing limbs or fingers that are noticeable
- a body merged into a vehicle, wall, machine or another person
- vehicles with wrong number of wheels, broken/melted/duplicated wheels, two vehicles fused together, hybrid vehicles, doubled grille, misplaced headlights, incomplete vehicle
- a moving vehicle (close or medium view) with nobody behind the steering wheel, or two steering wheels
- two suns or two moons
- visible gibberish text, letters, numbers, fake logos, badges or license plates
- a border, frame, margin or comic panel layout (must be one single full-bleed image)
- objects in the wrong place (car inside an office, desk standing in a street), modern objects (laptops, modern cars)
- the image does not match the intended scene (if given)
When in doubt, BAD. Reply ONLY with JSON: {"verdict":"OK" or "BAD","issue":"short reason, empty if OK"}"""
def review(model, path, scene):
    img = base64.b64encode(open(path, 'rb').read()).decode()
    body = {'contents': [{'parts': [{'text': CRIT + (f"\nINTENDED SCENE: {scene}" if scene else '')}, {'inline_data': {'mime_type': 'image/jpeg', 'data': img}}]}],
            'generationConfig': {'responseMimeType': 'application/json', 'temperature': 0}}
    for a in range(8):
        try:
            r = req(f'{B}/{model}:generateContent', body)
            t = r['candidates'][0]['content']['parts'][-1]['text']; return json.loads(t)
        except urllib.error.HTTPError as e:
            msg = e.read().decode()[:300]; print('HTTP', e.code, msg, flush=True)
            if e.code in (429, 500, 503): time.sleep(20 * (a + 1)); continue
            return {'verdict': 'ERR', 'issue': msg}
        except Exception as e:
            print('ERR', e, flush=True); time.sleep(10)
    return {'verdict': 'ERR', 'issue': 'retries exhausted'}
if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--project'); ap.add_argument('--dirs'); ap.add_argument('--scenes', default='')
    ap.add_argument('--out', default='gemini_review.json'); ap.add_argument('--model', default='auto'); ap.add_argument('--sleep', type=float, default=4.5)
    a = ap.parse_args(); d = f'projects/{a.project}'
    model = pick_model() if a.model == 'auto' else 'models/' + a.model; print('using', model, flush=True)
    sc = {}
    for f in [x for x in a.scenes.split(',') if x]: sc.update(json.load(open(f'{d}/{f}')))
    outp = f'{d}/{a.out}'; res = json.load(open(outp)) if os.path.exists(outp) else {}
    files = sorted(sum([glob.glob(f'{d}/{x}/*.jpg') for x in a.dirs.split(',')], []))
    for i, f in enumerate(files):
        n = os.path.basename(f)[:-4]
        if n in res and res[n]['verdict'] != 'ERR': continue
        r = review(model, f, sc.get(n.rsplit('_', 1)[0], '')); r['model'] = model.split('/')[-1]; res[n] = r
        print(i, n, r['verdict'], r.get('issue', ''), flush=True)
        if i % 20 == 0: json.dump(res, open(outp, 'w'), indent=0)
        time.sleep(a.sleep)
    json.dump(res, open(outp, 'w'), indent=0); print('done', len(res), sum(v['verdict'] == 'BAD' for v in res.values()), 'BAD')
