import json,os,urllib.parse,sys
sys.path.insert(0,'../_lib');from infocard_url import card
exec(open('shots.py').read())
tl=json.load(open('aud/timeline.json'));St=tl['starts'];END=tl['voice_end']+5.0
HD={'map':7.0,'stat':4.5,'title':4.0,'end':8.0,'info':7.0}
seq=[];last=max(P)
for p in sorted(P):
    a=0.0 if p==0 else St[p]; b=St[p+1] if p<last else END
    v=P[p];win=b-a
    fixed=sum(HD[x[0]] for x in v if x[0]!='img');ni=sum(1 for x in v if x[0]=='img')
    idur=(win-fixed)/ni
    if idur<3.5 or idur>7.6: print('WARN',p,round(idur,2))
    for j,x in enumerate(v):
        k=x[0];d=idur if k=='img' else HD[k]
        s=dict(kind=k,dur=round(d,3),p=p,j=j)
        if k=='img': s['name']=x[1]; s['src']=f'img/{x[1]}.jpg'
        else:
            s['src']=f'clips/h{p:02d}_{j}.mp4'
            if k=='map': s['url']=f"map.html?m={x[1]}"
            elif k=='stat': s['url']='card.html?'+urllib.parse.urlencode({'k':'stat','n':x[1],'l':x[2],'s':x[3]})
            elif k=='info': s['url']=card(x[1])
            elif k=='title': s['url']='card.html?'+urllib.parse.urlencode({'k':'title','n':x[1],'l':x[2]})
            else: s['url']='card.html?'+urllib.parse.urlencode({'k':'title','n':'FRONTLINE DAYS','l':'SUBSCRIBE · NEXT: LIFE IN A GERMAN STALAG'})
        seq.append(s)
t=0
for s in seq: s['t0']=round(t,3); t+=s['dur']
print(len(seq),'total',round(t,1),'imgs',sum(s['kind']=='img' for s in seq),'maximg',round(max(s['dur'] for s in seq if s['kind']=='img'),2))
json.dump(seq,open('seq.json','w'),indent=0)
