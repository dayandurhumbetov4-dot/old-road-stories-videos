"""Səs miksi (Səs üslubu A): diktor x2, kadra uyğun fon, hərəkət yalnız canlı kliplərdə, zərbələr d14 silkələnmə anlarında,
musiqi yalnız vacib anlarda (musicplan.py, yumşaq sidechain yalnız diktordan). music_only.wav ayrıca yazılır."""
import json,subprocess,sys
sys.path.insert(0,'../_lib')
from sfxmix import gain
from musicplan import music_filter,SC,check_levels
tm=json.load(open('scn/times.json'));T=tm['T'];T0=tm['t0']
seq=json.load(open('seq.json'));St=json.load(open('aud/timeline.json'))['starts']
X='sfx/'
CT=X+'fs_438140.mp3';CR=X+'crowd.mp3';F=X+'factory.mp3';W=X+'wind.mp3';BI=X+'birds.mp3';CL=X+'fs_790232.mp3';RT=X+'fs_405051.mp3'
OF=X+'fs_843683.mp3';WV=X+'waves.mp3';SH=X+'ship.mp3';TR=X+'train.mp3';SI=X+'fs_607382.mp3';PL=X+'plane.mp3';LA=X+'fs_765962.mp3'
G={CT:'a01 z04 b01 d04 d05 d07 b09 e16 e10 c04 z05 d15',
   CR:'z01 z02 b13 d03 e06 e07 b06 b07 c11 d20 c10 e11 e18',
   F:'a02 a03 a07 a12 a14 a17 a20 b11 c07 c09 c13 d10 a19 d09 d13 d18 c01',
   W:'a06 a08 a09 a11 a18 b10 c08 c12 c14 c18 d08 d12 d16 d19 e02 e13 e19 a05 e14',
   BI:'a10 b02 b04 b05 b15 c02 c06 d01 d06 d17 e05 e08 e09 e17 c19',
   CL:'a04 a15 b08 b12 c17 e01 e04 c21 d02 a16 c20 e12 e15',
   OF:'c16', RT:'z03 c05 b14', WV:'c03', TR:'a21 b16', PL:'e03', LA:'a13 c15 d11 b03',SI:'d14'}
AMB={n:f for f,v in G.items() for n in v.split()}
segs=[]
for i,s in enumerate(seq):
    a=sum(x['dur'] for x in seq[:i]);b=a+s['dur']
    f=AMB.get(s.get('name')) if s['kind']=='img' else None
    if segs and segs[-1][2]==f and abs(segs[-1][1]-a)<0.01: segs[-1][1]=b
    else: segs.append([a,b,f])
ins=[];flt=[];n=0
def add(f,st,d,kind,fi=0.8,fo=0.8,loop=True):
    global n
    g=gain(f,kind);ins.extend((['-stream_loop','-1'] if loop else [])+['-i',f]);n+=1;k=n
    flt.append(f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{d:.3f},afade=t=in:d={fi},afade=t=out:st={max(0,d-fo):.3f}:d={fo},volume={g},adelay={int(st*1000)}|{int(st*1000)}[x{k}]')
    return f'[x{k}]'
fx=[]
for a,b,f in segs:
    if f and b-a>0.3: fx.append(add(f,a,b-a,'fon',1.0,1.0))
MOVE=json.load(open('move.json'))  # {"c01":["sfx/truck.mp3","hereket"],...}
for nm,st,cd in tm['clips']:
    if nm in MOVE: fx.append(add(MOVE[nm][0],st,cd,MOVE[nm][1],0.4,0.5))
HITS=json.load(open('hits.json'))
for nm,hs in HITS.items():
    if nm not in T0: continue
    for j,h in enumerate(hs):
        fx.append(add([X+'fs_869468.mp3',X+'fs_165909.mp3'][j%2],T0[nm]+h-0.05,3.0,'zerbe',0.02,0.8,loop=False))
M=X+'m_'
cues=[dict(at=0.0,dur=30,file=M+'Investigations.mp3'),
 dict(at=St[2]-1,dur=22,file=M+'Night_on_the_Docks_-_Sax.mp3',ss=2),
 dict(at=St[6]-1,dur=22,file=M+'Sneaky_Snitch.mp3'),
 dict(at=St[10]-1,dur=24,file=M+'Hot_Swing.mp3'),
 dict(at=St[13]-1,dur=30,file=M+'Movement_Proposition.mp3'),
 dict(at=St[17]-1,dur=28,file=M+'Rising_Game.mp3'),
 dict(at=St[20],dur=25,file=M+'Ghost_Story.mp3',ss=3),
 dict(at=St[23]-1,dur=25,file=M+'Wholesome.mp3',ss=4),
 dict(at=St[26]-1,dur=T-St[26]+1,file=M+'Ascending_the_Vale.mp3')]
for a,b in zip(cues,cues[1:]): assert b['at']-(a['at']+a['dur'])>=30,(a['at'],b['at'])
print('musiqi payı',round(sum(c['dur'] for c in cues)/T*100),'%')
json.dump(cues,open('aud/music_cues.json','w'),indent=0)
mf,mins=music_filter(cues,T,n+1)
ins+=mins;flt.append(mf)
flt.append('[0:a]aresample=48000,pan=stereo|c0=c0|c1=c0,volume=2.0,asplit=2[vo][vok]')
flt.append(f'{"".join(fx)}amix=inputs={len(fx)}:normalize=0:duration=longest,atrim=0:{T:.3f}[fx]')
flt.append(f'[music][vok]{SC}[md0];[md0]asplit=2[md][mo]')
flt.append(f'[vo][fx][md]amix=inputs=3:normalize=0:duration=first,apad,atrim=0:{T:.3f},alimiter=limit=0.95[o]')
cmd=['ffmpeg','-v','error','-y','-i','aud/vo.wav']+ins+['-filter_complex',';'.join(flt),'-map','[o]','-c:a','pcm_s16le','aud/mix.wav','-map','[mo]','-c:a','pcm_s16le','aud/music_only.wav']
subprocess.run(cmd,check=True)
print(subprocess.run(['ffmpeg','-i','aud/mix.wav','-af','volumedetect','-f','null','-'],capture_output=True,text=True).stderr.split('\n')[-4:])
check_levels(cues,'aud/music_only.wav')
