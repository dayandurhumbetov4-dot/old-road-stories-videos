import json,math,os,sys,concurrent.futures as cf
sys.path.insert(0,'.');import par
seq=json.load(open('seq.json'))
REG=[None,(0.0,0.12,0.66,0.78),(0.34,0.10,1.0,0.76),None]
MOV=['push','right','left','pull']
jobs=[];out=[]
for i,s in enumerate(seq):
    if s['kind']!='img': out.append(s['src']); continue
    n=max(1,math.ceil(s['dur']/7.0)); d=s['dur']/n
    for j in range(n):
        fn=f'clips/i{i:03d}_{j}.mp4'; 
        shake=6 if s['p'] in (0,18) and j==0 else 0
        jobs.append((s['src'],fn,d,MOV[j%4] if n>1 else ['push','pull','left','right'][i%4],REG[j%4] if n>1 else None,shake)); out.append(fn)
open('order.txt','w').write('\n'.join(out))
def go(j):
    src,fn,d,mv,rg,sh=j
    if os.path.exists(fn): return fn
    par.render(src,fn+'.tmp.mp4',d,mv,0.025,sh,region=rg); os.rename(fn+'.tmp.mp4',fn); return fn
with cf.ProcessPoolExecutor(2) as ex:
    for k,f in enumerate(ex.map(go,jobs)):
        if k%10==0: print(k,len(jobs),f,flush=True)
print('done',len(jobs))
