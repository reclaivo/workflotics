import json,sys
K='/tmp/claude-0/s/x/Workflotics/studio/'
def caps(a,lines):
    # lines: (start,end,[chunks]); times proportional by chars
    out=[]
    for s,e,ch in lines:
        tot=sum(len(c.replace('*','')) for c in ch);acc=0
        for c in ch:
            out.append([round(max(0,s-a)+(e-s)*acc/tot,2),c]);acc+=len(c.replace('*',''))
    out[0][0]=0
    return out
def P(src,a,d,view,label,hl,lines,**kw):
    d_=dict(source=src,**{'in':a},duration=d,view=view,label=label,headline=hl,captions=caps(a,lines));d_.update(kw);return d_
def V(src,d,view,label,hl,cp,**kw):
    d_=dict(source=src,**{'in':0},duration=d,view=view,label=label,headline=hl,captions=cp);d_.update(kw);return d_
IMG=lambda *k:['workflotics-adshow-'+x for x in k]
plans={}
# ---------- ads (man = presenter 3)
plans['n032']=dict(title='Ads on a budget',hold=2.5,outro='Premium product videos',segments=[
 P(3,3.58,2.56,'products','Product ads',['Ads used to cost','*thousands.'],[(3.64,6.10,['Great ads used to *cost','*thousands and take weeks.'])]),
 V('vo_bA04',3.0,'flow','Your budget',['No huge','*budget needed.'],[[0,'Great *visuals do not need'],[1.5,'a huge *budget anymore.']],steps=['Your brand','Your product','Your budget']),
 P(3,12.98,2.96,'products','The shoot',['No photographer.','*No studio.'],[(13.02,13.85,['*No photographer?']),(14.08,15.93,['no *studio,','no *waiting around.'])],images=IMG('honey','olive','cream')),
 V('vo_bA07',2.2,'flow','Test fast',['Test more.','*Waste less.'],[[0,'*Test more.'],[1.1,'*Waste less.']],steps=['Test','Learn','Repeat']),
 P(3,32.96,2.5,'control','Final review',['Test fast.','*Win sooner.'],[(33.02,35.46,['Stop *guessing what works,','and start *testing fast.'])])],
 demo=dict(actions=['Brand colours','Product framing','Social formats']))
plans['n036']=dict(title='Ten ideas',hold=2.6,outro='Premium product videos',segments=[
 P(3,16.62,2.6,'sitemotion','Product ads',['Test 10 ideas','*for the price of 1.'],[(16.68,19.15,['You can test *10 ad ideas','for the price of *1.'])],clip='product-candle',vin=1.2),
 V('vo_bA03',2.8,'flow','More ideas',['More ideas.','*Better results.'],[[0,'More *ideas tested'],[1.3,'means better *results.']],steps=['Idea 1','Idea 2','Idea 3']),
 P(3,19.5,2.45,'products','The winners',['The winners','*get more clicks.'],[(19.56,21.88,['The *winners get more clicks','and cheaper *customers.'])],images=IMG('tea','honey','coffee')),
 V('vo_bA14',2.6,'flow','Lower cost',['Better ads.','*Lower cost.'],[[0,'Better *ads,'],[0.9,'lower *cost per customer.']],steps=['Test','Keep winners','Lower cost']),
 P(3,22.4,2.8,'control','Small brands',['Beat the','*big brands.'],[(22.46,25.11,['That is how *small businesses','beat the *big brands.'])])],
 demo=dict(actions=['Test ten ideas','Keep the winners','Cut the cost']))
plans['n038']=dict(title='Fresh every week',hold=2.6,outro='Premium product videos',segments=[
 P(3,8.52,2.88,'products','Product ads',['Product images.','*Lifestyle shots.'],[(8.58,9.37,['*Product images.']),(9.57,11.32,['*Lifestyle shots and video ads.'])],images=IMG('cream','coffee','olive')),
 V('vo_bA02',3.3,'flow','Every week',['Fresh creative','*every week.'],[[0,'Fresh *creative every week,'],[1.7,'without a *studio.']],steps=['Plan','Create','Post']),
 P(3,29.64,2.72,'sitemotion','On brand',['On brand.','*Ready to post.'],[(29.71,32.23,['Every visual is *on brand','and ready to *post.'])],clip='product-candle',vin=1.2),
 V('vo_bA09',1.9,'flow','Every feed',['Look sharp','*on every feed.'],[[0,'Look *sharp on every feed.']],steps=['Reels','Stories','Posts']),
 P(3,0.24,3.08,'control','The hook',['Same ads.','*Same result.'],[(0.34,1.88,["Your *ads look like","everyone *else's."]),(2.10,3.15,['and that is why they *fail.'])])],
 demo=dict(actions=['Pick your products','Match your style','Export every format']))
plans['n042']=dict(title='No shoots',hold=2.6,outro='Premium product videos',segments=[
 P(3,22.4,2.8,'control','Small brands',['Small brands.','*Big results.'],[(22.46,25.11,['And that is how *small','businesses *beat','the *big brands.'])]),
 V('vo_bA06',3.0,'flow','Scrollers',['Stop the scroll.','*Win the sale.'],[[0,'Strong *ads turn scrollers'],[1.65,'into *customers.']],steps=['Scroll','Stop','Buy']),
 P(3,12.98,2.96,'products','The shoot',['No photographer.','*No waiting.'],[(13.02,13.85,['*No photographer?']),(14.08,15.93,['no *studio,','no *waiting around.'])],images=IMG('tea','candle','honey')),
 V('vo_bA12',3.3,'flow','Just results',['No shoots.','*No delays.'],[[0,'No *shoots. No delays.'],[1.9,'Just *results.']],steps=['No shoots','No delays','Results']),
 P(3,0.24,3.08,'products','Product ads',['Same shot.','*Same scroll.'],[(0.34,1.88,['Your *ads look like','everyone *else’s.']),(2.10,3.15,['and that is why they *fail.'])],images=IMG('olive','cream','coffee'))],
 demo=dict(actions=['Brand colours','Product framing','Social formats']))
plans['n044']=dict(title='Stand out',hold=2.6,outro='Premium product videos',segments=[
 P(3,12.98,2.96,'sitemotion','Product ads',['No studio.','*No problem.'],[(13.02,13.85,['*No photographer?']),(14.08,15.93,['no *studio,','no *waiting around.'])],clip='product-candle',vin=1.2),
 V('vo_bA05',3.0,'flow','Your style',['Your brand.','*Your style.'],[[0,'Your *brand, your style,'],[1.6,'ready to *post.']],steps=['Your brand','Your style','Ready to post']),
 P(3,19.5,2.45,'products','The winners',['Winners','*keep running.'],[(19.56,21.88,['The *winners get more clicks','and cheaper *customers.'])],images=IMG('candle','tea','olive')),
 V('vo_bA13',2.2,'flow','Affordable',['Stand out','*without the cost.'],[[0,'Standing out is'],[0.9,'now *affordable.']] if False else [[0,'*Standing out is'],[1.1,'now *affordable.']],steps=['Stand out','Stay on brand','Stay in budget']),
 P(3,32.96,2.55,'control','Start testing',['Stop guessing.','*Start testing.'],[(33.02,35.46,['Stop *guessing what works,','and start *testing fast.'])])],
 demo=dict(actions=['Pick the winners','Keep your brand','Post every week']))
# ---------- chat (p2, p4)
plans['n019']=dict(title='Customers move on',hold=2.4,outro='Chatbots for businesses',segments=[
 P(2,16.25,3.6,'inbox','Missed messages',['Every missed','*message counts.'],[(16.29,19.81,['Every *missed message is a','customer who *quietly went','*somewhere else.'])]),
 V('vo_bC03',2.9,'answer','Instant replies',['They do not wait.','*They move on.'],[[0,'Customers do *not wait.'],[1.55,'They simply *move on.']]),
 P(4,12.18,3.2,'diary','Live calendar',['It checks','*your diary.'],[(12.23,15.31,['It checks your *diary','and books *customers','in at *2 *AM.'])]),
 V('vo_bC08',2.8,'confirm','Appointment',['Thursday,','*10:30 AM.'],[[0,'Late night *messages'],[1.3,'become *booked customers.']]),
 P(4,24.28,3.3,'control','Your chatbot',['Built for','*your business.'],[(24.32,27.52,['*Workflotics builds these','*chatbots for businesses','like *yours.'])])])
plans['n022']=dict(title='First to reply wins',hold=2.4,outro='Chatbots for businesses',segments=[
 P(4,3.11,2.75,'inbox','Unanswered chats',['Money walking','*out the door.'],[(3.17,5.75,['Every *message you miss is','*money walking out the door.'])]),
 V('vo_bC07',3.3,'answer','First reply',['First to reply,','*first to win.'],[[0,'The *first business to reply'],[1.7,'usually *wins the sale.']]),
 P(4,15.75,4.56,'diary','Follow ups',['Never lose','*a lead.'],[(15.81,17.56,['It *follows up with people','who went *quiet.']),(18.15,20.27,['Then it *hands you the ones','ready to *pay.'])]),
 V('vo_bC13',2.8,'confirm','Appointment',['Small business.','*Big feel.'],[[0,'That is how *small'],[1.2,'businesses feel *big.']]),
 P(2,40.95,2.9,'control','Your rules',['You stay','*in control.'],[(41.01,42.07,['You stay in *control.']),(42.47,43.79,['You decide what it *says.'])])])
# ---------- web (p5)
plans['n021']=dict(title='Looks nice, does nothing',hold=2.4,outro='Premium websites',segments=[
 P(5,3.78,2.5,'browser','Premium websites',['Looks nice.','*Does nothing.'],[(3.84,5.12,['Most sites *look nice.']),(5.34,6.23,['but they do *nothing.'])],site='vextr'),
 V('vo_bW08',1.9,'flow','Clear journeys',['No confused','*visitors.'],[[0,'No more *confused visitors.']],steps=['Land','Understand','Act']),
 P(5,6.39,2.75,'browser','The problem',['Visit. Confused.','*Gone.'],[(6.45,7.34,['Visitor *lands']),(7.55,8.37,['gets *confused']),(8.57,9.10,['and *leaves.'])],site='farinello'),
 V('vo_bW05',2.7,'flow','Built to convert',['Fast. Clear.','*Converts.'],[[0,'*Fast, clear and'],[1.4,'built to *convert.']],steps=['Fast','Clear','Converts']),
 P(5,12.3,3.75,'sitemotion','On the page',['Questions','*answered.'],[(12.38,13.32,['It *loads fast.']),(13.53,15.99,['It speaks to your *customer','and answers their *questions.'])],clip='chatbot',vin=1)])
plans['n023']=dict(title='Leads while you work',hold=2.6,outro='Premium websites',segments=[
 P(5,16.5,2.4,'diary','Booked calls',['Leads and calls,','*on its own.'],[(16.57,18.84,['It captures *leads and','books *calls on its own.'])]),
 V('vo_bW09',2.1,'flow','Lead capture',['Capture leads','*while you work.'],[[0,'*Leads captured while'],[1.2,'you are *busy.']],steps=['Visit','Lead','Follow up']),
 P(5,26.34,3.3,'sitemotion','One system',['Site. Chat.','*Leads.'],[(26.40,27.60,['One *system for your site,']),(28.00,28.64,['your *chat box,']),(28.96,29.57,['your *leads.'])],clip='workflow'),
 V('vo_bW14',2.3,'flow','Follow ups',['Every lead','*stays warm.'],[[0,'*Automation keeps'],[1.2,'every *lead warm.']],steps=['Lead','Reply','Booked']),
 P(5,30.22,2.9,'browser','Always open',['Every hour.','*Every day.'],[(30.28,32.91,['It runs every *hour','of every *day without you.'])],site='pixevon',vin=2)])
meta=[('n032','2026-12-19'),('n019','2026-12-20'),('n036','2026-12-21'),('n021','2026-12-22'),('n038','2026-12-23'),('n022','2026-12-24'),('n042','2026-12-25'),('n023','2026-12-26'),('n044','2026-12-27')]
json.dump(meta,open('/tmp/claude-0/s/gen/meta.json','w'))
for k,p in plans.items():
    tot=sum(s['duration'] for s in p['segments'])+p['hold']
    print(k,round(tot,2))
    json.dump(p,open(K+'ugc-%s.json'%k,'w'),ensure_ascii=False)
