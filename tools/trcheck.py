"checks every chosen trailer with YouTube's public oEmbed address: it exists, its title and channel. python3 tools/trcheck.py [film ...]"
import json,re,sys,urllib.request,urllib.error; from concurrent.futures import ThreadPoolExecutor
R=json.load(open('tools/trailers.json')); O={}
def one(k):
    f,v=k
    try: d=json.loads(urllib.request.urlopen('https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v='+v['id'],timeout=20).read()); return f,'ok',d['title'],d['author_name']
    except urllib.error.HTTPError as e: return f,str(e.code),'',''
    except Exception as e: return f,str(e)[:60],'',''
with ThreadPoolExecutor(4) as p: X=list(p.map(one,[(f,R[f]) for f in (sys.argv[1:] or R)]))
n=lambda s:re.sub(r'[^a-z0-9]','',s.lower().replace('’',''))
for f,s,t,c in X:
    if s!='ok' or n(f) not in n(t): print('LOOK',f,'|',s,'|',t[:90],'|',c)
print(len(X),'checked,',sum(x[1]=='ok' for x in X),'exist')
