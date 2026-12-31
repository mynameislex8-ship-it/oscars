"short films: the Letterboxd page with exactly this title, from 2025-2026 and under 41 minutes -> films/shorts.json"
import sys,json,re,html,time; sys.path.insert(0,'tools'); from scores import get,sl,n_
from concurrent.futures import ThreadPoolExecutor
D=json.load(open('home/predictions.json')); F={i['f']:c['c'] for c in D if c['c'].endswith('Short') for k in 'pro' for i in c[k]}
def one(f):
    hits=[]; seen=set()
    for q in dict.fromkeys([sl(f)+'-2026',sl(f),sl(f)+'-2025',sl(f)+'-2026-1',sl(f)+'-2025-1',sl(f)+'-1',sl(f)+'-2',sl(f.split(': ')[0])]):
        c,e,b=get(f'https://letterboxd.com/film/{q}/'); time.sleep(.3)
        if c!='200' or e in seen: continue
        seen.add(e); t=re.search(r'<meta property="og:title" content="([^"]*?) \((\d{4})\)"',b); m=re.search(r'(\d+)(?:&nbsp;|\s)mins?',b)
        if not t or n_(t[1])!=n_(f) or t[2] not in('2024','2025','2026') or (m and int(m[1])>41): continue
        d=re.search(r'<meta name="twitter:data1" content="([^"]*)"',b); r=re.search(r'"ratingValue":([\d.]+)',b); im=re.search(r'"image":"([^"]+)"',b); ds=re.search(r'<meta property="og:description" content="([^"]*)"',b); i=re.search(r'imdb\.com/title/(tt\d+)',b); g=re.findall(r'/films/genre/([a-z-]+)/',b); co=re.findall(r'/films/country/[a-z-]+/"[^>]*>([^<]+)',b)
        hits.append(dict(lbs=q,y=t[2],min=m and int(m[1]),dir=d and html.unescape(d[1]),lb=r and float(r[1]),img=im and im[1],text=ds and html.unescape(ds[1]),imdb=i and i[1],genre=list(dict.fromkeys(g)),country=[html.unescape(x) for x in co]))
    return f,hits
with ThreadPoolExecutor(5) as x: R=dict(x.map(one,F))
json.dump(R,open('films/shorts-found.json','w'),ensure_ascii=False,indent=1)
for f,h in R.items(): print(F[f][:4],f,'|',[(a['lbs'],a['y'],a['min'],a['dir'],a['lb'],bool(a['img']),a['genre'][:2],a['imdb']) for a in h])
