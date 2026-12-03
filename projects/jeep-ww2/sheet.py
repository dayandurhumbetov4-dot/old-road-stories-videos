import sys,subprocess
d=sys.argv[1];names=sys.argv[3:];o=sys.argv[2]
for k in range(0,len(names),12):
    grp=names[k:k+12]
    if len(grp)==1: grp=grp*2
    args=[];[args.extend(['-i',f'{d}/{n}.jpg']) for n in grp]
    fc=''.join(f"[{i}]scale=420:236,drawtext=text={n}:x=6:y=6:fontsize=22:fontcolor=yellow:box=1:boxcolor=black@0.6[v{i}];" for i,n in enumerate(grp))
    fc+=''.join(f'[v{i}]' for i in range(len(grp)))+f"xstack=inputs={len(grp)}:layout="+'|'.join(f'{(i%4)*420}_{(i//4)*236}' for i in range(len(grp)))+":fill=black"
    subprocess.run(['ffmpeg','-v','error','-y',*args,'-filter_complex',fc,'-frames:v','1',f'{o}{k//12}.jpg'])
