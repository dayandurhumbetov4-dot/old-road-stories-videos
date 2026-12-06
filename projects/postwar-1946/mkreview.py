import json,sys
exec(open('shots.py').read())
names=sys.argv[2:] if len(sys.argv)>2 else list(IMG)
pre=sys.argv[1]  # folder
k=3;chunks=[names[i::1] for i in range(1)]
n=len(names);parts=[names[i*n//k:(i+1)*n//k] for i in range(k)]
for j,ps in enumerate(parts):
    with open(f'review_{j}.txt','w') as f:
        for nm in ps:
            c=', '.join(f'{pre}/{nm}_{i}.jpg' for i in range(3))
            f.write(f"### {nm}  (candidates: {c})\nINTENDED SCENE: {IMG[nm]}\n\n")
    print(j,len(ps))
