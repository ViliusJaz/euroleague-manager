"""Starting free agents, checked one by one on 30 Dec 2026 (Wikipedia infoboxes, club and league news).
Runs after fix_ratings.py. Players who retired, play at a US college or at a club outside the game are taken out,
the same person listed twice is merged, players whose club is in the game go there. Everyone else stays a free agent."""
import json,os,sys,collections,unicodedata as U
F=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data.json'); d=json.load(open(F)); T={t['id'] for t in d['teams']}
RET={'E002100':'Nando De Colo','E000925':'Jan Vesely'}
COL={'E012593':'Quinn Ellis, St. John\'s','E012687':'Saliou Niang, LSU','E010318':'Brice Dessert, LSU','E008103':'Zsombor Maronka, St. John\'s','E012115':'Diego Garavaglia, Rutgers','E009359':'Gustav Knudsen, San Francisco','E012602':'Alec Anigbata, Utah','E013310':'Jared Grey, High Point'}
OUT={'E013386':'David McCormack','E007993':'Amath M\'Baye','E013378':'Xavier Rathan-Mayes','E008232':'Aleksej Pokusevski','E013927':'Mitchell Creek, Al-Ula','E011150':'Rasheed Sulaimon, Cayirova','E013910':'Nate Watson, Cayirova','E013957':'Bryn Forbes, Ramnicu Valcea','E012030':'Harrison Cleary, Rapid Bucharest','E013968':'Ledlum twice'}
FREE={'W4bb749641','W7bfb8748c','W6d4adf601','Wc4e6913dc'}      # left their Russian club or listed as free agents
CLUB={'E005353':('U-PAO',330,2028),'E013889':('D-KIRYATAT',180,2027),'G1630547':('G-MXC',39,2027),'Wac62410cd':('W-BSN-SGE',58,2027)}
isfa=lambda p:p[8]=='' and not p[19].get('sc') and not p[19].get('bd')
gone={**RET,**COL,**OUT}
for p in d['players']:
    if isfa(p) and p[0][0]=='W' and p[0] not in FREE and p[0] not in CLUB: gone[p[0]]=p[1]+' '+p[2]      # on a Russian roster this season
nn=lambda s:''.join(c for c in U.normalize('NFD',s) if c.isalpha()).lower()
by=collections.defaultdict(list)
for p in d['players']: by[nn(p[2])+p[3]].append(p)
for k,L in by.items():
    f=[p for p in L if isfa(p) and p[0] not in gone]; c=[p for p in L if p[8]]
    if f and c:
        print('same person:',f[0][1],f[0][2],'=',c[0][1],c[0][2],c[0][8]); gone[f[0][0]]='twice'
        if f[0][10]>c[0][10]: c[0][18]=c[0][18] or f[0][18]
    elif len(c)>1 and len({nn((p[1].split() or ['?'+p[0]])[0]) for p in c})==1 or {p[1] for p in c}&{'Charles Edward'}:   # one man on two rosters: a short tournament or a farm team against his own club
        c.sort(key=lambda p:(p[8].startswith('W-BAL'),p[8].startswith('W-'))); print('two clubs, keeps',c[0][1],c[0][2],c[0][8],'not',c[1][8]); gone[c[1][0]]='twice'
    elif len(c)>1: 0 and print('check',[(p[1],p[2],p[3],p[8]) for p in c])
for p in d['players']:
    if p[0] in CLUB and isfa(p):
        t,s,u=CLUB[p[0]]; assert t in T; p[8],p[16],p[17]=t,s,u; print('club:',p[1],p[2],t)
for p in d['players']:
    if p[0]=='E001057': gone[p[0]]='Dani Perez = Daniel Perez, Palencia'
n=len(d['players']); d['players']=[p for p in d['players'] if p[0] not in gone]; d['gone']=sorted(gone)
print('taken out',n-len(d['players']),'left free',[(p[1]+' '+p[2],p[10]) for p in d['players'] if isfa(p)])
for k in ('inj',):
    if isinstance(d.get(k),dict): d[k]={i:v for i,v in d[k].items() if i not in gone}
json.dump(d,open(F,'w'),ensure_ascii=False,separators=(',',':'))
