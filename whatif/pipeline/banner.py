import sys, math, cv2, numpy as np, cairocffi as cairo
sys.path.insert(0,'/tmp/wolf'); from chars import human, wolf, OUT
from render import ext
W,H=2560,1440
bg=cv2.imread('/tmp/wolf/bannerbg.jpg'); s=2944/bg.shape[1]
bg=cv2.resize(bg,(2944,int(bg.shape[0]*s)),interpolation=cv2.INTER_CUBIC)
my=int(392*s); pad=700-my+0
bg=cv2.copyMakeBorder(bg,max(pad,0),0,0,0,cv2.BORDER_REFLECT)
x0=int(965*s)-1280; bg=bg[:H, x0:x0+W]
if bg.shape[0]<H: bg=cv2.copyMakeBorder(bg,0,H-bg.shape[0],0,0,cv2.BORDER_REFLECT)
img=cv2.cvtColor(bg,cv2.COLOR_BGR2BGRA)
sf=cairo.ImageSurface.create_for_data(memoryview(img.reshape(-1)),cairo.FORMAT_ARGB32,W,H); cx=cairo.Context(sf)
def text(s,x,y,size,fill,stroke=None,lw=10,font='DejaVu Sans'):
    cx.select_font_face(font,cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); cx.set_font_size(size)
    e=ext(cx,s); px=x-e.width/2-e.x_bearing
    cx.move_to(px,y); cx.text_path(s)
    if stroke: cx.set_source_rgb(*stroke); cx.set_line_width(lw); cx.set_line_join(cairo.LINE_JOIN_ROUND); cx.stroke_preserve()
    cx.set_source_rgb(*fill); cx.fill()
    return e.width
NAVY=(0.07,0.1,0.2); AMB=(0.98,0.78,0.3)
# ayın üstündə başlıq
text('RAISED BY TALES',1280,640,112,NAVY,(1,0.97,0.88),12)
text('What if YOU were raised by wild animals?',1280,712,44,(1,1,1),NAVY,9)
# Subscribe düyməsi
bw,bh=520,84; bx,by=1280-bw/2,748
r=42; cx.new_sub_path(); cx.arc(bx+bw-r,by+r,r,-math.pi/2,math.pi/2); cx.arc(bx+r,by+r,r,math.pi/2,1.5*math.pi); cx.close_path()
cx.set_source_rgb(0.86,0.1,0.1); cx.fill_preserve(); cx.set_source_rgb(1,1,1); cx.set_line_width(5); cx.stroke()
# zəng ikonu
bxi,byi=bx+64,by+42
cx.set_source_rgb(1,1,1); cx.move_to(bxi-24,byi+16); cx.curve_to(bxi-20,byi-30,bxi+20,byi-30,bxi+24,byi+16); cx.close_path(); cx.fill()
cx.arc(bxi,byi+22,7,0,2*math.pi); cx.fill()
cx.select_font_face('DejaVu Sans',cairo.FONT_SLANT_NORMAL,cairo.FONT_WEIGHT_BOLD); cx.set_font_size(48)
cx.move_to(bx+112,by+60); cx.text_path('SUBSCRIBE'); cx.fill()
text('New story every week',1280,by+bh+50,34,AMB,NAVY,8)
# personajlar (təhlükəsiz zonanın kənarında) + altlarında qaya
cx.set_source_rgb(0.06,0.07,0.13)
for (a,b,c) in ((430,900,925),(1760,2080,925)):
    cx.move_to(a,c+20); cx.curve_to(a+40,c-25,b-40,c-30,b,c+20); cx.line_to(b,c+60); cx.line_to(a,c+60); cx.close_path(); cx.fill()
wolf(cx,660,925,1.05,'gray','howl',0.3)
human(cx,1920,925,1.45,'wildkid','crouch',0.2,face=-1,mood='surprised')
sf.flush(); cv2.imwrite('/tmp/wolf/banner.jpg',img[:,:,:3],[cv2.IMWRITE_JPEG_QUALITY,92])
# önizləmə: telefon (1546x423) və TV zonası
p=img[:,:,:3].copy(); cv2.rectangle(p,(507,508),(2053,931),(0,255,0),6)
cv2.imwrite('/tmp/wolf/banner_prev.jpg',cv2.resize(p,(1280,720)))
cv2.imwrite('/tmp/wolf/banner_phone.jpg',img[508:931,507:2053,:3])
