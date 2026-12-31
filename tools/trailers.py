"finds trailers on YouTube: candidates for every film -> films/yt/cand.json (title, channel, length, views). Then the choice is made by eye in tools/trailers.json"
import json,re,urllib.request,urllib.parse,sys,os; from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0,'tools'); import facts as X
M=json.load(open('films/meta.json')); D=json.load(open('home/data.json')); SHO=json.load(open('films/shorts.json'))
SHORT={i['f']:c['c'] for c in D if c['c'].endswith('Short') for k in 'pro' for i in c[k]}
def get(u):
    r=urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/130 Safari/537.36','Accept-Language':'en-US,en','Cookie':'CONSENT=YES+1; SOCS=CAI'}); return urllib.request.urlopen(r,timeout=25).read().decode('utf8','replace')
def vids(h):
    m=re.search(r'ytInitialData = (\{.*?\});</script>',h,re.S); out=[]
    def walk(o):
        if isinstance(o,dict):
            v=o.get('videoRenderer')
            if v and 'videoId' in v:
                t=lambda x:(x or {}).get('simpleText') or ''.join(r.get('text','') for r in (x or {}).get('runs',[])); out.append([v['videoId'],t(v.get('title')),t(v.get('ownerText')),t(v.get('lengthText')),t(v.get('viewCountText')),t(v.get('publishedTimeText'))])
            for x in o.values(): walk(x)
        elif isinstance(o,list): [walk(x) for x in o]
    if m: walk(json.loads(m[1]))
    return out
def one(f):
    m=M.get(f) or {}; d=(m.get('director') or [(SHO.get(f) or {}).get('dir','')])[0]; q=f'{f} {d} '+('short film trailer' if f in SHORT else 'official trailer 2026')
    try: return f,vids(get('https://www.youtube.com/results?hl=en&gl=US&search_query='+urllib.parse.quote(q)))[:8]
    except Exception as e: return f,str(e)
if __name__=='__main__':
    F=sys.argv[1:] or list(X.F); 
    with ThreadPoolExecutor(6) as p: R=dict(p.map(one,F))
    o=json.load(open('films/yt/cand.json')) if os.path.exists('films/yt/cand.json') else {}; o.update(R); json.dump(o,open('films/yt/cand.json','w'),ensure_ascii=False,indent=0)
    print(len(R),'ok',sum(isinstance(v,list) and len(v)>0 for v in R.values()),[f for f,v in R.items() if not isinstance(v,list) or not v][:5],[v for v in R.values() if not isinstance(v,list)][:2])
