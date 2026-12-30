import json,subprocess,os,re
from concurrent.futures import ThreadPoolExecutor
R='r2'
ids=[i for _,x in json.load(open(R+'/board_ids.json')) for i in x]
def f(i):
    r=subprocess.run(['curl','-sS','--compressed','-m','40',f'https://site.web.api.espn.com/apis/common/v3/sports/basketball/mens-college-basketball/athletes/{i}'],capture_output=True,text=True).stdout
    try: a=json.loads(r)['athlete']
    except Exception: return i,{}
    h=re.findall(r'\d+',a.get('displayHeight') or '');w=re.findall(r'\d+',a.get('displayWeight') or '');d=a.get('displayDOB') or ''
    m=re.match(r'(\d+)/(\d+)/(\d{4})',d)
    return i,dict(ht=round((int(h[0])*12+int(h[1] if len(h)>1 else 0))*2.54) if h else 0,wt=round(int(w[0])*.4536) if w else 0,born=f'{m[3]}-{int(m[1]):02d}-{int(m[2]):02d}' if m else '',cls=a.get('displayExperience',''),ctry=(a.get('displayBirthPlace') or 'USA').split(', ')[-1] if (a.get('displayBirthPlace') or '') and len((a.get('displayBirthPlace') or '').split(', ')[-1])>2 else 'USA')
with ThreadPoolExecutor(4) as e: o=dict(e.map(f,ids))
json.dump(o,open(R+'/bio.json','w'));print(len(o),list(o.items())[:4])
