"""Adds the Australian NBL, the Japanese B.League Premier and the wider NCAA to data.json, and corrects the Lithuanian budgets.
usage: python3 add_leagues.py <download folder> <data.json in> <data.json out>
Sources: basketball.com.au squads and stats (29 Dec 2026), bleague.jp player and club pages, Wikipedia (birth dates, coaches, arenas), ESPN college statistics and player pages, BasketNews / tv3.lt budgets."""
import sys,json,re,html,math,hashlib,glob,os
import numpy as np
W,INP,OUT=sys.argv[1:4]
d=json.load(open(INP,encoding='utf8'));AK=d['ak'] if isinstance(d['ak'],list) else 'fin pst mid thr ft hnd pas scr orb drb stl blk per int spd vrt str sta iq'.split()
h=lambda s:int(hashlib.md5(s.encode()).hexdigest()[:8],16)/0xffffffff
PI={'PG':0,'SG':1,'SF':2,'PF':3,'C':4}
def cells(p):
    s=open(p,encoding='utf8',errors='ignore').read();s=re.sub(r'(?s)<(script|style).*?</\1>','',s);s=html.unescape(re.sub(r'<[^>]+>','\n',s));return [x.strip() for x in s.split('\n') if x.strip()]
# ---------- reference: players of European domestic level with a real sample
REF=[]
for p in d['players']:
    R=[r for r in p[18] if r[0]==26 and r[1] in('U','B','ACB','ABA','GBL','LKL','ISR','G','BSL','E') and r[3]>=9 and r[2]>=5]
    if R and p[10]<80:
        r=max(R,key=lambda r:r[2]*r[3]);REF.append((p,r))
LV={'E':6,'U':1.5,'B':0,'ACB':2.5,'ABA':-.5,'GBL':-1,'LKL':-2.5,'ISR':-.5,'G':1.5,'BSL':1.5}
def feat(ht,mn,pts,reb,ast,stl,blk,p3,ft,a3,pi):
    k=36/max(mn,8);return [(ht-200)/6,pi*.75,(pts*k-15)/5,(reb*k-6.5)/2.4,(ast*k-3.2)/1.9,(stl*k-1.2)/.6,(blk*k-.6)/.6,(p3-33)/9 if a3 else -1.6,(ft-74)/11,(a3*k-4.5)/2.8]
FW=np.array([1,1.3,.9,1,1.2,.45,.9,.7,.4,1.1])
X=np.array([feat(p[4],r[3],r[4],r[5],r[6],r[7],r[8],r[11] or 0,r[12] or 70,r[13],PI[p[7]]) for p,r in REF])*FW
AT=np.array([p[12] for p,_ in REF],float);OV=np.array([p[10] for p,_ in REF],float);UT=np.array([[p[13],p[14],p[15]] for p,_ in REF],float)
# overall from per-game production, minutes and league
def prod(mn,pts,reb,ast,stl,blk,eff):return [1,mn,pts,reb,ast,stl,blk,eff]
def ef(r):  # points above what the shots should bring
    return (r[4] or 0)*((r[10] or 50)-52)/100
A=np.array([prod(r[3],r[4],r[5],r[6],r[7],r[8],ef(r)) for _,r in REF]);y=OV-np.array([LV[r[1]] for _,r in REF])
B=np.linalg.solve(A.T@A+np.diag([.01]+[40]*7),A.T@y);print('fit sd',(A@B-y).std().round(2),'n',len(REF))
def attrs(ov,f,seed):
    v=np.array(f)*FW;D=((X-v)**2).sum(1);ix=np.argsort(D)[:9];w=np.exp(-D[ix]/2.2)+.02;w/=w.sum()
    dv=(AT[ix]-OV[ix][:,None]);m=(dv*w[:,None]).sum(0)*1.14;a=[int(round(min(97,max(28,ov+m[i]+(h(seed+str(i))-.5)*4)))) for i in range(19)]
    u=(UT[ix]*w[:,None]).sum(0);return a,u
for p in d['players']:
    if p[6]=='JAP':p[6]='JPN'
def known(f,l,born,tid,num):
    q=next((p for p in d['players'] if (p[1]+' '+p[2]).lower()==(f+' '+l).lower()),None)
    if not q:return False
    if not q[8] and abs(int(q[3][:4] or 0)-int(born[:4]))<=1:q[8]=tid;q[9]=str(num);q[17]=2027;q[16]=wage(q[10],27);print('signed there now:',f,l);return True
    return bool(q[8]) and q[3][:7]==born[:7]
names={(p[1]+' '+p[2]).lower() for p in d['players']}
def wage(ov,age):return max(8,820*math.exp((ov-70)*.155)*math.exp(min(0,ov-67)*.13)*(.7 if age>36 else 1))
def add(pid,f,l,born,ht,wt,ct,pos,tm,num,r,lg,lvl,shift=0,imp=0,yr=2,est=0,cap=78):
    G,mn,pts,reb,ast,stl,blk,to,p2,p3,ft,a3,known=r
    if G:
        c=min(1,G*mn/260);o=float(np.dot(prod(mn,pts,reb,ast,stl,blk,(pts*((p2 or 50)-52)/100)),B));o=61+(o-61)*(1.42 if o>61 else 1.15)+lvl+shift;base=57+lvl+(4 if imp else 0);ov=base+(o-base)*(.35+.65*c)
    else: ov=56+lvl+(6 if imp else -2)
    ov=int(round(min(cap,max(44,ov))));ff=feat(ht,mn if G else 15,pts if G else 6,reb if G else 3,ast if G else 1.5,stl if G else .5,blk if G else .3,p3 or 0,ft or 70,a3 if G else 2,PI[pos])
    a,u=attrs(ov,ff,pid)
    if G and G*mn>150:
        if a3*G>25:a[3]=int(round(min(93,max(40,.45*a[3]+.55*(ov+(p3-34.5)*1.0+4)))))
        if ft and pts*G>60:a[4]=int(round(min(96,max(35,.35*a[4]+.65*ft))))
        fga=max(3,(pts-1.5)/1.02);usg=min(27,max(7,fga/mn*36*1.05+ (to or 1.3)/mn*36*.55));u=[.4*u[0]+.6*usg,min(.95,.3*u[1]+.7*a3/fga),u[2]]
    age=2026.7-(int(born[:4])+int(born[5:7])/12);gp=max(0,(27-age))
    pot=ov+int(round(gp*(.35+h(pid+'p')*1.25)*(1.3 if age<21 else 1))) if gp>0 else ov
    rs=[[26,lg,G,round(mn,1),round(pts,1),round(reb,1),round(ast,1),round(stl,1),round(blk,1),to if known else None,p2 if known else None,p3 or 0,ft or 0,round(a3,1) if known else None]] if G else []
    x={}
    if est:x['eb']=1
    p=[pid,f,l,born,ht,wt,ct,pos,tm,str(num),ov,min(94,pot),a,round(float(u[0]),1),round(float(min(.98,max(0,u[1]))),2),round(float(u[2]),2),wage(ov,age),2027+(1 if h(pid+'c')<.38 else 0),rs,x]
    d['players'].append(p);names.add((f+' '+l).lower());return p
def team(i,lg,name,sh,code,city,ct,c1,c2,conf,ar,cap,pay,bud,src,ow,sp):
    pr=int(round(44+7.2*math.log(max(1,bud)/2500)+5));d['teams'].append(dict(id=i,lg='D',name=name,sh=sh,code=code,city=city,ctry=ct,c1=c1,c2=c2,conf=conf,pr=pr,e='',d=lg,dg='',rw=0,rl=0,pay=pay,bud=bud,tax=1.55,msrc=src,hca=3.2 if ct=='AUS' else 2.9,hcs=0,ar=ar,cap=cap,ow=ow,sp=sp,st=[],tr=[]))
def settle(tid,pay):
    q=[p for p in d['players'] if p[8]==tid];s=sum(p[16] for p in q)
    for p in q:p[16]=max(8,int(round(p[16]*pay/s/2))*2)
SY=['pnr','motion','stagger','post','rungun'];have=set(c[5][0] for c in d['coaches']);SY=[s for s in SY if s in have];CV=['drop','hedge','switch','ice']
CV=[c for c in CV if c in {c[5][1] for c in d['coaches']}]
def coach(n,b,ct,tm,ov,sys=None,cov=None,tempo=None,note='',role='H'):
    r=lambda a,z,s:int(round(a+(z-a)*h(n+s)));d['coaches'].append([n,b,ct,tm,ov,[sys or SY[int(h(n+'s')*len(SY))%len(SY)],cov or CV[int(h(n+'c')*len(CV))%len(CV)],tempo or r(40,68,'t'),r(8,15,'d'),r(9,15,'v'),r(8,15,'i'),r(8,11,'r'),note,0],0,role])
# ---------- Australia
NB=[('Adelaide 36ers','36ers','ADL','Adelaide','#0a1f44','#e21833',10000,'Adelaide Entertainment Centre',4668,'E'),('Brisbane Bullets','Bullets','BRI','Brisbane','#002d62','#fdb927',10500,'Brisbane Entertainment Centre',3000,0),('Cairns Taipans','Taipans','CNS','Cairns','#f26522','#00274c',5300,'Cairns Convention Centre',2550,0),('Illawarra Hawks','Hawks (AUS)','ILW','Wollongong','#c8102e','#111111',5839,'WIN Entertainment Centre',2850,0),('Melbourne United','Melbourne Utd','MEL','Melbourne','#0b2240','#a7a9ac',10500,'John Cain Arena',3900,0),('New Zealand Breakers','Breakers','NZB','Auckland','#00539b','#111111',9740,'Spark Arena',2900,'E'),('Perth Wildcats','Wildcats','PER','Perth','#c8102e','#111111',14846,'RAC Arena',4832,'E'),('South East Melbourne Phoenix','SEM Phoenix','SEM','Melbourne','#00674b','#111111',10500,'John Cain Arena',2973,'E'),('Sydney Kings','Kings (AUS)','SYD','Sydney','#4f2683','#fdb927',18200,'Qudos Bank Arena',4200,0),('Tasmania JackJumpers','JackJumpers','TAS','Hobart','#00573f','#f2a900',4800,'MyState Bank Arena',3000,0)]
Q=cells(W+'/dl/nbl.html');wk=json.load(open(W+'/nblw.json'));ix=[i for i,c in enumerate(Q) if 'squad and projected rotation' in c];print('NBL blocks',len(ix))
PM={'Guard':1,'Forward':3,'Center':4,'Centre':4};n_=0
HC={'ADL':('Marko Marinovic',1983,'SRB',69),'BRI':('Will Weaver',1984,'USA',72),'CNS':('Adam Forde',1982,'AUS',69),'ILW':('Justin Tatum',1979,'USA',73),'MEL':('Jacob Chance',1993,'AUS',68),'NZB':('Gordon Herbert',1959,'CAN',79),'PER':('John Rillie',1971,'AUS',74),'SEM':('Josh King',1985,'USA',73),'SYD':('Brian Goorjian',1953,'AUS',79),'TAS':('Scott Roth',1963,'USA',76)}
for k,(nm,sh,code,city,c1,c2,cap,ar,cash,ok) in enumerate(NB):
    tid='AU-'+code;gross=cash*.56;pay=int(gross/1.55);bud=int(gross*2.6);team(tid,'NBL',nm,sh,code,city,'NZL' if code=='NZB' else 'AUS',c1,c2,'',ar,cap,pay,bud,'est.' if not ok else 'est. (player spend reported by ESPN)',None,[])
    coach(*HC[code][:3],tid,HC[code][3])
    i=next(j for j in ix if nm in Q[j-1] or nm in Q[j]);seg=Q[i:];e=next(j for j,c in enumerate(seg) if c.startswith('Projected') or c=='Coaching staff');seg=seg[:e];s=seg.index('FT%')+1;seg=seg[s:]
    j=0;L=[]
    while j<len(seg):
        m=[z for z in range(j,min(j+5,len(seg)-1)) if re.fullmatch(r"[^\W\d_]+\.(?: ?[^\W\d_]\.)*",seg[z])]
        if not m:break
        z=m[0];num=seg[z-2] if z-2>=j else '';f=seg[z-1];l=seg[z+1];q=z+2;rest=[]
        nx=next((t for t in range(q+1,len(seg)) if re.fullmatch(r"[^\W\d_]+\.(?: ?[^\W\d_]\.)*",seg[t])),None);end=len(seg) if nx is None else nx-1
        rest=seg[q:end]
        if nx is not None and rest and re.fullmatch(r'\d{1,2}|–|-',rest[-1]):rest=rest[:-1]
        L.append((num,f,l,rest));j=end if nx is None else end-(1 if re.fullmatch(r'\d{1,2}|–|-',seg[end-1]) else 0)
    for num,f,l,rest in L:
        ht=next((int(c[:3]) for c in rest if re.fullmatch(r'\d{3}cm',c)),0);ps=next((c for c in rest if re.match(r'(Guard|Forward|Cent)',c)),'Guard');typ=next((c for c in rest if c in('Import','DP','IRP','NRP','NS')),'')
        st=rest[-10:] if len(rest)>=10 else [];v=[]
        for c in st:
            try:v.append(float(c))
            except ValueError:v.append(None)
        w=wk['names'].get(nm+'|'+f+' '+l) or next((q for a,q in wk['names'].items() if a.startswith(nm) and a.endswith(' '+l) and a.split('|')[1][0]==f[0]),{}) 
        if not ht and w.get('m'):ht=int(float(w['m'])*100+.5)
        both='|' in ps;pi=2 if both and 'Guard' in ps else PM[ps.split(' ')[0].split('|')[0]]
        if not ht:ht={1:190,2:198,3:203,4:209}[pi]
        G=int(v[0]) if len(v)==10 and v[0] else 0
        if pi==1 and G and (v[4]/max(1,v[1])*36>=3.9 or ht<187):pi=0
        elif pi==1 and ht>=196:pi=2
        elif pi==3 and not both and ht<201:pi=2
        elif pi==3 and ht>=208:pi=4
        pos='PG SG SF PF C'.split()[pi];key=nm+'|'+f+' '+l;dob=wk['dob'].get(key);est=0
        if not dob:est=1;dob='%d-06-15'%(2007 if typ=='NS' else 2004 if typ=='DP' else 1997-int(h(key)*5)+2)
        imp=typ in('Import','IRP');ct=(w.get('nat') or ('USA' if imp else 'AUS'))[:3].upper()
        if known(f,l,dob,tid,num):continue
        if G:
            mn,pts,reb,ast,stl,blk,fg,p3,ft=[x or 0 for x in v[1:]];fga=max(.5,(pts*.86)/max(.55,2*fg/100+.22));sh3={0:.42,1:.46,2:.42,3:.3,4:.1}[pi];sh3*=0 if p3==0 else min(1.25,max(.5,1+(p3-33)*.02));a3=fga*sh3;p2=min(72,max(35,(fg-sh3*p3)/max(.3,1-sh3))) if fg else 48
            r=[G,mn,pts,reb,ast,stl,blk,None,p2,p3,ft,a3,0]
        else:r=[0]*13
        pl=add('AU'+hashlib.md5(key.encode()).hexdigest()[:8],f,l,dob,ht,int(float(w.get('kgs') or 0) or (ht-104)),ct,pos,tid,num if num.isdigit() else '',r,'NBL',1.6,0,imp,est=est);n_+=1
        if typ in('DP',):pl[10]=min(pl[10],56);pl[16]=8
        if typ=='NS':pl[11]=max(pl[11],pl[10]+12)
    settle(tid,pay)
print('NBL players',n_)
# ---------- Japan
J=json.load(open(W+'/jw.json'));EN={'702':('Levanga','HOK','Sapporo','E'),'692':('Sendai 89ers','SEN','Sendai','E'),'693':('Akita','AKI','Akita','E'),'712':('Ibaraki Robots','IBA','Mito','E'),'703':('Utsunomiya Brex','UTS','Utsunomiya','E'),'713':('Gunma','GUN','Ota','E'),'2486':('Altiri Chiba','ALT','Chiba','E'),'704':('Chiba Jets','CHJ','Funabashi','E'),'706':('Alvark Tokyo','ALV','Tokyo','E'),'726':('Sunrockers','SUN','Tokyo','E'),'727':('Kawasaki','KAW','Kawasaki','E'),'694':('Yokohama BC','YOK','Yokohama','E'),'696':('Toyama','TOY','Toyama','E'),'716':('Shinshu','SHS','Nagano','W'),'697':('San-en','SAN','Toyohashi','W'),'728':('Mikawa','MKW','Kariya','W'),'729':('Nagoya D','NGY','Nagoya','W'),'698':('Shiga Lakes','SHG','Otsu','W'),'699':('Kyoto','KYO','Kyoto','W'),'700':('Osaka Evessa','OSK','Osaka','W'),'718':('Kobe Storks','KOB','Kobe','W'),'720':('Shimane','SHM','Matsue','W'),'721':('Hiroshima','HIR','Hiroshima','W'),'1638':('Saga','SAG','Saga','W'),'2488':('Nagasaki Velca','NAG','Nagasaki','W'),'701':('Ryukyu','RYU','Okinawa','W')}
BIG={'704':1.75,'701':1.6,'706':1.6,'703':1.4,'728':1.25,'729':1.3,'2488':1.35,'713':1.25,'721':1.2,'727':1.15,'720':1.2,'702':1.1,'726':1.1}
CB=json.load(open(W+'/cdob.json'));CT={'702':('Torsten Loibl','GER'),'698':('Kenjiro Maeda','JPN'),'1638':('Yuta Miyanaga','JPN'),'692':('Dan Tacheny','USA'),'712':('Richard Glesmann','USA'),'703':('Zico Coronel','NZL'),'713':('Kyle Milling','USA'),'2486':('Andrej Lemanis','AUS'),'704':('Adrian Kovacs','HUN'),'706':('Dainius Adomaitis','LTU'),'726':('Shawn Dennis','AUS'),'727':('Ronen Ginzburg','ISR'),'694':('Lassi Tuovi','FIN'),'716':('Michael Katsuhisa','USA'),'697':('Atsushi Ono','JPN'),'728':('Ryan Richman','USA'),'729':('Roy Rana','CAN'),'700':('Mathias Fischer','GER'),'720':('Petar Bozic','SRB'),'2488':('Dean Vickerman','AUS'),'693':('Kenzo Maeda','JPN'),'696':('Honoo Hamaguchi','JPN'),'699':('Tsutomu Isa','JPN'),'718':('Taizo Kawabe','JPN'),'721':('Shogo Asayama','JPN'),'701':('Dai Oketani','JPN')}
CO={'706':76,'727':76,'703':76,'704':74,'701':76,'2488':76,'2486':74,'713':72,'729':74,'720':72,'694':74,'728':73,'726':73}
NT={'日本':'JPN','アメリカ':'USA','アメリカ合衆国':'USA','カナダ':'CAN','オーストラリア':'AUS','ニュージーランド':'NZL','フィリピン':'PHI','韓国':'KOR','大韓民国':'KOR','中国':'CHN','中華人民共和国':'CHN','チャイニーズ・タイペイ':'TPE','台湾':'TPE','ナイジェリア':'NGR','セネガル':'SEN','セルビア':'SRB','クロアチア':'CRO','モンテネグロ':'MNE','スロベニア':'SLO','ドイツ':'GER','フランス':'FRA','スペイン':'ESP','イタリア':'ITA','ギリシャ':'GRE','リトアニア':'LTU','ラトビア':'LAT','エストニア':'EST','ポーランド':'POL','チェコ':'CZE','ハンガリー':'HUN','ウクライナ':'UKR','ロシア':'RUS','ベルギー':'BEL','オランダ':'NED','イギリス':'GBR','アイルランド':'IRL','フィンランド':'FIN','スウェーデン':'SWE','デンマーク':'DEN','ブラジル':'BRA','アルゼンチン':'ARG','プエルトリコ':'PUR','ドミニカ共和国':'DOM','バハマ':'BAH','ジャマイカ':'JAM','コンゴ民主共和国':'COD','コンゴ共和国':'CGO','カメルーン':'CMR','マリ':'MLI','ガーナ':'GHA','南スーダン':'SSD','エジプト':'EGY','チュニジア':'TUN','イスラエル':'ISR','トルコ':'TUR','ボスニア・ヘルツェゴビナ':'BIH','北マケドニア':'MKD','マケドニア':'MKD','ブルガリア':'BUL','ルーマニア':'ROU','オーストリア':'AUT','スイス':'SUI','ジョージア':'GEO','モンゴル':'MGL','インドネシア':'IDN','タイ':'THA','グアム':'GUM','ガボン':'GAB','アンゴラ':'ANG','メキシコ':'MEX','ベネズエラ':'VEN','レバノン':'LBN','コロンビア':'COL','チャイニーズタイペイ':'TPE'}
unk={};bad=0;nj=0;seen=set()
for i,(sh,code,city,cf) in EN.items():
    w=J[i];tid='JP-'+code;pay=int(1850+640*(BIG.get(i,1)-.85));bud=int(8200*BIG.get(i,.95));pg=open(f'{W}/dl/bl/t{i}.html',encoding='utf8').read();ids=[x for x in dict.fromkeys(re.findall(r'PlayerID=(\d+)',pg)) if os.path.exists(f'{W}/dl/bl/p{x}.html') and x not in seen]
    raw=open(f'{W}/dl/bl/p{ids[0]}.html',encoding='utf8').read();c1=(re.search(r'playerInfo-num[^>]*color:\s*(#[0-9a-fA-F]{3,6})',raw) or [0,'#1a2b4c'])[1]
    ar=re.sub(r'\[\[(?:[^|\]]*\|)?|\]\]|:ja:|\(.*|,?<br.*','',w['arena']).strip();ar={'1638':'SAGA Arena','2488':'Happiness Arena','716':'White Ring','700':'Ookini Arena Maishima'}.get(i,ar);cap=int(re.sub(r'\D','',w['cap']) or {'706':10000,'2486':7512,'697':4002,'699':8000,'720':5500}.get(i,5000))
    team(tid,'BLG',w['n'],sh,code,city,'JPN',c1,'#ffffff' if c1.lower() not in('#fff','#ffffff') else '#1a2b4c','East' if cf=='E' else 'West',ar,cap,pay,bud,'est. (league cap ¥500–800M)',None,[])
    cn,cc=CT[i];key=re.sub(r'\[\[(?::\w+:)?|\]\]|\(.*','',w['coach']).strip();by=next((v[0] for k,v in CB.items() if k.startswith(key) and key),0);coach(cn,by or 0,cc,tid,CO.get(i,69 if cc!='JPN' else 66))
    T=cells(f'{W}/dl/bl/t{i}.html');rows={}
    for q in range(len(T)-3):
        if T[q]=='2026-27' and T[q+1]=='BP' and T[q+2] in('PG','SG','SF','PF','C') or (T[q]=='2026-27' and T[q+1]=='BP' and re.fullmatch(r'[PGSFC/・]+',T[q+2])):rows[(T[q-2])]=T[q+2:q+31]
    for pid in ids:
        seen.add(pid);C=cells(f'{W}/dl/bl/p{pid}.html');q=open(f'{W}/dl/bl/p{pid}.html',encoding='utf8').read();f=re.search(r'js-player-first-name">([^<]*)',q);l=re.search(r'js-player-last-name">([^<]*)',q)
        if not f or not l or not l[1].strip():bad+=1;continue
        f,l=[' '.join(z.capitalize() if z.isupper() and len(z)>2 else z for z in html.unescape(x[1]).split()) for x in(f,l)];num=(re.search(r'symbol">#</span>(\d+)',q) or [0,''])[1]
        g=lambda k:next((C[z+1] for z in range(len(C)-1) if C[z]==k),'');b=re.match(r'(\d{4})年(\d+)月(\d+)日',g('生年月日'));hw=re.findall(r'(\d+)(?=cm|kg)',g('身長／体重'));nat=g('リーグ登録国籍');ct=NT.get(nat)
        if not ct:unk[nat]=unk.get(nat,0)+1;ct='USA'
        ht=int(hw[0]) if hw else 195;wt=int(hw[1]) if len(hw)>1 else ht-104;est=0 if b else 1;dob='%s-%02d-%02d'%(b[1],int(b[2]),int(b[3])) if b else '1998-06-15'
        if known(f,l,dob,tid,num):continue
        R=rows.get(num);pos=re.split(r'[/・]',g('ポジション') or 'SF')[0];pos=pos if pos in PI else 'SF'
        if R:
            t=R[1:]
            try:
                G=int(t[0]);o=0 if re.match(r'\d+:\d+',t[1]) else 1;t=t[o:];m=t[2].split(':');mn=int(m[0])+int(m[1])/60;F=[float(z.replace('%','')) if re.match(r'^-?[\d.]+%?$',z) else 0 for z in t[3:]]
                pts=F[0];p2=F[6];a3=F[8];p3=F[9];ft=F[12];reb=F[15];ast,to,stl,blk=F[16:20];r=[G,mn,pts,reb,ast,stl,blk,round(to,1),round(p2,1),round(p3,1),round(ft,1),a3,1]
            except Exception as e:r=[0]*13;bad+=1
        else:r=[0]*13
        add('JP'+pid,f,l,dob,ht,wt,ct,pos,tid,num,r,'BLG',1.5 if ct!='JPN' else -.3,0,ct!='JPN',est=est);nj+=1
    settle(tid,pay)
print('BLG players',nj,'bad',bad,'unknown nat',unk)
# ---------- the wider NCAA
col={x['id']:x for x in json.load(open(W+'/col.json'))};ST={};E_=[p for p in d['players'] if p[19].get('cl')];XX=[];YY=[]
for p in E_:
    if p[18] and p[18][0][1]=='C':r=p[18][0];XX.append([1,r[4]+.9*r[5]+1.3*r[6]-1.4*r[9]+1.6*r[7]+1.6*r[8]+(r[10]-52)*.12,r[3]]);YY.append(p[10])
XX=np.array(XX);BB=np.linalg.solve(XX.T@XX+np.diag([.01,1,1]),XX.T@np.array(YY));print('college fit',BB.round(2))
CLS=['Freshman','Sophomore','Junior','Senior'];nc=0;SCH={p[19]['sc'] for p in E_}
for i,x in col.items():
    try:a=json.load(open(f'{W}/cb/{i}.json'))['athlete']
    except Exception:continue
    g,o,q=x['g'],x['o'],x['q'];cl=a.get('displayExperience') or 'Junior';cl='Freshman' if 'resh' in cl else next((c for c in CLS if c in cl),'Senior' if 'rad' in cl or 'ifth' in cl else 'Junior')
    H=re.findall(r'\d+',a.get('displayHeight') or '');ht=round((int(H[0])*12+int(H[1] if len(H)>1 else 0))*2.54) if H else {'G':189,'F':201,'C':209}[x['pos'][0]];wt=re.findall(r'\d+',a.get('displayWeight') or '');wt=round(int(wt[0])*.4536) if wt else ht-104
    bp=(a.get('displayBirthPlace') or '').split(', ')[-1];ct={'Canada':'CAN','Australia':'AUS','Germany':'GER','France':'FRA','Spain':'ESP','Serbia':'SRB','Lithuania':'LTU','Nigeria':'NGR','Senegal':'SEN','Mali':'MLI','England':'GBR','Italy':'ITA','Greece':'GRE','Latvia':'LAT','Croatia':'CRO','Slovenia':'SLO','Israel':'ISR','Turkey':'TUR','Sweden':'SWE','Finland':'FIN','Poland':'POL','Netherlands':'NED','Belgium':'BEL','Ukraine':'UKR','Bahamas':'BAH','Cameroon':'CMR','New Zealand':'NZL','Czech Republic':'CZE','Estonia':'EST','Montenegro':'MNE','Russia':'RUS','Georgia':'USA','South Sudan':'SSD','Dominican Republic':'DOM','Brazil':'BRA','Argentina':'ARG','Japan':'JPN','China':'CHN','Bosnia and Herzegovina':'BIH','Denmark':'DEN','Iceland':'ISL','Egypt':'EGY'}.get(bp,'USA')
    team_=(a.get('team') or {});sc=(team_.get('location') or team_.get('displayName') or x['sh'] or '').strip() or 'College';mn=g[1];pts,reb,ast,to=o[0],g[2],o[10],o[11];stl,blk=q;fm,fa,a3,p3,ft=o[1],o[2],o[5],o[6],o[9];p2=100*(fm-o[4])/max(.3,fa-a3)
    s=float(np.dot([1,pts+.9*reb+1.3*ast-1.4*to+1.6*stl+1.6*blk+(p2-52)*.12,mn],BB));ov=int(round(min(69,max(52,s-3.2-(0 if x['maj'] else 4)+(h(i)-.5)*2-(1.2 if CLS.index(cl)==0 else 0)))))
    gap={'Freshman':(4,13),'Sophomore':(3,10),'Junior':(1,7),'Senior':(0,3)}[cl];pot=min(82,ov+int(round(gap[0]+(gap[1]-gap[0])*h(i+'p')**1.5)));pi=1 if x['pos'][0]=='G' else 4 if x['pos'][0]=='C' else 3
    if pi==1:pi=0 if ast/mn*36>4.4 or ht<186 else 2 if ht>=198 else 1
    elif pi==3:pi=2 if ht<202 else 4 if ht>=211 else 3
    pos='PG SG SF PF C'.split()[pi];av,u=attrs(ov,feat(ht,mn,pts,reb,ast,stl,blk,p3,ft,a3,pi),i)
    if a3*g[0]>20:av[3]=int(round(min(90,max(38,.5*av[3]+.5*(ov+(p3-35)*.7+3)))))
    if o[8]*g[0]>15:av[4]=int(round(min(94,max(35,.35*av[4]+.65*ft))))
    age={'Freshman':19,'Sophomore':20,'Junior':21,'Senior':22.2}[cl];b=2026.9-age;f,l=x['f'],x['l']
    if (f+' '+l).lower() in names:continue
    f1=lambda v:round(v,1);d['players'].append(['C'+i,f,l,'%d-%02d-15'%(int(b),1+int(h(i+'m')*11)),ht,wt,ct,pos,'',a.get('jersey') or '',ov,pot,av,f1(min(27,max(9,fa/mn*36*1.05+to/mn*20))),round(min(.95,a3/max(1,fa)),2),round(min(.9,o[8]/max(1,fa)),2),0,0,[[26,'C',int(g[0]),f1(mn),f1(pts),f1(reb),f1(ast),f1(stl),f1(blk),f1(to),f1(p2),f1(p3),f1(ft),f1(a3)]],{'sc':sc,'cl':cl,'eb':1}]);names.add((f+' '+l).lower());nc+=1
print('college added',nc)
# ---------- Lithuania: whole-club budgets and squads of matching level
LK={'Nevezis':(800,-3.6,'est.'),'Jonava':(850,-3.4,'est. (at least 800, BN)'),'Gargzdai':(1000,-2.6,'est.'),'Taurage':(1100,-2.0,'est.'),'Juventus':(1700,-1.4,'est.'),'Siauliai':(1900,-1.6,'est.'),'Lietkabelis':(2700,-.6,'est.'),'Neptunas':(3308,-.4,'Club plan'),'Rytas':(10500,2.2,'BN')}
for t in d['teams']:
    if t['d']!='LKL':continue
    z=next((v for k,v in LK.items() if t['sh'].startswith(k)),None)
    if not z:continue
    b,s,src=z;q=[p for p in d['players'] if p[8]==t['id']];old=t['pay'];t['bud']=b;t['msrc']=src
    if src!='BN':t['pay']=round(b*.27)
    for p in q:
        n=int(round(p[10]+s+(h(p[0]+'r')-.5)));e=n-p[10];p[10]=n;p[11]=max(n,p[11]+e);p[12]=[max(25,min(97,int(round(a+e*(1 if e>0 else .45)+(.4*(62-a) if j in(2,3,4,5,6,18) and a<62 and n<61 else 0))))) for j,a in enumerate(p[12])]
        if src!='BN':p[16]=wage(n,26)
    if src!='BN':settle(t['id'],t['pay'])
    t['pr']=t['pr'] if b>3000 else int(38+7*math.log(b/800)+2)
    print(t['sh'],t['bud'],t['pay'],t['pr'],sorted([p[10] for p in q],reverse=True),sorted([p[16] for p in q],reverse=True)[:5])
json.dump(d,open(OUT,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
def lvl(i):
    a=sorted((p[10] for p in d['players'] if p[8]==i),reverse=True);return round(sum(a[:9])/9,1),len(a),a[:3]
for t in d['teams']:
    if t['d'] in('NBL','BLG'):print(t['sh'],lvl(t['id']),t['pay'],t['bud'],t['pr'],t['c1'])
for n in('Cotton','Fotu','Togashi','Kawamura','Cheatham','Mills'):
    for p in d['players']:
        if p[2]==n:print(p[1:12],p[16],p[18][:1])
