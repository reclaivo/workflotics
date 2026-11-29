import json,sys,numpy as np,soundfile as sf
from scipy.signal import butter,lfilter,sosfilt
name=sys.argv[1];cfg=json.load(open(f'cfg5_{name}.json'));SR=44100;T=cfg['total'];N=int(T*SR)
V={n:sf.read(f'../v{n}_44.wav')[0] for n in (1,2,3,4,5)}
vo=np.zeros(N)
for c in cfg['segs']:
    if c.get('vo'):continue
    a=int(c['s0']*SR);b=a+int(c['dur']*SR);seg=V[c['src']][a:b].copy()
    f=int(.03*SR);seg[:f]*=np.linspace(0,1,f);seg[-f:]*=np.linspace(1,0,f)
    st=int(c['t0']*SR);vo[st:st+len(seg)]+=seg[:max(0,N-st)]
sos=butter(2,90,'hp',fs=SR,output='sos');vo=sosfilt(sos,vo)
pres=sosfilt(butter(2,[2200,5200],'bp',fs=SR,output='sos'),vo);vo=vo+.35*pres
vo=np.tanh(vo*2.2)/np.tanh(2.2)*.95  # soft compression
vo=vo/np.max(np.abs(vo))*.92
# narrator (ElevenLabs) blended to match the character voices
act=np.abs(vo)>.05;ref=np.sqrt(np.mean(vo[act]**2)) if act.any() else .2
nv=np.zeros(N)
for c in cfg['segs']:
    if not c.get('vo'):continue
    w=sf.read(f"../vo/{c['vo']}.wav")[0]
    if w.ndim>1:w=w.mean(1)
    w=sosfilt(butter(2,90,'hp',fs=SR,output='sos'),w)
    w=w+.35*sosfilt(butter(2,[2200,5200],'bp',fs=SR,output='sos'),w)
    w=np.tanh(w*2.2/np.max(np.abs(w)))/np.tanh(2.2)
    ac=np.abs(w)>.05*np.max(np.abs(w));w=w*ref/np.sqrt(np.mean(w[ac]**2))
    f=int(.02*SR);w[:f]*=np.linspace(0,1,f);w[-f:]*=np.linspace(1,0,f)
    st=int((c['t0']+c.get('lead',0))*SR);nv[st:st+len(w)]+=w[:max(0,N-st)]
vo=vo+nv
# shared light room reverb on every voice
rr=np.random.default_rng(7);L=int(.28*SR);ir=rr.standard_normal(L)*np.exp(-np.arange(L)/SR*14);ir[0]=0
from scipy.signal import fftconvolve
vo=vo+.10*fftconvolve(vo,ir/np.sqrt((ir**2).sum()))[:N]
vo=vo/np.max(np.abs(vo))*.92
# music
TH=[dict(bpm=100,ch=[(220.0,261.63,329.63),(174.61,220.0,261.63),(261.63,329.63,392.0),(196.0,246.94,293.66)]),
    dict(bpm=108,ch=[(174.61,207.65,261.63),(138.59,174.61,207.65),(207.65,261.63,311.13),(155.56,196.0,233.08)]),
    dict(bpm=92,ch=[(146.83,174.61,220.0),(116.54,146.83,174.61),(174.61,220.0,261.63),(130.81,164.81,196.0)]),
    dict(bpm=112,ch=[(130.81,155.56,196.0),(103.83,130.81,155.56),(155.56,196.0,233.08),(116.54,146.83,174.61)]),
    dict(bpm=104,ch=[(196.0,233.08,293.66),(155.56,196.0,233.08),(233.08,293.66,349.23),(174.61,220.0,261.63)])][cfg['theme']]
beat=60/TH['bpm'];bar=beat*4;t=np.arange(N)/SR;mus=np.zeros(N)
for b in range(int(np.ceil(T/bar))):
    ch=TH['ch'][b%4];s0=int(b*bar*SR);s1=min(N,int((b+1)*bar*SR)+int(.25*SR))
    tt=np.arange(s1-s0)/SR;env=np.minimum(1,tt/.35)*np.minimum(1,np.maximum(0,(bar+.25-tt)/.4))
    pad=sum(np.sin(2*np.pi*f*tt)+.5*np.sin(2*np.pi*f*2*tt+.3)+.4*np.sin(2*np.pi*f*1.004*tt) for f in ch)
    mus[s0:s1]+=pad*env*.03
    for k in range(16):
        st=s0+int(k*beat/4*SR);L=int(.3*SR)
        if st+L>N:continue
        tt2=np.arange(L)/SR;f=ch[(k*2)%3]*(2 if k%2 else 4)
        mus[st:st+L]+=(np.sin(2*np.pi*f*tt2)+.3*np.sin(2*np.pi*2*f*tt2))*np.exp(-tt2*10)*.05
    for k in range(4):  # kick + bass
        st=s0+int(k*beat*SR);L=int(.35*SR)
        if st+L>N:continue
        tt2=np.arange(L)/SR;f=45+90*np.exp(-tt2*30)
        mus[st:st+L]+=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt2*9)*.2
        mus[st:st+L]+=np.sin(2*np.pi*(ch[0]/2)*tt2)*np.exp(-tt2*3.5)*.07
    for k in range(8):  # hats
        st=s0+int((k*.5+.5)*beat*SR) if k%2==0 else s0+int(k*.5*beat*SR);L=int(.05*SR)
        if st+L>N:continue
        rng=np.random.default_rng(b*8+k);n=rng.standard_normal(L);mus[st:st+L]+=sosfilt(butter(2,7000,'hp',fs=SR,output='sos'),n)*np.exp(-np.arange(L)/SR*70)*.03
fade=np.minimum(1,t/.6)*np.minimum(1,np.maximum(0,(T-t)/1.1));mus*=fade
env=np.convolve(np.abs(vo),np.ones(int(.15*SR))/int(.15*SR),'same');env=np.minimum(1,env*7);mus*=(1-.5*env)
# sfx
sfx=np.zeros(N);rng=np.random.default_rng(3)
def put(at,s):
    i=int(max(0,at)*SR)
    if i<N:sfx[i:i+len(s)]+=s[:N-i]
def pop(g=.2):
    L=int(.17*SR);tt=np.arange(L)/SR;f=520+900*tt/.17;return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*22)*g
def tick(g=.12):
    L=int(.05*SR);tt=np.arange(L)/SR;return np.sin(2*np.pi*1800*tt)*np.exp(-tt*90)*g
def click(g=.16):
    L=int(.08*SR);tt=np.arange(L)/SR;return (np.sin(2*np.pi*900*tt)*np.exp(-tt*60)+.4*np.sin(2*np.pi*1500*tt)*np.exp(-tt*80))*g
def whoosh(d=.55,g=.30):
    L=int(d*SR);n=rng.standard_normal(L);tt=np.arange(L)/SR
    n=lfilter(*butter(2,[300/(SR/2),3600/(SR/2)],'band'),n);e=np.sin(np.pi*np.minimum(1,tt/d))**2;return n*e*g*.5
def impact(g=.5):
    L=int(1.1*SR);tt=np.arange(L)/SR;f=70*np.exp(-tt*2.5)+38;s=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt*3.2)
    n=lfilter(*butter(2,[80/(SR/2),1500/(SR/2)],'band'),rng.standard_normal(L))*np.exp(-tt*9)*.4;return (s+n)*g
def shimmer(g=.07):
    L=int(1.5*SR);tt=np.arange(L)/SR;return sum(np.sin(2*np.pi*f*tt) for f in (880,1318.5,1760,2637))*np.exp(-tt*2.6)*g*.5
def swish(g=.18):
    L=int(.28*SR);n=rng.standard_normal(L);tt=np.arange(L)/SR
    n=lfilter(*butter(2,[600/(SR/2),5000/(SR/2)],'band'),n);return n*np.sin(np.pi*np.minimum(1,tt/.28))**2*g*.5
def riser(d=1.3,g=.16):
    L=int(d*SR);tt=np.arange(L)/SR;u=tt/d
    n=lfilter(*butter(2,[700/(SR/2),9000/(SR/2)],'band'),rng.standard_normal(L))*u**2.2
    f=260*(9**u);s=np.sin(2*np.pi*np.cumsum(f)/SR)*u**2.5*.5
    r=(n*.7+s)*g;r[-int(.015*SR):]*=np.linspace(1,0,int(.015*SR));return r
def ticker(d=3.0,g=.13):
    o=np.zeros(int(d*SR)+int(.1*SR));t=.02;iv=.34;k=0
    while t<d:
        L=int(.045*SR);tt=np.arange(L)/SR;f=1300+1500*min(1,t/d)
        o[int(t*SR):int(t*SR)+L]+=np.sin(2*np.pi*f*tt)*np.exp(-tt*110)*g*(.7+.5*min(1,t/d))+rng.standard_normal(L)*np.exp(-tt*200)*g*.3
        iv=max(.05,iv*.9);t+=iv;k+=1
    return o
def ding(g=.15):
    L=int(1.3*SR);tt=np.arange(L)/SR;o=np.sin(2*np.pi*1318.5*tt)*np.exp(-tt*4.5)+.3*np.sin(2*np.pi*2637*tt)*np.exp(-tt*7)
    d2=int(.13*SR);o2=np.zeros(L);o2[d2:]=np.sin(2*np.pi*1975.5*tt[:L-d2])*np.exp(-tt[:L-d2]*4)+.3*np.sin(2*np.pi*3951*tt[:L-d2])*np.exp(-tt[:L-d2]*8);return (o+o2)*g*.6
def swell(d=2.0,g=.2):
    L=int(d*SR);tt=np.arange(L)/SR;u=tt/d;f=40+30*u;s=np.sin(2*np.pi*np.cumsum(f)/SR)*u**2
    n=lfilter(*butter(2,400/(SR/2),'low'),rng.standard_normal(L))*u**2*.5;o=(s+n)*g;o[-int(.02*SR):]*=np.linspace(1,0,int(.02*SR));return o
def typing(d=1.4,g=.1):
    o=np.zeros(int(d*SR)+int(.1*SR));t=.0
    while t<d:
        L=int(.04*SR);tt=np.arange(L)/SR;f=rng.uniform(1100,2100)
        o[int(t*SR):int(t*SR)+L]+=(np.sin(2*np.pi*f*tt)*np.exp(-tt*120)+rng.standard_normal(L)*np.exp(-tt*160)*.4)*g;t+=rng.uniform(.06,.15)
    return o
K=dict(swish=swish,pop=pop,tick=tick,click=click,whoosh=whoosh,impact=impact,shimmer=shimmer,riser=riser,ticker=ticker,ding=ding,swell=swell,type=typing)
for e in cfg['sfx']:put(e[0],K[e[1]](*e[2:]))
# riser into end card
Lr=int(.9*SR);tt=np.arange(Lr)/SR;ri=lfilter(*butter(2,[500/(SR/2),6000/(SR/2)],'band'),rng.standard_normal(Lr))*(tt/.9)**2*.12;put(cfg['endT0']-.9,ri)
mix=vo+mus+sfx;mix=mix/max(1,np.max(np.abs(mix))/.95)
sf.write(f'mix5_{name}.wav',mix,SR);print('audio ok',name,T)
