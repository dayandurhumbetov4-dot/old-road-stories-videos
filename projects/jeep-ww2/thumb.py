import os,base64
from playwright.sync_api import sync_playwright
img=base64.b64encode(open('img/a01.jpg','rb').read()).decode()
H=f'''<html><body style="margin:0;width:1280px;height:720px;overflow:hidden;background:#000">
<div style="position:absolute;inset:0;background:url(data:image/jpeg;base64,{img}) center/cover;filter:saturate(1.15) contrast(1.1)"></div>
<div style="position:absolute;inset:0;background:linear-gradient(90deg,rgba(10,6,2,.92) 0%,rgba(10,6,2,.7) 38%,rgba(0,0,0,0) 62%)"></div>
<div style="position:absolute;left:44px;top:60px;font:900 150px/0.92 'DejaVu Sans',sans-serif;color:#fff;letter-spacing:-2px;text-shadow:0 8px 0 #000">THE<br>JEEP</div>
<div style="position:absolute;left:48px;top:360px;background:#d4221a;color:#fff;font:900 70px/1 'DejaVu Sans',sans-serif;padding:10px 24px 14px;box-shadow:0 8px 0 #000;transform:rotate(-2deg)">BUILT IN 49 DAYS</div>
<div style="position:absolute;left:50px;top:500px;font:900 64px 'DejaVu Sans',sans-serif;color:#f0c060;text-shadow:0 5px 0 #000">...WON WW2</div>
</body></html>'''
open('/tmp/th.html','w').write(H)
with sync_playwright() as pw:
    b=pw.chromium.launch();pg=b.new_page(viewport={'width':1280,'height':720});pg.goto('file:///tmp/th.html');pg.wait_for_timeout(300)
    os.makedirs('../../thumbnails',exist_ok=True);pg.screenshot(path='../../thumbnails/OldRoadStories_Jeep_WW2.jpg',type='jpeg',quality=92);b.close()
