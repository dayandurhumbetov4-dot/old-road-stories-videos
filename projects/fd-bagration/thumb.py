import os
from playwright.sync_api import sync_playwright
H='file://'+os.path.abspath('html/map.html')+'?s=deep&d=20'
OV='''<div style="position:fixed;inset:0;z-index:9">
<svg width="1280" height="720" style="position:absolute;inset:0">
<defs><marker id="h" markerWidth="2.2" markerHeight="2.2" refX="0.6" refY="1.1" orient="auto"><path d="M0,0 L2.2,1.1 L0,2.2Z" fill="#e3261b"/></marker></defs>
<path d="M1240,170 C1080,180 900,240 760,330" stroke="#5a0d07" stroke-width="58" fill="none" opacity=".6"/>
<path d="M1240,170 C1080,180 900,240 760,330" stroke="#e3261b" stroke-width="44" fill="none" marker-end="url(#h)"/>
<path d="M1240,600 C1080,590 900,520 780,440" stroke="#5a0d07" stroke-width="58" fill="none" opacity=".6"/>
<path d="M1240,600 C1080,590 900,520 780,440" stroke="#e3261b" stroke-width="44" fill="none" marker-end="url(#h)"/>
</svg>
<div style="position:absolute;left:50px;top:70px;font:900 128px/0.95 'Roboto Condensed',sans-serif;color:#fff;letter-spacing:1px;text-shadow:0 8px 0 #000,0 0 30px #000">OPERATION<br>BAGRATION</div>
<div style="position:absolute;left:54px;top:340px;background:#d4221a;color:#fff;font:900 76px/1 'Roboto Condensed',sans-serif;padding:10px 26px 14px;letter-spacing:2px;box-shadow:0 8px 0 #000">DAY BY DAY</div>
<div style="position:absolute;left:58px;top:470px;font:900 64px 'Roboto Condensed',sans-serif;color:#f0c060;text-shadow:0 5px 0 #000">1944</div>
</div>'''
with sync_playwright() as pw:
    b=pw.chromium.launch();pg=b.new_page(viewport={'width':1280,'height':720});pg.goto(H);pg.wait_for_timeout(300)
    pg.evaluate("seek(19)")
    pg.evaluate("""for(const id of ['clock','cap','leg','ttl'])document.getElementById(id).style.display='none';document.getElementById('s').style.filter='brightness(0.42) saturate(0.7) contrast(1.15)';document.body.insertAdjacentHTML('beforeend',%r)"""%OV)
    pg.wait_for_timeout(200);os.makedirs('../../thumbnails',exist_ok=True)
    pg.screenshot(path='../../thumbnails/FrontlineDays_Bagration.jpg',type='jpeg',quality=92)
    b.close()
