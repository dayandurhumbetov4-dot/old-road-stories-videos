import json,base64,subprocess,os,sys,concurrent.futures as cf
exec(open('shots.py').read())
T=open(os.path.expanduser('~/.ors/cf_ai_token')).read().strip(); A=open(os.path.expanduser('~/.ors/cf_account')).read().strip()
jobs=[]
for p,v in P.items():
    k=0
    for x in v:
        if x[0]=='img': jobs.append((f"img/p{p:02d}_{k}.jpg",x[1])); k+=1
only=set(sys.argv[1:])
def go(j):
    fn,pr=j
    if os.path.exists(fn) and fn not in only: return fn,'cached'
    for t in range(3):
        r=subprocess.run(["curl","-s","-m","120",f"https://api.cloudflare.com/client/v4/accounts/{A}/ai/run/@cf/black-forest-labs/flux-2-klein-4b","-H",f"Authorization: Bearer {T}","-F",f"prompt={STYLE+pr}","-F","width=1280","-F","height=720"],capture_output=True,text=True)
        try:
            d=json.loads(r.stdout); open(fn,"wb").write(base64.b64decode(d["result"]["image"])); return fn,'ok'
        except Exception: err=r.stdout[:300]
    return fn,'FAIL '+err
jl=[j for j in jobs if (not only) or j[0] in only]
with cf.ThreadPoolExecutor(3) as ex:
    for x in ex.map(go,jl): print(*x,flush=True)
