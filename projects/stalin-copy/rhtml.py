import json,os,sys,subprocess
seq=json.load(open('seq.json'))
for s in [s for s in seq if s['kind']!='img']:
    if os.path.exists(s['src']): continue
    subprocess.run(['python3','rec.py',os.path.abspath('html')+'/'+s['url'],s['src']+'.tmp.mp4',str(s['dur']),'15' if s['kind']=='map' else '30'],check=True);os.rename(s['src']+'.tmp.mp4',s['src']);print(s['src'],flush=True)
