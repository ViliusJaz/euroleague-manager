"""v2.2: merges players who were in two sources under two spellings, and unifies country codes. Run once, after add_nat.py"""
import json
D=json.load(open('data.json'));P=D['players'];by={p[0]:p for p in P}
DUP={'D460aleksandrvezenkov':'E003469','D60aleksanderbalcerowski':'E007553','E012622':'WKORFEZmattmitchell','E009948':'B224316','E008062':'B205893','E013922':'B342050','E013902':'B236807','E007437':'D3485kostasgontikas','E013932':'WGRAVELINljthorpe','G1630612':'WGRAVELINrjnembhard','E010444':'JP51000642'}
for d,k in DUP.items():
  if d not in by:continue
  a,b=by[d],by[k];have={(r[0],r[1]) for r in b[18]};b[18]+=[r for r in a[18] if (r[0],r[1]) not in have];b[18].sort(key=lambda r:-r[0])
CC={'UK ':'GBR','UNI':'GBR','ENG':'GBR','SVN':'SLO','SER':'SRB','MAL':'MLI','NIG':'NGR','NGA':'NGR','DRC':'COD','DEM':'COD','NET':'NED','SPA':'ESP','LIT':'LTU','IRE':'IRL','LVA':'LAT','COS':'CRC','NEW':'NZL','PUE':'PUR','MON':'MGL','IVO':'CIV'}
ID={'G1631253':'KOR','G1641871':'SSD'}
# play as locals although their listed country differs (general knowledge: citizenship or years in the youth system)
HG={'E007200':'TUR','E006661':'TUR','E005791':'ESP','E005713':'ESP','E007265':'ESP','E007553':'ESP'}
for p in P:
  p[6]=ID.get(p[0],CC.get(p[6],p[6]))
  if p[0] in HG:p[19]['hg']=HG[p[0]]
D['players']=[p for p in P if p[0] not in DUP]
json.dump(D,open('data.json','w'),ensure_ascii=False,separators=(',',':'));print(len(P),len(D['players']))
