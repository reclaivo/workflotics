import sys,re,json,os,subprocess,numpy as np,scipy.io.wavfile as wf
from scipy.signal import butter,sosfilt
name=sys.argv[1];port=int(sys.argv[2]);spec=json.loads(open(sys.argv[3]).read())
scn=spec['scenes'];segs=spec['segs']
H='/tmp/w/hero2';D=f'/tmp/w/{name}';SRC='/home/claude/workflotics/ugc-engine/source';VO='/home/claude/ugc/vo'
os.makedirs(D+'/fr',exist_ok=True)
for l in ('pf2','pf3','pf4','pf5','vframes','assets'):
    if not os.path.exists(f'{D}/{l}'):os.symlink(f'{H}/{l}',f'{D}/{l}')
SR=44100
def rd(p):
    subprocess.run(['ffmpeg','-v','error','-y','-i',p,'-vn','-ac','1','-ar',str(SR),'/tmp/w/_t.wav']);return wf.read('/tmp/w/_t.wav')[1].astype(float)
aud={c:rd(f'{SRC}/clip{c}.mp4') for c in (2,3,4,5)}
MAXF={2:20.5,3:29.5,4:16.4,5:29.5}
def quiet(c,dur,avoid=0):
    a=aud[c];n=int(dur*SR);hop=int(.25*SR);best=None
    for s in range(int(.2*SR),int(min(MAXF[c],len(a)/SR)*SR)-n,hop):
        e=np.sqrt(np.mean(a[s:s+n]**2))
        if best is None or e<best[0]:best=(e,s/SR)
    return best[1]

NUM={'one':'1','two':'2','three':'3','four':'4','five':'5','six':'6','seven':'7','eight':'8','nine':'9','ten':'10','eleven':'11','twelve':'12'}
def fixtxt(h):
    h=re.sub(r'\b(%s)(\s+|</b>\s*<b>)(AM|PM|a\.m\.|p\.m\.)'%'|'.join(NUM),lambda m:NUM[m.group(1).lower()]+' '+m.group(3).upper().replace('.',''),h,flags=re.I)
    h=re.sub(r'\btwenty[- ]four[- ]seven\b','24/7',h,flags=re.I)
    return h
def split_caps(x0,x1,h,mx=30):
    h=fixtxt(h)
    h=re.sub(r'<b>(.*?)</b>',lambda m:' '.join('<b>%s</b>'%w for w in m.group(1).split()),h)
    ws=h.split();ch=[];cur=[]
    for w in ws:
        t=' '.join(cur+[w]);L=len(re.sub('<[^>]+>','',t))
        if cur and L>mx:ch.append(cur);cur=[w]
        else:cur.append(w)
    if cur:ch.append(cur)
    n=[len(re.sub('<[^>]+>','',' '.join(c)))+2 for c in ch];tot=sum(n);out=[];t=x0
    for c,k in zip(ch,n):
        d=(x1-x0)*k/tot;out.append((t,t+d,' '.join(c)));t+=d
    return out
IMGS=['chat','stat','bars','night','flow','big']
OLD=['/assets/img/samples/'+x for x in ('candle-moors-v2.webp','skincare-splash-v2.webp','treats-orchard-v2.webp','biscuit-teatime-v2.webp','candle-window-v2.webp')]+['/assets/img/workflotics-website-pixevon-v2.webp','/assets/img/workflotics-website-reclaivo-v2.webp','/assets/img/workflotics-website-montaurelle-v2.webp','/assets/img/workflotics-card-workflow-automation-v2.webp','/assets/img/workflotics-card-phones-v4.jpg'];VFN={'candle-vertical':300,'candle-making':625,'olive-soap':625,'candle-forest':600};BR=spec.get('broll',IMGS);cur=0.0;cfg=[];tl=[];GAP=.08
for s in segs:
    if s['t']=='own':
        c=s['clip'];a=s['a']-.06;b=s['b']+.18;d=b-a
        w=aud[c][int(a*SR):int(b*SR)].copy();f=int(.02*SR);w[:f]*=np.linspace(0,1,f);w[-f:]*=np.linspace(1,0,f)
        cs=split_caps(cur+.06,cur+d-.18,s['text']);fa=a
    else:
        c=s['clip'];vw=rd(f'{VO}/{s["vo"]}.wav');vd=len(vw)/SR;d=vd+.5
        fa=quiet(c,d);bn=BR[(len([1 for x in cfg if x.get('vo')])+spec.get('bsel',0))%len(BR)];w=np.concatenate([np.zeros(int(.2*SR)),vw*(0.17/ max(1e-6,np.sqrt(np.mean(vw[np.abs(vw)>.05*np.max(np.abs(vw))]**2))))*0+vw*0+vw])
        w=np.concatenate([np.zeros(int(.2*SR)),vw]);cs=split_caps(cur+.2,cur+.2+vd,s['text'])
        s['_vo']=True
    cfg.append(dict(vo=(s['t']=='vo'),b=(bn if s['t']=='vo' else ''),clip=c,a=round(fa,3),t0=round(cur,3),d=round(d,3),caps=[[round(x,3),round(y,3),h] for x,y,h in cs]))
    tl.append((cur,w,s['t']=='vo'));cur+=d+GAP
END=cur;TOTAL=END+1.8;N=int(TOTAL*SR)
v=np.zeros(N);vv=np.zeros(N);ov=np.zeros(N)
for t0,w,isvo in tl:
    i=int(t0*SR);x=np.zeros(N);x[i:i+len(w)]=w[:N-i]
    (ov if isvo else v).__iadd__(x)
def norm(x,lvl):
    x=sosfilt(butter(2,90,'hp',fs=SR,output='sos'),x);ac=np.abs(x)>.05*max(1e-6,np.max(np.abs(x)));return x if not ac.any() else x*lvl/np.sqrt(np.mean(x[ac]**2))
v=norm(v,.17);ov=norm(ov,.17);vo=np.clip(v+ov,-.95,.95)
wf.write(f'{D}/voice.wav',SR,(vo*32767).astype(np.int16))
json.dump(dict(segs=cfg,end=END,total=TOTAL),open(f'{D}/cfg.json','w'))
h=open(f'{H}/index.html').read()
i0=h.index('const S=[');i1=h.index('];\nconst T=')
parts=[p.rstrip(',') for p in re.split(r'\n(?= s=>)',h[i0+9:i1].strip('\n'))]
h=h[:i0]+'const S=[\n'+',\n'.join(parts[i] for i in scn)+'\n'+h[i1:]
h=h.replace('</script></body></html>',open('/tmp/w/broll.js').read()+'</script></body></html>',1)
h=h.replace("const url='pf'+g.clip+'/f'+String(fi).padStart(4,'0')+'.jpg';","const VN={'candle-vertical':300,'candle-making':625,'olive-soap':625,'candle-forest':600};const url=('pf'+g.clip+'/f'+String(fi).padStart(4,'0')+'.jpg');")
h=h.replace("if(g.clip==5){pv.style.cssText=''","if(g.vo){pv.style.display='none';$('pv2').style.display='none';BROLL(true,g.b,lt,g.d)}else if(g.clip==5){BROLL(false);$('pv2').style.cssText='';pv.style.cssText=''")
h=h.replace("}else{pv.style.cssText='left:-300px;","}else{BROLL(false);$('pv2').style.cssText='';pv.style.cssText='left:-300px;")
h=re.sub(r'const CFG=\{.*?\};\n','const CFG='+json.dumps(dict(segs=cfg,end=END,total=TOTAL))+';\n',h,count=1,flags=re.S)
h=h.replace("if(g.clip==5){","if(g.clip==5){")
open(f'{D}/index.html','w').write(h)
m=open(f'{H}/mix.py').read().replace('T=39.95','T=%.2f'%TOTAL).replace('(t-37.75)/.6,0,1)*(t<39.7)','(t-%.2f)/.6,0,1)*(t<%.2f)'%(END-.1,TOTAL-.25))
open(f'{D}/mix.py','w').write(m)
r=open(f'{H}/render.py').read().replace('39.95*25','%.2f*25'%TOTAL).replace('8793',str(port))
open(f'{D}/render.py','w').write(r)
print(name,round(TOTAL,2),[(c['clip'],c['t0'],c['d']) for c in cfg])
