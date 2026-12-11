import json, os, sys, re, base64, urllib.request, subprocess, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import script as S
part = sys.argv[1]; os.makedirs(os.path.join(HERE, 'vo'), exist_ok=True); out = os.path.join(HERE, 'vo', f'{part}.wav')
lines = S.PARTS[part]
speakers = []
for sp, _ in lines:
    if sp not in speakers: speakers.append(sp)
assert len(speakers) <= 2, speakers
clean = lambda t: re.sub(r'\s+', ' ', re.sub(r'\{b:[\d.]+\}', ' ', t)).strip()
STYLE = {
 'Narrator': "a calm, warm, deep male documentary storyteller. Slow and unhurried, about two words per second, with a short natural pause after every sentence. Gentle wonder, a little dry humour; quieter and softer in the sad moments. Never rushed.",
 'Maya': "a friendly, practical female park ranger in her thirties; surprised and amused in her first lines, serious and worried later.",
 'Walt': "a gruff but kind old mountain man in his seventies, slow, dry, deadpan humour.",
 'Kid': "a small child of about eight, quiet and shy, speaking softly.",
}
notes = '\n'.join(f'- {sp}: {STYLE[sp]}' for sp in speakers)
if len(speakers) == 1:
    transcript = ' '.join(clean(t) for _, t in lines)
else:
    transcript = '\n'.join(f'{sp}: {clean(t)}' for sp, t in lines)
prompt = ("# AUDIO PROFILE: Animated YouTube story narration\n"
          "## THE SCENE: A quiet studio. An animated 'What if you were raised by bears?' story for an adult audience.\n"
          "### DIRECTOR'S NOTES\n" + notes +
          "\nRead the transcript exactly as written. Do not add, skip or change any words. Do not read these notes aloud.\n"
          "#### TRANSCRIPT\n" + transcript)
if len(speakers) == 1:
    sc = {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": S.VOICES[speakers[0]]}}}
else:
    sc = {"multiSpeakerVoiceConfig": {"speakerVoiceConfigs": [
        {"speaker": sp, "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": S.VOICES[sp]}}} for sp in speakers]}}
body = {"contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": sc}}
models = (os.environ.get('TTS_MODELS') or 'gemini-3.8-flash-tts').split(',')
for model in models:
    for attempt in range(2):
        req = urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
                                     data=json.dumps(body).encode(),
                                     headers={"x-goog-api-key": os.environ['GEMINI_API_KEY'], "Content-Type": "application/json"})
        try:
            r = json.load(urllib.request.urlopen(req, timeout=900))
            c = r['candidates'][0]
            if 'content' not in c: print(model, 'no audio', c.get('finishReason')); time.sleep(5); continue
            p = c['content']['parts'][0]['inlineData']
            pcm = base64.b64decode(p['data']); mime = p.get('mimeType', '')
            rate = int(mime.split('rate=')[1].split(';')[0]) if 'rate=' in mime else 24000
            subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 's16le', '-ar', str(rate), '-ac', '1', '-i', '-', out], input=pcm, check=True)
            print('OK', model, out, len(pcm) / 2 / rate, 's'); sys.exit(0)
        except urllib.error.HTTPError as e:
            msg = e.read().decode()[:300]; print(model, e.code, msg.replace('\n', ' '))
            if e.code in (500, 503): time.sleep(15); continue
            break
sys.exit(1)
