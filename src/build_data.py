"""Turns the raw league data into data.json (real rosters, coaches, schedules + model ratings).
usage: python3 build_data.py <raw_dir>"""
import json,re,glob,sys,os,unicodedata,hashlib,datetime
from collections import defaultdict,Counter
import bisect
RAW=sys.argv[1]; HERE=os.path.dirname(os.path.abspath(__file__))
L=lambda n:json.load(open(os.path.join(RAW,n)))
G=lambda p:sorted(glob.glob(os.path.join(RAW,p)))
def nice(s):
    out=[]
    for w in s.split():
        if w.upper() in('II','III','IV'): out.append(w.upper());continue
        w2='-'.join("'".join(q[:1].upper()+q[1:].lower() for q in p.split("'")) for p in w.split('-'))
        w2=re.sub(r"^Mc([a-z])",lambda m:'Mc'+m[1].upper(),w2)
        if re.fullmatch(r'([A-Za-z]\.?){2}',w) and (w.isupper()) and ('.' in w or w in('TJ','CJ','AJ','JP','DJ','PJ','RJ','KJ','JD','JJ','MJ','BJ','TK','OG','EJ','LJ','KC','AK','JT','DC')): w2=w.upper()
        out.append(w2)
    return ' '.join(out)
def flip(s):
    s=s.replace(' - ','-')
    if ',' in s: a,b=s.split(',',1); return (nice(b.strip()),nice(a.strip()))
    return ('',nice(s))
def norm(s):
    s=unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()
    return ' '.join(w for w in re.sub(r'[^a-z ]','',s.replace('-',' ')).split() if w not in('jr','sr','ii','iii','iv'))
def h01(s): return int(hashlib.md5(s.encode()).hexdigest()[:8],16)/0xffffffff
P={}      # key -> player
REC=defaultdict(list) # key -> stat records
TEAMS={}
COL=dict(l.split(':') for l in '''E-IST:#0b3f8f,#ffffff|E-MIL:#c8102e,#ffffff|E-BES:#111111,#ffffff|E-RED:#d5001c,#ffffff|E-DUB:#1a1a1a,#c9a24b|E-BAR:#a50044,#edbb00|E-MUN:#dc052d,#ffffff|E-ULK:#00205b,#ffed00|E-HTA:#c8102e,#ffffff|E-BAS:#0a2240,#c8102e|E-ASV:#111111,#ffffff|E-TEL:#0046ad,#ffd100|E-OLY:#c8102e,#ffffff|E-PAN:#007a3d,#ffffff|E-PRS:#0d1b3e,#e4c26b|E-PAR:#111111,#ffffff|E-MAD:#4b2e83,#ffffff|E-PAM:#e8590c,#111111|E-VIR:#111111,#ffffff|E-ZAL:#00694e,#ffffff
U-ARI:#111111,#ffd400|U-TRT:#1a1a1a,#ffffff|U-BAH:#c8102e,#0a2a5e|U-BLK:#00843d,#ffffff|U-BOS:#6b1f3a,#ffffff|U-BUD:#003da5,#ffffff|U-LJU:#00843d,#f36f21|U-BOU:#c8102e,#0a2a5e|U-TRN:#1a1a1a,#ffffff|U-JER:#c8102e,#111111|U-MAN:#c8102e,#ffffff|U-TNF:#ffd100,#111111|U-LEM:#b4560e,#ffffff|U-LKB:#b11226,#ffffff|U-LLI:#111111,#ffffff|U-MRO:#8e1f2f,#f0bc42|U-NAP:#0080c6,#ffffff|U-KLA:#0057a8,#ffd100|U-NIN:#f36f21,#111111|U-PAO:#111111,#ffffff|U-ULM:#f36f21,#111111|U-BGS:#5b2a86,#ffffff|U-RIG:#7a1c2e,#ffffff|U-BCR:#8e1f2f,#f0bc42|U-RTK:#0f7a8a,#ffffff|U-SIA:#111111,#ffd100|U-FRA:#0a2a5e,#ffffff|U-WRO:#00843d,#ffffff|U-BUR:#00693e,#ffffff|U-TTK:#0a2a5e,#29abe2|U-CLU:#111111,#ffffff|U-VNC:#7a1c2e,#d9a441
B-AEK:#ffd400,#111111|B-AJB:#00843d,#111111|B-ALBA:#003a78,#ffdd00|B-BAM:#8c1d2c,#ffffff|B-BONN:#e20074,#ffffff|B-CHO:#c8102e,#ffffff|B-CIB:#003da5,#c8102e|B-FAL:#ffd100,#111111|B-FCP:#00428c,#ffffff|B-GSM:#a90432,#fdb912|B-HERZ:#0a4ea2,#ffffff|B-HOLO:#5b2a86,#ffd100|B-IGO:#c8102e,#ffffff|B-JUVE:#111111,#ffffff|B-NTR:#00843d,#ffffff|B-PCE:#c8102e,#ffffff|B-PERI:#0a2a5e,#ffd100|B-REG:#c8102e,#ffffff|B-SAB:#0a2a5e,#ffffff|B-SBB:#111111,#ffffff|B-SIG:#c8102e,#ffffff|B-SKS:#c8102e,#ffffff|B-SPAR:#0057a8,#ffffff|B-TS:#7a1c2e,#5bb5e6|B-UCAM:#c8102e,#ffd100|B-UNI:#00843d,#5b2a86|B-VAR:#c8102e,#ffffff|B-VEC:#f36f21,#111111|B-VIL:#c8102e,#ffffff|B-VILN:#c8102e,#111111|B-WARS:#00693e,#ffffff|B-WGA:#c8102e,#ffffff
G-OKL:#007ac1,#ef3b24|G-LIN:#111111,#ffffff|G-AUS:#111111,#c4ced4|G-MHU:#5d76a9,#12173f|G-MCC:#1d428a,#c8102e|G-VAL:#1d1160,#e56020|G-RCR:#e03a3e,#111111|G-WCB:#ce1141,#111111|G-TEX:#00538c,#b8c4ca|G-CCG:#002b5c,#e31837|G-SCW:#1d428a,#ffc72c|G-CLC:#860038,#fdbb30|G-SLC:#002b5c,#f9a01b|G-GBO:#1d1160,#00788c|G-WES:#006bb6,#f58426|G-SDC:#c8102e,#1d428a|G-DEL:#006bb6,#ed174c|G-CPS:#e03a3e,#c1d32f|G-IWA:#0c2340,#78be20|G-STO:#5a2d81,#63727a|G-RGV:#ce1141,#111111|G-GRG:#0e2240,#fec524|G-OSC:#0077c0,#111111|G-NOB:#002d62,#fdbb30|G-MNE:#007a33,#ffffff|G-CVL:#552583,#fdb927|G-SXF:#98002e,#f9a01b|G-RAP:#ce1141,#111111|G-WIS:#00471b,#eee1c6|G-LTN:#0c2340,#c8102e|G-MXC:#1a1a1a,#d6a94a'''.replace('\n','|').split('|'))
SHORT={'E-IST':'Anadolu Efes','E-MIL':'Olimpia Milano','E-BES':'Besiktas','E-RED':'Crvena Zvezda','E-DUB':'Dubai','E-BAR':'Barcelona','E-MUN':'Bayern Munich','E-ULK':'Fenerbahce','E-HTA':'Hapoel Tel Aviv','E-BAS':'Baskonia','E-ASV':'ASVEL','E-TEL':'Maccabi Tel Aviv','E-OLY':'Olympiacos','E-PAN':'Panathinaikos','E-PRS':'Paris','E-PAR':'Partizan','E-MAD':'Real Madrid','E-PAM':'Valencia','E-VIR':'Virtus Bologna','E-ZAL':'Zalgiris',
'U-ARI':'Aris','U-TRT':'Tortona','U-BAH':'Bahcesehir','U-BLK':'Balkan','U-BOS':'Bosna','U-BUD':'Buducnost','U-LJU':'Cedevita Olimpija','U-BOU':'Bourg','U-TRN':'Trento','U-JER':'Hapoel Jerusalem','U-MAN':'Manresa','U-TNF':'Tenerife','U-LEM':'Le Mans','U-LKB':'Lietkabelis','U-LLI':'London Lions','U-MRO':'Maxima Roma','U-NAP':'Napoli','U-KLA':'Neptunas','U-NIN':'Chemnitz','U-PAO':'PAOK','U-ULM':'Ulm','U-BGS':'Burgos','U-RIG':'Riga Zelli','U-BCR':'Roma Basketball','U-RTK':'Rostock','U-SIA':'Siauliai','U-FRA':'Frankfurt','U-WRO':'Slask Wroclaw','U-BUR':'Tofas','U-TTK':'Turk Telekom','U-CLU':'Cluj-Napoca','U-VNC':'Reyer Venezia',
'B-AEK':'AEK','B-AJB':'Joventut','B-ALBA':'ALBA Berlin','B-BAM':'Bamberg','B-BONN':'Bonn','B-FAL':'Falco','B-GSM':'Galatasaray','B-HERZ':'Bnei Herzliya','B-HOLO':'Hapoel Holon','B-IGO':'Igokea','B-JUVE':'Juventus Utena','B-NTR':'Nanterre','B-PCE':'Pardubice','B-PERI':'Peristeri','B-REG':'Reggiana','B-SBB':'Bilbao','B-SIG':'Strasbourg','B-SKS':'Slavia Praha','B-SPAR':'Spartak Subotica','B-UCAM':'Murcia','B-VAR':'Varese','B-VILN':'Rytas','B-WGA':'Antwerp Giants','B-CHO':'Cholet'}
BCITY={'AEK':'Athens,GRE','AJB':'Badalona,ESP','ALBA':'Berlin,GER','BAM':'Bamberg,GER','BONN':'Bonn,GER','CHO':'Cholet,FRA','CIB':'Zagreb,CRO','FAL':'Szombathely,HUN','FCP':'Porto,POR','GSM':'Istanbul,TUR','HERZ':'Herzliya,ISR','HOLO':'Holon,ISR','IGO':'Laktasi,BIH','JUVE':'Utena,LTU','NTR':'Nanterre,FRA','PCE':'Pardubice,CZE','PERI':'Peristeri,GRE','REG':'Reggio Emilia,ITA','SAB':'Baku,AZE','SBB':'Bilbao,ESP','SIG':'Strasbourg,FRA','SKS':'Prague,CZE','SPAR':'Subotica,SRB','TS':'Trabzon,TUR','UCAM':'Murcia,ESP','UNI':'Malaga,ESP','VAR':'Varese,ITA','VEC':'Vechta,GER','VIL':'Rauma,FIN','VILN':'Vilnius,LTU','WARS':'Warsaw,POL','WGA':'Antwerp,BEL'}
WEST={'AUS','CVL','IWA','MHU','MXC','OKL','RGV','RCR','SLC','SDC','SCW','SXF','STO','TEX','VAL'}
GC={'SXF':'Mario Casamajor','NOB':'Bryce Taylor','LTN':'Joe Barrer','TEX':'Nate Mitchell','GBO':'Zach Peterson','WCB':'Quincy Pondexter','OSC':'Ronnie Burrell','WIS':'Schuyler Rimmer','CPS':'Sanjay Lumpkin','MCC':'Steve Scalzi','RCR':'Jonah Herscu'}
# club stature 1-100 (budget, pull on players): judgement, not official figures
PREST={'E-MAD':96,'E-PAN':95,'E-OLY':95,'E-ULK':94,'E-BAR':88,'E-HTA':87,'E-DUB':85,'E-IST':86,'E-MIL':85,'E-PAR':84,'E-RED':83,'E-TEL':84,'E-ZAL':82,'E-MUN':81,'E-PAM':84,'E-VIR':80,'E-BAS':79,'E-PRS':77,'E-ASV':76,'E-BES':80,
'U-BAH':72,'U-TTK':70,'U-LJU':71,'U-JER':72,'U-TNF':68,'U-VNC':68,'U-BUD':66,'U-BOU':67,'U-ULM':66,'U-ARI':66,'U-PAO':66,'U-LLI':64,'U-MRO':68,'U-BCR':64,'U-TRT':65,'U-TRN':64,'U-NAP':65,'U-MAN':65,'U-BGS':64,'U-CLU':64,'U-BUR':64,'B-UNI':74,'B-AEK':72,'B-GSM':72,'B-UCAM':68,'B-AJB':69,'B-ALBA':69,'B-TS':67,'B-SBB':64,'B-SPAR':63,'B-VILN':66,'B-BAM':63,'B-BONN':62,'B-NTR':61,'B-SIG':61,'B-CHO':61,'B-REG':61,'B-VAR':60,'B-PERI':61,'B-SAB':61}
# ---------- teams
def addteam(i,lg,name,city,ctry,conf):
    c=COL.get(i,'#333333,#ffffff').split(',')
    TEAMS[i]=dict(id=i,lg=lg,name=name,sh=SHORT.get(i,name),code=i.split('-')[1][:4],city=city,ctry=ctry,c1=c[0],c2=c[1],conf=conf,pr=PREST.get(i,{'E':78,'U':60,'B':58,'G':52}[lg]))
ugames=L('U_games.json')['data']; egames=L('E_games.json')['data']; ugrp={}
for g in ugames:
    for s in('local','road'): ugrp[g[s]['club']['code']]=g['group']['rawName']
for x in L('E_clubs.json')['data']: addteam('E-'+x['code'],'E',x['name'],nice(x['city'].strip()),x['country']['code'],'')
for x in L('U_clubs.json')['data']: addteam('U-'+x['code'],'U',x['name'],nice(x['city'].strip()),x['country']['code'],ugrp[x['code']])
btxt=open(os.path.join(RAW,'B_games.txt')).read(); dec=json.JSONDecoder()
bg=[];seen=set()
for m in re.finditer(r'\{"gameId":\d+,"gameName"',btxt):
    g,_=dec.raw_decode(btxt[m.start():])
    if g['gameId'] in seen: continue
    seen.add(g['gameId'])
    if re.fullmatch('[A-H]',g.get('groupPairingCode') or '') and g['teamA'].get('code') and g['teamB'].get('code'): bg.append(g)
bid={}
for g in bg:
    for s in 'AB':
        t=g['team'+s]; i='B-'+t['code']
        if i not in TEAMS:
            ci=BCITY[t['code']].split(','); addteam(i,'B',t['shortName'],ci[0],ci[1],g['groupPairingCode']); bid[t['teamId']]=i
idx=L('G_index.json')['resultSets'][0]; hx=idx['headers']; IDX=[dict(zip(hx,r)) for r in idx['rowSet']]
GT={}
for r in IDX:
    if r['TEAM_ID']:
        i='G-'+r['TEAM_ABBREVIATION']; GT[r['TEAM_ID']]=i
        if i not in TEAMS:
            n='Raptors 905' if r['TEAM_ABBREVIATION']=='RAP' else f"{r['TEAM_CITY']} {r['TEAM_NAME']}"
            addteam(i,'G',n,r['TEAM_CITY'] if n!='Raptors 905' else 'Mississauga','CAN' if n=='Raptors 905' else 'MEX' if 'Mexico' in n else 'USA','West' if r['TEAM_ABBREVIATION'] in WEST else 'East'); TEAMS[i]['sh']=n if len(n)<17 else r['TEAM_CITY'] 
for lg,n in(('E',20),('U',32),('B',32),('G',31)): assert sum(t['lg']==lg for t in TEAMS.values())==n,(lg)
# ---------- people
NAMEKEY={}
def bykey(name,born): return NAMEKEY.get((norm(name),str(born)[:4]))
def addp(key,first,last,born,ht,wt,ctry,rawpos,team,num,start=''):
    nm=(first+' '+last).strip(); k=bykey(nm,born)
    if k: key=k
    if key in P:
        o=P[key]
        if team and (not o['team'] or start>o['start']): o.update(team=team,start=start,num=num or o['num'])
        if not o['ht'] and ht: o['ht']=ht
        if not o['wt'] and wt: o['wt']=wt
        if rawpos and (not o['rp'] or ' ' in rawpos): o['rp']=rawpos
        return key
    P[key]=dict(key=key,f=first,l=last,born=str(born)[:10],ht=ht or 0,wt=wt or 0,ctry=ctry,rp=rawpos,team=team,num=num,start=start)
    NAMEKEY[(norm(nm),str(born)[:4])]=key; return key
COACH={}
def addc(name,born,ctry,team,role,lg):
    k=norm(name)
    if k in COACH:
        if team and role=='H': COACH[k].update(team=team,role='H',lg=lg)
        return
    COACH[k]=dict(name=name,born=str(born)[:4],ctry=ctry,team=team if role=='H' else None,role=role,lg=lg)
for yr in('','25'):
  for c in 'EU':
    for f in G(f'{c}{yr}_people_*.json'):
        code=f[-8:-5]
        for x in json.load(open(f)):
            pe=x['person']; fn,ln=flip(pe['name']); b=pe['birthDate'] or ''; ct=(pe['country'] or {}).get('code','')
            if x['type']=='J':
                addp('E'+pe['code'],fn,ln,b,pe['height'],pe['weight'],ct,x['positionName'] or '',f'{c}-{code}' if (x['active'] and not yr) else None,x['dorsal'],(x['startDate'] or '')[:10])
            elif x['type']=='E': addc(f'{fn} {ln}',b,ct,f'{c}-{code}' if x['active'] and not yr else None,'H' if (x['active'] and not yr) else 'F',c)
            elif x['type']=='A' and x['active'] and not yr: addc(f'{fn} {ln}',b,ct,None,'A',c)
def rec(key,lg,yr,gp,mn,pts,m2,a2,m3,a3,fm,fa,orb,drb,ast,stl,tov,blk,pf,fd,team=None):
    if mn and mn>0: REC[key].append(dict(lg=lg,yr=yr,gp=gp,mn=mn,pts=pts,m2=m2,a2=a2,m3=m3,a3=a3,fm=fm,fa=fa,orb=orb,drb=drb,ast=ast,stl=stl,tov=tov,blk=blk,pf=pf,fd=fd,team=team))
for c in 'EU':
    for y in(2026,2025):
        for s in L(f'{c}_stats_{y}.json')['players']:
            k='E'+s['player']['code']
            if k not in P:
                fn,ln=flip(s['player']['name']); k=next((NAMEKEY[q] for q in NAMEKEY if q[0]==norm(fn+' '+ln)),None)
                if not k: continue
            rec(k,c,y,s['gamesPlayed'],s['minutesPlayed'],s['pointsScored'],s['twoPointersMade'],s['twoPointersAttempted'],s['threePointersMade'],s['threePointersAttempted'],s['freeThrowsMade'],s['freeThrowsAttempted'],s['offensiveRebounds'],s['defensiveRebounds'],s['assists'],s['steals'],s['turnovers'],s['blocks'],s['foulsCommited'],s['foulsDrawn'],c+'-'+s['player']['team']['code'].split(';')[-1])
for f in G('B_team_*.txt'):
    t=open(f).read()
    m=re.search(r'"playerInCompetitionTeamStatistics":\[',t); S=dec.raw_decode(t[m.end()-1:])[0]
    m=re.search(r'"players":\[\{"personId"',t); R=dec.raw_decode(t[t.index('[',m.start()):])[0]
    tid=bid[next(s['teamId'] for s in S if s['teamId'] in bid)]; kmap={}
    for r in R:
        kmap[r['personId']]=addp('B%d'%r['personId'],r['firstName'].strip(),r['lastName'].strip(),r['dateOfBirth'],r['heightInCm'],0,r['nationality'],r['position'],tid,r['uniformNumber'],'2026-09-20')
    for s in S:
        if s['playerId'] in kmap and s['totalPlayTimeInSeconds']: rec(kmap[s['playerId']],'B',2026,s['totalGamesPlayed'],s['totalPlayTimeInSeconds']/60,s['totalPoints'],s['totalTwoPointsMade'],s['totalTwoPointsAttempted'],s['totalThreePointsMade'],s['totalThreePointsAttempted'],s['totalFreeThrowsMade'],s['totalFreeThrowsAttempted'],s['totalReboundsOffensive'],s['totalReboundsDefensive'],s['totalAssists'],s['totalSteals'],s['totalTurnovers'],s['totalBlocks'],s['totalFouls'],s['totalFreeThrowsAttempted']*.8,tid)
    for a,b,fnc,d in re.findall(r'"firstName":"([^"]*)","lastName":"([^"]*)","gender":"M","function":"(Head Coach|Assistant Coach)".{0,140}?"dateOfBirth":"([^"]*)"',t):
        ct=re.search(re.escape(f'"firstName":"{a}","lastName":"{b}"')+r'.{0,400}?"countryCode":"(\w+)"',t)
        addc(f'{a} {b}',d,ct[1] if ct else '',tid,'H' if fnc[0]=='H' else 'A','B')
IDXBY={r['PERSON_ID']:r for r in IDX}
def ftcm(s): 
    try: a,b=s.split('-'); return round((int(a)*12+int(b))*2.54)
    except: return 0
onroster=set(); gkey={}
for f in G('G_roster_*.json'):
    d=json.load(open(f))['resultSets']; hh=d[0]['headers']; tid=GT[int(f[-15:-5])]
    for r in d[0]['rowSet']:
        r=dict(zip(hh,r)); q=IDXBY.get(r['PLAYER_ID'],{}); a,_,b=r['PLAYER'].partition(' ')
        try: born=datetime.datetime.strptime(r['BIRTH_DATE'],'%b %d, %Y').strftime('%Y-%m-%d')
        except: born='2001-01-01'
        ct={'USA':'USA'}.get(q.get('COUNTRY'),(q.get('COUNTRY') or 'USA')[:3].upper())
        gkey[r['PLAYER_ID']]=addp('G%d'%r['PLAYER_ID'],a,b,born,ftcm(r['HEIGHT']),round(int(r['WEIGHT'] or 0)*.4536),ct,r['POSITION'],tid,r['NUM'],'2026-11-06')
    hc=[c for c in d[1]['rowSet'] if c[7]=='Head Coach']; ab=tid[2:]
    addc(GC.get(ab) or hc[0][5],1983,'USA',tid,'H','G')
def grec(fn,yr):
    r=L(fn)['resultSets'][0]
    for s in r['rowSet']:
        s=dict(zip(r['headers'],s)); k=gkey.get(s['PLAYER_ID'])
        if not k:
            for q in(int(2026-s['AGE']),int(2025-s['AGE']),int(2027-s['AGE']),int(2024-s['AGE'])):
                k=k or NAMEKEY.get((norm(s['PLAYER_NAME']),str(q)))
        if not k: 
            if yr==2026 and s['MIN']>100 and s['PLAYER_ID'] in IDXBY and not IDXBY[s['PLAYER_ID']]['TEAM_ID']:
                q=IDXBY[s['PLAYER_ID']]; k=gkey[s['PLAYER_ID']]=addp('G%d'%s['PLAYER_ID'],q['PLAYER_FIRST_NAME'],q['PLAYER_LAST_NAME'],f"{int(2026-s['AGE'])}-06-15",ftcm(q['HEIGHT']),round(int(q['WEIGHT'] or 0)*.4536),(q['COUNTRY'] or 'USA')[:3].upper(),q['POSITION'],None,q['JERSEY_NUMBER'])
            else: continue
        rec(k,'G',yr,s['GP'],s['MIN'],s['PTS'],s['FGM']-s['FG3M'],s['FGA']-s['FG3A'],s['FG3M'],s['FG3A'],s['FTM'],s['FTA'],s['OREB'],s['DREB'],s['AST'],s['STL'],s['TOV'],s['BLK'],s['PF'],s['PFD'],GT.get(s['TEAM_ID']))
grec('G_2026-27_Regu.json',2026);grec('G_2026-27_Show.json',2026);grec('G_2025-26_Regu.json',2025);grec('G_2025-26_Show.json',2025)
# keep rostered players + unattached ones with a real sample
for k in list(P):
    if not P[k]['team'] and (sum(r['mn'] for r in REC[k])<140 or not P[k]['ht']): del P[k]
# ---------- rating model
FAC={'E':1,'U':.875,'B':.855,'G':.79}; SHIFT={'E':0,'U':-.012,'B':-.014,'G':-.012}; WY={2026:1,2025:.45}
CN=('pts','a2','a3','fa','orb','drb','ast','stl','tov','blk','pf','fd')
def grp(p):
    r=p['rp'] or ''
    return 'C' if r.startswith('C') else 'G' if ('Guard' in r or r.startswith('G')) else 'F'
AVG={}
for g in 'GFC':
    tot=Counter()
    for k,p in P.items():
        if grp(p)==g:
            for r in REC[k]:
                w=WY[r['yr']]; tot['mn']+=r['mn']*w
                for c in CN: tot[c]+=r[c]*w*(FAC[r['lg']] if c not in('tov','pf') else 1)
    AVG[g]={c:tot[c]/tot['mn']*36 for c in CN}
HT={'G':191,'F':202,'C':210}
for k,p in P.items():
    g=grp(p); R=REC[k]; mn=sum(r['mn']*WY[r['yr']] for r in R); K=190
    if not p['ht']: p['ht']=HT[g]; p['hte']=1
    v={}
    for c in CN:
        s=sum(r[c]*WY[r['yr']]*(FAC[r['lg']] if c not in('tov','pf') else 1) for r in R)
        pri=AVG[g][c]*(.62 if c in('pts','ast','stl','blk','fd','fa') else .85 if c not in('tov','pf') else 1.1)
        v[c]=(s+pri*K/36)/(mn+K)*36
    def pct(m,a,prior,kk):
        ms=sum(WY[r['yr']]*r[m] for r in R); As=sum(WY[r['yr']]*r[a] for r in R); sh=sum(WY[r['yr']]*r[a]*SHIFT[r['lg']] for r in R)
        return (ms+sh+prior*kk)/(As+kk)
    v['ftp']=pct('fm','fa',{'G':.77,'F':.73,'C':.66}[g],14)
    a3r=sum(WY[r['yr']]*r['a3'] for r in R)/(mn+60)*36
    v['p3']=pct('m3','a3',min(.36,.27+.012*a3r+.10*(v['ftp']-.72)),75)
    v['p2']=pct('m2','a2',{'G':.48,'F':.52,'C':.57}[g],45)
    cur=[r for r in R if r['yr']==2026] or R
    top=max(cur,key=lambda r:r['mn'],default=None); gp=sum(r['gp'] for r in cur)
    v['mpg']=(sum(r['mn']/(1.2 if r['lg']=='G' else 1) for r in cur)/gp*(min(1,gp/6)) if gp else 0)
    lgw=Counter()
    for r in R: lgw[r['lg']]+=r['mn']*WY[r['yr']]
    v['lgq']=(sum({'E':1,'U':.36,'B':.27,'G':.2}[l]*w for l,w in lgw.items())+.1*60)/(mn+60)
    v['mn']=mn; v['age']=2026.8-float(p['born'][:4] or 2000)-(int(p['born'][5:7] or 6)/12 if p['born'][5:7] else .5)
    m2=v['p2']*v['a2'];m3=v['p3']*v['a3']; miss=v['a2']-m2+v['a3']-m3
    ts_pts=2*m2+3*m3+v['ftp']*v['fa']
    v['gs']=ts_pts-.62*miss-.4*(v['fa']*(1-v['ftp']))+.7*v['orb']+.35*v['drb']+.75*v['ast']+1.1*v['stl']+.8*v['blk']-.95*v['tov']-.35*v['pf']+.25*v['fd']
    v['use']=v['a2']+v['a3']+.44*v['fa']+v['tov']
    p['v']=v
    h=p['ht']
    if g=='G': pos='PG' if (v['ast']>4.3 or h<=187 or (h<=191 and v['ast']>3.0)) and h<200 else ('SF' if h>=199 and v['ast']<3.4 else 'SG')
    elif g=='F': pos='C' if h>=210 and v['a3']<1.5 else 'PF' if h>=203 or (h>=201 and v['drb']>4.8) else 'SF'
    else: pos='C' if h>=203 else 'PF'
    r={'Point Guard':'PG','Shooting Guard':'SG','Small Forward':'SF','Power Forward':'PF','Center':'C'}.get(p['rp'])
    if r and (p['key'][0]=='B' or ' ' in p['rp']): pos=r
    p['pos']=pos
ALL=list(P.values())
def ranker(f):
    xs=sorted(f(p) for p in ALL); n=len(xs)
    def q(p): return bisect.bisect_left(xs,f(p))/(n-1)
    return q
PTS=[(0,28),(.03,38),(.12,49),(.3,60),(.5,68),(.7,75),(.85,82),(.94,89),(.985,94),(1,99)]
def curve(q,pts=PTS):
    for (a,x),(b,y) in zip(pts,pts[1:]):
        if q<=b: return x+(y-x)*(q-a)/(b-a)
    return pts[-1][1]
PI={'PG':0,'SG':1,'SF':2,'PF':3,'C':4}
V=lambda c:(lambda p:p['v'][c]); bmi=lambda p:(p['wt']/(p['ht']/100)**2 if p['wt']>60 else 23.6+PI[p['pos']]*.35)
def agey(p,peak,rate): return -abs(max(0,p['v']['age']-peak))*rate
M=dict(
 ins=lambda p:(p['v']['p2']-.52)*9+(p['v']['a2']+.6*p['v']['fa'])*.13+PI[p['pos']]*.05+p['v']['lgq']*.35,
 mid=lambda p:(p['v']['ftp']-.75)*4+(p['v']['p2']-.52)*3+p['v']['a2']*.09-PI[p['pos']]*.12+(p['v']['p3']-.34)*4+p['v']['lgq']*.4,
 thr=lambda p:(p['v']['p3']-.34)*15+min(p['v']['a3'],8)*.27+(p['v']['ftp']-.75)*1.5+p['v']['lgq']*.3,
 ft=lambda p:p['v']['ftp'],
 hnd=lambda p:p['v']['ast']*.28-PI[p['pos']]*.75-max(0,p['v']['tov']-.42*p['v']['ast']-.6)*.35+p['v']['use']*.03+p['v']['lgq']*.4,
 pas=lambda p:p['v']['ast']+.6*p['v']['ast']/max(1,p['v']['tov'])+p['v']['lgq']*.7,
 orb=V('orb'),drb=V('drb'),
 stl=lambda p:p['v']['stl']+p['v']['lgq']*.12, blk=lambda p:p['v']['blk']+(p['ht']-200)*.006,
 per=lambda p:p['v']['stl']*1.0+p['v']['mpg']*.03-abs(p['ht']-197)*.06-PI[p['pos']]*.12-max(0,p['v']['use']-13)*.09-max(0,p['v']['age']-31)*.1+p['v']['lgq']*1.0-(p['v']['pf']-3)*.1,
 int=lambda p:p['v']['blk']*.7+p['v']['drb']*.13+(p['ht']-200)*.055+(bmi(p)-24)*.05+p['v']['lgq']*.7+p['v']['mpg']*.012,
 spd=lambda p:-PI[p['pos']]*.55-(p['ht']-195)*.03-max(0,p['v']['age']-28)*.13+p['v']['stl']*.35+p['v']['fa']*.05-(bmi(p)-24)*.05+(h01(p['key']+'s')-.5)*.5,
 str=lambda p:PI[p['pos']]*.4+(p['ht']-195)*.03+(bmi(p)-24)*.16+p['v']['orb']*.15-max(0,22-p['v']['age'])*.22+(h01(p['key']+'b')-.5)*.3,
 sta=lambda p:p['v']['mpg']*.09-max(0,p['v']['age']-31)*.12-PI[p['pos']]*.04,
 iq=lambda p:p['v']['ast']/max(1,p['v']['tov'])*.35-p['v']['pf']*.12+min(p['v']['age'],33)*.075+p['v']['lgq']*1.3+p['v']['mpg']*.03)
Q={a:ranker(f) for a,f in M.items()}
score=lambda p:p['v']['gs']*.155+p['v']['mpg']*.055+p['v']['lgq']*1.75
qs=ranker(score)
OP=[(0,45),(.06,51),(.2,58),(.4,65),(.6,71),(.75,75.5),(.87,80.5),(.94,84.5),(.975,87.5),(.993,91),(1,96)]
mean=lambda xs:sum(xs)/max(1,len(xs))
for p in ALL:
    v=p['v']; a={k:round(curve(Q[k](p))) for k in M}
    ovr=curve(qs(p),OP)
    a['ft']=max(25,min(99,round(75+(v['ftp']-.76)*150)))
    # attributes of a stronger player sit a bit higher than raw rates suggest, and vice versa
    for k in a:
        if k!='ft': a[k]=max(25,min(99,round(a[k]*.86+ovr*.14)))
    p['a']=a; p['ovr']=round(ovr)
    age=v['age']; up=max(0,27.5-age)*(1.0+1.1*h01(p['key']+'p'))*(1 if age>19 else .95)
    p['pot']=min(97,round(max(ovr,ovr+up*(1 if ovr<82 else .6)))) if age<28 else p['ovr']
    use=v['use']; p['u']=round(use,1); p['t3']=round(v['a3']/max(1,v['a2']+v['a3']),2); p['tf']=round(v['fa']/max(1,v['a2']+v['a3']),2)
    # archetype
    A=a; big=p['pos'] in('PF','C'); t3=p['t3']
    if big:
        arch=('Point Center' if p['pos']=='C' else 'Point Forward') if A['pas']>=82 else 'Stretch Big' if t3>.38 and A['thr']>=68 else 'Rim Protector' if A['blk']>=88 and A['int']>=82 else 'Post Scorer' if A['ins']>=84 and use>15 else 'Glass Cleaner' if A['orb']>=88 or A['drb']>=90 else 'Rim Runner' if t3<.12 and use<14 else 'Defensive Anchor' if A['int']>=84 else 'Versatile Forward' if p['pos']=='PF' else 'Interior Big'
    else:
        arch='Floor General' if A['pas']>=88 and use<18.5 else 'Offensive Engine' if use>=18 and A['pas']>=80 else 'Three-Level Scorer' if use>=16 and A['thr']>=80 and A['ins']>=72 else 'Slasher' if A['ins']>=80 and t3<.42 else 'Sharpshooter' if A['thr']>=85 and t3>.48 else '3&D Wing' if A['thr']>=70 and A['per']>=80 else 'Lockdown Defender' if A['per']>=88 else 'Shot Creator' if use>=16 else 'Playmaker' if A['pas']>=78 else 'Spot-Up Shooter' if t3>.5 else 'Two-Way Wing' if A['per']>=72 else 'Combo Guard' if p['pos'] in('PG','SG') else 'Role Wing'
    b=[]
    def B(c,n): 
        if c: b.append(n)
    B(A['thr']>=88 and v['p3']>=.375,'Deadeye');B(A['thr']>=80 and v['a3']>=6.5,'Volume Shooter');B(A['ft']>=93,'Free Throw Ace');B(A['pas']>=92,'Dimer');B(A['hnd']>=92,'Ankle Breaker');B(A['stl']>=92,'Pickpocket');B(A['blk']>=93,'Shot Eraser');B(A['orb']>=93,'Put-Back Boss');B(A['drb']>=93,'Board Hunter');B(A['per']>=92,'On-Ball Menace');B(A['int']>=93,'Paint Wall');B(A['ins']>=92,'Finisher');B(p['tf']>=.42 and v['fa']>4,'Foul Magnet');B(A['iq']>=92,'Court Vision');B(A['sta']>=94,'Iron Man');B(use>=20,'Go-To Scorer')
    p['arch']=arch; p['b']=b[:5]
# ---------- coaches: results-driven, with reputations for established names
REP={'zeljko obradovic':97,'saras jasikevicius':95,'georgios bartzokas':94,'pablo laso':92,'pedro martinez':92,'sergio scariolo':91,'xavi pascual':90,'ettore messina':90,'ergin ataman':93,'ibon navarro':86,'andrea trinchieri':85,'luca banchi':85,'sasa djordjevic':85,'dimitris itoudis':89,'txus vidorreta':85,'oded kattash':85,'dusan alimpijevic':85,'joan penarroya':84,'velimir perasovic':84,'sito alonso':84,'jaka lakovic':83,'neven spahija':83,'sasa obradovic':83,'vassilis spanoulis':83,'jasmin repesa':82,'alex mumbru':83,'frederic fauthoux':82,'gordon herbert':85,'tuomas iisalo':86,'ioannis sfairopoulos':85,'pierric poupet':78,'jaume ponsarnau':81,'dimitris priftis':81,'israel gonzalez':82,'svetislav pesic':86,'andrea mazzon':78,'tomas masiulis':81,'zvezdan mitrovic':81,'dragan sakota':78,'tony parker':74,'dusko ivanovic':82,'erdem can':81,'pedro calles':80,'dario gjergja':80,'daniel miret':79}
res=defaultdict(list)
for c,gs in(('E',egames),('U',ugames)):
    for g in gs:
        if g['played']:
            a,b=c+'-'+g['local']['club']['code'],c+'-'+g['road']['club']['code']; x,y=g['local']['score'],g['road']['score']; res[a].append((x,y));res[b].append((y,x))
for g in bg:
    if g['teamAScore'] and g['statusCode']=='VALID':
        a,b='B-'+g['teamA']['code'],'B-'+g['teamB']['code'];x,y=g['teamAScore'],g['teamBScore'];res[a].append((x,y));res[b].append((y,x))
gst=L('G_2026-27_Show.json')['resultSets'][0]; byt=defaultdict(list)
for s in gst['rowSet']:
    s=dict(zip(gst['headers'],s)); byt[GT.get(s['TEAM_ID'])].append(s)
ts=defaultdict(Counter)
for k,R in REC.items():
    for r in R:
        if r['yr']==2026 and r['team']:
            for c in('mn','a2','a3','fa','orb','tov','ast'): ts[r['team']][c]+=r[c]
            if k in P and P[k]['v']['age']<23: ts[r['team']]['yng']+=r['mn']
lgA={}
for lg in 'EUB': 
    z=[x for t,l in res.items() if t[0]==lg for x in l]; lgA[lg]=mean([a for a,b in z])
for t in TEAMS.values():
    i=t['id']; l=res.get(i,[])
    if l: t['rw']=sum(a>b for a,b in l); t['rl']=len(l)-t['rw']; of=mean([a for a,b in l])-lgA[t['lg']]; de=lgA[t['lg']]-mean([b for a,b in l])
    elif byt.get(i):
        s=max(byt[i],key=lambda s:s['GP']); t['rw'],t['rl']=s['W'],s['L']; m=sum(x['PLUS_MINUS'] for x in byt[i])/5/max(1,s['GP']); of=de=m/2
    else: of=de=0; t['rw']=t['rl']=0
    c=ts[i]; poss=(c['a2']+c['a3']+.44*c['fa']-c['orb']+c['tov'])/max(1,c['mn'])*(200 if t['lg']!='G' else 240)
    t['_s']=(of,de,poss,c['a3']/max(1,c['a2']+c['a3']),c['yng']/max(1,c['mn']))
def zrank(lg,j,x):
    xs=sorted(t['_s'][j] for t in TEAMS.values() if t['lg']==lg); return bisect.bisect_left(xs,x)/(len(xs)-1)
out=[]
clip=lambda x,a,b:int(round(max(a,min(b,x))))
for k,c in COACH.items():
    r=h01(k); t=TEAMS.get(c['team'] or '')
    base={'E':79,'U':71,'B':69,'G':67}[c['lg']]-(0 if c['role']=='H' else 1 if c['role']=='F' else 11)
    if t:
        of,de,ps,r3,yg=t['_s']; q=[zrank(t['lg'],j,t['_s'][j]) for j in range(5)]
        m=REP.get(k,base+clip((of+de)*.45,-6,7)); o=m+clip(of*.8,-6,6); d=m+clip(de*.8,-6,6); dv=m-6+q[4]*16
        style='Pace & Space' if q[2]>.6 and q[3]>.55 else 'Run & Gun' if q[2]>.72 else 'Three-Point Hunters' if q[3]>.72 else 'Defensive Grind' if q[1]>.6 and q[2]<.5 else 'Inside-Out' if q[3]<.33 else 'Half-Court Control' if q[2]<.33 else 'Balanced'
    else:
        m=REP.get(k,base+(r-.5)*10); o=m+(h01(k+'o')-.5)*9; d=m+(h01(k+'d')-.5)*9; dv=m+(h01(k+'v')-.5)*18
        style=['Pace & Space','Run & Gun','Three-Point Hunters','Defensive Grind','Inside-Out','Half-Court Control','Balanced'][int(h01(k+'y')*6.99)]
    out.append([c['name'],int(c['born'] or 1980),c['ctry'],c['team'] or '',clip(m,40,98),clip(o,40,99),clip(d,40,99),clip(dv,40,99),clip(m+(r-.5)*10,40,99),style,c['role']])
heads=Counter(c[3] for c in out if c[3]); assert all(heads[i]==1 for i in TEAMS),[i for i in TEAMS if heads[i]!=1]
# keep every head coach, every recently active head coach, and a slice of assistants
AK=list('ins mid thr ft hnd pas orb drb stl blk per int spd str sta iq'.split())
PL=[]
for p in sorted(ALL,key=lambda p:(p['team'] or 'zz',-p['ovr'])):
    cur=[r for r in REC[p['key']] if r['yr']==2026]; yr=26
    if not cur: cur=[r for r in REC[p['key']] if r['yr']==2025]; yr=25
    rs=0
    if cur:
        top=Counter()
        for r in cur: top[r['lg']]+=r['mn']
        lg=top.most_common(1)[0][0]; cur=[r for r in cur if r['lg']==lg]; g=sum(r['gp'] for r in cur); S=lambda c:sum(r[c] for r in cur); f=lambda x:round(x,1)
        rs=[yr,lg,int(g),f(S('mn')/g),f(S('pts')/g),f((S('orb')+S('drb'))/g),f(S('ast')/g),f(S('stl')/g),f(S('blk')/g),f(S('tov')/g),f(100*S('m2')/max(1,S('a2'))),f(100*S('m3')/max(1,S('a3'))),f(100*S('fm')/max(1,S('fa'))),int(S('a3'))]
    PL.append([p['key'],p['f'],p['l'],p['born'],p['ht'],p['ctry'],p['pos'],p['team'] or '',str(p['num'] or ''),p['ovr'],p['pot'],[p['a'][k] for k in AK],p['u'],p['t3'],p['tf'],p['arch'],p['b'],rs,p.get('hte',0)])
d0=datetime.date(2026,9,28)
dn=lambda s:(datetime.date.fromisoformat(s[:10])-d0).days
SCH=[[ 'E',dn(g['date']),g['round'],'E-'+g['local']['club']['code'],'E-'+g['road']['club']['code']] for g in egames]+[['U',dn(g['date']),g['round'],'U-'+g['local']['club']['code'],'U-'+g['road']['club']['code']] for g in ugames]+[['B',dn(g['gameDateTime']),0,'B-'+g['teamA']['code'],'B-'+g['teamB']['code']] for g in bg]
SCH.sort(key=lambda g:g[1])
for t in TEAMS.values(): t.pop('_s')
json.dump(dict(ak=AK,teams=list(TEAMS.values()),players=PL,coaches=out,sched=SCH),open(os.path.join(HERE,'data.json'),'w'),separators=(',',':'),ensure_ascii=False)
print('players',len(PL),'unattached',sum(not p[7] for p in PL),'coaches',len(out),'sched',Counter(g[0] for g in SCH),os.path.getsize(os.path.join(HERE,'data.json')))
if '-v' in sys.argv:
    for lg in 'EUBG ':
        z=[p for p in PL if (p[7][:1] or ' ')==lg]; z.sort(key=lambda p:-p[9]); print('\n',lg,'n',len(z),'mean',round(mean([p[9] for p in z]),1))
        for p in z[:14]: print(' ',p[9],p[10],p[1],p[2],p[6],p[7],p[15],p[16],dict(zip(AK,p[11])),p[17][3:7] if p[17] else '')
    print(sorted([(round(mean(sorted([p[9] for p in PL if p[7]==t])[-10:]),1),t,sum(p[7]==t for p in PL)) for t in TEAMS],reverse=True))
    print(sorted([(c[4],c[0],c[3],c[9]) for c in out],reverse=True)[:40]); print(Counter(p[15] for p in PL)); print(Counter(p[6] for p in PL))
