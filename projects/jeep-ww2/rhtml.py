import json,os,sys,subprocess
seq=json.load(open('seq.json'));part,n=int(sys.argv[1]),int(sys.argv[2])
H=[s for s in seq if s['kind']!='img']
H.sort(key=lambda s:-s['dur'])
for i,s in enumerate(H):
    if i%n!=part or os.path.exists(s['out']): continue
    subprocess.run(['python3','rec.py',os.path.abspath('html')+'/'+s['url'],s['out']+'.tmp.mp4',str(s['dur']),'15' if s['kind']=='map' else '30'],check=True);os.rename(s['out']+'.tmp.mp4',s['out']);print(s['out'],flush=True)
