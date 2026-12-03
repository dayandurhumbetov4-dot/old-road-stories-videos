import json,os,urllib.parse
exec(open('shots.py').read())
tl=json.load(open('aud/timeline.json'));St=tl['starts'];END=tl['voice_end']+4.0
HD={'stat':4.5,'title':4.0,'map':9.0}
seq=[]
for p in sorted(P):
    a=0.0 if p==0 else St[p]; b=St[p+1] if p+1<len(St) else END
    v=P[p];win=b-a
    if v[0][0]=='end': seq.append(dict(kind='end',dur=win,p=p,j=0));continue
    fixed=sum(HD[x[0]] for x in v if x[0]!='img');ni=sum(1 for x in v if x[0]=='img')
    idur=(win-fixed)/ni
    if idur<3.6: print('WARN short',p,round(idur,2))
    for j,x in enumerate(v):
        d=idur if x[0]=='img' else HD[x[0]]
        seq.append(dict(kind=x[0],arg=list(x[1:]),dur=round(d,3),p=p,j=j))
tot=sum(s['dur'] for s in seq)
print(len(seq),round(tot,1),END,'imgs',sum(1 for s in seq if s['kind']=='img'),'max img',max(s['dur'] for s in seq if s['kind']=='img'))
for s in seq:
    k=s['kind'];fn=f"clips/c{s['p']:02d}_{s['j']}.mp4";s['out']=fn
    if k=='map': s['url']=f"map.html?m={s['arg'][0]}"
    elif k=='stat': s['url']='card.html?'+urllib.parse.urlencode({'k':'stat','n':s['arg'][0],'l':s['arg'][1],'s':s['arg'][2]})
    elif k=='title': s['url']='card.html?'+urllib.parse.urlencode({'k':'title','n':s['arg'][0],'l':s['arg'][1]})
    elif k=='end': s['url']='card.html?'+urllib.parse.urlencode({'k':'title','n':'OLD ROAD STORIES','l':'SUBSCRIBE · SEE YOU ON THE OLD ROAD'})
json.dump(seq,open('seq.json','w'),indent=0)
