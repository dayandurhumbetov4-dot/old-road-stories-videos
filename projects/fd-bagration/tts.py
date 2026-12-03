import re,json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/kok/kokoro-v1.0.onnx','/home/claude/kok/voices-v1.0.bin')
P=open('script.txt').read().strip().split('\n\n')
SR=24000;out=[np.zeros(int(0.6*SR),np.float32)];starts=[];durs=[];t=0.6
for i,p in enumerate(P):
    sents=re.split(r'(?<=[.!?])\s+',p.strip());seg=[]
    for s in sents:
        a,sr=k.create(s,voice='am_fenrir',speed=0.95,lang='en-us');seg+= [a.astype(np.float32),np.zeros(int(0.28*SR),np.float32)]
    seg=np.concatenate(seg[:-1]);starts.append(round(t,3));durs.append(round(len(seg)/SR,3))
    out+=[seg,np.zeros(int(1.2*SR),np.float32)];t+=len(seg)/SR+1.2
    print(i,round(t,1),flush=True)
v=np.concatenate(out);sf.write('aud/vo.wav',v,SR)
json.dump({'starts':starts,'durs':durs,'voice_end':round(t-1.2,3)},open('aud/timeline.json','w'))
print('END',t)
