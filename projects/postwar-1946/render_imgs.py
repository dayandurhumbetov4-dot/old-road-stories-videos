import json,math,os,sys,concurrent.futures as cf
sys.path.insert(0,'.');import par
seq=json.load(open('seq.json'))
FLAT={'b04','a05','c19','e13','e03','e09','e17','c06'}
HITS={'d14':[0.8,2.6,4.4]}
REG=[None,(0.0,0.12,0.66,0.78),(0.34,0.10,1.0,0.76),None]
MOV=['push','right','left','pull']
only=set(sys.argv[1:])
jobs=[]
for i,s in enumerate(seq):
    if s['kind']!='img': continue
    nm=s['name']
    if only and nm not in only: continue
    if not os.path.exists(s['src']): continue
    n=max(1,math.ceil(s['dur']/7.0)); d=s['dur']/n
    for j in range(n):
        fn=f'clips/i_{nm}_{j}.mp4'
        jobs.append((s['src'],fn,d,MOV[j%4] if n>1 else ['push','pull','left','right'][i%4],REG[j%4] if n>1 else None,nm in FLAT,HITS.get(nm) if j==0 else None))
def go(j):
    src,fn,d,mv,rg,fl,h=j
    if os.path.exists(fn): return fn
    par.render(src,fn+'.tmp.mp4',d,mv,0.0,0,region=rg,flat=fl,hits=h); os.rename(fn+'.tmp.mp4',fn); return fn
with cf.ProcessPoolExecutor(2) as ex:
    for k,f in enumerate(ex.map(go,jobs)):
        if k%10==0: print(k,len(jobs),f,flush=True)
print('done',len(jobs))
