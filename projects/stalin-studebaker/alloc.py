import json,os
exec(open('shots.py').read())
tl=json.load(open('aud/timeline.json'));S=tl['starts'];END=tl['voice_end']+4.0
HD={'map':6.0,'stat':4.5,'title':4.0,'end':6.0}
seq=[]
for p in sorted(P):
    a=0.0 if p==0 else S[p]; b=S[p+1] if p+1<len(S) else END
    if p==30: a=S[p]; 
    v=P[p]; win=b-a
    hsum=sum(HD[x[0]] for x in v if x[0]!='img'); ni=sum(1 for x in v if x[0]=='img')
    idur=(win-hsum)/ni if ni else 0
    k=0
    for j,x in enumerate(v):
        if x[0]=='img': seq.append(dict(kind='img',src=f'img/p{p:02d}_{k}.jpg',dur=idur,p=p)); k+=1
        else: seq.append(dict(kind=x[0],src=f'clips/h{p:02d}_{j}.mp4',dur=HD[x[0]],p=p))
    if ni==0 and abs(win-hsum)>0.05:
        seq[-1]['dur']+=win-hsum
    if ni and idur<2.5: print('WARN short',p,round(idur,2))
    if ni and idur>11: print('WARN long',p,round(idur,2))
print(len(seq),round(sum(s['dur'] for s in seq),2),END)
missing=[s['src'] for s in seq if not os.path.exists(s['src'])];print('missing',missing)
json.dump(seq,open('seq.json','w'),indent=0)
