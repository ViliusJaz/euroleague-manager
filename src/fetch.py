"""Downloads rosters, stats and schedules into an empty folder. usage: python3 fetch.py <raw_dir>"""
import json,re,subprocess,os,sys,time
from concurrent.futures import ThreadPoolExecutor
R=os.path.join(sys.argv[1],"")
os.makedirs(R,exist_ok=True)
def get(u,h={}):
    a=['curl','-sSL','--fail','--retry','3','--compressed','-m','90','-A','Mozilla/5.0']
    for k,v in h.items(): a+=['-H',f'{k}: {v}']
    return subprocess.run(a+[u],capture_output=True,check=True).stdout
def save(n,u,h={}):
    if os.path.exists(R+n): return json.load(open(R+n))
    try: d=json.loads(get(u,h))
    except Exception as e: print('FAIL',n,str(e)[-120:]); return None
    json.dump(d,open(R+n,'w')); return d
B='https://api-live.euroleague.net/'
for c in 'EU':
    cl=save(f'{c}_clubs.json',f'{B}v2/competitions/{c}/seasons/{c}2026/clubs')
    codes=[x['code'] for x in cl['data']]; print(c,len(codes),codes)
    with ThreadPoolExecutor(4) as ex: list(ex.map(lambda k:save(f'{c}_people_{k}.json',f'{B}v2/competitions/{c}/seasons/{c}2026/clubs/{k}/people'),codes))
    for y in (2026,2025):
        d=save(f'{c}_stats_{y}.json',f'{B}v3/competitions/{c}/statistics/players/traditional?SeasonMode=Single&SeasonCode={c}{y}&limit=1000&statisticMode=Accumulated')
        print(c,y,d and (d['total'],len(d['players'])))
    g=save(f'{c}_games.json',f'{B}v2/competitions/{c}/seasons/{c}2026/games?limit=1000'); print('games',g and len(g['data']))
H={'Referer':'https://stats.gleague.nba.com/','Origin':'https://stats.gleague.nba.com'}
S='https://stats.gleague.nba.com/stats/'
for s in ('2026-27','2025-26'):
    for t in ('Regular+Season','Showcase'):
        d=save(f'G_{s}_{t[:4]}.json',f"{S}leaguedashplayerstats?College=&Conference=&Country=&DateFrom=&DateTo=&Division=&DraftPick=&DraftYear=&GameScope=&GameSegment=&Height=&LastNGames=0&LeagueID=20&Location=&MeasureType=Base&Month=0&OpponentTeamID=0&Outcome=&PORound=0&PaceAdjust=N&PerMode=Totals&Period=0&PlayerExperience=&PlayerPosition=&PlusMinus=N&Rank=N&Season={s}&SeasonSegment=&SeasonType={t}&ShotClockRange=&StarterBench=&TeamID=0&TwoWay=0&VsConference=&VsDivision=&Weight=",H)
        print(s,t,d and len(d['resultSets'][0]['rowSet']))
idx=save('G_index.json',S+'playerindex?LeagueID=20&Season=2026-27&Historical=0&Active=&AllStar=&College=&Country=&DraftPick=&DraftRound=&DraftYear=&Height=&TeamID=0&Weight=',H)
r=idx['resultSets'][0]; tid=r['headers'].index('TEAM_ID'); T=sorted({x[tid] for x in r['rowSet'] if x[tid]}); print('G teams',len(T))
for t in T:
    save(f'G_roster_{t}.json',f'{S}commonteamroster?LeagueID=20&Season=2026-27&TeamID={t}',H); time.sleep(.3)
W='https://www.championsleague.basketball/en/'
def page(n,u):
    p=R+n
    if not os.path.exists(p):
        s=get(u).decode(); ch=re.findall(r'self\.__next_f\.push\(\[1,("(?:[^"\\]|\\.)*")\]\)',s)
        open(p,'w').write(''.join(json.loads(c) for c in ch))
    return open(p).read()
t=page('B_teams.txt',W+'teams'); sl=sorted(set(re.findall(r'/en/teams/([a-z0-9-]+)',get(W+'teams').decode()))); print('BCL',len(sl))
for k in sl: page(f'B_team_{k}.txt',W+'teams/'+k); time.sleep(.3)
for k in ('standings','games'): print(k,len(page(f'B_{k}.txt',W+k)))
for c in 'EU':
    cl=save(f'{c}25_clubs.json',f'{B}v2/competitions/{c}/seasons/{c}2025/clubs'); codes=[x['code'] for x in cl['data']]
    with ThreadPoolExecutor(4) as ex: list(ex.map(lambda k:save(f'{c}25_people_{k}.json',f'{B}v2/competitions/{c}/seasons/{c}2025/clubs/{k}/people'),codes))
