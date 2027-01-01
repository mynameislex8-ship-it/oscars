"reads the public Letterboxd feed of one person and keeps only the movies that are in Sealed: python3 read.py OUT.json"
import sys,json,re,html,os,urllib.request,urllib.error,xml.etree.ElementTree as ET
H=os.path.dirname(os.path.abspath(__file__)); OUT=sys.argv[1]; UA={'User-Agent':'sealed-feed-reader/1.0 (reads one RSS feed once an hour)'}
def get(u): r=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=40); return r.geturl(),r.read()
src=sys.argv[2] if len(sys.argv)>2 else ''
if src: data=open(src,'rb').read()
else:
    p=open(H+'/profile.txt').read().strip()
    if 'boxd.it/' in p:  # only where the short link leads to; the profile page itself is never opened
        class Stay(urllib.request.HTTPRedirectHandler):
            def redirect_request(self,*a): return None
        try: urllib.request.build_opener(Stay).open(urllib.request.Request(p,headers=UA),timeout=40); p=''
        except urllib.error.HTTPError as e: p=e.headers.get('Location') or ''
    m=re.match(r'https://letterboxd\.com/([A-Za-z0-9_]{1,30})/?',p)
    if not m: sys.exit('the link does not lead to a Letterboxd profile')
    data=get(f'https://letterboxd.com/{m[1]}/rss/')[1]
if b'<!DOCTYPE' in data[:2000] or b'<!ENTITY' in data: sys.exit('not a feed')
L='{https://letterboxd.com}'; F=json.load(open(H+'/films.json')); S,N=set(F['slugs']),set(F['names']); new={}; items=0
for i in ET.fromstring(data).iter('item'):
    n=i.findtext(L+'filmTitle'); m=re.search(r'/film/([a-z0-9-]+)/',i.findtext('link') or '')
    if not n or not m: continue
    items+=1; k,y=m[1],i.findtext(L+'filmYear') or ''
    if k not in S and f'{n.lower()}|{y}' not in N: continue
    d=i.findtext('description') or ''; d=re.sub(r'<p>\s*<img[^>]*>\s*</p>|<p>\s*(<em>)?\s*This review may contain spoilers\.?\s*(</em>)?\s*</p>','',d); d=re.sub(r'<br\s*/?>|</p>','\n',d); d=html.unescape(re.sub(r'<[^>]+>','',d)); d=re.sub(r'\n\s*\n+','\n',d).strip()
    if re.fullmatch(r'Watched on \w+ \w+ \d+, \d{4}\.?',d): d=''
    e={'n':n,'y':y,'d':i.findtext(L+'watchedDate') or '','r':float(i.findtext(L+'memberRating') or 0),'l':(i.findtext(L+'memberLike') or '')=='Yes','t':d[:2000]}
    o=new.get(k)  # the newest entry of a movie counts; what it lacks comes from an older one
    if not o: new[k]=e
    else:
        o['r']=o['r'] or e['r']; o['l']=o['l'] or e['l']; o['t']=o['t'] or e['t']
old={}
try: old=json.load(open(OUT))['films']
except Exception: pass
for k,o in old.items():  # the feed only holds the latest entries: what came over before stays
    if k not in new: new[k]=o
json.dump({'films':dict(sorted(new.items()))},open(OUT,'w'),ensure_ascii=False,indent=1); print(items,'entries in the feed,',len(new),'of them in Sealed')
