import os,base64
from playwright.sync_api import sync_playwright
img=base64.b64encode(open('img/c04.jpg','rb').read()).decode()
H=f'''<html><body style="margin:0;width:1280px;height:720px;overflow:hidden;background:#000">
<div style="position:absolute;inset:0;background:url(data:image/jpeg;base64,{img}) 65% center/cover;filter:saturate(1.2) contrast(1.12)"></div>
<div style="position:absolute;inset:0;background:linear-gradient(90deg,rgba(12,7,3,.94) 0%,rgba(12,7,3,.75) 40%,rgba(0,0,0,0) 64%)"></div>
<div style="position:absolute;left:46px;top:58px;font:900 148px/0.92 'DejaVu Sans',sans-serif;color:#fff;letter-spacing:-3px;text-shadow:0 8px 0 #000">SAME<br>CAR?</div>
<div style="position:absolute;left:50px;top:372px;background:#d4221a;color:#fff;font:900 86px/1 'DejaVu Sans',sans-serif;padding:10px 26px 16px;box-shadow:0 8px 0 #000;transform:rotate(-2deg)">1942 = 1946</div>
<div style="position:absolute;left:54px;top:530px;font:900 52px 'DejaVu Sans',sans-serif;color:#f0c060;text-shadow:0 5px 0 #000">DETROIT'S SECRET</div>
</body></html>'''
open('/tmp/th.html','w').write(H)
with sync_playwright() as pw:
    b=pw.chromium.launch();pg=b.new_page(viewport={'width':1280,'height':720});pg.goto('file:///tmp/th.html');pg.wait_for_timeout(300)
    pg.screenshot(path='../../thumbnails/OldRoadStories_1946_Looked_Like_1942.jpg',type='jpeg',quality=92);b.close()
