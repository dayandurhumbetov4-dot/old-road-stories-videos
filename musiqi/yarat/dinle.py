"""Müstəqil dinləyici: Gemini səsləri qulaq asıb qiymətləndirir."""
import os,sys,json,base64,subprocess,urllib.request,time
KEY=os.environ['GEMINI_API_KEY'];MODEL=os.environ.get('DINLE','gemini-3.8-flash')
def clip(f,ss,t):
    return base64.b64encode(subprocess.run(['ffmpeg','-v','error','-ss',str(ss),'-t',str(t),'-i',f,'-ac','1','-b:a','96k','-f','mp3','-'],capture_output=True).stdout).decode()
def ask(parts,schema=True):
    b=json.dumps(dict(contents=[dict(parts=parts)],generationConfig=dict(responseMimeType='application/json',temperature=0.2))).encode()
    for k in range(4):
        try:
            r=json.load(urllib.request.urlopen(urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent',b,{'Content-Type':'application/json','x-goog-api-key':KEY}),timeout=240));return json.loads(''.join(p.get('text','') for p in r['candidates'][0]['content']['parts']))
        except urllib.error.HTTPError as e:
            t=e.read().decode()[:300];print('HTTP',e.code,t,file=sys.stderr);time.sleep(20*(k+1))
    sys.exit('Gemini cavab vermədi')
CTX="""You are a strict, independent music supervisor with deep knowledge of Arabic / Hijazi / Gulf / Islamic nasheed music. The client runs an Instagram page selling Hajj and Umrah tours; a male narrator talks over the background. Client's demands: unmistakably ARABIC character from the first 3 seconds; NOT guitar or anything that sounds like guitar, not piano; not template-like: every piece must clearly differ from the others in the first 3 seconds; calm, must not distract; natural, not synthetic/cheap MIDI. Listen to the real audio, do not guess, do not flatter."""
def tek(f,ss=0,t=30):
    return ask([dict(text=CTX+"""\nReturn JSON: {"first3s": "what is literally heard in first 3 s","instruments":[..],"sounds_like_guitar":bool,"piano":bool,"words_or_lyrics":bool,"female_voice":bool,"arabic_0_10":n,"arabic_first3s_0_10":n,"natural_0_10":n,"calm_under_narration_0_10":n,"glitches":"..","mood":"..","verdict":"accept|reject","why":".."}"""),dict(inlineData=dict(mimeType='audio/mp3',data=clip(f,ss,t)))])
def qrup(fs,t=8):
    p=[dict(text=CTX+"\nBelow are the first seconds of several pieces, each preceded by its code.")]
    for k,f in fs: p+=[dict(text=f'CODE {k}:'),dict(inlineData=dict(mimeType='audio/mp3',data=clip(f,0,t)))]
    p.append(dict(text='Return JSON: {"variety_0_10":n,"near_duplicates":[["code","code"]],"opening":{"code":"short distinct description"},"drop":["codes that should be dropped because of similarity or weakness"],"summary":".."}'));return ask(p)
