"""Yekun montaj: səhnə klipləri (+ canlı kliplər) -> concat; səs: diktor + fon + hərəkət + zərbə + musiqi (sidechain)."""
import json,os,subprocess,glob,math
from sfxmix import gain
seq=json.load(open('seq.json'))
OKCLIPS=json.load(open('clips_ok.json'))  # {"a02":"vid_modal/a02_ltx13.mp4",...}
os.makedirs('scn',exist_ok=True)
def run(c): subprocess.run(c,check=True)
def dur(f): return float(subprocess.run(['ffprobe','-v','0','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
ENC=['-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-r','30','-an']
parts=[];t=0;CLIPT=[]
for i,s in enumerate(seq):
    out=f'scn/{i:03d}.mp4';d=s['dur']
    if s['kind']=='img':
        nm=s['name'];stills=sorted(glob.glob(f"clips/i_{nm}_*.mp4"))
        if nm in OKCLIPS:
            cl=OKCLIPS[nm];cd=min(dur(cl)-0.05,d)
            vf='scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720' if 'wan5' in cl else 'scale=1280:720:flags=lanczos'
            run(['ffmpeg','-v','error','-y','-i',cl,'-t',f'{cd:.3f}','-vf',vf+',fps=30,setsar=1']+ENC+['scn/tmp_a.mp4'])
            lst=['scn/tmp_a.mp4']
            rest=d-cd
            if rest>0.05:
                # still render's tail (continues Ken Burns of the same image)
                sd=sum(dur(x) for x in stills)
                run(['ffmpeg','-v','error','-y']+sum([['-i',x] for x in stills],[])+['-filter_complex',''.join(f'[{k}:v]' for k in range(len(stills)))+f'concat=n={len(stills)}:v=1[v];[v]trim=start={sd-rest:.3f},setpts=PTS-STARTPTS,fps=30,setsar=1[o]','-map','[o]']+ENC+['scn/tmp_b.mp4'])
                lst.append('scn/tmp_b.mp4')
            open('scn/l.txt','w').write(''.join(f"file '{os.path.basename(x)}'\n" for x in lst))
            run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','scn/l.txt']+ENC+['-t',f'{d:.3f}',out])
            CLIPT.append((nm,t,cd))
        else:
            run(['ffmpeg','-v','error','-y']+sum([['-i',x] for x in stills],[])+['-filter_complex',''.join(f'[{k}:v]' for k in range(len(stills)))+f'concat=n={len(stills)}:v=1,fps=30,setsar=1[o]','-map','[o]']+ENC+['-t',f'{d:.3f}',out])
    else:
        run(['ffmpeg','-v','error','-y','-i',s['src'],'-vf','fps=30,setsar=1']+ENC+['-t',f'{d:.3f}',out])
    s['T0']=t;t+=d;parts.append(out)
open('scn/all.txt','w').write(''.join(f"file '{os.path.basename(p)}'\n" for p in parts))
run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','scn/all.txt','-c','copy','scn/video.mp4'])
json.dump({'T':t,'clips':CLIPT,'t0':{s.get('name',f"#{i}"):s['T0'] for i,s in enumerate(seq)}},open('scn/times.json','w'),indent=0)
print('video',t,dur('scn/video.mp4'))
