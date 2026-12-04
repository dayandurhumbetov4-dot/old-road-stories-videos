import cv2,numpy as np,sys,glob
def edge(lines):
    n=0
    for L in lines:
        if L.std()<10 and (L.mean()>195 or L.mean()<30): n+=1
        else: break
    return n
def trim(path):
    im=cv2.imread(path);h,w=im.shape[:2];g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32)
    t=edge([g[i] for i in range(h//8)]);b=edge([g[h-1-i] for i in range(h//8)])
    l=edge([g[:,i] for i in range(w//8)]);r=edge([g[:,w-1-i] for i in range(w//8)])
    sides=sum(x>=2 for x in (t,b,l,r))
    if sides<2: return 0
    m=max(t,b,l*h/w,r*h/w)
    my=int(m)+6;mx=int(my*w/h)
    c=im[my:h-my,mx:w-mx];cv2.imwrite(path,cv2.resize(c,(w,h),interpolation=cv2.INTER_CUBIC),[cv2.IMWRITE_JPEG_QUALITY,95]);return (t,b,l,r)
for p in sorted(glob.glob(sys.argv[1]+'/*.jpg')):
    m=trim(p)
    if m: print(p,m)
