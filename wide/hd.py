"""Sharp pictures for iPad and PC -> wide/src/hd/*.webp and wide/src/hd/list.json {name: [width, height, version]}
python3 wide/hd.py films [slug ...]     posters (slug.webp) and wide stills (slug-s.webp) of the movies, where the original is clearly larger than the packed one
python3 wide/hd.py objects              statue, trophies, film strip, light beams
python3 wide/hd.py one SOURCE NAME [width=1400] [box=x,y,w,h] [kb=280]   any other picture (box in points of the source), for instance a day picture of Home
From Python: import hd; hd.put(image, 'name', width=1400, kb=280)
A page asks list.json first and only then for a file that stands in it: '../wide/hd/NAME.webp?v=VERSION'."""
import os,sys,re,json,io,base64,fcntl,hashlib,subprocess
B='/tmp/claude-0/s/354872677911/scratchpad/'; OUT=B+'wide/src/hd/'; os.chdir(B); sys.path.insert(0,B+'tools'); sys.path.insert(0,B+'wide')
import numpy as np
from PIL import Image
os.makedirs(OUT,exist_ok=True)
def note(name,entry):
    "several teams may write at once"
    with open(OUT+'.lock','w') as k:
        fcntl.flock(k,fcntl.LOCK_EX); f=OUT+'list.json'; L=json.load(open(f)) if os.path.exists(f) else {}
        if entry is None: L.pop(name,None)
        else: L[name]=entry
        open(f+'.new','w').write(json.dumps(dict(sorted(L.items())),separators=(',',':'))); os.replace(f+'.new',f)
def put(im,name,width=1400,kb=280,q=80,low=62,aq=100):
    "never larger than the original; quality goes down a little when a grainy picture would get too heavy, then the size"
    w=min(width,im.width)
    while 1:
        i=im if w==im.width else im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
        for z in range(q,low-1,-6):
            o=io.BytesIO(); i.save(o,'WEBP',quality=z,method=5,**({'alpha_quality':aq} if i.mode=='RGBA' else {})); d=o.getvalue()
            if len(d)<=kb*1000: break
        if len(d)<=kb*1020 or w<=width*.68: break
        w=round(w*.9)
    open(OUT+name+'.webp','wb').write(d); note(name,[*i.size,hashlib.sha256(d).hexdigest()[:8]]); return i.size,len(d)//1000,z
def packed(slug,k):
    v=json.load(open(f'site/films/{slug}.json')).get(k) or ''; return Image.open(io.BytesIO(base64.b64decode(v.split('base64,')[1]))).convert('RGB') if v else None
def far(a,b):
    "how different two pictures are at the small size (mean of 255), after both are made small: 0 to 3 is the same picture"
    s=(215,round(215*a.height/a.width)); return float(np.abs(np.asarray(a.resize(s,Image.BOX),float)-np.asarray(b.resize(s,Image.BOX),float)).mean())
def art():
    "art() of tools/films.py itself, only with a larger target, so that crop and retouching stay the same"
    import films as F; s=open('tools/films.py').read(); i=s.index('def art(f):'); s=s[i:s.index('\ndef smooth(',i)]
    for a,b in (('p=p.resize((860,round(860*p.height/p.width)),Image.LANCZOS)','SRC=p.width; p=p.resize((min(1400,SRC),round(min(1400,SRC)*p.height/p.width)),Image.LANCZOS)'),('.resize((800,800),Image.LANCZOS)','')): assert s.count(a)==1,a; s=s.replace(a,b)
    s=re.sub(r'\n    lg=None;.*',"\n    return p,b",s,flags=re.S); ns=dict(vars(F)); exec(s,ns); return F,ns['art']
def unused():
    "stills the wide movie page never shows (the same photo already stands on it): read from film.js, so that both always agree"
    s=open('wide/src/film.js').read(); g=lambda n:set(re.search(n+r"='([^']+)'\.split",s)[1].split()); J=json.load(open('wide/_film_bodies.json')) if os.path.exists('wide/_film_bodies.json') else {}
    return {k for k in g('SAME') if k in g('POSTER') or J.get(k) and 'class="own' not in J[k]['body']}-g('WIDE1')
def movie(x):
    f,slug=x; p,b=ART(f); r=[slug]
    if p.width>=860*1.25:
        o=packed(slug,'art'); d=far(p,o)
        r.append(('art',)+put(p,slug)+(round(d,2),) if d<4 and abs(p.height/p.width-o.height/o.width)<.004 else ('art',f'DIFFERENT {d:.1f}, left out'))
    if b is not None and min(b.size)>=1000 and slug not in NO:
        o=packed(slug,'still'); d=far(b,o) if o else 99
        r.append(('still',)+put(b,slug+'-s',1640,300)+(round(d,2),) if d<4 else ('still',f'DIFFERENT {d:.1f}, left out'))
    return r
def films(only):
    global ART,NO; NO=unused(); print('not needed:',*sorted(NO)); F,ART=art();
    for k in NO:
        if os.path.exists(OUT+k+'-s.webp'): os.remove(OUT+k+'-s.webp'); note(k+'-s',None)
    from concurrent.futures import ProcessPoolExecutor; import multiprocessing as mp
    T=[(f,F.SL[f]) for f in F.ALL if f in F.ID and (not only or F.SL[f] in only)]
    with ProcessPoolExecutor(3,mp_context=mp.get_context('fork')) as x:
        for r in x.map(movie,T): print(*r,flush=True)
def objects():
    for k in('os','gg','cc','ba','ac'):
        i=Image.open(f'home/big/{k}.webp').convert('RGBA')
        if k=='os': print('statue',put(i,'statue',370,200,88))
        j=i.convert('RGBa').resize((round(i.width*640/i.height),640),Image.LANCZOS).convert('RGBA'); print('pop-up',k,put(j,'t-'+k,900,120,86))
        print('shelf',k,put(Image.open(f'home/dr-{k}.webp').convert('RGBA'),'d-'+k,900,60,90))
    # the strip: the drawing of tools/behind.js, photographed four times as large
    js="const{film,G}=require(process.cwd()+'/tools/behind.js'),{chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:390,height:540},deviceScaleFactor:4});await p.setContent(`<body style=\"margin:0;background:transparent\"><svg viewBox=\"0 -60 390 540\" width=\"390\" height=\"540\" style=\"display:block\">${G}${film()}</svg>`);await p.screenshot({path:process.argv[1],omitBackground:true});await b.close()})()"
    subprocess.run(['node','-e',js,OUT+'strip.png'],check=True); i=Image.open(OUT+'strip.png').convert('RGBA'); os.remove(OUT+'strip.png'); o=Image.open('home/film-back.webp').convert('RGBA'); g=Image.new('RGBA',i.size,'#2a478f'); g2=Image.new('RGBA',o.size,'#2a478f'); print('strip',put(i,'strip',1560,160,82),'difference',round(far(Image.alpha_composite(g,i).convert('RGB'),Image.alpha_composite(g2,o).convert('RGB')),2))
    # the beams: stage() of tools/films.py at twice the size
    src=open('tools/backs.py').read(); K=2.0513; a,c=src.split("for k in 'od':"); a=a.replace('W,H=780,1120','W,H=1600,2297'); ns={}; exec(a,ns)
    for x,y in (('px,py=rnd.integers(4,W-4),rnd.integers(4,int(H*.75)); d[py-1:py+1,px-1:px+1]+=rnd.random()*2','px,py=int(rnd.integers(4,776)*K),int(rnd.integers(4,840)*K); d[py-2:py+2,px-2:px+2]+=rnd.random()*2'),('GaussianBlur(1.3)','GaussianBlur(1.3*K)')): assert c.count(x)==1,x; c=c.replace(x,y)
    ns['K']=K; exec("for k in 'o':"+c.split('    # C:')[0].replace("save(fade(A,bg),f'A-{k}')",'pass').replace("save(fade(C,bg,.02,.68),f'B-{k}')",'pass'),ns)
    x,y=ns['x'],ns['y']; I=np.clip(np.clip(ns['B'],0,1.6)*.62+ns['pool']*1.1+ns['d']*np.clip(ns['B'],0,1)*1.6,0,.94); out=np.clip((y-.62)/.38,0,1)**1.2; top=np.clip(1-y/.16,0,1); I=I*np.clip(1-np.maximum(out,top*.9),0,1)
    i=Image.fromarray(np.dstack([np.ones(I.shape)*255,np.ones(I.shape)*224,np.ones(I.shape)*164,I*255]).astype(np.uint8),'RGBA'); o=Image.open('home/stage-any.webp').convert('RGBA'); g=Image.new('RGBA',i.size,'#2a478f'); g2=Image.new('RGBA',o.size,'#2a478f'); print('beams',put(i,'beams',1600,170,80,74,aq=55),'difference',round(far(Image.alpha_composite(g,i).convert('RGB'),Image.alpha_composite(g2,o).convert('RGB')),2)); print('glow',put(o:=Image.open('home/oscar-glow.webp').convert('RGBA'),'glow',309,60,86))
if __name__=='__main__':
    a=sys.argv[1:] or ['']
    if a[0]=='films': films(a[1:])
    elif a[0]=='objects': objects()
    elif a[0]=='one':
        o=dict(z.split('=',1) for z in a[3:]); i=Image.open(a[1]); i=i.convert('RGBA' if i.mode in('RGBA','LA','P') else 'RGB')
        if 'box' in o: x,y,w,h=map(int,o['box'].split(',')); i=i.crop((x,y,x+w,y+h))
        print(a[2],*put(i,a[2],int(o.get('width',1400)),int(o.get('kb',280))))
    else: print(__doc__); sys.exit()
    L=json.load(open(OUT+'list.json')); print(len(L),'files,',round(sum(os.path.getsize(OUT+n+'.webp') for n in L)/1e6,1),'MB')
