import sys,subprocess,time
from playwright.sync_api import sync_playwright
html,out,dur=sys.argv[1],sys.argv[2],float(sys.argv[3]);fps=int(sys.argv[4]) if len(sys.argv)>4 else 30;n=int(round(dur*fps))
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r',str(fps),'-i','-','-vf','fps=30','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
t0=time.time()
with sync_playwright() as pw:
    b=pw.chromium.launch();pg=b.new_page(viewport={'width':1280,'height':720});pg.goto('file://'+html);pg.wait_for_timeout(300)
    for i in range(n):
        pg.evaluate(f'seek({i/fps})');p.stdin.write(pg.screenshot(type='jpeg',quality=88))
    b.close()
p.stdin.close();p.wait();print('fps',round(n/(time.time()-t0),1),file=sys.stderr)
