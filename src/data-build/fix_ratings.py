"""Overall check for every team: rank by real production (this and last season), league strength and role.
Fixes two faults of rate2.py: a high salary lifted the overall too much (Walkup), and a handful of games this season
hid a full last season (Banchero, Leonard, Edwards). Run once on src/data.json, last step before fix_fa.py."""
import json,collections,statistics as st,math,unicodedata as U,os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import known as KN
F=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data.json'); d=json.load(open(F))
if d.get('rat'): sys.exit('ratings already checked')
T={t['id']:t for t in d['teams']}
nn=lambda s:''.join(c for c in U.normalize('NFD',s.replace('-',' ').replace("'",'')) if c.isascii()).lower()
LF={'E':1,'ACB':.86,'U':.84,'B':.8,'ABA':.78,'GBL':.72,'ISR':.72,'LKL':.68,'N':1,'G':.6}
def S(r):
    y,lg,g,mn,pts,reb,ast,stl,blk,to,p2,p3,ft,a3=r[:14]
    if not mn or pts is None or not g: return None
    p2=(p2 or 50)/100;p3=(p3 or 0)/100;a3=a3 or 0;m3=a3*p3;pt2=max(0,pts-3*m3);ftm=min(pt2,.19*pts);m2=(pt2-ftm)/2;miss=m2*(1/max(.3,p2)-1)+(a3-m3)
    v=pts+.65*(reb or 0)+1.15*(ast or 0)+1.3*(stl or 0)+.8*(blk or 0)-1.1*(to or 0)-.7*miss
    return (v*.55+v/mn*22*.45)+mn*.16
def score(p,nba):
    A=[]
    for r in p[18]:
        if r[0]<25 or (nba and r[1]!='N') or r[1]=='C': continue
        s=S(r)
        if not s: continue
        w=(1.6*r[2] if r[0]==26 else .8*r[2]) if nba else (3.4*min(r[2],19) if r[0]==26 else .8*min(r[2],38))*(1 if r[1] in 'EUB' else .55)*(.3 if r[1]=='G' else 1)
        if r[0]==26 and r[3]<8 and not nba: w*=.5
        A.append((w,s*LF.get(r[1],.66)**.9))
    W=sum(a[0] for a in A)
    return (sum(a[0]*a[1] for a in A)/W,W) if W>=12 else None
G=collections.defaultdict(list)
for p in d['players']:
    t=T.get(p[8])
    if t and t['lg']!='G':
        s=score(p,t['lg']=='N')
        if s: G[t['lg'] if t['lg']!='D' else t['d']].append((s,p))
new={}
for k,L in G.items():
    if len(L)<30: continue
    L.sort(key=lambda x:-x[0][0]); O=sorted([p[10] for _,p in L],reverse=True)
    mu=st.mean(s[0] for s,_ in L);sd=st.pstdev([s[0] for s,_ in L]);om=st.mean(O);od=st.pstdev(O)
    for i,(s,p) in enumerate(L):
        q=O[i]; g=lambda y:sum(r[2] for r in p[18] if r[0]==y and r[1]=='N')
        if k=='N':
            hurt=g(26)<15 and g(25)>=25; v=p[10]*.15+q*.85 if hurt and q>p[10] else p[10]*.75+q*.25 if s[1]>=40 else p[10]
        else:
            z=om+(s[0]-mu)/sd*od*(1.22 if k=='E' else 1.08); w=.8 if k=='E' else .5; nw=w*z+(1-w)*q
            a=(.95 if k=='E' else .7)*min(1,s[1]/45); v=p[10]*(1-a)+nw*a
            sal=KN.SAL.get(nn(p[1]+' '+p[2]),0) if k=='E' else 0
            if sal>=700: v=.84*v+.16*min(80,72.5+7*math.log(sal/1000))
        few=k=='E' and sum(r[2] for r in p[18] if r[1]=='E')<10      # hardly any EuroLeague games yet
        new[p[0]]=max(p[10]-5,min(p[10]+(4 if few else 9),v))
HAND={('Tyrese','Haliburton'):90}      # missed all of last season, 8 games this season: level from before the injury
for p in d['players']:
    if (p[1],p[2]) in HAND: new[p[0]]=HAND[(p[1],p[2])]
hv=lambda b:float(b[:4] or 2000)+int(b[5:7] or 6)/12
d['fix']={}
for p in d['players']:
    if p[0] not in new: continue
    v=round(new[p[0]]); dv=v-p[10]
    if not dv: continue
    ck=nn(p[1]+' '+p[2]) in KN.ATT
    if not ck: p[12]=[max(22,min(99,round(a+dv*(0 if k in('ft','spd','vrt','str') else .7)))) for k,a in zip(d['ak'],p[12])]
    age=2026.8-hv(p[3]); q=p[11]; p[10]=v; p[11]=v if age>=28 else max(v,min(97,p[11]+round(dv*.8)))
    d['fix'][p[0]]=[dv,p[11]-q,int(ck)]      # for careers saved with the old numbers
d['rat']=1; json.dump(d,open(F,'w'),ensure_ascii=False,separators=(',',':'))
