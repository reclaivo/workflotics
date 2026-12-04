import sys
from playwright.sync_api import sync_playwright
k,n=int(sys.argv[1]),int(sys.argv[2]);N=int(39.95*25)
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':1920,'height':1080})
    pg.goto('http://127.0.0.1:8793/index.html');pg.evaluate('document.fonts.ready');pg.wait_for_timeout(500)
    for i in range(k,N,n):
        pg.evaluate(f'frame({i/25})');pg.screenshot(path=f'fr/f{i:05d}.jpg',type='jpeg',quality=90)
    b.close()
