import numpy as np,scipy.io.wavfile as wf
from scipy.signal import butter,sosfilt,fftconvolve
SR=44100;T=39.95;N=int(T*SR)
sr,v=wf.read('voice.wav');v=v.astype(float)
vo=np.zeros(N);vo[:len(v)]=v[:N]
# light cleanup: highpass, normalise
vo=sosfilt(butter(2,90,'hp',fs=SR,output='sos'),vo)
ac=np.abs(vo)>.05*np.max(np.abs(vo));vo*=0.17/np.sqrt(np.mean(vo[ac]**2))
fade=int(.03*SR);vo[:fade]*=np.linspace(0,1,fade)
vo=np.clip(vo,-.95,.95)
TH=dict(bpm=100,ch=[(220.0,261.63,329.63),(174.61,220.0,261.63),(261.63,329.63,392.0),(196.0,246.94,293.66)])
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
    for k in range(4):
        st=s0+int(k*beat*SR);L=int(.35*SR)
        if st+L>N:continue
        tt2=np.arange(L)/SR;f=45+90*np.exp(-tt2*30)
        mus[st:st+L]+=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-tt2*9)*.2
        mus[st:st+L]+=np.sin(2*np.pi*(ch[0]/2)*tt2)*np.exp(-tt2*3.5)*.07
    for k in range(8):
        st=s0+int((k*.5+.5)*beat*SR) if k%2==0 else s0+int(k*.5*beat*SR);L=int(.05*SR)
        if st+L>N:continue
        rng=np.random.default_rng(b*8+k);n=rng.standard_normal(L);mus[st:st+L]+=sosfilt(butter(2,7000,'hp',fs=SR,output='sos'),n)*np.exp(-np.arange(L)/SR*70)*.03
mus*=np.minimum(1,t/.8)*np.minimum(1,np.maximum(0,(T-t)/1.6))
env=np.convolve(np.abs(vo),np.ones(int(.15*SR))/int(.15*SR),'same');env=np.minimum(1,env*9);mus*=(1-.55*env)
mus=mus/np.max(np.abs(mus))*.5
# end-card swell: music a touch louder after voice ends
mus*=1+.5*np.clip((t-37.75)/.6,0,1)*(t<39.7)
mix=vo+mus*0.55
mix=mix/np.max(np.abs(mix))*.9
wf.write('mix.wav',SR,(mix*32767).astype(np.int16));print('ok',np.sqrt(np.mean(vo**2)),np.sqrt(np.mean(mus**2)))
