import json,math,os,sys,concurrent.futures as cf
sys.path.insert(0,'.');import par
seq=json.load(open('seq.json'))
# Qayda: at/heyvan və maşın kadrlarında 3D parallax YOX (başı gedib-gəlir, gövdə əyilir) -> flat
FLATW=('horse','cavalry','mule','donkey','ox ','oxen','camel','dog','cattle','truck','car ','cars','jeep','tank','vehicle','wagon','cart','tractor','bus','motorcycle','locomotive','train','sedan','pickup','convoy','studebaker','limousine')
FLAT=set()
try:
    import shots
    for p,L in shots.P.items():
        k=0
        for x in L:
            if x[0]=='img':
                if any(w in str(x[1]).lower() for w in FLATW): FLAT.add(f"img/p{p:02d}_{k}.jpg")
                k+=1
except Exception as e: print('shots import failed, flat list empty',e)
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
    fl=src in FLAT
    if os.path.exists(fn): return fn
    par.render(src,fn+'.tmp.mp4',d,mv,0.025,sh,region=rg,flat=fl); os.rename(fn+'.tmp.mp4',fn); return fn
with cf.ProcessPoolExecutor(2) as ex:
    for k,f in enumerate(ex.map(go,jobs)):
        if k%10==0: print(k,len(jobs),f,flush=True)
print('done',len(jobs))
