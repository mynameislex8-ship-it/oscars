"""Pictures from a movie, to look at before drawing its world: python3 tools/stills.py 'Name' ... → stills/{slug}.jpg. Frames of its trailer. Only to look at, never used in the picture."""
import sys,re,json,io,urllib.request
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
T=json.load(open('stills/trailers.json')); ID=json.load(open('films/ids.json'))
def get(u):
    try: i=Image.open(io.BytesIO(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'Mozilla/5.0'}),timeout=15).read())).convert('RGB'); return i if i.width>130 else None
    except Exception: return None
def one(f):
    v=T.get(f); U=[f'https://i.ytimg.com/vi/{v}/{k}.jpg' for k in('maxresdefault','maxres1','maxres2','maxres3')] if v else []
    I=[i for i in map(get,U) if i] or [i for i in map(get,[f'https://i.ytimg.com/vi/{v}/{k}.jpg' for k in('hqdefault','hq1','hq2','hq3')]) if i] if v else []
    b=get(f'https://images.metahub.space/background/medium/{ID[f]}/img') if f in ID else None; I+=[b] if b else []; s=Image.new('RGB',(5*330,190),'#222')
    for k,i in enumerate(I[:5]): i.thumbnail((326,186)); s.paste(i,(k*330,0))
    n=re.sub(r'[^a-z0-9]+','-',f.lower()).strip('-'); s.save(f'stills/{n}.jpg',quality=88); return f,len(I)
with ThreadPoolExecutor(6) as x: print(list(x.map(one,sys.argv[1:] or list(T))))
