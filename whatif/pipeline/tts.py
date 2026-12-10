import json,os,sys,base64,urllib.request,subprocess,time
text_file,voice,out=sys.argv[1],sys.argv[2],sys.argv[3]
style=sys.argv[4] if len(sys.argv)>4 else "Read this as a calm, deep, cinematic documentary narrator telling a gripping true-feeling story. Unhurried pace, natural pauses, subtle emotion."
text=open(text_file).read().strip()
prompt=f"# AUDIO PROFILE: Documentary narrator\n## THE SCENE: A quiet recording booth. A mature male storyteller narrates a YouTube documentary about a child raised by wolves.\n### DIRECTOR'S NOTES\nStyle: {style}\nRead the transcript exactly as written. Do not add or change words.\n#### TRANSCRIPT\n{text}"
body={"contents":[{"parts":[{"text":prompt}]}],
      "generationConfig":{"responseModalities":["AUDIO"],"speechConfig":{"voiceConfig":{"prebuiltVoiceConfig":{"voiceName":voice}}}}}
models=(os.environ.get('TTS_MODELS') or 'gemini-3.1-flash-tts-preview').split(',')
for model in models:
    for attempt in range(3):
        req=urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",data=json.dumps(body).encode(),headers={"x-goog-api-key":os.environ['GEMINI_API_KEY'],"Content-Type":"application/json"})
        try:
            r=json.load(urllib.request.urlopen(req,timeout=600))
            c=r['candidates'][0]
            if 'content' not in c: print(model,'no audio',c.get('finishReason')); time.sleep(5); continue
            part=c['content']['parts'][0]['inlineData']
            pcm=base64.b64decode(part['data']); mime=part.get('mimeType','')
            rate=int(mime.split('rate=')[1].split(';')[0]) if 'rate=' in mime else 24000
            subprocess.run(['ffmpeg','-y','-v','error','-f','s16le','-ar',str(rate),'-ac','1','-i','-',out],input=pcm,check=True)
            print('OK',model,out); sys.exit(0)
        except urllib.error.HTTPError as e:
            msg=e.read().decode()[:200]; print(model,e.code,msg.replace('\n',' '))
            if e.code in (429,500,503): time.sleep(15); continue
            break
sys.exit(1)
