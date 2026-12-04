import cv2,numpy as np,onnxruntime as ort,sys,subprocess
sess=ort.InferenceSession('/tmp/studer/midas.onnx',providers=['CPUExecutionProvider'])
def depth(img):
    x=cv2.resize(img,(256,256))[:,:,::-1].astype(np.float32)/255.
    x=(x-[0.485,0.456,0.406])/[0.229,0.224,0.225]
    d=sess.run(None,{sess.get_inputs()[0].name:x.transpose(2,0,1)[None].astype(np.float32)})[0][0]
    d=cv2.resize(d,(img.shape[1],img.shape[0]));d=(d-d.min())/(d.max()-d.min()+1e-6)
    return cv2.GaussianBlur(d,(0,0),6)
def render(src,out,dur,move='push',crop=0.0,shake=0,fps=30,W=1280,H=720,region=None,flat=False,hits=None):
    # hits: partlayış/top atəşi anları (san, klipin içində) — kamera həmin anda silkələnir və 0.6 san-da sönür; səs effekti də eyni anlara qoyulur
    img=cv2.imread(src)
    if crop:
        h,w=img.shape[:2];c=int(w*crop);r=int(h*crop);img=img[r:h-r,c:w-c]
    if region:
        h,w=img.shape[:2];x0,y0,x1,y1=region;img=img[int(y0*h):int(y1*h),int(x0*w):int(x1*w)]
    img=cv2.resize(img,(int(W*1.2),int(H*1.2)),interpolation=cv2.INTER_CUBIC)
    d=depth(img).astype(np.float32);h,w=d.shape
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    n=int(round(dur*fps))
    p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(fps),'-i','-','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
    dd=cv2.resize(d,(W,H))
    if flat: dd=np.full_like(dd,0.5)  # atlar/maşınlar: dərinliksiz sadə zoom/pan (şəkil əyilmir)
    rng=np.random.default_rng(1)
    for i in range(n):
        t=i/max(n-1,1); e=t*t*(3-2*t)
        if move=='push': z=1.0+0.06*e; zf=0.10*e; sx=0; sy=0
        elif move=='left': z=1.04; zf=0.03; sx=-40*(e-0.5); sy=0
        elif move=='right': z=1.04; zf=0.03; sx=40*(e-0.5); sy=0
        else: z=1.06-0.06*e; zf=0.08*(1-e); sx=0; sy=-15*(e-0.5)
        zz=z+zf*dd
        cx,cy=W/2,H/2
        mx=(xx-cx)/zz+cx - sx*dd ; my=(yy-cy)/zz+cy - sy*dd
        ox=(w-W)/2; oy=(h-H)/2
        jx=jy=0
        if hits:
            ts=i/fps; amp=sum((shake or 9)*np.exp(-(ts-h)/0.18) for h in hits if 0<=ts-h<0.6)
            if amp>0.3: jx,jy=rng.normal(0,amp,2)
        elif shake: amp=shake*max(0,np.sin(t*np.pi*6))**4; jx,jy=rng.normal(0,amp,2)
        f=cv2.remap(img,(mx+ox+jx).astype(np.float32),(my+oy+jy).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
        p.stdin.write(f.tobytes())
    p.stdin.close();p.wait()
if __name__=='__main__':
    a=sys.argv; render(a[1],a[2],float(a[3]),a[4],float(a[5]) if len(a)>5 else 0, float(a[6]) if len(a)>6 else 0)
