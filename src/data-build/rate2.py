# ===== second half: one rating scale, contracts, money, coaches, schedules =====
AK='fin pst mid thr ft hnd pas scr orb drb stl blk per int spd vrt str sta iq'.split()
# fill the draft board to 100 with the most productive remaining underclassmen
have={p['bd'] for p in P.values() if p.get('bd')}; cand=[]
for n,xs in col.items():
    for x in xs:
        if 'C'+x['athlete']['id'] in P: continue
        g=x['categories'][0]['values'];o=x['categories'][1]['values'];d_=x['categories'][2]['values']
        if g[0]<6 or g[1]<24: continue
        cand.append((o[0]+.9*(g[12] if len(g)>12 else g[-1])+1.3*o[10]-1.4*o[11]+1.6*d_[0]+1.6*d_[1]-.55*(o[2]-o[1]),x))
MAJ={'DUKE','UK','KU','UNC','UCLA','ARIZ','CONN','HOU','ILL','MICH','MSU','PUR','IOWA','WIS','OSU','IND','TENN','ARK','ALA','AUB','FLA','LSU','MISS','MSST','SC','UGA','VAN','TEX','TA&M','OU','MIZ','BAY','TTU','TCU','KSU','ISU','WVU','UCF','CIN','BYU','UTAH','COLO','ASU','LOU','SMU','STAN','CAL','ND','PITT','CLEM','FSU','MIA','NCSU','UVA','VT','WAKE','GT','SYR','BC','GONZ','SJU','NOVA','MARQ','CREI','PROV','HALL','BUT','XAV','GTWN','DEP','USC','ORE','WASH','MD','RUTG','PSU','NEB','MINN','NW','SDSU','SLU','DAY','VCU','MEM'}
cand=[c for c in cand if c[1]['athlete'].get('teamShortName') in MAJ]; cand.sort(key=lambda c:-c[0]); nxt=max(have)+1
for s_,x in cand:
    if nxt>100: break
    a=x['athlete']; k='C'+a['id']; pos={'Guard':'SG','Forward':'SF','Center':'C'}.get(a['position']['name'],'SF')
    P[k]=PRO[k]=dict(key=k,f=a['firstName'],l=a['lastName'],born='2006-01-15',ht=0,wt=0,ctry='USA',rp='C' if pos=='C' else 'Guard' if pos=='SG' else 'Forward',team='',num='',start='',bpos=pos,bd=nxt,sch=a['teamShortName'],cls='',fill=1); eid[a['id']]=k; nxt+=1
for q in range(1,12):
    nbarec(f'{R2}/nba/c_{q}.json',2026,'C',lambda x:eid.get(x['athlete']['id']) if P.get(eid.get(x['athlete']['id']),{}).get('fill') and not REC[eid[x['athlete']['id']]] else None)
CLSAGE={'Freshman':19.0,'Sophomore':20.0,'Junior':21.0,'Senior':22.2}
for k,p in PRO.items():
    if not p['born'] or p['born']=='2007-06-15':
        ag=CLSAGE.get(p.get('cls'),19.6); p['born']=f'{int(2026.9-ag)}-{1+int(h01(k)*11):02d}-15'
bi2=json.load(open(R2+'/bio.json')) if os.path.exists(R2+'/bio.json') else {}
# keep rostered players + unattached ones with a real sample
for k in list(P):
    p=P[k]
    if p.get('sch'): continue
    if not p['team'] and (sum(r['mn'] for r in REC[k])<140 or not p['ht']): del P[k]
FAC={'N':1,'E':.845,'ACB':.70,'U':.72,'BSL':.68,'ABA':.655,'B':.69,'GBL':.62,'ISR':.62,'LKL':.585,'G':.645,'C':.60}
SHIFT={'N':0,'E':.004,'ACB':-.002,'U':-.006,'ABA':-.008,'B':-.01,'GBL':-.01,'ISR':-.012,'LKL':-.016,'G':-.006,'C':-.012}
LQ={'N':1,'E':.76,'ACB':.44,'U':.46,'BSL':.42,'ABA':.38,'B':.41,'GBL':.3,'ISR':.3,'LKL':.24,'G':.3,'C':.2}
CN=('pts','a2','a3','fa','orb','drb','ast','stl','tov','blk','pf','fd')
def grp(p):
    b=p.get('bpos')
    if b: return 'G' if b in('PG','SG') else 'C' if b=='C' else 'F'
    r=p['rp'] or ''; return 'C' if r.startswith('C') else 'G' if ('Guard' in r or r.startswith('G')) else 'F'
def wy(r,p): return 1 if r['yr']==2026 else p['wp']
for k,p in P.items():
    m=sum(r['mn'] for r in REC[k] if r['yr']==2026); p['wp']=1 if m<150 else .75 if m<400 else .5
AVG={}
for g in 'GFC':
    tot=Counter()
    for k,p in P.items():
        if grp(p)==g:
            for r in REC[k]:
                w=wy(r,p); tot['mn']+=r['mn']*w
                for c in CN: tot[c]+=r[c]*w*(FAC[r['lg']] if c not in('tov','pf') else 1)
    AVG[g]={c:tot[c]/tot['mn']*36 for c in CN}
HT={'G':191,'F':202,'C':210}
PNX={'Point Guard':'PG','Shooting Guard':'SG','Small Forward':'SF','Power Forward':'PF','Center':'C','PG':'PG','SG':'SG','SF':'SF','PF':'PF','C':'C'}
for k,p in P.items():
    g=grp(p); R=REC[k]; mn=sum(r['mn']*wy(r,p) for r in R); K=200
    if not p['ht'] or p['ht']<160: p['ht']=HT[g]; p['hte']=1
    v={}; p['v']=v; v['mn']=mn
    for c in CN:
        s=sum(r[c]*wy(r,p)*(FAC[r['lg']] if c not in('tov','pf') else 1) for r in R)
        pri=AVG[g][c]*(.6 if c in('pts','ast','stl','blk','fd','fa') else .82 if c not in('tov','pf') else 1.1)
        v[c]=(s+pri*K/36)/(mn+K)*36
    def pct(m,a,prior,kk):
        ms=sum(wy(r,p)*r[m] for r in R); As=sum(wy(r,p)*r[a] for r in R); sh=sum(wy(r,p)*r[a]*SHIFT[r['lg']] for r in R)
        return (ms+sh+prior*kk)/(As+kk)
    v['ftp']=pct('fm','fa',{'G':.78,'F':.74,'C':.67}[g],14); a3r=sum(wy(r,p)*r['a3'] for r in R)/(mn+60)*36
    v['p3']=pct('m3','a3',min(.36,.27+.012*a3r+.10*(v['ftp']-.72)),85); v['p2']=pct('m2','a2',{'G':.48,'F':.52,'C':.57}[g],45)
    cur=[r for r in R if r['yr']==2026 and r['mn']>40] or R
    # strongest league he actually plays in defines his level
    best=max(cur,key=lambda r:r['mn']/max(1,r['gp'])*LQ[r['lg']]*min(1,r['gp']/6),default=None)
    v['mpg']=best['mn']/best['gp'] if best else 0; v['mq']=v['mpg']*(LQ[best['lg']] if best else 0)*(min(1,best['gp']/7) if best else 0)
    v['lgq']=(sum(LQ[r['lg']]*r['mn']*wy(r,p) for r in R)+.12*60)/(mn+60)
    v['age']=2026.8-float(p['born'][:4] or 2000)-(int(p['born'][5:7] or 6)/12 if p['born'][5:7] else .5)
    m2=v['p2']*v['a2'];m3=v['p3']*v['a3'];miss=v['a2']-m2+v['a3']-m3
    v['gs']=2*m2+3*m3+v['ftp']*v['fa']-.62*miss-.4*(v['fa']*(1-v['ftp']))+.7*v['orb']+.35*v['drb']+.75*v['ast']+1.1*v['stl']+.8*v['blk']-.95*v['tov']-.35*v['pf']+.25*v['fd']
    v['use']=v['a2']+v['a3']+.44*v['fa']+v['tov']; h=p['ht']
    pos=p.get('bpos') if p.get('bpos') in('PG','SG','SF','PF','C') else PNX.get(p['rp'])
    if not pos:
        if g=='G': pos='PG' if (v['ast']>4.2 or h<=186 or (h<=191 and v['ast']>3.0)) and h<201 else ('SF' if h>=200 and v['ast']<3.2 else 'SG')
        elif g=='F': pos='C' if h>=210 and v['a3']<1.5 else 'PF' if h>=203 or (h>=201 and v['drb']>4.6) else 'SF'
        else: pos='C' if h>=204 else 'PF'
    p['pos']=pos; p['score']=v['gs']*.118+v['mq']*.105+v['lgq']*2.3
ALL=list(P.values()); mean=lambda xs:sum(xs)/max(1,len(xs))
# score -> overall. Anchored on the NBA: best player 99, median rotation player mid 70s; everyone else sits on the same line.
ns=sorted([p['score'] for p in ALL if (p['team'] or '')[:2]=='N-' and p['v']['mn']>100],reverse=True)
q=lambda r:ns[min(len(ns)-1,r)]
ANC=[(q(0),98),(q(4),95),(q(14),91),(q(40),86),(q(90),82),(q(160),78.5),(q(250),75.5),(q(340),72.5),(q(420),69.5)]
ANC=[(max(a,ANC[i+1][0]+.001) if i<len(ANC)-1 else a,b) for i,(a,b) in enumerate(ANC)]
def ovof(s):
    if s>=ANC[0][0]: return 98
    for (a,x),(b,y) in zip(ANC,ANC[1:]):
        if s>=b: return y+(x-y)*(s-b)/(a-b)
    a,x=ANC[-1]; return max(40,x-(a-s)*5.2)
CLB={'BBL':61,'LBA':62,'LNB':61.5,'BSL':61.5,'ISR':60,'ACB':64,'ABA':59.5,'GBL':59.5,'LKL':57.5}
HOME={'BBL':{'GER'},'LBA':{'ITA'},'LNB':{'FRA'},'BSL':{'TUR'},'ISR':{'ISR'},'ACB':{'ESP'},'ABA':{'SRB','SLO','CRO','BIH','MNE'},'GBL':{'GRE'},'LKL':{'LTU'}}
for p in ALL:
    v=p['v']; t=T.get(p['team'] or ''); p['ovr']=ovof(p['score'])
    if v['mn']<60 and not p.get('sch'):   # no usable stat line: estimate from league, passport and age
        d=(t or {}).get('d','')
        if t and t['id'] in KN.LNB: pass
        b=CLB.get(d,62)+(2 if p['ctry'] not in HOME.get(d,()) else -2.5)+(h01(p['key']+'o')-.5)*6
        if t and t['lg'] in 'EUB': b=min(b,{'E':67,'U':65,'B':64}[t['lg']])
        if t and t['lg']=='N': b=70 if v['age']<24 else 69
        if t and t['lg']=='G': b=62
        a=v['age']; b-=max(0,22-a)*2.2; b-=max(0,a-34)*1.2
        p['ovr']=max(44,b); p['est']=1
    _s=KN.SAL.get(nn(p['f']+' '+p['l']),0)
    if _s>=700 and t and t['lg']=='E': p['ovr']=max(p['ovr'],p['ovr']*.4+.6*(72.5+7.0*math.log(_s/1000)+.0))
    if p.get('sch'): p['ovr']=max(60,min(81,79.5-3.2*math.log(max(1,p['bd']))+(v['gs']-11)*.18))
    n=nn(p['f']+' '+p['l']); p['n']=n
TOP={'victor wembanyama':99,'nikola jokic':98,'shai gilgeous alexander':98,'luka doncic':96,'giannis antetokounmpo':95}
for p in ALL:
    if p['n'] in TOP: p['ovr']=TOP[p['n']]
def ranker(f):
    xs=sorted(f(p) for p in ALL); n=len(xs); return lambda p:bisect.bisect_left(xs,f(p))/(n-1)
PTS=[(0,28),(.03,36),(.12,46),(.3,57),(.5,65),(.7,72),(.85,79),(.94,87),(.985,94),(1,99)]
def curve(q,pts=PTS):
    for (a,x),(b,y) in zip(pts,pts[1:]):
        if q<=b: return x+(y-x)*(q-a)/(b-a)
    return pts[-1][1]
PI={'PG':0,'SG':1,'SF':2,'PF':3,'C':4}
bmi=lambda p:(p['wt']/(p['ht']/100)**2 if p['wt']>60 else 23.6+PI[p['pos']]*.35)
ov=lambda p:(p['ovr']-65)/10
M=dict(
 fin=lambda p:(p['v']['p2']-.52)*8+(p['v']['a2']+.6*p['v']['fa'])*.12+PI[p['pos']]*.08+ov(p)*.5,
 pst=lambda p:PI[p['pos']]*.7+(p['v']['p2']-.52)*4+p['v']['a2']*.08+(bmi(p)-24)*.1-p['v']['a3']*.08+ov(p)*.35+p['v']['fa']*.06,
 mid=lambda p:(p['v']['ftp']-.75)*4.5+(p['v']['p2']-.52)*2+p['v']['a2']*.08-PI[p['pos']]*.14+(p['v']['p3']-.34)*5+ov(p)*.5,
 thr=lambda p:(p['v']['p3']-.34)*15+min(p['v']['a3'],8)*.27+(p['v']['ftp']-.75)*1.5+ov(p)*.2,
 ft=lambda p:p['v']['ftp'],
 hnd=lambda p:p['v']['ast']*.28-PI[p['pos']]*.75-max(0,p['v']['tov']-.42*p['v']['ast']-.6)*.35+p['v']['use']*.03+ov(p)*.3,
 pas=lambda p:p['v']['ast']+.6*p['v']['ast']/max(1,p['v']['tov'])+ov(p)*.5-PI[p['pos']]*.1,
 scr=lambda p:PI[p['pos']]*.8+(bmi(p)-24)*.12+p['v']['orb']*.12+(p['ht']-200)*.02+p['v']['age']*.02,
 orb=lambda p:p['v']['orb'],drb=lambda p:p['v']['drb'],
 stl=lambda p:p['v']['stl']+ov(p)*.1, blk=lambda p:p['v']['blk']+(p['ht']-200)*.012,
 per=lambda p:p['v']['stl']*.9+p['v']['mpg']*.03-abs(p['ht']-198)*.05-PI[p['pos']]*.22-max(0,p['v']['use']-13)*.17-max(0,p['v']['age']-31)*.12+ov(p)*.6-(p['v']['pf']-3)*.1-max(0,bmi(p)-26)*.1,
 int=lambda p:p['v']['blk']*.7+p['v']['drb']*.13+(p['ht']-200)*.075+PI[p['pos']]*.4+(bmi(p)-24)*.05+ov(p)*.4+p['v']['mpg']*.012,
 spd=lambda p:-PI[p['pos']]*.55-(p['ht']-195)*.02-max(0,p['v']['age']-28)*.15+p['v']['stl']*.35+p['v']['fa']*.05-(bmi(p)-24)*.12+ov(p)*.2+(h01(p['key']+'s')-.5)*.5,
 vrt=lambda p:p['v']['blk']*.5+p['v']['orb']*.18+p['v']['fa']*.08-max(0,p['v']['age']-27)*.16-max(0,p['ht']-206)*.05-max(0,bmi(p)-25.5)*.22+(p['v']['p2']-.52)*4-p['v']['a3']*.06+ov(p)*.25+(h01(p['key']+'v')-.5)*.6,
 str=lambda p:PI[p['pos']]*.4+(p['ht']-195)*.03+(bmi(p)-24)*.2+p['v']['orb']*.12-max(0,22-p['v']['age'])*.22+(h01(p['key']+'b')-.5)*.3,
 sta=lambda p:p['v']['mpg']*.09-max(0,p['v']['age']-31)*.12-PI[p['pos']]*.04+ov(p)*.2,
 # basketball IQ: decisions (assist/turnover relative to position), fouls, shot quality, experience, level played at
 iq=lambda p:(p['v']['ast']/max(.9,p['v']['tov'])-[1.9,1.35,1.15,.95,.8][PI[p['pos']]])*.75-(p['v']['pf']-[2.8,2.8,3.1,3.6,4.2][PI[p['pos']]])*.22-(p['v']['tov']/max(6,p['v']['use'])-.14)*7+min(max(p['v']['age'],19),34)*.085+ov(p)*.55)
Q={a:ranker(f) for a,f in M.items()}
for p in ALL:
    v=p['v']; a={k:curve(Q[k](p)) for k in M}; a['ft']=max(25,min(98,75+(v['ftp']-.76)*150))
    for k in a:
        if k not in('ft','spd','vrt','str','iq'): a[k]=a[k]*.84+p['ovr']*.16
    a.update(KN.ATT.get(p['n'],{})); p['a']={k:int(max(22,min(99,round(a[k])))) for k in AK}
    if p['n'] in KN.ATT: p['ck']=1
    age=v['age']; bd=p.get('bd')
    up=max(0,28-age)*(.75+1.0*h01(p['key']+'p')) if age<28 else 0
    if bd: up=max(up,16-3.0*math.log(bd)+3*h01(p['key']+'q'))
    if (p['team'] or '')[:2]=='N-' and age<24: up=max(up,(24.5-age)*1.7)
    p['pot']=int(max(round(p['ovr']),min(97,round(p['ovr']+up*(1 if p['ovr']<80 else .7))))); p['ovr']=int(round(p['ovr']))
    if age>=28: p['pot']=p['ovr']
    p['u']=round(v['use'],1); p['t3']=round(v['a3']/max(1,v['a2']+v['a3']),2); p['tf']=round(v['fa']/max(1,v['a2']+v['a3']),2)
# ---------- contracts. until = season end year
trk=text(open(R2+'/../p/track.html').read()); CON={}
for l in trk.split('\n'):
    m=re.match(r'^(PG|SG|SF|PF|C)(?:/\w+)* \| ([^|(]+?)(?: \([^)]*\))? \| (.*?) \|',l)
    if m:
        st=m[3]; y=re.search(r'until (20\d\d)(?: *\+ *(\d))?',st); CON[nn(m[2])]=(int(y[1]) if y else 0,int(y[2] or 0) if y else 0,'loan' in st.lower(),st)
hit=0
bl=defaultdict(list)
for p in ALL:
    if p['team'] and p['team'][0]=='E': bl[p['n'].split()[-1]].append(p)
for n,(y,o,ln,st) in CON.items():
    c=[p for p in ALL if p['n']==n and p['team'][:1] in 'EUBD'] or [p for p in bl.get(n.split()[-1],[]) if similar(n,p['n'])]
    if len(c)>=1 and y: c[0]['until']=max(2027,y); c[0]['copt']=o; c[0]['loan']=ln; c[0]['csrc']=1; hit+=1
print('real contract terms',hit,'of',len(CON))
for p in ALL:
    t=p['team'] or ''
    if t[:1]=='N':
        p['until']=2027+max(0,int(p.get('nyr') or 1)-1) if p.get('nyr') else 2027; p['sal']=round((p.get('nsal') or 0)*KN.USD/1000) or 540; p['csrc']=1 if p.get('nsal') else 0
        if not p.get('nsal'):
            if p['ovr']<75: p['tw']=1
            else: p['sal']=int(round(KN.USD*(2500+max(0,p['ovr']-74)**1.75*330),-1)); p['until']=2028
    elif t[:1]=='G': p['until']=2027; p['sal']=39
    elif t:
        if not p.get('until'):
            h=h01(p['key']+'c'); a=p['v']['age']; p['until']=2027 if h<(.5 if a<33 else .8) else 2028 if h<.84 else 2029
# ---------- club money
def tier(t): return {'E':0,'U':1,'B':1}.get(t['lg'],2)
for t in T.values():
    if t['lg'] in 'NG': continue
    k=t['id']; src='est.'; bud=0
    if k in KN.MONEY: bud,pay,src=KN.MONEY[k]
    elif WT.get(k) in KN.LNB: bud,pay=KN.LNB[WT[k]]; src='BN'
    else: pay=KN.PAY.get(k) or KN.PAYD.get(t['d'],.9)*(1 if t['lg']=='D' else 1.25)*(.85+.3*h01(k))
    tx=KN.TAX.get(t['ctry'],1.5)
    if not bud: bud=round(pay*tx*1.72+1,1)
    t.update(pay=round(pay*1000),bud=round(bud*1000),tax=tx,msrc=src)
    ps=sorted([p for p in ALL if p['team']==k],key=lambda p:-p['ovr']); left=pay*1000; unk=[]
    for p in ps:
        s=KN.SAL.get(p['n'])
        if s: p['sal']=s; p['ssrc']=1; left-=s
        else: unk.append(p)
    w=[(p,math.exp((p['ovr']-60)*.145)*(.35 if p['v']['age']<21 else 1)*(1+.12*((p['ctry']=='USA')))) for p in unk]; W_=sum(x for _,x in w) or 1; left=max(left,pay*1000*.22)
    cap=min([x['sal'] for x in ps if x.get('ssrc')] or [9e9]) if k in('E-TEL',) else 9e9
    for p,x in w: p['sal']=max(12,int(round(min(left*x/W_,max(pay*1000*.17,60)),-1)))
for p in ALL:
    if not p['team']: p['sal']=0;p['until']=0
    n=p['n']; p['pers'],p['note']=KN.PERS.get(n,('',''))
    if n in KN.BUYOUT: p['bo']=KN.BUYOUT[n]
# ---------- stature from money + squad quality
for t in T.values():
    ps=sorted([p['ovr'] for p in ALL if p['team']==t['id']],reverse=True)[:10]; t['q']=round(mean(ps),1)
    if t['lg']=='N': t['pr']=round(70+(t['q']-74)*1.6); t['pay']=0;t['bud']=0;t['tax']=1;t['msrc']='real contracts'
    elif t['lg']=='G': t['pay']=600;t['bud']=2500;t['tax']=1;t['msrc']='est.'
    else: t['pr']=int(max(30,min(99,round(38+17.5*math.log(1+t['pay']/900)))))
    if t['id'] in PREST and t['lg']!='G' : t['pr']=round((t['pr']+PREST[t['id']])/2)
hc=json.load(open(R2+'/hca.json'))
for t in T.values():
    c=t['id'][2:]; x=hc.get(c) if t['lg'] in 'EU' else None
    t['hca']=x['adj'] if x and x['n']>25 else {'N':2.3,'G':2.2}.get(t['lg'],3.4 if t['ctry'] in('SRB','GRE','TUR','MNE','LTU') else 2.9); t['hcs']=x['n'] if x and x['n']>25 else 0
    t.setdefault('ar','');t.setdefault('cap',0)
# ---------- coaches + staff
REP=eval(re.search(r'^REP=(\{.*?\})$',open(os.path.join(HERE,'orig_build.py')).read(),re.M)[1]); REP.update({'pedro martinez':93,'sarunas jasikevicius':95,'erik spoelstra':95,'steve kerr':92})
# current head coaches named by Wikipedia for the domestic leagues
wl=json.load(open(R2+'/wiki/leagues.json'))
def hcs(w):
    out={}
    for tb in re.findall(r'\{\|.*?\n\|\}',w,re.S):
        if 'ead coach' not in tb: continue
        for row in re.split(r'\n\|-[^\n]*',tb)[1:]:
            cells=[c for c in re.split(r'\n\s*\||\|\|',row) if c.strip()]
            if len(cells)<2: continue
            hd=[re.sub(r'\W','',c).lower() for c in re.split(r'\n!|!!',tb.split('|-')[1] if tb.count('|-')>1 and '!' in tb.split('|-')[1] else tb.split('|-')[0])][1:]
            idx=next((i for i,h in enumerate(hd) if 'headcoach' in h),1)
            if idx<len(cells): 
                cl=lambda s:re.sub(r'\{\{[^{}]*\}\}|<ref.*?</ref>|<[^>]*>','',re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]',r'\1',s)).strip(' |')
                out[re.sub(r'\s+',' ',cl(cells[0]))]=(cl(cells[idx]),(re.findall(r'flagicon\|(\w{3})',cells[idx]) or [''])[0].upper())
    return out
HC={}
for w in wl.values(): HC.update(hcs(w))
cur_h={c['team'] for c in COACH.values() if c['role']=='H'}; nh=0
def tmatch(nm): 
    n=nn(nm)
    for i,a in WT.items():
        if similar(n,nn(a)) or n in nn(a) or nn(a) in n or nn(T[i]['name'])==n or nn(T[i]['sh']) in n.split(): return i
for nm,(c,ct) in HC.items():
    i=tmatch(nm)
    if i and c and 3<len(c)<40 and i not in cur_h: addc(c,1974,ct or T[i]['ctry'],i,'H','D'); cur_h.add(i); nh+=1
for i,a in WT.items():
    if i in cur_h: continue
    m=re.search(r'\|\s*(?:headcoach|head_coach|coach)\s*=\s*([^\n]*)',pages.get(a,''),re.I)
    if m:
        c=re.sub(r'\{\{[^{}]*\}\}|<ref.*?(</ref>|/>)|<[^>]*>','',re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]',r'\1',m[1])).strip(' |')
        if 3<len(c)<40: addc(c,1974,T[i]['ctry'],i,'H','D'); cur_h.add(i); nh+=1
XC=json.load(open(R2+'/hc_extra.json')); XC.update({'D-2466':'Paulius Malašauskas','D-254':'Evaldas Beržininkaitis','D-3485':'Interim Coach'})
for i,c in XC.items():
    c=c.split('=')[-1].strip()
    if i in T and i not in cur_h and c: addc(c,1974,T[i]['ctry'],i,'H','D'); cur_h.add(i); nh+=1
print('domestic head coaches',nh)
STAFF=defaultdict(list)
for c in 'EU':
    for f in G(f'{c}_people_*.json'):
        for x in json.load(open(f)):
            if x['type']=='A' and x['active']:
                a,b=flip(x['person']['name']); STAFF[f'{c}-{f[-8:-5]}'].append(a+' '+b)
print('ZAL staff',STAFF.get('E-ZAL'))
def zr(ts,key):
    return
CO=[]
SYS=['pnr','motion','stagger','post','rungun','princeton','star','drive']; COV=['drop','hedge','switch','ice','zone','matchup','press']
for c in COACH.values():
    n=nn(c['name']); t=T.get(c['team'] or ''); r=lambda s:h01(n+s); cu=KN.COACH.get(n)
    base=(t['pr']*.45+38 if t else {'E':74,'U':68,'B':66,'G':62,'N':80,'D':60}.get(c['lg'],62))-(0 if c['role']=='H' else 6)
    if t and t['lg']=='N': base=82
    m=REP.get(n,base+(r('m')-.5)*8)
    if cu: s,cv,tp,dm,dv,di,ro,nt=cu; row=[s,cv,int(tp),int(dm),int(dv),int(di),int(ro),nt,1]
    else: row=[SYS[int(r('s')*7.99)] if r('s')<.55 else 'pnr' if r('z')<.6 else 'motion',COV[int(r('c')*6.99)] if r('c')<.4 else 'drop' if r('y')<.55 else 'hedge' if r('y')<.8 else 'switch',int(30+r('t')*45),int(7+r('d')*9),int(7+r('v')*10),int(8+r('i')*8),int(9+r('o')*2.99),'',0]
    CO.append([c['name'],int(c['born'] or 1974),c['ctry'],c['team'] or '',int(max(40,min(98,m))),row,KN.COACHSAL.get(n,0),c['role']])
heads=Counter(c[3] for c in CO if c[3]); miss=[i for i in T if not heads[i]]; print('no coach',[(i,T[i]['sh']) for i in miss],[i for i in heads if heads[i]>1])
# fill a missing bench with an unattached real coach of the same country
free=[c for c in CO if not c[3]]
for i in miss:
    c=next((c for c in free if c[2]==T[i]['ctry'] and not c[3]),None) or next(c for c in free if not c[3]); c[3]=i
seen=set()
for c in CO:
    if c[3] in seen and c[3]: c[3]=''
    seen.add(c[3])
# ---------- schedules (real): EL, EC, BCL, NBA
d0=datetime.date(2026,9,28); dn=lambda s:(datetime.date.fromisoformat(s[:10])-d0).days
SCH=[['E',dn(g['date']),g['round'],'E-'+g['local']['club']['code'],'E-'+g['road']['club']['code']] for g in egames]+[['U',dn(g['date']),g['round'],'U-'+g['local']['club']['code'],'U-'+g['road']['club']['code']] for g in ugames]+[['B',dn(g['gameDateTime']),0,'B-'+g['teamA']['code'],'B-'+g['teamB']['code']] for g in bg]
nbg=0
for m in('202610','202611','202612','202701','202702','202703','202704'):
    for e in json.load(open(f'{R2}/nba/sd_{m}.json'))['events']:
        if e['season']['slug']!='regular-season': continue
        h={c['homeAway']:c['team']['abbreviation'] for c in e['competitions'][0]['competitors']}
        if 'N-'+h['home'] in T and 'N-'+h['away'] in T:
            dt=(datetime.datetime.fromisoformat(e['date'].replace('Z','+00:00'))-datetime.timedelta(hours=6)).date(); SCH.append(['N',(dt-d0).days,0,'N-'+h['home'],'N-'+h['away']]); nbg+=1
print('NBA games',nbg,Counter(Counter([g[3] for g in SCH if g[0]=='N']+[g[4] for g in SCH if g[0]=='N']).values()))
cn=Counter([g[3] for g in SCH if g[0]=='N']+[g[4] for g in SCH if g[0]=='N']); xx=[t for t,c in cn.items() if c>82]
if len(xx)==2: SCH.remove(next(g for g in SCH if g[0]=='N' and {g[3],g[4]}==set(xx) and 60<g[1]<95))   # NBA Cup final does not count
SCH.sort(key=lambda g:g[1])
# ---------- injuries from the user's tracker
INJ=json.load(open(R2+'/injuries.json')); byn={}
for b,x in INJ['players'].items(): byn[nn(x['name'])]=x
m_=0
for p in ALL:
    x=byn.get(p['n'])
    if x:
        m_+=1; p['inj']=[x['n'],x['days'],Counter(x['parts']).most_common(1)[0][0]]
        s=[z for z in x['now'] if z['start']<='2026-10-02']
        if s and s[0]['k'] not in('Illness','Undisclosed'): p['inj'].append(s[0]['k'])
print('tracker injuries matched',m_)
def st(r):
    g=max(1,r['gp']); f=lambda x:round(x/g,1); return [r['yr']-2000,r['lg'],int(r['gp']),f(r['mn']),f(r['pts']),f(r['orb']+r['drb']),f(r['ast']),f(r['stl']),f(r['blk']),f(r['tov']),round(100*r['m2']/r['a2'],1) if r['a2'] else 0,round(100*r['m3']/r['a3'],1) if r['a3'] else 0,round(100*r['fm']/r['fa'],1) if r['fa'] else 0,round(r['a3']/g,1)]
PL=[]
for p in sorted(ALL,key=lambda p:(p['team'] or 'zz',-p['ovr'])):
    R=sorted([r for r in REC[p['key']] if r['gp']],key=lambda r:(-r['yr'],-r['mn']))[:6]
    x={}
    for a,b in(('est','e'),('ck','k'),('hte','h'),('csrc','cs'),('ssrc','ss'),('copt','o'),('loan','ln'),('tw','tw'),('exp','xp'),('bd','bd'),('sch','sc'),('inj','ij'),('bo','bo'),('pers','ps'),('note','nt'),('cls','cl'),('fill','fl')):
        if p.get(a): x[b]=p[a]
    PL.append([p['key'],p['f'],p['l'],p['born'],p['ht'],p['wt'] if p['wt']>60 else 0,p['ctry'],p['pos'],p['team'] or '',str(p['num'] or ''),p['ovr'],p['pot'],[p['a'][k] for k in AK],p['u'],p['t3'],p['tf'],p['sal'],p['until'],[st(r) for r in R],x])
for t in T.values(): t.setdefault('rw',0);t.setdefault('rl',0)
import extra as X
for i,t in T.items():
    a=i[2:]
    if t['lg']=='N':
        t['ar'],t['cap']=X.NAR.get(a,('Home arena',18000)); o=X.NOW.get(a); t['ow']=[o[0],o[1],''] if o else None
        t['sp']=([[X.PATCH[a],'shirt',X.PMONEY.get(a,10000),0]] if a in X.PATCH else [])
        t['ar'] and t['sp'].append(['Arena naming partner','name',X.PMONEY.get(a,10000)*.8,0])
    else: t['ow']=list(X.OW[i]) if i in X.OW else None; t['sp']=[list(z) for z in X.SP.get(i,[])]; t['rs']=1 if i in X.SP and X.SP[i] else 0
TE=[{k:t[k] for k in('id','lg','name','sh','code','city','ctry','c1','c2','conf','pr','e','d','dg','rw','rl','pay','bud','tax','msrc','hca','hcs','ar','cap')}|({'par':t['par']} if t.get('par') else {})|{'ow':t['ow'],'sp':t['sp'],'st':STAFF.get(t['id'],[])[:6],'tr':list(KN.TRAINER.get(t['id'],()))} for t in T.values()]
json.dump(dict(ak=AK,teams=TE,players=PL,coaches=CO,sched=SCH,inj=INJ['types'],riv=X.RIV,col=X.COL),open(OUT,'w'),separators=(',',':'),ensure_ascii=False)
print('teams',len(TE),'players',len(PL),'free',sum(not p[8] and 'sc' not in p[19] for p in PL),'est',sum('e' in p[19] for p in PL),'coaches',len(CO),'KB',os.path.getsize(OUT)//1024,Counter(t['d'] for t in TE))
if '-v' in sys.argv:
    show=lambda z,n=16:[print('  ',p[10],p[11],p[1],p[2],p[7],p[8],'sal',p[16],p[17],dict(zip(AK,p[12]))) for p in z[:n]]
    for lg in 'NEUBGD ':
        z=[p for p in PL if (p[8][:1] or ' ')==lg and 'sc' not in p[19]]; z.sort(key=lambda p:-p[10]); print('\n',lg,len(z),'mean',round(mean([p[10] for p in z]),1)); show(z,14 if lg in 'NE' else 5)
    print('Zalgiris'); show([p for p in PL if p[8]=='E-ZAL'],20)
    print('draft'); show(sorted([p for p in PL if 'bd' in p[19]],key=lambda p:p[19]['bd']),12)
    for l in('E','U','ACB','LKL','ABA','BBL','LNB','LBA','BSL','ISR','GBL','N'): print(l,[(t['sh'],t['q'],t['pr'],t['pay'],sum(p[8]==t['id'] for p in PL)) for t in sorted([t for t in T.values() if t['lg']==l or t['d']==l],key=lambda t:-t['q'])])
