"""Last step (once): one overall scale for every league, and ten leagues taken out of the game.
Scale: players with 120+ minutes in both leagues score about 25% less in the NBA than in the EuroLeague, stars lose the most.
So everything above 66 outside the NBA is pulled in: 82 becomes 76, 75 becomes 72, 70 becomes 68. Skills move half as much."""
import json,os,sys
F=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','data.json'); d=json.load(open(F))
if d.get('scale'): sys.exit('already on one scale')
OUT={'TWN','PBA','NZB','IBL','BAL','LUB','BSN','MEX','DE2','GSL'}
X={t['id'] for t in d['teams'] if t['d'] in OUT}; n=len(d['players']); m=len(d['coaches'])
assert all(i.split('-')[0]=='W' and i.split('-')[1] in OUT for i in X),[i for i in X if i.split('-')[1] not in OUT][:5]
d['teams']=[t for t in d['teams'] if t['id'] not in X]; d['players']=[p for p in d['players'] if p[8] not in X]
def keep(x):
    s=json.dumps(x); return not any('"'+i+'"' in s for i in X)
for k in('coaches','sched','riv'): d[k]=[x for x in d[k] if keep(x)]
N={t['id'] for t in d['teams'] if t['lg']=='N'}; K=.62; f=lambda v:v if v<=66 else 66+(v-66)*K; PH={'ft','spd','vrt','str'}
for p in d['players']:
    if p[8] in N or p[19].get('sc') or p[19].get('bd'): continue
    v=round(f(p[10])); dv=v-p[10]; pot=max(v,round(f(p[11]))); p[10]=v; p[11]=pot
    if dv: p[12]=[a if k in PH else max(22,round(a+dv*.5)) for k,a in zip(d['ak'],p[12])]
d['scale']=1; json.dump(d,open(F,'w'),ensure_ascii=False,separators=(',',':'))
print('clubs out',len(X),'players out',n-len(d['players']),'coaches out',m-len(d['coaches']),'left',len(d['teams']),len(d['players']))
