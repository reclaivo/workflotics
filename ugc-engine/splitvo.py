import json,subprocess,numpy as np,soundfile as sf,os
bj=json.load(open('/home/claude/ugc/work/bank.json'))
name={}
for r in bj['reels']:
    name[r['v1t']]=r['v1'];name[r['v2t']]=r['v2']
print(len(name),'named lines in bank')
B={'A1':"Scroll stopping ads, made in a fraction of the time.|Fresh creative every week, without a studio.|More ideas tested means better results.|Great visuals do not need a huge budget anymore.|Your brand, your style, ready to post.",
'A2':"Strong ads turn scrollers into customers.|Test more. Waste less.|Quality creative, delivered fast.|Look sharp on every feed.|The ads that win keep running.",
'A3':"Creative that sells, built around your brand.|No shoots. No delays. Just results.|Standing out is now affordable.|Better ads, lower cost per customer.|Customers do not wait. They simply move on.",
'C1':"Your inbox never sleeps when AI is on the job.|A quick reply is the best sales pitch.|Imagine every enquiry answered before you wake up.|The first business to reply usually wins the sale.|Late night messages become booked customers.",
'C2':"No more missed chats. No more lost sales.|Your team stays focused while AI handles the rest.|Fast, friendly answers, every single time.|Every enquiry gets a reply, even on weekends.|That is how small businesses feel big.",
'W1':"Less chasing. More booking.|A website should earn its keep.|Visitors turn into leads when the site responds.|Your best salesperson never takes a day off.|Smart sites answer questions in real time.",
'W2':"Fast, clear and built to convert.|Every page has one job. Bring in customers.|AI makes your website feel personal.|No more confused visitors.|Leads captured while you are busy.",
'W3':"Booking made easy, right from the page.|Turn clicks into conversations.|Your site, working around the clock.|Built once, selling for years.|Automation keeps every lead warm."}
def tw(src,dst):subprocess.run(['ffmpeg','-v','error','-y','-i',src,'-ar','44100','-ac','1',dst],check=True)
for k,t in B.items():
    tw(k+'.mp3',k+'.wav');x,sr=sf.read(k+'.wav');lines=t.split('|')
    fr=int(.01*sr);n=len(x)//fr;e=np.array([np.sqrt(np.mean(x[i*fr:(i+1)*fr]**2)) for i in range(n)])
    thr=max(e.max()*0.02,1e-4);act=e>thr
    first=int(np.argmax(act));last=n-1-int(np.argmax(act[::-1]))
    gaps=[];i=first
    while i<=last:
        if not act[i]:
            j=i
            while j<=last and not act[j]:j+=1
            gaps.append((j-i,i,j));i=j
        else:i+=1
    import itertools
    cand=[g for g in gaps if g[0]>=12]
    L=[len(l) for l in lines];tot=sum(L)
    best=None
    for comb in itertools.combinations(sorted(cand,key=lambda g:g[1]),4):
        pts=[first]+[(g[1]+g[2])//2 for g in comb]+[last+1]
        d=[(pts[i+1]-pts[i]) for i in range(5)];T=sum(d)
        cost=sum((d[i]/T-L[i]/tot)**2 for i in range(5))-0.02*sum(g[0] for g in comb)*.01
        if best is None or cost<best[0]:best=(cost,comb)
    top=list(best[1])
    print(k,'chosen gaps at',[round(g[1]*.01,2) for g in top])
    cuts=[first]+[(g[1]+g[2])//2 for g in top]+[last+1]
    for li,text in enumerate(lines):
        a=max(0,cuts[0]*fr-int(.03*sr)) if li==0 else cuts[li]*fr
        b=cuts[li+1]*fr if li<4 else min(len(x),(last+1)*fr+int(.05*sr))
        seg=x[a:b];nm=name[text];sf.write(f'../vo/{nm}.wav',seg,sr);print(' ',nm,round(len(seg)/sr,2),text)
for nm in ['vo_chat_answered','vo_web_sleep','vo_noreply','vo_ads_ai','vo_faster']:
    tw(nm+'.mp3',f'../vo/{nm}.wav')
print(len(os.listdir('../vo')))
