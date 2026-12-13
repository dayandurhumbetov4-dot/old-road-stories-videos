import subprocess, sys, numpy as np
END=31.5
# (file, start, trim_from, dur, vol_db, fade_in, fade_out)
SRC=[('sfx/hope.mp3',0,0,END,-34,1.5,1.2),('sfx/wind2.mp3',0,0,13.3,-36,.8,.8),('sfx/snowstep1.mp3',0,2,6.3,-30,.3,.4),
     ('sfx/birds0.mp3',13.0,0,8.8,-38,.6,.8),('sfx/whoosh0.mp3',5.95,0,2.3,-20,0,.3),('sfx/glitch0.mp3',12.95,0,.9,-24,0,.2),
     ('sfx/boom1.mp3',21.3,0,2.2,-20,0,.8),('sfx/howl0.mp3',25.8,0,2.2,-24,.1,.9),('sfx/boom0.mp3',27.35,0,2.0,-17,0,1.0)]
def bg_filter(base):
    parts=[];labs=[]
    for i,(f,st,tf,d,v,fi,fo) in enumerate(SRC):
        ms=int(st*1000); parts.append(f"[{base+i}:a]aresample=48000,aformat=channel_layouts=stereo,atrim={tf}:{tf+d},asetpts=PTS-STARTPTS,volume={v}dB"+(f",afade=t=in:d={fi}" if fi else "")+f",afade=t=out:st={max(0,d-fo)}:d={fo},adelay={ms}|{ms}[b{i}]"); labs.append(f"[b{i}]")
    parts.append("".join(labs)+f"amix=inputs={len(SRC)}:normalize=0,apad=whole_dur={END},atrim=0:{END}[bg]")
    return ";".join(parts)
ins=sum([['-i',f] for f,*_ in SRC],[])
vo=f"[1:a]aresample=48000,aformat=channel_layouts=stereo,volume=2.0,adelay=400|400,apad=whole_dur={END},atrim=0:{END}"
if sys.argv[1]=='check':
    subprocess.run(['ffmpeg','-y','-v','error','-f','lavfi','-i','anullsrc=r=48000','-i','vo2.wav']+ins+['-filter_complex',vo+"[vo];"+bg_filter(2),'-map','[vo]','-ac','1','-ar','16000','vo_c.wav','-map','[bg]','-ac','1','-ar','16000','bg_c.wav'],check=True)
    rd=lambda f: np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-'],capture_output=True).stdout,np.float32)
    v,b=rd('vo_c.wav'),rd('bg_c.wav'); n=min(len(v),len(b)); w=8000; bad=[]
    for i in range(0,n-w,w):
        a=np.sqrt(np.mean(v[i:i+w]**2))+1e-9; c=np.sqrt(np.mean(b[i:i+w]**2))+1e-9
        if a>0.02 and 20*np.log10(a/c)<15: bad.append((i/16000,round(float(20*np.log10(a/c)),1)))
    print('bad:',bad)
else:
    subprocess.run(['ffmpeg','-y','-v','error','-i','video2_noaudio.mp4','-i','vo2.wav']+ins+['-filter_complex',vo+",asplit=2[v1][v2];"+bg_filter(2)+";[bg][v1]sidechaincompress=threshold=0.03:ratio=4:attack=20:release=300[bd];[v2][bd]amix=inputs=2:normalize=0,alimiter=limit=0.89[a]",
       '-map','0:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','RaisedByTales_StyleTest_2.mp4'],check=True)
