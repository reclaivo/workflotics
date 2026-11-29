import json,random,itertools,datetime
random.seed(11)
# face-line pools: id -> (src, [(a,b,text)...])
L={}
def add(i,src,*p):L[i]=(src,list(p))
# CHAT
add('c_h1',2,(0.36,0.95,"Be honest."),(1.37,4.98,"How many customers messaged your business last night and never got a reply?"))
add('c_h2',2,(5.58,8.70,"Imagine never having to say sorry, I missed your message,"),(8.95,9.62,"ever again."))
add('c_h3',2,(16.29,19.81,"Every missed message is a customer who quietly went somewhere else."),(20.01,21.23,"and you never even find out."))
add('c_h4',2,(10.20,12.94,"You cannot answer every call while serving a customer."))
add('c_h5',4,(3.17,5.75,"Every message you miss is money walking out the door."))
add('c_s1',4,(10.90,11.73,"Any time of day."))
add('c_s2',4,(12.23,15.31,"It checks your diary and books customers in at two AM."))
add('c_s3',4,(15.81,17.56,"It follows up with people who went quiet."))
add('c_s4',4,(18.15,20.27,"Then it hands you the ones who are ready to pay."))
add('c_s5',2,(24.18,25.65,"replies and follows up."),(25.96,27.63,"So nothing slips through while you work."))
add('c_s6',4,(20.89,23.82,"That is AI automation doing the work of a whole team."))
add('c_c1',4,(24.32,27.52,"Workflotics builds these chatbots for businesses like yours."))
add('c_c2',2,(36.71,40.42,"Small businesses can have the same fast replies that big companies have."))
add('c_c3',2,(41.01,42.07,"You stay in control."),(42.47,43.79,"You decide what it says."))
add('c_c4',4,(31.24,33.58,"Stop doing by hand what AI can do for you."))
add('c_c5',2,(21.75,23.90,"Workflotics gives you AI that picks up,"),(24.18,25.65,"replies and follows up."))
# ADS
add('a_h1',3,(0.34,1.88,"Your ads look like everyone else's."),(2.10,3.15,"and that is why they fail"))
add('a_h2',3,(3.64,6.10,"Great ads used to cost thousands and take weeks."),(6.40,8.17,"Now AI can create them in a day."))
add('a_h3',3,(13.02,13.85,"No photographer?"),(14.08,15.93,"no studio, no waiting around."))
add('a_s1',3,(8.58,9.37,"product images."),(9.57,11.32,"Lifestyle shots and video ads."))
add('a_s2',3,(11.56,12.54,"All made with AI."))
add('a_s3',3,(16.68,19.15,"You can test 10 ad ideas for the price of 1."))
add('a_s4',3,(19.56,21.88,"The winners get more clicks and cheaper customers."))
add('a_s5',3,(22.46,25.11,"And that is how small businesses beat the big brands."))
add('a_c1',3,(25.58,29.20,"Workflotics designs AI ads and images that actually sell."))
add('a_c2',3,(29.71,32.23,"Every visual is on brand and ready to post."))
add('a_c3',3,(33.02,35.46,"Stop guessing what works, and start testing fast."))
add('a_c4',2,(28.21,31.86,"We also create ad videos and websites that bring new customers in."))
# WEB
add('w_h1',5,(0.33,1.70,"Your website is a brochure."),(1.95,3.29,"and it should be a salesperson."))
add('w_h2',5,(3.84,5.12,"Most sites look nice."),(5.34,6.23,"but they do nothing."))
add('w_h3',5,(6.45,7.34,"visitor lands"),(7.55,8.37,"gets confused"),(8.57,9.10,"and leaves."))
add('w_s1',5,(9.38,11.93,"A modern AI website works very differently."))
add('w_s2',5,(12.38,13.32,"It loads fast."),(13.53,15.99,"It speaks to your customer and answers their questions."))
add('w_s3',5,(16.57,18.84,"It captures leads and books calls on its own."))
add('w_s4',5,(20.30,22.28,"Automation sends the follow-ups for you."))
add('w_s5',5,(26.40,27.60,"One system for your site,"),(28.00,28.64,"your chat box,"),(28.96,29.57,"your leads."))
add('w_s6',5,(30.28,32.91,"It runs every hour of every day without you."))
add('w_c1',5,(22.70,26.02,"Workflotics designs websites and builds the AI behind them."))
add('w_c2',5,(33.64,35.34,"Your competitors are already upgrading."))
add('w_c3',2,(28.21,31.86,"We also create ad videos and websites that bring new customers in."))
POOL={'C':dict(H=['c_h1','c_h2','c_h3','c_h4','c_h5'],S=['c_s1','c_s2','c_s3','c_s4','c_s5','c_s6'],C=['c_c1','c_c2','c_c3','c_c4','c_c5']),
 'A':dict(H=['a_h1','a_h2','a_h3'],S=['a_s1','a_s2','a_s3','a_s4','a_s5'],C=['a_c1','a_c2','a_c3','a_c4']),
 'W':dict(H=['w_h1','w_h2','w_h3'],S=['w_s1','w_s2','w_s3','w_s4','w_s5','w_s6'],C=['w_c1','w_c2','w_c3'])}
# cross-theme S/C lines that fit anywhere (used to widen variety)
CROSS_S=['c_s6','w_s4','w_s6']
VO={'C':["Every message answered in seconds, day or night.","No reply means no customer. It is that simple.","Faster replies win more business.","Customers do not wait. They simply move on.","Your inbox never sleeps when AI is on the job.","A quick reply is the best sales pitch.","Imagine every enquiry answered before you wake up.","The first business to reply usually wins the sale.","Late night messages become booked customers.","No more missed chats. No more lost sales.","Your team stays focused while AI handles the rest.","Fast, friendly answers, every single time.","Every enquiry gets a reply, even on weekends.","That is how small businesses feel big.","Less chasing. More booking."],
 'A':["Ads, images and websites, all built with AI.","Scroll stopping ads, made in a fraction of the time.","Fresh creative every week, without a studio.","More ideas tested means better results.","Great visuals do not need a huge budget anymore.","Your brand, your style, ready to post.","Strong ads turn scrollers into customers.","Test more. Waste less.","Quality creative, delivered fast.","Look sharp on every feed.","The ads that win keep running.","Creative that sells, built around your brand.","No shoots. No delays. Just results.","Standing out is now affordable.","Better ads, lower cost per customer."],
 'W':["A site that works for you, even while you sleep.","A website should earn its keep.","Visitors turn into leads when the site responds.","Your best salesperson never takes a day off.","Smart sites answer questions in real time.","Fast, clear and built to convert.","Every page has one job. Bring in customers.","AI makes your website feel personal.","No more confused visitors.","Leads captured while you are busy.","Booking made easy, right from the page.","Turn clicks into conversations.","Your site, working around the clock.","Built once, selling for years.","Automation keeps every lead warm."]}
EXIST={"Every message answered in seconds, day or night.":"vo_chat_answered","No reply means no customer. It is that simple.":"vo_noreply","Faster replies win more business.":"vo_faster","Ads, images and websites, all built with AI.":"vo_ads_ai","A site that works for you, even while you sleep.":"vo_web_sleep"}
def voname(th,i):
    t=VO[th][i]
    return EXIST.get(t) or f"vo_b{th}{i:02d}"
HS={'C':(["Missed messages","Slow replies","Unanswered chats","Late night enquiries","Silent inboxes","Ignored customers","Lost enquiries","Unread messages"],["cost you customers.","lose you sales.","cost real money.","hurt your growth.","drive buyers away.","are not free."]),
 'A':(["Boring ads","Weak ads","Generic ads","Tired ads","Expensive shoots","Slow edits","Old visuals","Flat images"],["cost you sales.","get ignored.","waste your budget.","lose to AI ads.","hold you back.","can be fixed fast."]),
 'W':(["Dead websites","Old websites","Brochure sites","Slow websites","Confusing pages","Static websites","Weak websites","Outdated sites"],["lose leads.","scare buyers off.","never sell.","need an AI upgrade.","should work harder.","turn visitors away."])}
BEH={'C':['clock','night','core','big'],'A':['ads','core','big','night'],'W':['core','night','big','clock']}
FUL={'C':['chat','stat','core','bars'],'A':['core','bars','stat','web'],'W':['web','core','bars','stat']}
CHATS=[[['u','Hi, are you open today?'],['a','Yes! How can I help?'],['u','Can I book tomorrow?'],['a','Done. Booked for 3 PM ✓']],
 [['u','Do you have availability Friday?'],['a','Yes, 10 AM or 2 PM.'],['u','2 PM please'],['a','Booked. See you then ✓']],
 [['u','What are your prices?'],['a','Happy to help. Here is our menu.'],['u','Great, send me a quote'],['a','Sent. Anything else?']],
 [['u','Is anyone there?'],['a','Yes, I am here 24/7.'],['u','I need to reschedule'],['a','All done. New time confirmed ✓']]]
BIG={'C':['24/7','AI','FAST','2 AM'],'A':['AI','ADS','NEW','10X'],'W':['AI','SITE','LEADS','24/7']}
TIN=['push','zoom','flip','wipe','whip','spin','drop','glitch']
START=datetime.date(2026,12,3)
def dates():
    d=START;out=[]
    while len(out)<90:
        if d.weekday()!=6:out.append(d)
        d+=datetime.timedelta(1)
    return out
order=(['C','A','W']*30)[:90]
# make theme counts C36 A27 W27: replace
order=[]
cyc=['C','A','W','C','W','A']
while len(order)<90:order+=cyc
order=order[:90]
use={};vouse={}
def pick(pool,k,speaker_avoid=None):
    ps=sorted(pool,key=lambda i:(use.get(i,0),random.random()))
    return ps[0]
reels=[];seen=set();hooks=set()
dts=dates()
for n,th in enumerate(order):
    P=POOL[th]
    for tries in range(200):
        h=pick(P['H'],1);s=pick(P['S']+CROSS_S*0 ,1);c=pick(P['C'],1)
        # light randomisation so all combos used
        if random.random()<.45:s=random.choice(P['S'])
        if random.random()<.3:h=random.choice(P['H'])
        if random.random()<.3:c=random.choice(P['C'])
        if len({h,s,c})<3:continue
        # speakers: avoid identical clip for h and s so cuts feel natural
        v1=min(range(15),key=lambda i:(vouse.get((th,i),0),random.random()))
        v2=min([i for i in range(15) if i!=v1],key=lambda i:(vouse.get((th,i),0),random.random()))
        sig=(h,s,c,v1,v2)
        if sig in seen:continue
        a,b=HS[th];hook=None
        for _ in range(60):
            x,y=random.choice(a),random.choice(b);hk=f"{x}<br><b>{y}</b>"
            if hk not in hooks:hook=hk;break
        if not hook:continue
        seen.add(sig);hooks.add(hook);break
    for i in (h,s,c):use[i]=use.get(i,0)+1
    for i in (v1,v2):vouse[(th,i)]=vouse.get((th,i),0)+1
    r=dict(n=n+1,date=str(dts[n]),theme=th,H=h,S=s,C=c,v1=voname(th,v1),v1t=VO[th][v1],v2=voname(th,v2),v2t=VO[th][v2],hook=hook,
      beh=[random.choice(BEH[th]) for _ in range(3)],ful=random.sample(FUL[th],2),chat=random.randrange(4),big=random.choice(BIG[th]),
      tin=random.sample(TIN,2),music=random.randrange(5),zz=round(random.uniform(1.14,1.24),2))
    reels.append(r)
json.dump(dict(lines=L,reels=reels),open('bank.json','w'),indent=1)
sigs={(r['H'],r['S'],r['C'],r['v1'],r['v2']) for r in reels}
print('reels',len(reels),'unique combos',len(sigs),'unique hooks',len({r['hook'] for r in reels}))
print('face-line uses min/max',min(use.values()),max(use.values()),'lines',len(use))
print('last post date',reels[-1]['date'])
print('theme counts',{t:order.count(t) for t in 'CAW'})
newvo=sorted({(voname(t,i),VO[t][i]) for t in VO for i in range(15) if voname(t,i).startswith('vo_b')})
print('new VO lines',len(newvo),'chars',sum(len(x[1]) for x in newvo))
json.dump(newvo,open('vo_todo.json','w'),indent=1)
