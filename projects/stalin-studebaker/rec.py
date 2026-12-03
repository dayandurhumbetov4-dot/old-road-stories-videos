import sys,subprocess
from playwright.sync_api import sync_playwright
html,out,dur=sys.argv[1],sys.argv[2],float(sys.argv[3]);fps=30;n=int(round(dur*fps))
p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','16','-pix_fmt','yuv420p',out],stdin=subprocess.PIPE)
with sync_playwright() as pw:
    b=pw.chromium.launch();pg=b.new_page(viewport={'width':1280,'height':720});pg.goto('file://'+html);pg.wait_for_timeout(300)
    for i in range(n):
        pg.evaluate(f'seek({i/fps})');p.stdin.write(pg.screenshot(type='jpeg',quality=92))
    b.close()
p.stdin.close();p.wait()
