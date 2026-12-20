# Azerbaijani narration for Götür-Qoy: one wav per line, Gemini TTS
import json, os, sys, base64, urllib.request, subprocess, time

req = json.load(open(sys.argv[1]))
outdir = sys.argv[2]
os.makedirs(outdir, exist_ok=True)
voice = req.get('voice', 'Orus')
style = req['style']
models = req.get('models', ['gemini-3.8-flash-tts', 'gemini-3.8-flash-lite-tts'])
only = req.get('only')  # optional list of line numbers to (re)make


def tts(text, out):
    prompt = ("# AUDIO PROFILE: Azerbaijani YouTube narrator (male)\n"
              "## THE SCENE: A quiet home studio in Baku. A courier talks sincerely to his viewers about researching companies.\n"
              f"### DIRECTOR'S NOTES\nLanguage: Azerbaijani (az-AZ), natural Baku pronunciation.\nStyle: {style}\n"
              "Read the transcript exactly as written. Do not add or change words.\n#### TRANSCRIPT\n" + text)
    body = {"contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                                 "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}}}
    for model in models:
        for attempt in range(3):
            r = urllib.request.Request(
                f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
                data=json.dumps(body).encode(),
                headers={"x-goog-api-key": os.environ['GEMINI_API_KEY'], "Content-Type": "application/json"})
            try:
                j = json.load(urllib.request.urlopen(r, timeout=600))
                c = j['candidates'][0]
                if 'content' not in c:
                    time.sleep(5)
                    continue
                p = c['content']['parts'][0]['inlineData']
                pcm = base64.b64decode(p['data'])
                mime = p.get('mimeType', '')
                rate = int(mime.split('rate=')[1].split(';')[0]) if 'rate=' in mime else 24000
                subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 's16le', '-ar', str(rate), '-ac', '1', '-i', '-', out],
                               input=pcm, check=True)
                return model
            except urllib.error.HTTPError as e:
                print(model, e.code, e.read().decode()[:200].replace('\n', ' '))
                if e.code in (429, 500, 503):
                    time.sleep(20)
                    continue
                break
            except Exception as e:
                print(model, 'error', e)
                time.sleep(10)
    return None


log = []
for i, t in enumerate(req['lines'], 1):
    if only and i not in only:
        continue
    m = tts(t, f"{outdir}/s{i:02d}.wav")
    log.append({"i": i, "model": m})
    print(i, m, flush=True)
json.dump(log, open(f"{outdir}/models.json", "w"), indent=1)
