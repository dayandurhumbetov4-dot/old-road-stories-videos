"""Səs miksi (Səs üslubu A): diktor x2, kadra uyğun fon, hərəkət yalnız canlı kliplərdə, zərbələr silkələnmə anlarında,
musiqi yalnız vacib anlarda (musicplan.py, yumşaq sidechain yalnız diktordan). music_only.wav ayrıca yazılır."""
import json,subprocess,sys
sys.path.insert(0,'../_lib')
from sfxmix import gain
from musicplan import music_filter,SC,check_levels
tm=json.load(open('scn/times.json'));T=tm['T'];T0=tm['t0']
seq=json.load(open('seq.json'));St=json.load(open('aud/timeline.json'))['starts']
X='sfx/'
W=X+'wind.mp3';BL=X+'fs_679941.mp3';R=X+'rain.mp3';WV=X+'waves.mp3';SH=X+'ship.mp3';CR=X+'crowd.mp3';CL=X+'fs_790232.mp3'
BI=X+'birds.mp3';FF=X+'fs_404334.mp3';WF=X+'fs_320788.mp3';TR=X+'train.mp3';FI=X+'fire.mp3';CH=X+'cheer.mp3';CT=X+'fs_438140.mp3';MG=X+'mg.mp3'
G={CL:'z01 z05 a02 a10 a12 b10 b14 c08 c11 c12 c15 c40 c41 d11 d12 d13 d22 d23 d24 d33 d34 d41',
   CR:'z02 a03 a07 a08 a11 b08 b13 c06 d35 d37',
   BI:'z03 b01 b03 b04 b05 b06 b07 b11 b12 c17 c19 c20 c21 c22 c23 c24 c25 c26 c27 c28 d18 d20 d21 d36 d39 d40',
   W:'z04 a04 a05 a06 a09 b02 c18 c33 c34 d14 d15 d16 d17 d27 d32 d38 d42 d43',
   SH:'c04 c05', WV:'c02 c16 c26x d26 d28 d29', TR:'c01 d30 d31', R:'c07 c09 c10 c36 c37 c38 c39',
   FF:'c29 c30 c32 d03', MG:'c31', WF:'d02 d04 d08 d10', BL:'d01 d05 d06 d07 d09', FI:'c35', CH:'d19', CT:'d25'}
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
MOVE={'c05':(WV,'detal'),'c35':(FI,'detal'),'d05':(X+'fs_18770.mp3','hereket'),'a05':(X+'steps.mp3','hereket'),'d07':(X+'snowsteps.mp3','hereket'),'d03':(BL,'detal')}
for nm,st,cd in tm['clips']:
    if nm in MOVE: fx.append(add(MOVE[nm][0],st,cd,MOVE[nm][1],0.4,0.5))
HITS=json.load(open('hits.json'))  # {"d03":[...],...} klip/kadr daxili saniyələr
for nm,hs in HITS.items():
    if nm not in T0: continue
    for j,h in enumerate(hs):
        fx.append(add([X+'fs_869468.mp3',X+'fs_165909.mp3'][j%2],T0[nm]+h-0.05,3.0,'zerbe',0.02,0.8,loop=False))
M=X+'m_'
cues=[dict(at=0.0,dur=30,file=M+'Darkness_Speaks.mp3'),
 dict(at=St[3]-1,dur=22,file=M+'Americana.mp3',ss=2),
 dict(at=St[7],dur=30,file=M+'Rising_Tide.mp3'),
 dict(at=St[13],dur=25,file=M+'Heavy_Interlude.mp3'),
 dict(at=St[17],dur=35,file=M+'Lightless_Dawn.mp3',ss=5),
 dict(at=St[21],dur=25,file=X+'Heroic_Age.mp3'),
 dict(at=St[27]-1,dur=T-St[27]+1,file=M+'Sad_Trio.mp3')]
for a,b in zip(cues,cues[1:]): assert b['at']-(a['at']+a['dur'])>=30,(a['at'],b['at'])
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
