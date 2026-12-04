import json,re,os
B=json.load(open('/home/claude/ugc/work/bank.json'));LN=B['lines'];RS={r['n']:r for r in B['reels']}
KW=['customers','customer','leads','ads','website','reply','replies','messages','message','Workflotics','sales','chatbots','sleep','business','visitor','money','brand','salesperson']
def txt(k):
    c,ps=LN[k];out=[]
    for p in ps:
        t=p[2].strip()
        if t and t[-1] not in '.?!,':t+=','
        out.append(t)
    t=' '.join(out).rstrip(',')+('.' if not out[-1].endswith(('.','?','!')) else '')
    t=t[0].upper()+t[1:]
    for w in KW:
        if re.search(r'\b'+w+r'\b',t):t=re.sub(r'\b'+w+r'\b','<b>'+w+'</b>',t,count=1);break
    return t
def own(k):
    c,ps=LN[k];return dict(t='own',clip=c,a=ps[0][0],b=ps[-1][1],text=txt(k))
def ok(k):return not re.search(r'\bAI\b',' '.join(p[2] for p in LN[k][1]))
pools={}
for th,ch in (('c','C'),('a','A'),('w','W')):
    pools[ch]={x:[k for k in LN if k.startswith(f'{th}_{x}') and ok(k)] for x in 'hsc'}
# single-word fragment lines too short: drop
for ch in pools:
    pools[ch]['s']=[k for k in pools[ch]['s'] if (LN[k][1][-1][1]-LN[k][1][0][0])>1.2]
VO={}
for r in B['reels']:
    for k in('v1','v2'):
        if not re.search(r'\bAI\b',r[k+'t']):VO[r[k]]=r[k+'t']
vp={'A':[k for k in sorted(VO) if k.startswith('vo_bA')],'C':[k for k in sorted(VO) if k.startswith('vo_bC')]+['vo_chat_answered','vo_faster','vo_noreply'],'W':[k for k in sorted(VO) if k.startswith('vo_bW')]+['vo_web_sleep']}
SC={'C':[0,5,6,7,1,10],'A':[2,3,4,1,8,10],'W':[8,9,10,7,1,5]}
BR=None
def hl(t,words=('instantly','booked','results','customer','customers','leads','sales','money','fast','sleep','site','brand')):
    for w in words:
        if re.search(r'\b'+w+r'\b',t) and '<b>' not in t:return re.sub(r'\b'+w+r'\b','<b>'+w+'</b>',t,count=1)
    return t
cnt={'A':0,'C':0,'W':0};seen=set();os.makedirs('/tmp/w/specs/bank',exist_ok=True);meta={}
for n in range(1,91):
    r=RS[n];th=r['theme'];k=cnt[th];cnt[th]+=1;P=pools[th];V=vp[th]
    for bump in range(60):
        kk=k+bump*7
        H=P['h'][kk%len(P['h'])];ST={'A':['C','W'][kk%2],'C':'A','W':'A'}[th];SP=pools[ST]['s'];S=SP[(kk*3+kk//len(P['h']))%len(SP)];C=P['c'][(kk*5+kk//2)%len(P['c'])]
        a=V[(kk*7+bump)%len(V)];b=V[(kk*7+3+kk//len(V)+bump)%len(V)]
        if a==b:b=V[(V.index(a)+1)%len(V)]
        key=(H,S,C,a,b)
        if key not in seen:seen.add(key);break
    sc=SC[th];off=n%len(sc);scn=[sc[(off+i)%len(sc)] for i in range(5)]
    segs=[own(H),dict(t='vo',clip=3,vo=a,text=hl(VO[a]),bo=(n*97)%300),own(S),dict(t='vo',clip=3,vo=b,text=hl(VO[b]),bo=(n*131+50)%300),own(C)]
    rot=None
    json.dump(dict(scenes=scn,bsel=n*3,segs=segs),open(f'/tmp/w/specs/bank/r{n:03d}.json','w'))
    meta[n]=dict(theme=th,H=H,S=S,C=C,v1=a,v2=b)
json.dump(meta,open('/tmp/w/specs/bank/meta.json','w'),indent=1)
print({th:{x:len(v) for x,v in P.items()} for th,P in pools.items()},len(seen),{k:len(v) for k,v in vp.items()})
