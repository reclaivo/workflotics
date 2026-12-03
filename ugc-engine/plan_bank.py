import sys,json
from plan5 import *
B=json.load(open('bank.json'));LN=B['lines'];RS={r['n']:r for r in B['reels']}
KW=['AI','customers','customer','ads','ad','website','leads','reply','replies','messages','message','Workflotics','sales','chatbots','AM','night','sleep']
def kws(txt):return [w for w in KW if re.search(r'\b'+re.escape(w)+r'\b',txt)][:3]
def seg(i,zz=None):
    src,ps=LN[i];ps=[tuple(p) for p in ps];return S(src,ps,kws(' '.join(p[2] for p in ps)),zz=zz)
TT={'C':('AI REPLIES','INSTANT ANSWERS'),'A':('PREMIUM PRODUCT ADS','BUILT WITH AI'),'W':('AI WEBSITE','SMART SITES')}
LAB={'C':'replies sent','A':'ads created','W':'leads captured'}
CH=[[['u','Hi, are you open today?'],['a','Yes! How can I help?'],['u','Can I book tomorrow?'],['a','Done. Booked for 3 PM ✓']],
 [['u','Do you have availability Friday?'],['a','Yes, 10 AM or 2 PM.'],['u','2 PM please'],['a','Booked. See you then ✓']],
 [['u','What are your prices?'],['a','Happy to help. Here is our menu.'],['u','Great, send me a quote'],['a','Sent. Anything else?']],
 [['u','Is anyone there?'],['a','Yes, I am here 24/7.'],['u','I need to reschedule'],['a','All done. New time confirmed ✓']]]
CLIPS=['candle-vertical','candle-making','olive-soap','candle-forest']
import os
VIDN=[int(x) for x in os.environ.get('VIDN','').split(',') if x]
def beh(t,i,r):
    a=(i,0);b=(i,'end')
    if t=='clock':return B_('clock',a,b,x=0,y=-330,sc=.8)
    if t=='core':return B_('core',a,b,x=0,y=-330,sc=.85)
    if t=='night':return B_('night',a,b,x=0,y=-230,sc=.85)
    if t=='ads':return B_('ads',a,b,x=0,y=-300,sc=.62)
    return B_('big',a,b,text=r['big'],size=420 if len(r['big'])>2 else 480,y=-250,x=0,sc=1.0)
def ful(t,i,r,k):
    a=(i,0);b=(i,'end');th=r['theme'];tin=r['tin'][k]
    if t=='chat':return F('chat',a,b,title='AI CHATBOT',tin=tin,msgs=CH[r['chat']])
    if t=='web':return F('web',a,b,title='AI WEBSITE',tin=tin)
    if t=='stat':return F('stat',a,b,title=TT[th][0],val=0,suf='',label=LAB[th],pct=.03,tin=tin)
    if t=='vid':return F('vid',a,b,title='PREMIUM PRODUCT VIDEOS',tin=tin,clip=CLIPS[(i*5+r['n'])%4],off=(r['n']*37)%200,chip='Made with AI')
    if t=='bars':return F('bars',a,b,title='FAST WINS',n='FAST',tin=tin)
    return F('core',a,b,title=TT[th][k],tin=tin)
B_=B  # placeholder replaced below
from plan5 import B as _Bf
B_=_Bf
def build(n):
    r=dict(RS[n]);th=r['theme']
    if n in VIDN or (n%3==0 and not os.environ.get('NOVID')):r['ful']=[r['ful'][0],'vid']
    h=seg(r['H'],zz=(1.0,r['zz']));v1=V(h,r['v1'],r['v1t'],kws(r['v1t']))
    s=seg(r['S']);v2=V(s,r['v2'],r['v2t'],kws(r['v2t']));c=seg(r['C'])
    sc=[beh(r['beh'][0],0,r),ful(r['ful'][0],1,r,0),beh(r['beh'][1],2,r),ful(r['ful'][1],3,r,1),beh(r['beh'][2],4,r)]
    cues=[(0,-1.3,'riser',1.3),(1,0,'impact'),(1,0.05,'shimmer'),(4,-2.0,'swell',2.0),(4,0.4,'shimmer')]
    if th=='C':cues+=[(0,1.2,'ticker',3.0),(2,1.6,'ding'),(3,0.2,'type',1.2)]
    elif th=='W':cues+=[(1,0.3,'type',1.3),(2,1.4,'ding'),(3,0,'riser',1.4)]
    else:cues+=[(1,0.3,'tick'),(2,1.5,'tick'),(3,0,'riser',1.4),(3,1.5,'impact')]
    mk(f'r{n:03d}',[h,v1,s,v2,c],sc,r['hook'],theme=r['music'],flashes=(2,4),cues=cues)
if __name__=='__main__':
    for a in sys.argv[1:]:build(int(a))
