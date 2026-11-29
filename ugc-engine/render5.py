import json,sys,os,shutil
from playwright.sync_api import sync_playwright
name=sys.argv[1]; mode=sys.argv[2]  # 'test' times... or 'full' part k of n
cfg=json.load(open(f'cfg5_{name}.json'));FPS=cfg['fps']
def run(frames,outdir,fmt):
    with sync_playwright() as p:
        b=p.chromium.launch();pg=b.new_page(viewport=dict(width=1080,height=1920))
        errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:errs.append(m.text) if m.type=='error' else None)
        pg.goto('http://127.0.0.1:8765/reel5.html');pg.evaluate('document.fonts.ready');pg.wait_for_function('window.G3&&window.G3.ready',timeout=30000);pg.wait_for_timeout(400)
        pg.evaluate('init(%s)'%json.dumps(cfg))
        for t,fn in frames:
            pg.evaluate('frame(%f)'%t)
            if fmt=='png': pg.screenshot(path=f'{outdir}/{fn}.png')
            else: pg.screenshot(path=f'{outdir}/{fn}.jpg',type='jpeg',quality=90)
        print('errs',errs[:4]);b.close()
if mode=='test':
    od=f't5_{name}';os.makedirs(od,exist_ok=True)
    ts=[float(x) for x in sys.argv[3:]]
    run([(t,f't{t:06.2f}') for t in ts],od,'png')
else:
    k,n=int(sys.argv[3]),int(sys.argv[4]);od=f'fr5_{name}';os.makedirs(od,exist_ok=True)
    N=int(cfg['total']*FPS)
    run([(i/FPS,f'f{i:05d}') for i in range(k,N,n)],od,'jpg')
