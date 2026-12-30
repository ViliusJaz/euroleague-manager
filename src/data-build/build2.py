"""Builds data.json for the game: usage build2.py <raw v1 dir> <raw v2 dir> <out>"""
import sys,os,json,re,glob,math,collections
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
R2=sys.argv[2]; OUT=sys.argv[3]
exec(open(os.path.join(HERE,'base_rosters.py')).read())
import known as KN
from hx import text
def nn(s):
    for a,b in(('ł','l'),('Ł','L'),('ø','o'),('đ','d'),('Đ','D'),('ı','i'),('ə','a')): s=s.replace(a,b)
    return norm(s)
KNAME={}
def rekey():
    KNAME.clear()
    for k,p in P.items(): KNAME.setdefault(nn(p['f']+' '+p['l']),[]).append(k)
rekey()
import difflib
def similar(a,b):
    if a==b: return True
    x,y=a.split(),b.split()
    if not x or not y: return False
    if x[-1]==y[-1] and (x[0][0]==y[0][0]): return True
    return difflib.SequenceMatcher(None,a,b).ratio()>.86
# ---------- domestic clubs
T=TEAMS
for t in T.values(): t.update(e=t['lg'] if t['lg'] in 'EUB' else '',d='',dg='',bn=None)
MAP={'265':'E-ZAL','445':'U-LKB','703':'B-VILN','286':'U-KLA','606':'U-SIA','666':'B-JUVE','368':'E-MAD','1401':'U-TNF','677':'E-PAM','709':'E-BAS','83':'B-SBB','60':'E-BAR','401':'B-UCAM','370':'B-UNI','50':'B-AJB','372':'U-MAN','2322':'U-BGS','74':'E-RED','77':'E-PAR','463':'U-BUD','351':'U-LJU','6':'B-IGO','723':'B-CIB','3359':'E-DUB','595':'B-SPAR','542':'U-BOS','1983':'U-CLU','460':'E-OLY','33':'E-PAN','36':'B-PERI','530':'U-PAO','527':'U-ARI','29':'B-AEK'}
NEWBN={'2466':('Gargzdai','Gargzdai','LTU'),'2150':('Taurage','Taurage','LTU'),'254':('Nevezis','Kedainiai','LTU'),'244':('Jonava','Jonava','LTU'),
'896':('Zaragoza','Zaragoza','ESP'),'3300':('Girona','Girona','ESP'),'924':('Obradoiro','Santiago','ESP'),'361':('Breogan','Lugo','ESP'),'3395':('Coruna','A Coruna','ESP'),'3396':('Lleida','Lleida','ESP'),'2219':('Andorra','Andorra la Vella','ESP'),
'2144':('Slovan Bratislava','Bratislava','SVK'),'3488':('Siroki','Siroki Brijeg','BIH'),'58':('Borac Cacak','Cacak','SRB'),'428':('Krka','Novo Mesto','SLO'),'78':('FMP','Belgrade','SRB'),'721':('Zadar','Zadar','CRO'),'3489':('BC Vienna','Vienna','AUT'),'3487':('SC Derby','Podgorica','MNE'),'2214':('Mega','Belgrade','SRB'),'3486':('Ilirija','Ljubljana','SLO'),
'3441':('Karditsa','Karditsa','GRE'),'3387':('Kolossos','Rhodes','GRE'),'3483':('Iraklis','Thessaloniki','GRE'),'3484':('Mykonos','Mykonos','GRE'),'31':('Maroussi','Athens','GRE'),'3485':('Vikos Falcons','Ioannina','GRE'),'2425':('Promitheas','Patras','GRE')}
COLD=['#00594f,#fff','#7a1c2e,#fff','#1d3f8f,#fff','#b3541e,#fff','#4b2e83,#fff','#0f6b8a,#fff','#111,#ffd100','#8c1d2c,#ffd9a0','#2f6b2f,#fff','#33415c,#fff']
def newteam(i,lg,name,sh,city,ctry):
    c=COLD[int(h01(i)*9.99)].split(',')
    T[i]=dict(id=i,lg=lg,name=name,sh=sh,code=re.sub(r'[^A-Z]','',nn(sh).upper())[:3],city=city,ctry=ctry,c1=c[0],c2=c[1],conf='',pr=50,e='',d='',dg='',bn=None,rw=0,rl=0)
bn=json.load(open(R2+'/bn_leagues.json')); side={'357','181','410','584'}
LK={'LKL':'LKL','ACB':'ACB','ABA':'ABA','GBL':'GBL'}
stand={k:open(f'{R2}/../p/st_{l}.html').read() for k,l in {'LKL':'51-lithuanian-basketball-league','ACB':'41-liga-endesa','ABA':'6-adriatic-league','GBL':'37-gbl'}.items()}
ABAORDER=[]
for k,v in bn.items():
    for i,(slug,nm) in v.items():
        if i in side: continue
        if k!='GBL' and i in('460','33'): continue
        if k!='ABA' and i in('74','77'): continue
        tid=MAP.get(i)
        if not tid:
            sh,city,ct=NEWBN[i]; tid='D-'+i
            if tid not in T: newteam(tid,'D',nm,sh,city,ct)
        T[tid]['d']=k; T[tid]['bn']=i
        if k=='ABA': ABAORDER.append((stand['ABA'].find(f'/teams/{i}-'),tid))
ABAORDER.sort()
for j,(_,t) in enumerate(ABAORDER): T[t]['dg']='A' if j<len(ABAORDER)/2 else 'B'
W={'BBL':('GER',{'Bamberg Baskets':'B-BAM','Alba Berlin':'B-ALBA','Telekom Baskets Bonn':'B-BONN','Niners Chemnitz':'U-NIN','Skyliners Frankfurt':'U-FRA','FC Bayern Munich (basketball)':'E-MUN','Rostock Seawolves':'U-RTK','ratiopharm Ulm':'U-ULM','SC Rasta Vechta':'B-VEC'}),
'BSL':('TUR',{'Anadolu Efes S.K.':'E-IST','Bahçeşehir Koleji S.K.':'U-BAH',"Beşiktaş J.K. (men's basketball)":'E-BES','Fenerbahçe S.K. (basketball)':'E-ULK',"Galatasaray S.K. (men's basketball)":'B-GSM','Tofaş S.K.':'U-BUR','Trabzonspor B.K.':'B-TS','Türk Telekom B.K.':'U-TTK'}),
'ISR':('ISR',{'Bnei Herzliya Basket':'B-HERZ','Hapoel Holon B.C.':'B-HOLO','Hapoel Jerusalem B.C.':'U-JER','Hapoel Tel Aviv B.C.':'E-HTA','Maccabi Tel Aviv B.C.':'E-TEL'}),
'LNB':('FRA',{'Cholet Basket':'B-CHO','JL Bourg Basket':'U-BOU','ASVEL Basket':'E-ASV','Le Mans Sarthe Basket':'U-LEM','Nanterre 92':'B-NTR','Paris Basketball':'E-PRS','SIG Strasbourg':'B-SIG'}),
'LBA':('ITA',{'Olimpia Milano':'E-MIL','Pallacanestro Varese':'B-VAR','Reyer Venezia':'U-VNC','Napoli Basket (2016)':'U-NAP','Pallacanestro Reggiana':'B-REG','Virtus Bologna':'E-VIR','BC Roma':'U-BCR','Maxima Roma':'U-MRO','Derthona Basket':'U-TRT','Aquila Basket Trento':'U-TRN'})}
clubs=json.load(open(R2+'/wiki/clubs.json')); pages=json.load(open(R2+'/wiki/pages.json')); lw=' '.join(json.load(open(R2+'/wiki/leagues.json')).values())
SHW={'Basketball Löwen Braunschweig':'Braunschweig','Phoenix Hagen':'Hagen','Hamburg Towers':'Hamburg','Science City Jena':'Jena','Riesen Ludwigsburg':'Ludwigsburg','Mitteldeutscher BC':'Weissenfels','Baskets Oldenburg':'Oldenburg','Gladiators Trier':'Trier','Würzburg Baskets':'Wurzburg','Körfez Basket':'Korfez','Bursaspor Basketbol':'Bursaspor','Esenler Erokspor (basketball)':'Esenler Erokspor','Karşıyaka Basket':'Karsiyaka','Petkim Spor':'Petkim Spor','Bandırma Bordo Basketbol':'Bandirma','Denizli Basket':'Denizli',"Hapoel Be'er Sheva B.C.":"Be'er Sheva",'Hapoel Galil Elyon':'Galil Elyon','Hapoel HaEmek':'HaEmek','Hapoel Ironi Eilat':'Eilat','Ironi Kiryat Ata B.C.':'Kiryat Ata','Ironi Ness Ziona B.C.':'Ness Ziona','Maccabi Ashdod B.C.':'Ashdod','Maccabi Ironi Ramat Gan':'Ramat Gan','Maccabi Rishon LeZion (basketball)':'Rishon LeZion','BCM Gravelines-Dunkerque':'Gravelines','Boulazac Basket Dordogne':'Boulazac','Chorale Roanne Basket':'Roanne','Élan Béarnais':'Pau','Élan Chalon':'Chalon','JDA Dijon Basket':'Dijon','Limoges CSP':'Limoges','Saint-Quentin Basket-Ball':'Saint-Quentin','SLUC Nancy Basket':'Nancy','Pallacanestro Cantù':'Cantu','Scaligera Basket Verona':'Verona','Universo Treviso Basket':'Treviso','Scafati Basket':'Scafati','APU Udine':'Udine','Pallacanestro Trieste':'Trieste'}
WT={}
for k,(ct,m) in W.items():
    for a,b,arena,cap in clubs[k]:
        if a=='Çayırova Belediyespor': continue      # no published squad found
        tid=m.get(a)
        if not tid:
            tid='D-'+nn(SHW[a]).replace(' ','')[:8].upper(); newteam(tid,'D',b,SHW[a],SHW[a],ct)
        T[tid]['d']=k; WT[tid]=a
        if arena: T[tid]['ar']=arena
        if cap: T[tid]['cap']=cap
CAP={'E-ZAL':('Zalgirio Arena',15400),'E-PAN':('OAKA',18000),'E-OLY':('Peace and Friendship Stadium',12000),'E-MAD':('Movistar Arena',13000),'E-BAR':('Palau Blaugrana',7500),'E-PAM':('Roig Arena',15600),'E-BAS':('Buesa Arena',15500),'E-RED':('Belgrade Arena',18300),'E-PAR':('Belgrade Arena',18300),'E-DUB':('Coca-Cola Arena',17000),'E-MIL':('Unipol Forum',12700),'E-VIR':('Virtus Arena',10000),'E-MUN':('SAP Garden',11500),'E-HTA':('Menora Mivtachim Arena',10383)}
for k,(a,c) in CAP.items(): T[k]['ar']=a;T[k]['cap']=c
# ---------- NBA
C3={'USA':'USA','United States':'USA','Slovenia':'SLO','Serbia':'SRB','France':'FRA','Germany':'GER','Spain':'ESP','Greece':'GRE','Lithuania':'LTU','Latvia':'LAT','Turkey':'TUR','Türkiye':'TUR','Italy':'ITA','Croatia':'CRO','Bosnia and Herzegovina':'BIH','Bosnia & Herzegovina':'BIH','Montenegro':'MNE','Israel':'ISR','Georgia':'GEO','Ukraine':'UKR','Russia':'RUS','Czech Republic':'CZE','Czechia':'CZE','Finland':'FIN','Sweden':'SWE','Denmark':'DEN','Belgium':'BEL','Netherlands':'NED','Switzerland':'SUI','Austria':'AUT','Poland':'POL','Portugal':'POR','England':'GBR','United Kingdom':'GBR','Scotland':'GBR','Canada':'CAN','Australia':'AUS','Nigeria':'NGR','Cameroon':'CMR','Senegal':'SEN','Mali':'MLI','South Sudan':'SSD','Sudan':'SSD','DR Congo':'COD','Democratic Republic of the Congo':'COD','Congo':'COD','Bahamas':'BAH','Jamaica':'JAM','Dominican Republic':'DOM','Brazil':'BRA','Argentina':'ARG','Japan':'JPN','China':'CHN','New Zealand':'NZL','Puerto Rico':'PUR','Guinea':'GUI','Ivory Coast':'CIV','Hungary':'HUN','Romania':'ROU','Bulgaria':'BUL','Macedonia':'MKD','North Macedonia':'MKD','Estonia':'EST','Iceland':'ISL','Norway':'NOR','Haiti':'HAI','Saint Lucia':'LCA','Angola':'ANG','Egypt':'EGY','Uganda':'UGA','Kenya':'KEN','Cape Verde':'CPV','Mexico':'MEX','Venezuela':'VEN'}
E2T={}; espn={}
for x in json.load(open(R2+'/nba/teams.json'))['sports'][0]['leagues'][0]['teams']:
    x=x['team']; ab=x['abbreviation']; i='N-'+ab; E2T[x['id']]=i; E2T[ab]=i
    c1='#'+x['color']; c2='#'+(x.get('alternateColor') or 'ffffff')
    T[i]=dict(id=i,lg='N',name=x['displayName'],sh=x['shortDisplayName'] if x['shortDisplayName'] not in('Kings',) else 'Kings',code=ab,city=x['location'],ctry='CAN' if ab=='TOR' else 'USA',c1=c1,c2=c2,conf='East' if ab in KN.DIV['East'] else 'West',pr=90,e='',d='',dg='',bn=None,rw=0,rl=0)
    d=json.load(open(f"{R2}/nba/r_{x['id']}.json")); hc=d['coach'][0] if d.get('coach') else {}
    addc(f"{hc.get('firstName','')} {hc.get('lastName','')}".strip(),1970,'USA',i,'H','N')
    for a in d['athletes']:
        bp=(a.get('birthPlace') or {}).get('country','USA'); nm=a['firstName'],a['lastName']; born=(a.get('dateOfBirth') or '2002-01-01')[:10]
        k=None
        for q in KNAME.get(nn(' '.join(nm)),[]):
            if abs(int(P[q]['born'][:4] or 0)-int(born[:4]))<=1: k=q
        if not k: k=addp('N'+a['id'],nm[0],nm[1],born,round((a.get('height') or 78)*2.54),round((a.get('weight') or 215)*.4536),C3.get(bp,bp[:3].upper()),{'G':'Guard','F':'Forward','C':'Center','PG':'Point Guard','SG':'Shooting Guard','SF':'Small Forward','PF':'Power Forward'}.get(a['position']['abbreviation'],'Forward'),i,a.get('jersey',''),'2026-10-01')
        p=P[k]; p.update(team=i,num=a.get('jersey',''),start='2026-12-01'); espn[a['id']]=k
        if not p.get('wt'): p['wt']=round((a.get('weight') or 215)*.4536)
        ct=a.get('contract') or {}; p['nsal']=ct.get('salary') or 0; p['nyr']=ct.get('yearsRemaining') or 0; p['opt']=ct.get('optionType') or 0; p['exp']=(a.get('experience') or {}).get('years',0); p['bird']=ct.get('birdStatus',0)
for g,n in KN.AFF.items(): T['G-'+g]['par']='N-'+n
def nbarec(f,yr,lg,resolve):
    d=json.load(open(f)); cats={c['name']:c['names'] for c in d['categories']}
    for x in d['athletes']:
        k=resolve(x)
        if not k: continue
        s={}
        for c in x['categories']:
            for a,b in zip(cats[c['name']],c['values']): s[a]=b or 0
        gp=s.get('gamesPlayed',0); mn=s.get('minutes') or s.get('avgMinutes',0)*gp
        if not mn: continue
        reb=s.get('rebounds') or s.get('avgRebounds',0)*gp
        a3=s['threePointFieldGoalsAttempted'];a2=s['fieldGoalsAttempted']-a3
        p=P.get(k) or PRO[k]; big=p['rp'].startswith('C') or (p['ht'] or 200)>206; ors=.3 if big else .19 if (p['ht'] or 200)>200 else .13
        (REC if k in P else PREC)[k].append(dict(lg=lg,yr=yr,gp=gp,mn=mn,pts=s['points'],m2=s['fieldGoalsMade']-s['threePointFieldGoalsMade'],a2=a2,m3=s['threePointFieldGoalsMade'],a3=a3,fm=s['freeThrowsMade'],fa=s['freeThrowsAttempted'],orb=reb*ors,drb=reb*(1-ors),ast=s['assists'],stl=s.get('steals',0),tov=s['turnovers'],blk=s.get('blocks',0),pf=s.get('fouls',0),fd=s['freeThrowsAttempted']*.62,team=p.get('team') if yr==2026 else None))
rekey()
def rs(x):
    a=x['athlete']
    if a['id'] in espn: return espn[a['id']]
    q=KNAME.get(nn(a['displayName']),[])
    return q[0] if len(q)==1 else None
nbarec(R2+'/nba/s_2027.json',2026,'N',rs); nbarec(R2+'/nba/s_2026.json',2025,'N',rs)
# ---------- BasketNews domestic stats + squads
def num(s): 
    try: return float(s)
    except: return 0.
def frac(s):
    m=re.match(r'(\d+)/(\d+)',s); return (int(m[1]),int(m[2])) if m else (0,0)
BNL={'LKL':'Lithuanian Basketball League','ACB':'Liga Endesa','ABA':'Adriatic League','GBL':'GBL'}
CC={'LKL':'LTU','ACB':'ESP','ABA':'SRB','GBL':'GRE'}
added=0; est=set()
def find(tid,name,born=None,strict=False):
    n=nn(name)
    for k in ROST[tid]:
        if similar(n,nn(P[k]['f']+' '+P[k]['l'])): return k
    for q in KNAME.get(n,[]):
        if not born or abs(int(P[q]['born'][:4] or 0)-born)<=1: return q
    return None
ROST=defaultdict(list)
def reroster():
    ROST.clear()
    for k,p in P.items():
        if p['team']: ROST[p['team']].append(k)
reroster()
for tid,t in list(T.items()):
    if not t['bn'] or t['d'] not in BNL: continue
    s=open(f"{R2}/bn/{t['bn']}_r.html").read(); r=text(s[s.find('<h1'):]); i=r.find('roster 2026-27'); 
    info={}
    if i>0:
        L_=r[i:].split('Close')[0].split('Age\n')[-1].split('\n'); j=0
        while j<len(L_)-1:
            if re.fullmatch(r'\d{1,2}',L_[j]) and not re.fullmatch(r'\d{1,2}|\d+ (cm|kg)',L_[j+1]):
                nm=L_[j+1];b=dict(num=L_[j],pos='',ht=0,wt=0,age=0);j+=2
                while j<len(L_):
                    x=L_[j]
                    if re.fullmatch(r'(PG|SG|SF|PF|C|G|F)(, ?(PG|SG|SF|PF|C|G|F))*',x): b['pos']=x.split(',')[0]
                    elif x.endswith(' cm'): b['ht']=int(x[:-3])
                    elif x.endswith(' kg'): b['wt']=int(x[:-3])
                    elif re.fullmatch(r'\d\d',x) and (b['ht'] or b['pos']) and not b['age'] and 14<int(x)<46: b['age']=int(x)
                    else: break
                    j+=1
                info[nm]=b
            else: j+=1
    s=open(f"{R2}/bn/{t['bn']}_p.html").read(); r=text(s[s.find('<h1'):]); r=r[r.find('player stats 2026-27'):] if 'player stats 2026-27' in r else ''
    sec=re.split(r'\n([^\n|]{3,60})\n#',r); rows={}
    for a,b in zip(sec[1::2],sec[2::2]):
        if a.strip()==BNL[t['d']]:
            for l in b.split('\n'):
                c=[x.strip() for x in l.split('|')]
                if len(c)>=15 and re.fullmatch(r'\d+',c[2] or ''): rows[c[1]]=c
    euro=t['lg']!='D'
    for nm in list(dict.fromkeys(list(info)+list(rows))):
        b=info.get(nm,{}); c=rows.get(nm); k=find(tid,nm,2026-b['age'] if b.get('age') else None)
        if k and P[k]['team'] not in(None,tid) and not (c and P[k]['team'][0]=='G'):
            if not c: continue
        if not k:
            if euro and (not c or num(c[2])*(int(c[3].split(':')[0]) if ':' in c[3] else 0)<60): continue
            if not b.get('age') and not c: continue
            f,_,l=nm.partition(' '); k=addp(f'D{t["bn"]}{nn(nm).replace(" ","")}',f,l or f,f"{2026-(b.get('age') or 24)}-{1+int(h01(nm)*11):02d}-15",b.get('ht',0),b.get('wt',0),'',b.get('pos') or 'SF',tid,b.get('num',''),'2026-09-01'); added+=1
            P[k]['bnp']=1; ROST[tid].append(k); KNAME.setdefault(nn(nm),[]).append(k)
        p=P[k]
        if not p['team']: p['team']=tid; ROST[tid].append(k)
        if b.get('pos'): p['bpos']=b['pos']
        if b.get('wt') and not p['wt']: p['wt']=b['wt']
        if c:
            g=num(c[2]); mm=c[3].split(':'); mpg=int(mm[0])+int(mm[1])/60 if len(mm)==2 else 0
            m2,a2=frac(c[4]);m3,a3=frac(c[5]);fm,fa=frac(c[6]); rb=re.findall(r'[\d.]+',c[7]); d_,o_=(num(rb[1]),num(rb[2])) if len(rb)>2 else (0,0)
            rec(k,t['d'],2026,int(g),mpg*g,2*m2+3*m3+fm,m2,a2,m3,a3,fm,fa,o_*g,d_*g,num(c[8])*g,num(c[9])*g,num(c[10])*g,num(c[11])*g,num(c[12])*g,num(c[13])*g,tid)
# ---------- squads from Wikipedia (Germany, France, Italy, Turkey, Israel)
def wsquad(a):
    w=pages.get(a,'')
    L_=re.findall(r'\{\{\s*player\d?\s*\|[^{}]*\}\}',w,re.I)
    if len(L_)<6:
        for x in re.findall(r'\{\{([^{}|]*(?:roster|squad)[^{}|]*)',w,re.I): L_+=re.findall(r'\{\{\s*player\d?\s*\|[^{}]*\}\}',pages.get('Template:'+x.strip(),''),re.I)
    out=[]
    for l in L_:
        d={k.strip().lower():v.strip() for k,v in (x.split('=',1) for x in l.strip('{}').split('|')[1:] if '=' in x)}
        cl=lambda s:re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]',r'\1',re.sub(r'<[^>]*>.*?(</ref>)?','',s or '')).strip()
        if cl(d.get('last')) : out.append((cl(d.get('first')),cl(d.get('last')),d.get('nat','')[:3].upper(),cl(d.get('pos')).split('/')[0],num(d.get('m','0')),num(d.get('kgs') or d.get('kg') or 0),int(num(d.get('year') or 0)),int(num(d.get('month') or 6)) or 6,int(num(d.get('date') or d.get('day') or 15)) or 15,d.get('num','')))
    return out
PW={'G':'Guard','F':'Forward','GF':'Guard-Forward','FC':'Forward-Center','F/C':'Forward-Center','PG':'PG','SG':'SG','SF':'SF','PF':'PF','C':'C','CF':'C'}
for tid,a in WT.items():
    euro=T[tid]['lg']!='D'
    for f,l,nat,pos,m,kg,y,mo,dd,nr in wsquad(a):
        k=find(tid,f+' '+l,y or None)
        if k:
            p=P[k]
            if not p['team']: p['team']=tid;ROST[tid].append(k)
            if kg and not p['wt']: p['wt']=int(kg)
            if len(pos)==2 and pos in PW: p['bpos']=p.get('bpos') or (pos if pos in('PG','SG','SF','PF') else None)
            continue
        if euro or not y: continue
        k=addp(f'W{tid[2:]}{nn(f+l).replace(" ","")}',f or l,l,f'{y}-{mo:02d}-{dd:02d}',round(m*100) if m<3 else round(m),int(kg),nat,PW.get(pos,'Forward'),tid,nr,'2026-09-01'); added+=1
        ROST[tid].append(k)
        if pos in('PG','SG','SF','PF','C'): P[k]['bpos']=pos
# Israel: official league table of individual stats (one page)
s=text(open(f'{R2}/nba/isr_1.html').read())
isrn=0
for l in s.split('\n'):
    c=[x.strip() for x in l.split('|')]
    if len(c)>20 and c[0].isdigit():
        n=nn(c[1]); k=next((q for t in T.values() if t['d']=='ISR' for q in ROST[t['id']] if similar(n,nn(P[q]['f']+' '+P[q]['l']))),None)
        if not k: continue
        isrn+=1; g=num(c[3]);mn=num(c[4])*g;pts=num(c[5])*g; p2,p3,pf=[num(x.strip('%'))/100 for x in c[6:9]]; big=(P[k]['ht'] or 200)>205; a3=mn/36*(1.5 if big else 5.5)*(1 if p3>0 else 0); fa=num(c[13])*g*.75; a2=max(0,(pts-3*p3*a3-pf*fa)/max(.8,2*p2)) if p2 else 0
        rec(k,'ISR',2026,int(g),mn,pts,p2*a2,a2,p3*a3,a3,pf*fa,fa,num(c[10])*g,num(c[9])*g,num(c[16])*g,num(c[14])*g,num(c[15])*g,num(c[17])*g,num(c[12])*g,num(c[13])*g,P[k]['team'])
print('added domestic players',added,'israel rows',isrn)
# ---------- draft prospects
PRO={};PREC=defaultdict(list)
board=[]
u=open(R2+'/../p/ubb.html').read()+open(R2+'/../p/ubbb.html').read(); seen=set()
for rk,nm,ps,sc in re.findall(r'<span class="bb-rank">(\d+)</span>.*?<strong>([^<]*)</strong><small>([^<·]*)·([^<]*)</small>',u,re.S):
    nm=nm.replace('&#039;',"'").replace('’',"'"); n=nn(nm)
    if n in seen: continue
    if any(similar(n,x) and x.split()[-1]==n.split()[-1] for x in seen): continue
    seen.add(n); board.append((int(rk),nm,ps.strip(),sc.replace('Club:','').strip().replace('&#039;',"'")))
board.sort(); board=[b for b in board]
nd=text(open(R2+'/../p/ndb.html').read())
for rk,nm,ps,sc in re.findall(r'\n(\d+) \| ([^–|]+) – ([A-Z/]+) – ([^–]+) –',nd):
    n=nn(nm.replace('’',"'"))
    if n in seen or any(similar(n,x) for x in seen): continue
    seen.add(n); board.append((200+int(rk),nm.strip().replace('’',"'"),ps,re.sub(r'\s*\([^)]*\)','',sc).strip()))
print('board',len(board))
rekey(); col={}
for q in range(1,12):
    for x in json.load(open(f'{R2}/nba/c_{q}.json'))['athletes']: col.setdefault(nn(x['athlete']['displayName']),[]).append(x)
json.dump([(b[1],[y['athlete']['id'] for y in col.get(nn(b[1]),[])]) for b in board],open(R2+'/board_ids.json','w'))
bio=json.load(open(R2+'/bio.json')) if os.path.exists(R2+'/bio.json') else {}
PROKEY=[];eid={}
ORD=0
for rk,nm,ps,sc in board:
    ORD+=1; n=nn(nm)
    ex=[k for k in KNAME.get(n,[])] or [k for t in T.values() if t['lg'] not in 'NG' for k in ROST[t['id']] if similar(n,nn(P[k]['f']+' '+P[k]['l'])) and P[k]['born']>'2004']
    if ex: P[ex[0]]['bd']=ORD; continue
    xs=[y for y in col.get(n,[])]
    if not xs: continue
    x=max(xs,key=lambda y:y['categories'][0]['values'][1]); i=x['athlete']['id']; b=bio.get(i,{}); f,_,l=nm.partition(' ')
    k='C'+i; pos={'G':'SG','F':'SF','W':'SF','G/F':'SG','F/C':'PF'}.get(ps.split('/')[0] if ps not in('G/F','F/C') else ps,ps if ps in('PG','SG','SF','PF','C') else {'Guard':'SG','Forward':'SF','Center':'C'}.get(x['athlete']['position']['name'],'SF'))
    PRO[k]=dict(key=k,f=f,l=l,born=b.get('born') or '2007-06-15',ht=b.get('ht') or 0,wt=b.get('wt') or 0,ctry=C3.get(b.get('ctry','USA'),'USA'),rp='C' if pos=='C' else 'Guard' if pos in('PG','SG') else 'Forward',team='',num='',start='',bpos=pos,bd=ORD,sch=sc,cls=b.get('cls','')); eid[i]=k
for q in range(1,12): nbarec(f'{R2}/nba/c_{q}.json',2026,'C',lambda x:eid.get(x['athlete']['id']))
for k,p in PRO.items(): P[k]=p; REC[k]=PREC[k]
print('college prospects',len(PRO),'on pro teams',[(p['bd'],p['l'],p['team']) for p in P.values() if p.get('bd') and not p.get('sch')])
exec(open(os.path.join(HERE,'rate2.py')).read())
