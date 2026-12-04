import json,math,os,sys,concurrent.futures as cf
sys.path.insert(0,'.');import par
seq=json.load(open('seq.json'))
FLAT=set(os.environ.get('FLAT','').split(',')); ALLFLAT=os.environ.get('ALLFLAT')=='1'   # images that get simple zoom (no depth)
jobs=[]
for i,s in enumerate(seq):
    if s['kind']!='img': continue
    n=s['arg'][0];src=f'img/{n.rstrip("b")}.jpg';reg=(0.18,0.1,0.98,0.9) if n.endswith('b') else None
    mv=['push','pull','left','right'][i%4]
    jobs.append((src,s['out'],s['dur'],mv,reg,ALLFLAT or n in FLAT))
def go(j):
    src,fn,d,mv,rg,flat=j
    if os.path.exists(fn): return fn
    par.render(src,fn+'.tmp.mp4',d,mv,0.03,0,region=rg,flat=flat); os.rename(fn+'.tmp.mp4',fn); return fn
with cf.ProcessPoolExecutor(int(os.environ.get('NP','2'))) as ex:
    for f in ex.map(go,jobs): print(f,flush=True)
