import json,base64,urllib.request,sys,re,difflib
import os; key=os.environ['GEMINI_API_KEY']
def norm(s): return re.sub(r'[^a-z0-9 ]','',s.lower().replace('-',' ')).split()
for i in sys.argv[1:]:
    import subprocess; subprocess.run(['ffmpeg','-y','-v','error','-i',f'/tmp/wolf/vo/p{i}.wav','-ac','1','-b:a','48k','/tmp/wolf/vo/_c.mp3'])
    body={"contents":[{"parts":[{"inline_data":{"mime_type":"audio/mp3","data":base64.b64encode(open('/tmp/wolf/vo/_c.mp3','rb').read()).decode()}},{"text":"Transcribe this English audio exactly, word for word. Output only the transcript."}]}]}
    import time; tr=None
    for m in ['gemini-flash-latest','gemini-3.5-flash','gemini-3.8-flash','gemini-flash-latest']:
        req=urllib.request.Request(f"https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent",data=json.dumps(body).encode(),headers={"x-goog-api-key":key,"Content-Type":"application/json"})
        try: tr=json.load(urllib.request.urlopen(req,timeout=300))['candidates'][0]['content']['parts'][0]['text']; break
        except Exception as e: print('  retry',m,e); time.sleep(10)
    if tr is None: print(f'p{i} FAILED'); continue
    a=norm(open(f'/tmp/wolf/script/p{i}.txt').read()); b=norm(tr)
    sm=difflib.SequenceMatcher(None,a,b); print(f'p{i} similarity {sm.ratio():.3f}')
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        if op!='equal': print('   ',op,' '.join(a[i1:i2]),'=>',' '.join(b[j1:j2]))
