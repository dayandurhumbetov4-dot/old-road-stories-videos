"""H1-H14 fonlarını quran kod (ərəb məqamları, sözsüz kişi xoru). Lazımdır: fluidsynth, FluidR3_GM.sf2 (MIT), mido, numpy, scipy.

from oz_fonlar import piece; piece("H20","hicaz","a",ton=53,beat=1.0)  -> out/H20.mp3
Məqamlar: M, cümlələr: P. hum=daha sakit mırıltı, daf=yüngül dəf, amb=(təbiət faylı, başlanğıc saniyə).
"""
import numpy as np,mido,subprocess,sys,json,os
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve
SR=48000;SF='/usr/share/sounds/sf2/FluidR3_GM.sf2'
M=dict(hicaz=[0,100,390,500,700,800,1000],bayati=[0,150,300,500,700,800,1000],rast=[0,200,350,500,700,900,1050],nehavend=[0,200,300,500,700,800,1000],ecem=[0,200,400,500,700,900,1100],kurd=[0,100,300,500,700,800,1000],huseyni=[0,150,300,500,700,850,1000])
def c(m,d): o,k=divmod(d,7);return M[m][k]+1200*o
# cümlə: (pillə, zərb) ; None=nəfəs
P=dict(
 a=[[(4,3),(3,1),(2,2),(1,1),(0,5)],[(0,1),(1,1),(2,3),(3,1),(2,1),(1,2),(0,5)],[(4,2),(5,1),(4,3),(3,1),(2,1),(3,4)],[(2,2),(1,1),(2,1),(1,1),(0,6)]],
 b=[[(0,2),(2,1),(3,1),(4,5)],[(4,1),(5,2),(6,1),(5,1),(4,5)],[(7,4),(6,1),(5,1),(4,4)],[(3,2),(2,1),(1,2),(0,6)]],
 c=[[(2,4),(3,1),(2,1),(1,4)],[(1,2),(2,1),(1,1),(0,2),(-1,1),(0,5)],[(3,3),(4,1),(3,1),(2,4)],[(2,1),(1,3),(0,6)]],
 d=[[(0,5),(1,1),(0,4)],[(0,2),(2,2),(1,1),(0,5)],[(3,4),(2,1),(1,1),(2,4)],[(1,3),(-1,1),(0,6)]],
 e=[[(4,5),(5,1),(4,4)],[(4,1),(3,1),(4,1),(5,1),(4,2),(3,4)],[(3,2),(2,1),(3,1),(4,1),(2,5)],[(3,1),(2,2),(1,2),(0,6)]],
 f=[[(0,2),(1,1),(2,1),(3,1),(4,5)],[(7,3),(8,1),(7,2),(6,1),(5,1),(4,4)],[(5,1),(4,1),(3,2),(4,1),(3,1),(2,4)],[(4,1),(3,1),(2,1),(1,2),(0,6)]])
def chan(mid,ch,prog,ev):
    t=mido.MidiTrack();mid.tracks.append(t);z=[(0,mido.Message('program_change',channel=ch,program=prog))]
    for cc,v in ((101,0),(100,0),(6,12),(38,0),(91,0),(93,0)): z.append((0,mido.Message('control_change',channel=ch,control=cc,value=v)))
    z+=ev;z.sort(key=lambda x:x[0]);p=0
    for s,m in z:
        k=int(s*960);t.append(m.copy(time=k-p));p=k
def note(ev,ch,s,d,cent,vel,frm=None,vib=14,orn=False,amp=1):
    n=int(round(cent/100));off=cent-n*100;ev.append((s,mido.Message('note_on',channel=ch,note=n,velocity=vel)));ev.append((s+d,mido.Message('note_off',channel=ch,note=n)))
    for t in np.arange(0,d+.9,.02):
        x=off
        if frm is not None: x+=(frm-cent)*(.5+.5*np.cos(np.pi*min(t/.22,1)))
        if orn and .55<t<.85: x+=orn*np.sin(np.pi*(t-.55)/.3)
        x+=vib*np.sin(2*np.pi*5.1*t)*np.clip((t-.7)/.8,0,1)
        ev.append((s+t,mido.Message('pitchwheel',channel=ch,pitch=int(np.clip(x/1200*8191,-8191,8191)))))
        e=np.clip(t/.35,0,1)*np.clip((d+.5-t)/.8,0,1);ev.append((s+t,mido.Message('control_change',channel=ch,control=11,value=int(np.clip(127*amp*(.35+.65*e)*(e>0),0,127)))))
def render(mid,f):
    mid.save(f+'.mid');subprocess.run(['fluidsynth','-ni','-q','-R','0','-C','0','-g','0.6','-r',str(SR),'-F',f+'.wav',SF,f+'.mid'],check=True,capture_output=True)
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f+'.wav','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(np.float64);os.remove(f+'.wav');os.remove(f+'.mid');return x
rng=np.random.default_rng(7)
def ir(rt):
    n=int(rt*1.2*SR);t=np.arange(n)/SR;o=0
    for lo,hi,k in((90,500,1.),(500,1500,.75),(1500,4500,.4)):
        o=o+sosfilt(butter(2,[lo,hi],'bandpass',fs=SR,output='sos'),rng.standard_normal(n))*10**(-3*t/(rt*k))*(1.2 if lo<500 else .7)
    o[:int(.02*SR)]*=.2;return o/np.sqrt((o**2).sum())
def piece(kod,maq,ph,ton,beat,prog=53,oct2=False,daf=False,amb=None,ambdb=-14,rest=3.5,wet=.62,rt=4.6,L=165,hum=False,seed=1):
    r=np.random.default_rng(seed);mid=mido.MidiFile(ticks_per_beat=480);mid.tracks.append(mido.MidiTrack([mido.MetaMessage('set_tempo',tempo=500000)]))
    L1,L2,D=[],[],[[],[],[]];s=5.;i=0;order=[0,1,0,3,2,1,2,3];dr=[]
    while s<L-14:
        p=P[ph][order[i%8]];prev=None;t0=s
        for j,(g,b) in enumerate(p):
            d=b*beat*r.uniform(.94,1.08);ce=ton*100+c(maq,g);k=(i+j)%2;ev=(L1,L2)[j%2]
            note(ev,j%2,s,d*.98,ce,72,prev,orn=(120 if b>=3 and r.random()<.45 else 0),amp=.95 if j else .85);s+=d;prev=ce
        dr.append((t0,s,order[i%8]==2));s+=rest*beat*r.uniform(.85,1.3);i+=1
    end=s+4
    # zümzümə (dəm): tonika + kvinta, nəfəslərlə növbəli
    q=0;t=0.
    while t<end-6:
        d=r.uniform(10,14);B=any(a<=t+d/2<=b and z for a,b,z in dr);hi=c(maq,3 if B else 4)-1200
        note(D[q%2],2+q%2,t,d,ton*100-1200 if ton-12>=38 else ton*100,58,vib=5,amp=.8);note(D[2],4+q%2,t+.6,d-.8,ton*100+hi,50,vib=5,amp=.62);t+=d-1.6;q+=1
    chan(mid,0,prog,L1);chan(mid,1,prog,L2);x=render(mid,f'/tmp/{kod}l')
    mz=mido.MidiFile(ticks_per_beat=480);mz.tracks.append(mido.MidiTrack([mido.MetaMessage('set_tempo',tempo=500000)]));chan(mz,0,52,L1);chan(mz,1,52,L2);xa=render(mz,f'/tmp/{kod}a')
    m2=mido.MidiFile(ticks_per_beat=480);m2.tracks.append(mido.MidiTrack([mido.MetaMessage('set_tempo',tempo=500000)]))
    for ch,e in((2,D[0]),(3,D[1])):chan(m2,ch,52,e)
    for ch in(4,5):chan(m2,ch,53,[z for z in D[2] if z[1].channel==ch])
    y=render(m2,f'/tmp/{kod}d');n=int((end+4)*SR);fit=lambda a:np.pad(a[:n],(0,max(0,n-len(a))));x,y,xa=fit(x),fit(y),fit(xa)
    R=lambda a:np.sqrt((a[abs(a)>1e-4]**2).mean()+1e-12)
    lp=lambda a,f:sosfilt(butter(2,f,fs=SR,output='sos'),a)
    x=lp(x/R(x)+(0 if hum else .4)*xa/R(xa),1500 if hum else 2600);y=lp(y/R(y),900)*.6
    m=x+y
    if hum: m=x*.45+y*1.1
    I=ir(rt);w=fftconvolve(m,I)[:n];m=(1-wet)*m+wet*w*R(m)/R(w)
    if daf:
        g=np.zeros(n);tt=np.arange(int(.7*SR))/SR;dum=np.sin(2*np.pi*(78*tt+6*(1-np.exp(-tt*25))/25*4))*np.exp(-tt*8)*np.clip(tt/.006,0,1);nz=rng.standard_normal(len(tt));tek=sosfilt(butter(2,[300,900],'bandpass',fs=SR,output='sos'),nz)*np.exp(-tt*22)*.35
        bt=beat*4;t=9.
        while t<end-10:
            for o,h,v in((0,dum,1),(.375,tek,.5),(.5,dum,.6),(.75,tek,.45)):
                k=int((t+o*bt+r.normal(0,.008))*SR);g[k:k+len(h)]+=h[:n-k]*v*r.uniform(.8,1)
            t+=bt
        g=.6*g+.4*fftconvolve(g,ir(1.6))[:n];m=m+g/np.abs(g).max()*daf
    if amb:
        f,b=amb;a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(b),'-t',str(n/SR+4),'-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).astype(np.float64)
        k=3*SR
        while len(a)<n:
            u=np.linspace(0,1,k);a=np.concatenate([a[:-k],a[-k:]*(1-u)+a[:k]*u,a[k:]])
        a=sosfilt(butter(2,90,'highpass',fs=SR,output='sos'),a[:n]);m=m+a/R(a)*R(m)*10**(ambdb/20)
    F=int(2.5*SR);m[:F]*=np.linspace(0,1,F);m[-2*F:]*=np.linspace(1,0,2*F)**1.5
    m=m/np.abs(m).max()*.7;m.astype(np.float32).tofile(f'/tmp/{kod}.f32')
    subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i',f'/tmp/{kod}.f32','-af','loudnorm=I=-20:TP=-2:LRA=9','-ar',str(SR),'-b:a','96k',f'out/{kod}.mp3'],check=True);os.remove(f'/tmp/{kod}.f32');return kod,round(n/SR)
