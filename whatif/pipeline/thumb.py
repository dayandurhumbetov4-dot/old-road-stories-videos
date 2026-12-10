import sys, cv2, numpy as np, cairocffi as cairo, math
sys.path.insert(0,'/tmp/wolf'); from chars import human, wolf
from render import text_c, AMBER
bg=cv2.imread('/tmp/wolf/bg/howl_night.jpg'); bg=cv2.resize(bg,(1280,720))
M=cv2.getRotationMatrix2D((640,360),0,1.25); bg=cv2.warpAffine(bg,M,(1280,720),borderMode=cv2.BORDER_REFLECT)
img=cv2.cvtColor(bg,cv2.COLOR_BGR2BGRA)
s=cairo.ImageSurface.create_for_data(memoryview(img.reshape(-1)),cairo.FORMAT_ARGB32,1280,720); cx=cairo.Context(s)
g=cairo.RadialGradient(640,360,200,640,360,800); g.add_color_stop_rgba(0,0,0,0,0); g.add_color_stop_rgba(1,0,0,0,0.6); cx.set_source(g); cx.paint()
wolf(cx,1000,760,2.1,'gray','howl',0.3)
human(cx,330,1180,3.3,'wildkid','stand',0.1,mood='surprised')
cx.save(); cx.translate(640,100); cx.rotate(-0.03)
text_c(cx,'RAISED BY',0,0,88,(1,1,1)); text_c(cx,'WOLVES?',0,135,128,AMBER)
cx.restore()
s.flush(); cv2.imwrite('/tmp/wolf/thumbnail.jpg',img[:,:,:3],[cv2.IMWRITE_JPEG_QUALITY,92])
