"""3D yoxlaması: hər clips/i*.mp4 üçün ilk|orta|son kadr yan-yana -> qa3d/sheet_XX.jpg (hər vərəqdə 6 klip).
usage: python3 qa3d.py   -> sonra hər vərəqi Read ilə aç; forma dəyişən klipi flat=True ilə yenidən render et."""
import glob,os,subprocess
cl=sorted(glob.glob('clips/i*.mp4')); os.makedirs('qa3d',exist_ok=True); rows=[]
for c in cl:
    n=c.split('/')[-1][:-4]; o=f'qa3d/{n}.jpg'
    d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',c],capture_output=True,text=True).stdout or 1)
    ins=sum([['-ss',str(t),'-i',c] for t in (0.05,d/2,max(d-0.1,0))],[])
    subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex','[0:v]scale=400:-1[a];[1:v]scale=400:-1[b];[2:v]scale=400:-1[c];[a][b][c]hstack=3,drawtext=text=%s:x=8:y=8:fontsize=22:fontcolor=yellow:box=1:boxcolor=black'%n,'-frames:v','1',o])
    rows.append(o)
for k in range(0,len(rows),6):
    g=rows[k:k+6]; ins=sum([['-i',x] for x in g],[])
    subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',''.join(f'[{i}:v]' for i in range(len(g)))+f'vstack={len(g)}' if len(g)>1 else 'null','-frames:v','1',f'qa3d/sheet_{k//6:02d}.jpg'])
print(len(cl),'klip,',(len(rows)+5)//6,'vərəq -> qa3d/')
