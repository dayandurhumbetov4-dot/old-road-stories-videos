import re,json,os,hashlib,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/kok/kokoro-v1.0.onnx','/home/claude/kok/voices-v1.0.bin')
P=open('script.txt').read().strip().split('\n\n')
GAP=float(os.environ.get('GAP','1.2'))
SR=24000;os.makedirs('aud/par',exist_ok=True)
segs=[]
for i,p in enumerate(P):
    fn=f"aud/par/{i:02d}_{hashlib.md5(p.encode()).hexdigest()[:8]}.wav"
    if not os.path.exists(fn):
        seg=[]
        for s in re.split(r'(?<=[.!?])\s+',p.strip()):
            a,sr=k.create(s,voice='am_fenrir',speed=0.95,lang='en-us');seg+=[a.astype(np.float32),np.zeros(int(0.28*SR),np.float32)]
        sf.write(fn,np.concatenate(seg[:-1]),SR)
    segs.append(sf.read(fn,dtype='float32')[0]);print(i,flush=True)
out=[np.zeros(int(0.6*SR),np.float32)];starts=[];durs=[];t=0.6
for seg in segs:
    starts.append(round(t,3));durs.append(round(len(seg)/SR,3));out+=[seg,np.zeros(int(GAP*SR),np.float32)];t+=len(seg)/SR+GAP
sf.write('aud/vo.wav',np.concatenate(out),SR)
json.dump({'starts':starts,'durs':durs,'voice_end':round(t-GAP,3)},open('aud/timeline.json','w'))
print('END',t)
