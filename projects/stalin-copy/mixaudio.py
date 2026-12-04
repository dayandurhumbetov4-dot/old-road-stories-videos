"""Səs miksi: diktor x2, fon (kadra uyğun), hərəkət yalnız canlı kliplərdə, zərbə c07-də, musiqi sidechain."""
import json,subprocess
from sfxmix import gain
tm=json.load(open('scn/times.json'));T=tm['T'];T0=tm['t0']
seq=json.load(open('seq.json'))
W='sfx/wind.mp3';F='sfx/factory.mp3';C='sfx/fs_438140.mp3';K='sfx/fs_790232.mp3';R='sfx/rain.mp3';S='sfx/waves.mp3'
B='sfx/fs_679941.mp3';L='sfx/fs_765962.mp3';CR='sfx/crowd.mp3';SH='sfx/fs_18770.mp3';TR='sfx/train.mp3';SI='sfx/fs_607382.mp3'
AMB={'z01':W,'z02':W,'z03':C,'z04':F,'a01':C,'a02':W,'a03':F,'a04':K,'a05':K,'a06':F,'a07':K,'a08':S,'a09':W,'a10':F,'a11':W,'a12':W,
'a13':CR,'a14':S,'a15':F,'a16':F,'a17':W,'a18':W,'a19':SH,'a20':K,'a21':F,'a22':W,'a23':F,'a24':W,'b01':W,'b02':L,'b03':W,'b04':S,
'b05':L,'b06':F,'b07':CR,'b08':B,'b09':W,'b10':F,'b11':F,'b12':W,'b13':W,'b14':W,'b15':C,'b16':K,'b17':W,'b18':W,'b19':F,'b20':R,
'b21':R,'b22':R,'b23':R,'b24':W,'b25':W,'b26':W,'c01':W,'c02':W,'c03':B,'c04':B,'c05':B,'c06':B,'c07':SI,'c08':W,'c09':F,'c10':W,
'c11':F,'c12':K,'c13':F,'c14':K,'c15':F,'c16':F,'c17':L,'c18':F,'c19':C,'c20':W,'c21':W,'c22':W,'c23':W,'d01':C,'d02':C,'d03':K,
'd04':C,'d05':TR,'d06':K,'d07':W,'d08':W,'d09':K,'d10':W,'d11':W,'d12':W,'d13':F,'d14':W,'d15':W,'d16':W,'d17':W,'d18':F,'d19':K,
'd20':W,'d21':K,'d22':W,'d23':W,'d24':W,'d25':W,'d26':W}
# fon seqmentləri (ardıcıl eyni fayl birləşir; kartlar/xəritələr fonu kəsir)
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
MOVE={'a02':'sfx/hooves.mp3','a12':'sfx/fs_511766.mp3','b15':'sfx/truck.mp3','c19':'sfx/truck.mp3','z01':'sfx/fs_511766.mp3',
      'c04':'sfx/truck.mp3','b12':'sfx/truck.mp3','b23':'sfx/truck.mp3','d04':'sfx/fs_511766.mp3'}
for nm,st,cd in tm['clips']:
    if nm in MOVE: fx.append(add(MOVE[nm],st,cd,'hereket',0.4,0.5))
c7=T0['c07']
for j,h in enumerate([0.8,2.6,4.4]):
    fx.append(add(['sfx/fs_869468.mp3','sfx/fs_165909.mp3'][j%2],c7+h-0.05,3.0,'zerbe',0.02,0.8,loop=False))
# musiqi
M=['sfx/m_Echoes_of_Time.mp3','sfx/m_Stormfront.mp3','sfx/m_Lost_Frontier.mp3']
mi=len(ins)//1
for m in M: ins+=['-i',m]
b0=n+1
flt.append(f'[{b0}:a][{b0+1}:a]acrossfade=d=4[m1];[m1][{b0+2}:a]acrossfade=d=4,aresample=48000,aformat=channel_layouts=stereo,atrim=0:{T:.3f},afade=t=in:d=1.5,afade=t=out:st={T-5:.3f}:d=5,volume=0.35[mus]')
flt.append(f'[0:a]aresample=48000,pan=stereo|c0=c0|c1=c0,volume=2.0,asplit=2[vo][vok]')
flt.append(f'{"".join(fx)}amix=inputs={len(fx)}:normalize=0:duration=longest,atrim=0:{T:.3f},asplit=2[fx][fxk]')
flt.append('[vok][fxk]amix=inputs=2:normalize=0,volume=3[key]')
flt.append('[mus][key]sidechaincompress=threshold=0.015:ratio=10:attack=10:release=500[md]')
flt.append(f'[vo][fx][md]amix=inputs=3:normalize=0:duration=first,apad,atrim=0:{T:.3f},alimiter=limit=0.95[o]')
cmd=['ffmpeg','-v','error','-y','-i','aud/vo.wav']+ins+['-filter_complex',';'.join(flt),'-map','[o]','-c:a','pcm_s16le','aud/mix.wav']
subprocess.run(cmd,check=True)
print(subprocess.run(['ffmpeg','-i','aud/mix.wav','-af','volumedetect','-f','null','-'],capture_output=True,text=True).stderr.split('\n')[-4:])
