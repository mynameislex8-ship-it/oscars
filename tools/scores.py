"""ratings and the exact address of each film on Letterboxd and Metacritic -> films/scores.json
A page counts only when it carries the film's own IMDb number (Letterboxd) or its exact name and year (Metacritic)."""
import json,re,subprocess,sys,time,html,unicodedata
from concurrent.futures import ThreadPoolExecutor
ID=json.load(open('films/ids.json')); M=json.load(open('films/meta.json')); W=json.load(open('films/wt.json'))
try: S=json.load(open('films/scores.json'))
except Exception: S={}
def get(u):
    r=subprocess.run(['curl','-sL','--compressed','-m','25','-w','\n%{http_code} %{url_effective}',u],capture_output=True).stdout.decode('utf8','ignore'); b,_,t=r.rpartition('\n'); c,_,e=t.partition(' '); return c,e,b
sl=lambda t:re.sub(r'[^a-z0-9]+','-',unicodedata.normalize('NFKD',t.lower().replace('’','').replace("'",'').replace('.','').replace('!','')).encode('ascii','ignore').decode().replace('&','and')).strip('-')
n_=lambda t:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',html.unescape(t).lower()).encode('ascii','ignore').decode())
def one(f):
    o=dict(S.get(f,{})); s=sl(f); alt=sl(f.split(': ')[0]); log=[]
    for q in dict.fromkeys(([o['lbs']] if o.get('lbs') else [])+[s+'-2026',s,s+'-2025',s+'-1',s+'-2026-1',s+'-2',alt+'-2026',alt]):
        c,e,b=get(f'https://letterboxd.com/film/{q}/'); log.append((q,c))
        if c=='200' and ID[f] in b:
            m=re.search(r'"ratingValue":([\d.]+)',b) or re.search(r'content="([\d.]+) out of 5"',b); o['lbs']=q; o['lb']=round(float(m[1]),1) if m else None; break
        if c not in('200','404'): time.sleep(2)
        time.sleep(.4)
    w=re.findall(r'metacritic\.com/movie/([a-z0-9-]+)',W.get(f,[0,''])[1])
    for q in dict.fromkeys(([o['mcs']] if o.get('mcs') else [])+w[:1]+[s,s+'-2026',s+'-2025']):
        c,e,b=get(f'https://www.metacritic.com/movie/{q}/'); log.append(('mc '+q,c)); t=re.search(r'<title[^>]*>([^<]*?) Reviews - Metacritic',b); y=re.search(r'"datePublished":"(\d{4})',b)
        if c=='200' and t and n_(t[1]) in(n_(f),n_(f.split(': ')[0])) and (not y or y[1] in('2025','2026','2027')):
            m=re.search(r'"aggregateRating":\{[^}]*?"ratingValue":(\d+)',b); o['mcs']=q; o['mc']=int(m[1]) if m else None; break
        time.sleep(.3)
    try: o['im']=json.loads(get(f'https://v3-cinemeta.strem.io/meta/movie/{ID[f]}.json')[2])['meta'].get('imdbRating') or o.get('im')
    except Exception: pass
    return f,o,log
if __name__=='__main__':
    L=[f for f in ID if f in(sys.argv[1:] or ID)]; t=time.time()
    with ThreadPoolExecutor(5) as x:
        for f,o,log in x.map(one,L):
            S[f]=o
            if not o.get('lbs') or not o.get('mcs'): print(f,{k:o.get(k) for k in('lb','mc')},log)
    json.dump(S,open('films/scores.json','w'),ensure_ascii=False,indent=0); print(len(L),'letterboxd pages',sum(bool(o.get('lbs')) for o in S.values()),'ratings',sum(bool(o.get('lb')) for o in S.values()),'metacritic pages',sum(bool(o.get('mcs')) for o in S.values()),'scores',sum(o.get('mc') is not None for o in S.values()),round(time.time()-t),'s')
