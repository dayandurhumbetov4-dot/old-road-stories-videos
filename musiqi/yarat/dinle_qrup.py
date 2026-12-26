import sys,json,os,glob,urllib.request,urllib.error,time;sys.path.insert(0,'.')
import dinle as d
MS=['gemini-3.7-flash','gemini-3.6-flash','gemini-3.5-flash','gemini-3-flash-preview','gemini-2.5-flash','gemini-3.8-flash','gemini-3.5-flash-lite','gemini-3.1-flash-lite']
def ask(parts):
    b=json.dumps(dict(contents=[dict(parts=parts)],generationConfig=dict(responseMimeType='application/json',temperature=0.1))).encode()
    for rnd in range(3):
        for m in list(MS):
            try:
                r=json.load(urllib.request.urlopen(urllib.request.Request(f'https://generativelanguage.googleapis.com/v1beta/models/{m}:generateContent',b,{'Content-Type':'application/json','x-goog-api-key':d.KEY}),timeout=150));t=''.join(p.get('text','') for p in r['candidates'][0]['content']['parts']);
                q=json.loads(t)
                if isinstance(q,list): q=q[0] if q and 'items' in q[0] else dict(items=q)
                if 'items' not in q: q=dict(items=[dict(code=k,**v) for k,v in q.items() if isinstance(v,dict)],**{k:v for k,v in q.items() if not isinstance(v,dict)})
                for z in('near_duplicates','best_varied_set','variety_of_openings'):q.setdefault(z,None)
                for y in q['items']:
                    for z in('first3s','why','glitches'):y[z]=str(y.get(z,''))
                    for z in('arabic_first3s','arabic','natural','calm_under_narration','fits_hajj_umrah_ad'):y.setdefault(z,-1)
                    y.setdefault('instruments',[])
                return m,q
            except urllib.error.HTTPError as e:
                x=e.read().decode();print(m,e.code,('PerDay' if 'PerDay' in x else x[60:130]).replace('\n',' '),flush=True)
                if e.code==404 or 'PerDay' in x: MS.remove(m)
            except Exception as e: print(m,type(e).__name__,str(e)[:80],flush=True)
        time.sleep(20)
    return None,None
F='''Return ONLY JSON: {"items":[{"code":"..","first3s":"what is literally heard in the first 3 s","instruments":[..],"sounds_like_guitar":bool,"piano":bool,"words_or_lyrics":bool,"female_voice":bool,"church_or_gregorian_feel":bool,"dance_or_belly_dance_feel":bool,"arabic_first3s":0-10,"arabic":0-10,"natural":0-10,"calm_under_narration":0-10,"fits_hajj_umrah_ad":0-10,"glitches":"..","why":"short"}],"near_duplicates":[["code","code"]],"best_varied_set":["codes, ordered, that are good AND mutually different in the first 3 s"],"variety_of_openings":0-10}'''
def grp(fs,t):
    p=[dict(text=d.CTX+' Oud (lute) that a layman would mistake for guitar counts as sounds_like_guitar=true. A church/Gregorian feel is unacceptable for a Muslim page. Below are the opening parts of several pieces, each preceded by its code.')]
    for f in fs:p+=[dict(text='CODE '+os.path.basename(f)[:-4]+':'),dict(inlineData=dict(mimeType='audio/mp3',data=d.clip(f,0,t)))]
    return ask(p+[dict(text=F)])
def show(m,r):
    print('##',m)
    for x in r['items']:print(x['code'],'| ilk3',x['arabic_first3s'],'ərəb',x['arabic'],'təbii',x['natural'],'sakit',x['calm_under_narration'],'uyğun',x['fits_hajj_umrah_ad'],'|',' '.join(k for k in('sounds_like_guitar','piano','words_or_lyrics','female_voice','church_or_gregorian_feel','dance_or_belly_dance_feel') if x.get(k)),'|',','.join(x['instruments'])[:80],'|',x['first3s'][:90],'|',x['why'][:120],'|',str(x['glitches'])[:60])
    print('oxşar',r['near_duplicates'],'dəst',r['best_varied_set'],'müxtəliflik',r['variety_of_openings'],flush=True)
if __name__=='__main__':
    fs=sorted(glob.glob(sys.argv[1]));n=int(sys.argv[3]);t=int(sys.argv[4]);A=[]
    for i in range(0,len(fs),n):
        m,r=grp(fs[i:i+n],t)
        if r:
            A.append(r);show(m,r);json.dump(A,open(sys.argv[2],'w'),ensure_ascii=False)
