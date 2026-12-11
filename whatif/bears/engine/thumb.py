import sys, os, math, numpy as np, cairo, cv2
sys.path.insert(0, os.path.dirname(__file__))
from core import *
import scenes, gfx
import shots as SH
from shots import bear, kid, KID, GROUND
sf = surf(); g = cairo.Context(sf)
Ls = scenes.set_huckleberry(dark=0.35)
cam = Cam(t=0, Z=1.0)
back = [L for L in Ls if L.z >= .95]; front = [L for L in Ls if L.z < .95]
for L in back: L.draw(g, cam)
g.save(); cam.apply(g, 1.0)
# big standing bear behind, kid in front, surprised
bear(g, 1640, 0.0, 300, 'stand', eye='open', flip=True, y=GROUND + 20)
kid(g, 1270, u=112, pose=dict(arms=[[35, 25], [25, 15]], lean=-8), expr='surprised', look=.9, flip=False, y=GROUND + 20)
g.restore()
for L in front: L.draw(g, cam)
# dark left panel for text contrast
gr = cairo.LinearGradient(0, 0, 1100, 0); gr.add_color_stop_rgba(0, .02, .02, .05, .72); gr.add_color_stop_rgba(1, .02, .02, .05, 0)
g.set_source(gr); g.rectangle(0, 0, 1100, H); g.fill()
gfx.gtext(g, 'RAISED BY', 70, 400, 150, col=gfx.CREAMT, align='left', glow_r=24)
gfx.gtext(g, 'BEARS?', 60, 640, 250, col=gfx.ORANGE, align='left', glow_r=30)
gfx.gtext(g, '90 DAYS · NO FOOD', 76, 780, 62, col=gfx.CREAMT, align='left', glow_r=12, track=.04)
rgb, _ = to_np(sf)
out = post(rgb, fi=7, bars=0, grain=.012, bloom=.3)
img = (np.clip(out, 0, 1)[..., ::-1] * 255 + .5).astype(np.uint8)
cv2.imwrite(sys.argv[1] if len(sys.argv) > 1 else '/tmp/bear/thumb.jpg', img, [cv2.IMWRITE_JPEG_QUALITY, 92])
