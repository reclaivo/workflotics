import json,re,os,sys
import numpy as np
PRE,POST=0.08,0.14
BASEZ={1:1.1,2:1.0,3:1.0,4:1.05,5:1.3}
ZP=[(1.0,1.05),(1.2,1.27),(1.08,1.02),(1.32,1.4),(1.12,1.2),(1.26,1.18)]
def syl(w): return max(1,len(re.findall(r'[aeiouy]+',w.lower())))+0.45
def faceY(n):
    d=f'../m{n}'
    if n==1:return 800
    if n==2:return 760
    try:
        fs=sorted(os.listdir(d));import cv2
        m=cv2.imread(f'{d}/{fs[len(fs)//2]}',0)
        rows=np.where((m>128).sum(axis=1)>8)[0];y0=int(rows[0])
        return int(y0*2+480+215)
    except Exception as e:
        return 800
def nfr(n):
    try: return len(os.listdir(f'../c{n}'))
    except: return {1:662,2:1226,3:956,4:897,5:995}[n]

def mk(name,segdefs,scenes,hook,theme=0,end_len=3.0,tin=None,flashes=(),cues=()):
    segs=[];caps=[];t=0.0
    for i,sd in enumerate(segdefs):
        src=sd['src'];pcs=sd['p'];a0=pcs[0][0];b1=pcs[-1][1]
        vo=sd.get('vo');pre=.25 if vo else PRE
        if vo: s0=sd['f0'];dur=pre+(b1-a0)+.6
        else: s0=a0-PRE;dur=(b1+POST)-s0
        z0,z1=ZP[i%len(ZP)];bz=BASEZ[src]
        if i==0:z0,z1=1.0,1.06
        if sd.get('zz'):z0,z1=sd['zz']
        if vo: z0=z1=segs[-1]['z'][1]/BASEZ[segs[-1]['src']]
        segs.append(dict(src=src,t0=round(t,3),dur=round(dur,3),s0=round(s0,3),z=[round(z0*bz,3),round(z1*bz,3)],flash=(i in flashes),vo=vo,lead=(pre if vo else 0)))
        keys=set(k.upper() for k in sd.get('k',[]))
        groups=[]
        for (a,b,text) in pcs:
            ws=text.split();wt=[syl(re.sub(r'[^\w]','',w)) for w in ws];tot=sum(wt);acc=0;tim=[]
            for w,x in zip(ws,wt):
                tim.append((w,t+pre+(a-a0)+(b-a)*acc/tot,t+pre+(a-a0)+(b-a)*(acc+x)/tot));acc+=x
            cur=[]
            for (w,x0,x1) in tim:
                cur.append((w,x0,x1));chars=sum(len(c[0]) for c in cur)
                if len(cur)>=3 or chars>=13 or w[-1] in '.,?!': groups.append(cur);cur=[]
            if cur:groups.append(cur)
        for gi,g in enumerate(groups):
            h=" ".join(("<b>%s</b>"%w if re.sub(r'[^\w]','',w).upper() in keys else w) for (w,_,_) in g)
            t0=g[0][1]-0.02
            t1=(groups[gi+1][0][1]-0.02) if gi+1<len(groups) else (t+pre+(b1-a0)+0.16)
            if gi+1<len(groups) and groups[gi+1][0][1]-g[-1][2]>0.35: t1=g[-1][2]+0.2
            caps.append(dict(t0=round(t0,3),t1=round(t1,3),h=h))
        t+=dur
    endT0=round(t+0.12,3);total=round(endT0+end_len,3)
    sc=[];sfx=[]
    tins=tin or ['push','zoom','whip','flip','wipe','spin','glitch','drop']
    k=0
    for s in scenes:
        s=dict(s);i0,o0=s.pop('a');i1,o1=s.pop('b')
        T0=segs[i0]['t0']+o0
        T1=(segs[i1]['t0']+segs[i1]['dur']) if o1=='end' else segs[i1]['t0']+o1
        s['t0']=round(T0,3);s['t1']=round(T1,3)
        if s['t1']-s['t0']<.8:continue
        if s['kind']=='full':
            s.setdefault('tin',tins[k%len(tins)]);k+=1
            s.setdefault('tout',s['tin'] if s['tin'] not in('glitch','spin','cut') else 'zoom')
            s['dIn']=0.0 if s['tin']=='cut' else .42;s['dOut']=.42
            sfx.append((s['t0'],'whoosh'));sfx.append((s['t1']-.05,'whoosh'))
            ty=s['type']
            sfx+=[(s['t0']+.5+j*.6,'pop') for j in range(3)]
        else:
            sfx.append((s['t0']+.2,'pop'))
        sc.append(s)
    # chain: a full scene that ends where next full scene starts stays until next fully in
    fulls=[s for s in sc if s['kind']=='full']
    for i,s in enumerate(fulls[:-1]):
        nx=fulls[i+1]
        if abs(nx['t0']-s['t1'])<.05:
            s['t1']=round(s['t1']+nx['dIn']+.02,3);s['dOut']=0
    for i,sg in enumerate(segs):
        if i>0 and sg['flash']:sfx.append((sg['t0']-.02,'swish'))
    for c in cues:
        i,off,nm=c[0],c[1],c[2];tt=segs[i]['t0']+(off if off>=0 else segs[i]['dur']+off);sfx.append((round(tt,3),nm)+tuple(c[3:]))
    sfx.append((endT0,'impact'));sfx.append((endT0+.3,'shimmer'))
    h1=max(2.6,min(segs[0]['dur']-.1,3.4))
    cfg=dict(name=name,fps=25,segs=segs,caps=caps,scenes=sc,hook=dict(h=hook,t1=round(h1,2)),endT0=endT0,total=total,
      faceY={str(n):faceY(n) for n in (1,2,3,4,5)},maxIdx={str(n):nfr(n) for n in (1,2,3,4,5)},base="http://127.0.0.1:8765",sfx=sorted(sfx),theme=theme,endT0_=endT0)
    json.dump(cfg,open(f'cfg5_{name}.json','w'))
    print(name,'total',total,'segs',len(segs),'caps',len(caps),'scenes',len(sc))

def S(src,pcs,k=(),zz=None): return dict(src=src,p=pcs,k=list(k),zz=zz)
import soundfile as _sf
def V(prev,f,text,k=()):
    d=_sf.info(f'../vo/{f}.wav').duration
    return dict(src=prev['src'],p=[(0.0,d,text)],k=list(k),vo=f,f0=prev['p'][-1][1]+.14)
def F(type,a,b,**kw): return dict(kind='full',type=type,a=a,b=b,**kw)
def B(type,a,b,**kw): return dict(kind='behind',type=type,a=a,b=b,**kw)

# ---------------- clip 3: man, AI ads
mk('m1',[
 S(3,[(0.34,1.88,"Your ads look like everyone else's,"),(2.10,3.15,"and that is why they fail.")],['ads','everyone','fail']),
 S(3,[(3.64,6.10,"Great ads used to cost thousands and take weeks.")],['thousands','weeks']),
 S(3,[(6.40,8.17,"Now AI can create them in a day.")],['AI','day']),
 S(3,[(8.58,9.37,"Product images."),(9.57,11.32,"Lifestyle shots and video ads."),(11.56,12.54,"All made with AI.")],['images','video','AI']),
 S(3,[(13.02,13.85,"No photographer?"),(14.08,15.93,"No studio, no waiting around.")],['photographer','studio']),
 S(3,[(25.58,29.20,"Workflotics designs AI ads and images that actually sell.")],['workflotics','sell']),
],[
 B('ads',(0,0),(0,'end'),x=0,y=-300,sc=.62),
 F('stat',(1,.9),(1,'end'),title='AD SHOOTS COST',pre='£',val=3000,suf='+',label='for one photoshoot',pct=.9,tin='push'),
 F('cube',(2,0),(2,'end'),title='AI MAKES IT IN A DAY',tin='zoom'),
 F('ads',(3,0),(3,'end'),title='PREMIUM PRODUCT ADS',tin='whip'),
 B('cube',(4,0),(4,'end'),x=0,y=-330,sc=.85),
 B('big',(5,0),(5,'end'),text='AI',size=480,y=-250,x=0,sc=1.0),
],"Your ads look like<br><b>everyone else's.</b>",theme=0,flashes=(1,4,5))

mk('m2',[
 S(3,[(16.68,19.15,"You can test ten ad ideas for the price of one.")],['ten','one']),
 S(3,[(19.56,21.88,"The winners get more clicks and cheaper customers.")],['clicks','cheaper']),
 S(3,[(22.46,25.11,"And that is how small businesses beat the big brands.")],['small','beat']),
 S(3,[(29.71,32.23,"Every visual is on brand and ready to post.")],['brand','ready']),
 S(3,[(33.02,35.46,"Stop guessing what works, and start testing fast.")],['guessing','fast']),
],[
 B('bars',(0,0),(0,'end'),x=0,y=-380,sc=.6),
 F('bars',(1,.2),(1,'end'),title='MORE CLICKS',n='MORE CLICKS',tin='wipe'),
 F('flow',(2,0),(2,'end'),title='SMALL BEATS BIG',tin='glitch'),
 B('ads',(3,0),(3,'end'),x=0,y=-330,sc=.6),
 F('cube',(4,.9),(4,'end'),title='TEST FAST',tin='spin'),
],"Test <b>10 ads</b> for<br>the price of <b>1.</b>",theme=2,flashes=(1,3))

# ---------------- clip 4: woman, chatbot
mk('w1',[
 S(4,[(0.34,2.53,"Your business is losing customers while you sleep.")],['losing','sleep']),
 S(4,[(6.37,8.57,"An AI chatbot fixes that completely.")],['AI','chatbot']),
 S(4,[(9.12,10.62,"It answers questions instantly,"),(10.90,11.73,"any time of day.")],['instantly','day']),
 S(4,[(12.23,15.31,"It checks your diary and books customers in at two AM.")],['books','AM']),
 S(4,[(24.32,27.52,"Workflotics builds these chatbots for businesses like yours.")],['workflotics','chatbots']),
],[
 B('night',(0,0),(0,'end'),x=0,y=-230,sc=.85),
 F('chat',(1,0),(1,'end'),title='AI CHATBOT',tin='push',msgs=[['u','Hi, are you open today?'],['a','Yes! How can I help?'],['u','Can I book tomorrow?'],['a','Done. Booked for 3 PM ✓']]),
 B('big',(2,0),(2,'end'),text='24/7',size=420,y=-250,x=0,sc=1.0),
 F('night',(3,0),(3,'end'),title='BOOKED AT 2 AM',tin='flip'),
 B('cube',(4,0),(4,'end'),x=0,y=-330,sc=.85),
],"Losing customers<br><b>while you sleep?</b>",theme=1,flashes=(2,4))

mk('w2',[
 S(4,[(3.17,5.75,"Every message you miss is money walking out the door.")],['miss','money']),
 S(4,[(15.81,17.56,"It follows up with people who went quiet.")],['follows','quiet']),
 S(4,[(18.15,20.27,"Then it hands you the ones who are ready to pay.")],['ready','pay']),
 S(4,[(20.89,23.82,"That is AI automation doing the work of a whole team.")],['AI','automation']),
 S(4,[(28.14,29.06,"Setup is fast,"),(29.30,30.78,"and it pays for itself quickly.")],['fast','pays']),
 S(4,[(31.24,33.58,"Stop doing by hand what AI can do for you.")],['hand','AI']),
],[
 B('flow',(0,0),(0,'end'),x=0,y=-330,sc=.62),
 F('flow',(1,0),(1,'end'),title='AI FOLLOWS UP',tin='zoom'),
 B('big',(2,0),(2,'end'),text='LEADS',size=360,y=-250,x=0,sc=1.0),
 F('cube',(3,0),(3,'end'),title='AI AUTOMATION',tin='spin'),
 F('bars',(4,0),(4,'end'),title='PAYS FOR ITSELF',n='FAST ROI',tin='drop'),
 B('big',(5,0),(5,'end'),text='AI',size=480,y=-250,x=0,sc=1.0),
],"Every missed message<br>is <b>money lost.</b>",theme=3,flashes=(1,5))

# ---------------- clip 5: woman, website
mk('w3',[
 S(5,[(0.33,1.70,"Your website is a brochure,"),(1.95,3.29,"and it should be a salesperson.")],['brochure','salesperson']),
 S(5,[(3.84,5.12,"Most sites look nice,"),(5.34,6.23,"but they do nothing.")],['nice','nothing']),
 S(5,[(6.45,7.34,"A visitor lands,"),(7.55,8.37,"gets confused,"),(8.57,9.10,"and leaves.")],['visitor','leaves']),
 S(5,[(9.38,11.93,"A modern AI website works very differently.")],['AI','differently']),
 S(5,[(12.38,13.32,"It loads fast,"),(13.53,15.99,"speaks to your customer and answers their questions.")],['fast','answers']),
 S(5,[(22.70,26.02,"Workflotics designs websites and builds the AI behind them.")],['workflotics','AI']),
],[
 B('cube',(0,0),(0,'end'),x=0,y=-330,sc=.85),
 F('stat',(2,.5),(2,'end'),title='VISITORS LEAVE',val=0,suf='',label='enquiries from this visitor',pct=.03,tin='whip'),
 F('web',(3,0),(4,2.4),title='AI WEBSITE',tin='push'),
 B('big',(5,0),(5,'end'),text='WEB',size=470,y=-250,x=0,sc=1.0),
],"Your website is<br>a <b>brochure.</b>",theme=4,flashes=(1,5))

mk('w4',[
 S(5,[(16.57,18.84,"It captures leads and books calls on its own.")],['captures','books']),
 S(5,[(19.42,19.90,"Behind it,"),(20.30,22.28,"automation sends the follow ups for you.")],['automation','follow']),
 S(5,[(26.40,27.60,"One system for your site,"),(28.00,28.64,"your chat box,"),(28.96,29.57,"your leads.")],['system','leads']),
 S(5,[(30.28,32.91,"It runs every hour of every day without you.")],['every','without']),
 S(5,[(33.64,36.91,"Your competitors are already upgrading, so do not get left behind.")],['competitors','behind']),
],[
 B('bars',(0,0),(0,'end'),x=0,y=-380,sc=.6),
 F('flow',(1,0),(1,'end'),title='AUTOMATION',tin='whip'),
 F('cube',(2,0),(2,'end'),title='ONE SYSTEM',tin='glitch'),
 B('night',(3,0),(3,'end'),x=0,y=-230,sc=.85),
 F('bars',(4,1.2),(4,'end'),title='DO NOT GET LEFT BEHIND',n='STAY AHEAD',tin='wipe'),
],"Your website should<br><b>sell for you.</b>",theme=0,flashes=(3,))

# ---------------- clip 1: man (slow replies)
mk('m3',[
 S(1,[(0.36,2.30,"If your business takes hours to reply,"),(2.56,4.16,"you are already losing customers.")],['hours','losing']),
 S(1,[(8.46,10.68,"If nobody answers, you do not wait around.")],['nobody','wait']),
 S(1,[(11.09,13.51,"You open the next tab, and you message someone else.")],['next','someone']),
 S(1,[(20.11,23.43,"Every slow reply is a customer who quietly walked away.")],['slow','walked']),
],[
 B('night',(0,0),(0,'end'),x=0,y=-230,sc=.85),
 F('chat',(1,0),(1,'end'),title='NO REPLY',tin='zoom',msgs=[['u','Hello? Are you open?'],['u','Anyone there?'],['u','Hello??']]),
 F('web',(2,1.2),(2,'end'),title='NEXT TAB',tin='whip'),
 B('big',(3,0),(3,'end'),text='SLOW',size=470,y=-250,x=0,sc=1.0),
],"Slow replies cost<br><b>you customers.</b>",theme=2,flashes=(1,3))

mk('m4',[
 S(1,[(4.75,5.78,"Think about how you shop."),(6.18,7.24,"You send one message.")],['shop','message']),
 S(1,[(13.98,15.80,"Your customers do exactly the same thing.")],['customers','same']),
 S(1,[(16.21,17.19,"They are not being rude."),(17.44,18.17,"They are just busy,"),(18.50,19.56,"and they expect an answer now.")],['rude','busy','now']),
 S(1,[(23.76,26.16,"And most of the time, you never even find out they were there.")],['never','find']),
],[
 B('cube',(0,0),(0,'end'),x=0,y=-330,sc=.85),
 F('cube',(1,0),(1,'end'),title='SAME BEHAVIOUR',tin='spin'),
 F('night',(2,.6),(2,'end'),title='THEY EXPECT NOW',tin='flip'),
 B('big',(3,0),(3,'end'),text='NEVER',size=470,y=-250,x=0,sc=1.0),
],"Your customers<br><b>will not wait.</b>",theme=4,flashes=(1,3))

# ---------------- clip 2: woman (missed messages)
mk('w5',[
 S(2,[(0.36,0.95,"Be honest."),(1.37,4.98,"How many customers messaged your business last night and never got a reply?")],['honest','messaged','reply']),
 S(2,[(10.20,12.94,"You cannot answer every call while serving a customer,"),(13.30,15.61,"and a missed call usually goes to your competitor.")],['call','competitor']),
 S(2,[(16.29,19.81,"Every missed message is a customer who quietly went somewhere else,"),(20.01,21.23,"and you never even find out.")],['missed','else']),
 S(2,[(21.75,23.90,"Workflotics gives you AI that picks up,"),(24.18,25.65,"replies and follows up."),(25.96,27.63,"So nothing slips through while you work.")],['workflotics','AI','slips']),
],[
 B('night',(0,0),(0,'end'),x=0,y=-230,sc=.85),
 F('flow',(1,0),(1,'end'),title='MISSED CALLS',tin='push'),
 B('big',(2,0),(2,'end'),text='MISSED',size=380,y=-250,x=0,sc=1.0),
 F('cube',(3,1.6),(3,'end'),title='AI PICKS UP',tin='whip'),
],"How many customers<br><b>did you miss?</b>",theme=1,flashes=(1,3))

mk('w6',[
 S(2,[(5.58,8.70,"Imagine never having to say sorry, I missed your message,"),(8.95,9.62,"ever again.")],['sorry','again']),
 S(2,[(36.71,40.42,"Small businesses can have the same fast replies that big companies have.")],['fast','big']),
 S(2,[(28.21,31.86,"We also create ad videos and websites that bring new customers in.")],['ad','websites']),
 S(2,[(32.27,35.99,"Your inbox stops feeling like a second job, and you get your evenings back.")],['inbox','evenings']),
],[
 B('cube',(0,0),(0,'end'),x=0,y=-330,sc=.85),
 F('bars',(1,.2),(1,'end'),title='BIG COMPANY SPEED',n='FAST REPLIES',tin='wipe'),
 F('ads',(2,1.2),(2,'end'),title='ADS AND WEBSITES',tin='zoom',chip='AI ads + websites'),
 B('big',(3,0),(3,'end'),text='EVENINGS',size=420,y=-250,x=0,sc=1.0),
],"No more <b>sorry,</b><br><b>I missed it.</b>",theme=3,flashes=(1,3))
