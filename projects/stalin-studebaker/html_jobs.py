import urllib.parse,os,subprocess,sys
exec(open('shots.py').read())
jobs=[]
for p,v in P.items():
    for k,x in enumerate(v):
        fn=f"clips/h{p:02d}_{k}.mp4"
        if x[0]=='map': jobs.append((fn,'map.html?m='+x[1],6.0))
        elif x[0]=='stat': jobs.append((fn,'card.html?'+urllib.parse.urlencode({'k':'stat','n':x[1],'l':x[2],'s':x[3]}),4.5))
        elif x[0]=='title': jobs.append((fn,'card.html?'+urllib.parse.urlencode({'k':'title','n':x[1],'l':x[2]}),4.0))
        elif x[0]=='end': jobs.append((fn,'card.html?'+urllib.parse.urlencode({'k':'title','n':'OLD ROAD STORIES','l':'SUBSCRIBE FOR MORE STORIES FROM THE OLD ROAD'}),6.0))
part=int(sys.argv[1]);n=int(sys.argv[2])
for i,(fn,u,d) in enumerate(jobs):
    if i%n!=part or os.path.exists(fn): continue
    subprocess.run(['python3','rec.py',os.path.abspath('html')+'/'+u.split('?')[0]+'?'+u.split('?',1)[1] if '?' in u else u,fn+'.tmp.mp4',str(d)],check=True); os.rename(fn+'.tmp.mp4',fn); print(fn,flush=True)
