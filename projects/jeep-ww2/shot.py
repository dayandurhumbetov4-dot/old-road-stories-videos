import sys
from playwright.sync_api import sync_playwright
H='file:///home/claude/repo/projects/fd-bagration/html/map.html'
with sync_playwright() as pw:
    b=pw.chromium.launch();pg=b.new_page(viewport={'width':1280,'height':720})
    for s in sys.argv[2:]:
        pg.goto(f'{H}?s={s}&d=20');pg.wait_for_timeout(200)
        for t in (0.5,10,19.9):
            pg.evaluate(f'seek({t})');pg.screenshot(path=f'{sys.argv[1]}/{s}_{int(t)}.jpg',type='jpeg',quality=80)
    msgs=[]
    b.close()
