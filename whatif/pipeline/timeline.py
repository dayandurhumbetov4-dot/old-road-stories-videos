import json,os,subprocess,sys,re
sys.path.insert(0,'/tmp/wolf'); import shots as S
GAP=1.4; LEAD=0.25; tl=[]; t=0.0; parts=[]
def words(s): return re.findall(r"[A-Za-z0-9']+",s)
for k in S.ORDER:
    d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f'/tmp/wolf/vo/{k}.wav'],capture_output=True,text=True).stdout)
    text=open(f'/tmp/wolf/script/{k}.txt').read(); W=words(text); low=[w.lower() for w in W]
    span=d+GAP; parts.append((k,t,d))
    starts=[]
    for i,a in enumerate(S.AT[k]):
        if not a: starts.append(t); continue
        aw=[w.lower() for w in words(a)]
        idx=next(j for j in range(len(low)) if low[j:j+len(aw)]==aw)
        starts.append(t+LEAD+d*idx/len(W)-0.15)
    assert len(starts)==len(S.P[k]),k
    for i in range(len(starts)):
        e=starts[i+1] if i+1<len(starts) else t+span
        tl.append(dict(part=k,i=i,start=round(starts[i],3),end=round(e,3),dur=round(e-starts[i],3)))
    t+=span
json.dump(tl,open('/tmp/wolf/timeline.json','w')); json.dump(parts,open('/tmp/wolf/parts.json','w'))
print('shots',len(tl),'total',round(t,1),'s; shortest',min(x['dur'] for x in tl))
