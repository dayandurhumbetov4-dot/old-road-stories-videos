import json
exec(open('shots.py').read())
L=[{"name":n,"prompt":STY+p+"."+END,"seed":5101+k*7} for k,(n,p) in enumerate(IMG.items())]
json.dump(L,open('prompts.json','w'),indent=0);print(len(L))
