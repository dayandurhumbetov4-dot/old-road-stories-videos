import subprocess, sys, numpy as np
END=45.0
# (file, start, trim_from, dur, vol_db, fade_in, fade_out)
SRC=[('sfx/vigil.mp3',0,0,30.8,-33,1.0,1.2),('sfx/hope.mp3',29.8,0,15.2,-34,1.5,.4),('sfx/wind2.mp3',0,0,9.0,-36,.6,.8),
     ('sfx/howl0.mp3',7.5,0,1.7,-24,.1,.6),('sfx/boom0.mp3',8.65,0,1.2,-18,0,.6),('sfx/howl0.mp3',8.9,0,2.6,-33,0,1.0),
     ('sfx/whoosh0.mp3',16.4,0,1.2,-20,0,.3),('sfx/howl2.mp3',29.1,0,1.9,-24,.1,.6),('sfx/boom1.mp3',30.2,0,1.6,-22,0,.6),('sfx/whoosh2.mp3',38.15,0,0.7,-28,0,.3)]
def bg_filter(base):
    parts=[];labs=[]
    for i,(f,st,tf,d,v,fi,fo) in enumerate(SRC):
        ms=int(st*1000); parts.append(f"[{base+i}:a]aresample=48000,aformat=channel_layouts=stereo,atrim={tf}:{tf+d},asetpts=PTS-STARTPTS,volume={v}dB"+(f",afade=t=in:d={fi}" if fi else "")+f",afade=t=out:st={max(0,d-fo)}:d={fo},adelay={ms}|{ms}[b{i}]"); labs.append(f"[b{i}]")
    parts.append("".join(labs)+f"amix=inputs={len(SRC)}:normalize=0,apad=whole_dur={END},atrim=0:{END}[bg]")
    return ";".join(parts)
ins=sum([['-i',f] for f,*_ in SRC],[])
vo=f"[1:a]aresample=48000,aformat=channel_layouts=stereo,volume=2.0,adelay=300|300,apad=whole_dur={END},atrim=0:{END}"
if sys.argv[1]=='check':
    subprocess.run(['ffmpeg','-y','-v','error','-f','lavfi','-i','anullsrc=r=48000','-i','vo3.wav']+ins+['-filter_complex',vo+"[vo];"+bg_filter(2),'-map','[vo]','-ac','1','-ar','16000','vo_c.wav','-map','[bg]','-ac','1','-ar','16000','bg_c.wav'],check=True)
    rd=lambda f: np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-'],capture_output=True).stdout,np.float32)
    v,b=rd('vo_c.wav'),rd('bg_c.wav'); n=min(len(v),len(b)); w=8000; bad=[]
    for i in range(0,n-w,w):
        a=np.sqrt(np.mean(v[i:i+w]**2))+1e-9; c=np.sqrt(np.mean(b[i:i+w]**2))+1e-9
        if a>0.02 and 20*np.log10(a/c)<15: bad.append((i/16000,round(float(20*np.log10(a/c)),1)))
    print('bad:',bad)
else:
    subprocess.run(['ffmpeg','-y','-v','error','-i','short_noaudio.mp4','-i','vo3.wav']+ins+['-filter_complex',vo+",asplit=2[v1][v2];"+bg_filter(2)+";[bg][v1]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=300[bd];[v2][bd]amix=inputs=2:normalize=0,alimiter=limit=0.89[a]",
       '-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','RaisedByTales_Short_WolfBoy.mp4'],check=True)
