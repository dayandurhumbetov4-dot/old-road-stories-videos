import os,base64
from playwright.sync_api import sync_playwright
img=base64.b64encode(open('img/c30.jpg','rb').read()).decode()
H=f'''<html><body style="margin:0;width:1280px;height:720px;overflow:hidden;background:#000">
<div style="position:absolute;inset:0;background:url(data:image/jpeg;base64,{img}) 70% center/cover;filter:saturate(1.15) contrast(1.12)"></div>
<div style="position:absolute;inset:0;background:linear-gradient(90deg,rgba(10,6,2,.94) 0%,rgba(10,6,2,.75) 36%,rgba(0,0,0,0) 58%)"></div>
<div style="position:absolute;left:44px;top:50px;font:900 170px/0.9 'DejaVu Sans',sans-serif;color:#fff;letter-spacing:-3px;text-shadow:0 8px 0 #000">18</div>
<div style="position:absolute;left:44px;top:215px;font:900 92px/1 'DejaVu Sans',sans-serif;color:#fff;letter-spacing:-2px;text-shadow:0 7px 0 #000">&amp; DRAFTED</div>
<div style="position:absolute;left:50px;top:350px;background:#c41e16;color:#fff;font:900 74px/1 'DejaVu Sans',sans-serif;padding:10px 26px 14px;box-shadow:0 8px 0 #000;transform:rotate(-2deg)">1943</div>
<div style="position:absolute;left:50px;top:500px;font:900 52px 'DejaVu Sans',sans-serif;color:#f0c060;text-shadow:0 5px 0 #000">8 LETTERS HOME</div>
</body></html>'''
open('/tmp/claude-0/th.html','w').write(H)
with sync_playwright() as pw:
    b=pw.chromium.launch();pg=b.new_page(viewport={'width':1280,'height':720});pg.goto('file:///tmp/claude-0/th.html');pg.wait_for_timeout(300)
    os.makedirs('../../thumbnails',exist_ok=True);pg.screenshot(path='../../thumbnails/FrontlineDays_Drafted_GI.jpg',type='jpeg',quality=92);b.close()
