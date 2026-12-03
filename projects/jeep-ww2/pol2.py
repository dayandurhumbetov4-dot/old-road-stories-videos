import json,urllib.parse,urllib.request,sys,concurrent.futures as cf
K=open('/root/.ors/pollinations').read().strip()
P={p['name']:p for p in json.load(open('prompts2.json'))}
names=sys.argv[1:]
def go(n):
    p=P[n];u='https://gen.pollinations.ai/image/'+urllib.parse.quote(p['prompt'])+f"?model=black-forest-labs/flux.2-klein-4b&width=1280&height=720&seed={p['seed']}"
    r=urllib.request.Request(u,headers={'Authorization':'Bearer '+K})
    try:
        d=urllib.request.urlopen(r,timeout=180).read();open(f'img_pol2/{n}.jpg','wb').write(d);return n,len(d)
    except Exception as e: return n,str(e)[:200]
with cf.ThreadPoolExecutor(3) as ex:
    for r in ex.map(go,names): print(r,flush=True)
