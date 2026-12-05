import json
exec(open('shots.py').read())
L=[];k=0
for n,p in IMG.items():
    for c in range(3):
        L.append({"name":f"{n}_{c}","prompt":STY+p+"."+END,"seed":7001+k*3+c})
    k+=1
json.dump(L,open('prompts.json','w'),indent=0);print(len(IMG),len(L))
