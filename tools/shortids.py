"the right page for each short film (picked by title, length, kind and maker) and what Stremio knows about it -> films/shorts.json"
import sys,json,time; sys.path.insert(0,'tools'); from scores import get
from concurrent.futures import ThreadPoolExecutor
R=json.load(open('films/shorts-found.json')); P={'Danse Macabre':'danse-macabre-2026-1','Apart':'apart-2026-1','Agnès':'agnes-2026-1'}
R['The End']=[dict(lbs='the-end-2026-4',y='2026',min=16,dir='Niki Lindroth von Bahr',lb=None)]
import re,html
o={}
for f,h in R.items():
    x=next((a for a in h if a['lbs']==P[f]),None) if f in P else h[0]; o[f]={k:x.get(k) for k in('lbs','y','min','dir','lb','imdb')}
c,e,b=get('https://letterboxd.com/film/the-end-2026-4/'); m=re.search(r'"ratingValue":([\d.]+)',b); i=re.search(r'imdb\.com/title/(tt\d+)',b); o['The End'].update(lb=m and float(m[1]),imdb=i and i[1])
def meta(f):
    t=o[f]['imdb']
    if not t: return f,{}
    try: return f,json.loads(get(f'https://v3-cinemeta.strem.io/meta/movie/{t}.json')[2]).get('meta') or {}
    except Exception: return f,{}
with ThreadPoolExecutor(5) as x:
    for f,m in x.map(meta,o): o[f]['st']=bool(m.get('name')); o[f]['im']=m.get('imdbRating') or None; print(f,'|',m.get('name'),o[f])
for a in o.values(): a['lb']=a['lb'] and round(a['lb'],1)
json.dump(o,open('films/shorts.json','w'),ensure_ascii=False,indent=0)
