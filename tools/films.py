"a page like The Odyssey's for every other film: one shared shell (films/film.html) and one small file per film"
import sys,json,re,os,html,base64,io,hashlib,colorsys,math; sys.path.insert(0,'tools'); import numpy as np
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
import news as NW,pal,paint as PT,one,home as H,motif as MO,facts as X,fdata as FD,extra as E
esc,W,ic=one.esc,one.W,one.ic
ID=json.load(open('films/ids.json')); M=json.load(open('films/meta.json')); G=json.load(open('home/genres.json')); G.update({k:'Music documentary' for k in('Gregg Allman: The Music of My Soul','Linda Perry: Let It Die Here')}|{'The Eyes of Ghana':'Documentary','Once upon a Time in the Middle East':'War drama'}|{i['f']:'Documentary' for c in json.load(open('home/data.json')) if c['c']=='Documentary Feature' for k in 'pro' for i in c[k]}); D=X.D; O='out/films'
SHORT={i['f']:c['c'] for c in D if c['c'].endswith('Short') for k in 'pro' for i in c[k]}
slug=lambda f:re.sub(r'[^a-z0-9]+','-',__import__('unicodedata').normalize('NFKD',f.lower().replace('’','').replace("'",'')).encode('ascii','ignore').decode()).strip('-')[:60]
ALL=[f for f in X.F if f not in('The Odyssey','The Debut')]; SL={f:slug(f) for f in ALL}; assert len(set(SL.values()))==len(ALL)
hx=lambda h,l,s:'#%02x%02x%02x'%tuple(round(v*255) for v in colorsys.hls_to_rgb(h,l,s)); rgb=lambda c:','.join(str(int(c[i:i+2],16)) for i in(1,3,5))
uri=lambda b,t='webp':f'data:image/{t};base64,'+base64.b64encode(b).decode()
def enc(im,q=74): o=io.BytesIO(); im.save(o,'WEBP',quality=q,method=5); return o.getvalue()
MONTH='January February March April May June July August September October November December'.split()
THEATRE={x[2]:x for x in E.CIN}; ATHOME={x[2]:x for x in E.HOM}; MO3={'Jan':'January','Feb':'February','Mar':'March'}
def release(f):
    d=THEATRE.get(f) or ATHOME.get(f)
    if d:
        day=d[0]; w=(f'{MO3[d[1]]} {day}' if day.isdigit() else (day.capitalize()+' '+MO3[d[1]]).strip()); n=d[3]
        n=n if n.startswith('Expected') else 'US cinemas in January, day not confirmed' if f=='Tangles' else 'Brazil cinemas in February, day not confirmed' if f=='Wicker' else n+', '+w
        return ('In cinemas soon' if f in THEATRE else 'At home soon'),n
    r=(M.get(f) or {}).get('released') or ''
    if r:
        y,m,d=map(int,r[:10].split('-')); return ('Out now' if (y,m,d)<=(2026,12,30) else 'Coming soon'),f'{"Since " if (y,m,d)<=(2026,12,30) else ""}{MONTH[m-1]} {d}, {y}'
    r=X.date(f)
    if r: return 'First shown',f'{MONTH[r[1]-1]} {r[0]}'
    m=M.get(f) or {}; return f'A {(m.get("year") or "2026")[:4]} film',(m.get('country') or '').split(',')[0]
CROP={'The Invite':(.035,.027),'Digger':(.03,.02)}
def drawn(f):
    "the app's own cut-paper picture for a short nobody has made a poster for, without its lettering"
    h=7
    for c in f: h=(h*33+ord(c))&0xffffffff
    return h
def look(f,p):
    w=MO.world([G.get(f) or ' '.join((M.get(f) or {}).get('genre') or []) or ('Animated' if 'Animated' in SHORT.get(f,'') else 'Documentary' if 'Documentary' in SHORT.get(f,'') else 'Drama')])
    if f in PT.C: a=PT.C[f]
    elif f in ID: v=pal.make(Image.open(p),'C',Image.open(f'films/l/{ID[f]}') if os.path.exists(f'films/l/{ID[f]}') else None); a=(v['bg'],v['am'])  # a new film: straight from the poster, then choose by eye in paint.py
    else: import drawn as DR; q=DR.PAL[drawn(f)%10]; a=(q[0],q[1])
    return dict(PT.make(*a),world=w)
def rows(f):
    P=[];R=[]
    for c in D:
        for k in 'pro':
            for i in c[k]:
                if i['f']!=f or (NW.NOM and k!='p'): continue
                n=(i.get('n') or '').strip('“”'); x=[c['c'],n,int(k=='p'),int(c['s']>0)]
                (P if k=='p' or x[3] else R).append(x)
    return P,R
ROLE={'Director':'director','Actor':'actor','Actress':'actress','Supporting Actor':'supporting actor','Supporting Actress':'supporting actress','Original Screenplay':'screenplay','Adapted Screenplay':'screenplay'}
def strip(f,P,R,L):
    n=sum(x[2] for x in P); short=sum(x[3] for x in P); src=[x for x in P if x[2]] or P+R; W_=len(NW.won('Oscars',f)) if NW.NOM else 0; ppl={}; first=[];rest=[]
    for c,nm,*_ in src:
        if c=='Picture': first.append(('Best Picture',''))
        elif c in ROLE and nm: ppl.setdefault(nm,[]).append(ROLE[c])
        elif c in ROLE: rest.append((c,''))
        else: rest.append((c,nm if c=='Original Song' else ''))
    A=[('Not nominated for an Oscar','')] if NW.NOM and not n else first+[(a,', '.join(b)) for a,b in ppl.items()]+rest; more=len(A)-5
    if more>0: A=A[:4]+[(f'and {len(A)-4} more','')]
    S="font-family:'Instrument Serif',serif"; li=''.join(f'<div style="display:flex;align-items:baseline;gap:7px;white-space:nowrap;{S};line-height:22.4px"><span class="nq" style="font-size:17px">{esc(a)}</span>'+(f'<span style="font-size:13.4px;font-style:italic;line-height:18px;color:{L["am"]}">{esc(b)}</span>' if b and len(a+b)<38 else '')+'</div>' for a,b in A)
    big=n or len(src); lab=('expected nomination' if n==1 else 'expected nominations') if n else 'Oscar nominations' if NW.NOM else 'in the running'; sub=f'{short} shortlist{"s" if short>1 else ""}' if short and n else 'on the shortlist' if short else 'details' if n else 'runner-up'
    if NW.NOM: sub=f'{W_} won' if W_ else 'details'
    return f'<a data-go href="#" style="position:absolute;left:24px;right:24px;top:696px;box-sizing:border-box;height:112px;text-decoration:none;color:inherit;display:flex;align-items:center;justify-content:center;gap:28px;padding:0"><div style="flex:none;display:flex;flex-direction:column;align-items:center"><div style="{S};font-size:92px;line-height:68px;height:70px;letter-spacing:-.03em;margin-right:-.03em;color:{L["am"]}">{big}</div><div style="{S};font-size:15.5px;line-height:18px;margin:5px 0 3px;white-space:nowrap">{lab}</div><div style="display:flex;align-items:center;gap:5px;white-space:nowrap;font-size:12px;line-height:16px;color:{L["mu"]}">{sub} {ic("M4 12h16M14 6l6 6-6 6",14)}</div></div><div style="flex:0 1 auto;min-width:0;overflow:hidden">{li}</div></a>'
def art(f):
    "poster, closing still and lettering, sized for the phone"
    i=ID.get(f); md,fy,story=FD.X.get(f,('s',.4,''))
    if i:
        p=Image.open(f'films/p/{i}').convert('RGB'); b=Image.open(f'films/b/{i}').convert('RGB') if os.path.exists(f'films/b/{i}') else None
        if md=='s':
            w=round(b.height*.667); cx={'Elsinore':.50,'Steal This Story, Please!':.5,'Ask E. Jean':.25,'Linda Perry: Let It Die Here':.5,'Behemoth!':.5,'Artificial':.68,'Once upon a Time in the Middle East':.46,'Adult Supervision':.40,**FD.STILL}[f]; x=min(max(0,round(b.width*cx-w/2)),b.width-w); p=b.crop((x,0,x+w,b.height))
        if f=='Adult Supervision':  # the three men on their yellow poster, with more yellow above them and none of the names
            q=Image.open(f'films/p/{i}').convert('RGB'); m=q.crop((0,104,q.width,round(q.height*.58))); p=Image.new('RGB',(780,1170)); top=1170-m.height-200; p.paste((232,173,9),(0,0,780,top)); p.paste(m,(0,top)); p.paste(m.crop((0,m.height-3,780,m.height)).resize((780,200)),(0,top+m.height))
        if f=='Maserati: The Brothers': p=p.point(lambda v:round(255*(v/255)**.66))
        if f in CROP: a_,t_=CROP[f]; p=p.crop((round(p.width*a_),round(p.height*t_),round(p.width*(1-a_)),round(p.height*(1-t_))))
        p=p.resize((860,round(860*p.height/p.width)),Image.LANCZOS)
        if b:
            w=round(b.height*1.0); x=(b.width-w)//2; b=b.crop((x,0,x+w,b.height)).resize((800,800),Image.LANCZOS)
    else: p=Image.open(f'films/d/{SL[f]}.png').convert('RGB').resize((860,1290),Image.LANCZOS); b=None; md='s'
    lg=None; q=f'films/l/{i}'
    if i and f not in FD.TYPE and f not in('Digger','Steal This Story, Please!') and os.path.exists(q):
        g=Image.open(q).convert('RGBA'); g=g.crop(g.getchannel('A').point(lambda v:255 if v>20 else 0).getbbox())
        if f in FD.FLAT: a=g.getchannel('A'); g=Image.new('RGBA',g.size,'#fdf1de'); g.putalpha(a)
        k=min(312/g.width,92/g.height,math.sqrt(17500/(g.width*g.height))); wd,ht=g.width*k,g.height*k; g=g.resize((round(wd*2.5),round(ht*2.5)),Image.LANCZOS) if wd*2.5<g.width else g; lg=(uri(enc(g,86)),round(wd),round(ht))
    return p,b,lg,md,fy,story
def smooth(x,a,b): x=np.clip((x-a)/(b-a),0,1); return x*x*(3-2*x)
def bare(g):
    "only the white letters, without the light burning behind them"
    n=np.asarray(g).astype(float); a=n[...,3]/255*smooth(n[...,:3].min(2)*n[...,3]/255,205,240); return Image.fromarray(np.dstack([np.full(a.shape+(3,),255.),a*255]).astype(np.uint8),'RGBA')
def dune(g):
    "the light flare inside the E becomes its plain middle bar"
    g=Image.open(f"films/l/{ID['Dune: Part Three']}").convert('RGBA'); g=g.crop(g.getbbox()); n=np.asarray(g).astype(float); a=n[...,3]/255; t_=np.arange(a.shape[0])[:,None]>95; a=np.where(t_,smooth(a,.12,.5),a*smooth(n[...,:3].max(2),90,170)*smooth(a,.5,.9)); a[18:62,520:624]=0; a[18:62,633:]=0; a[36:42,646:698]=1
    o=np.zeros(n.shape); o[...,:3]=(45,20,8); o[...,3]=a*255; return Image.fromarray(o.astype(np.uint8),'RGBA')
def outline(g,c,w,low=1):
    "the lettering keeps its own colours and gets an edge, like a sticker"
    from PIL import ImageFilter; w=max(3,round(g.width*w)); o=Image.new('RGBA',(g.width+4*w,g.height+4*w)); o.paste(g,(2*w,2*w)); a=o.getchannel('A').point(lambda v:255 if v>110 else 0).filter(ImageFilter.MaxFilter(2*w+1)).filter(ImageFilter.GaussianBlur(1.1)); a.paste(0,(0,round(a.height*low),a.width,a.height)); e=Image.new('RGBA',o.size,c); e.putalpha(a); return Image.alpha_composite(e,o)
SPECIAL={'Project Hail Mary':bare,'Coyote vs. Acme':lambda g:outline(g,'#2a0d06',.011),'Spider-Man: Brand New Day':lambda g:outline(g,'#fff6ea',.007,.735),'Dune: Part Three':dune}
CREAM={'A Fox under a Pink Moon'}
def letters(f,lg,L):
    "lettering that would vanish on the page's colour is printed in the colour of the text"
    if not lg or f in('Toy Story 5','Star Wars: The Mandalorian and Grogu','I Love Boosters'): return lg
    g=Image.open(io.BytesIO(base64.b64decode(lg[0].split(',')[1]))).convert('RGBA'); q=[c for c in g.resize((120,50)).getdata() if c[3]>150]; b=PT.rg(L['bg'])
    if f in SPECIAL:
        h=SPECIAL[f](g); h=h.crop(h.getbbox()); k=min(312/h.width,92/h.height,math.sqrt(17500/(h.width*h.height))); return (uri(enc(h,88)),round(h.width*k),round(h.height*k))
    seen=0 if f in CREAM else sum(pal.con(tuple(v/255 for v in c[:3]),b)>2.1 for c in q)/len(q)
    if seen>.62: return lg
    a=g.getchannel('A'); g=Image.new('RGBA',g.size,L['cr']); g.putalpha(a); return (uri(enc(g,86)),*lg[1:])
def title(f):
    w=f.split(': ',1) if ': ' in f else None
    if w: return f'<small>{esc(w[0])}</small>{W(w[1])}'
    return W(f)
def genre(g):
    g=[{'Sci-Fi':'Science fiction','Biography':'Biographical','Animation':'Animated','Romance':'Romantic','History':'Historical'}.get(x,x) for x in g]
    if not g: return ''
    if 'Documentary' in g: return 'Documentary'
    main=[x for x in g if x in('Drama','Comedy','Horror','Adventure','Thriller')]; adj=[x for x in g if x not in main]
    a=adj[0] if adj else ''; b=main[0] if main else ''
    if a and b: return f'{a} {b.lower()}'
    return ' '.join([main[0]]+[main[1].lower()]) if len(main)>1 else a or b
item=NW.item
# ratings and exact addresses: python3 tools/scores.py (films), tools/shorts.py + tools/shortids.py (short films)
RT={**json.load(open('films/shorts.json')),**json.load(open('films/scores.json'))}
def page(f):
    # pictures are worked out once and remembered; only the words are made again (python3 tools/films.py --fresh makes all of it again)
    q=f'{O}/{SL[f]}.json'; old=CACHE.get(f) if os.path.exists(q) else None; md,fy,story=FD.X.get(f,('s',.4,''))
    if old and old['set']==[md,fy,PT.C.get(f)]: r,lg,b,L=old['r'],old['lg'],old['b'],old['L']; p=None
    else:
        p,b,lg,md,fy,story=art(f); tmp=io.BytesIO(); p.save(tmp,'PNG'); L=look(f,tmp); r=p.height/p.width; lg=letters(f,lg,L)
    keep=dict(set=[md,fy,PT.C.get(f)],r=r,lg=['',*lg[1:]] if lg else None,b=bool(b),L=L); P,R=rows(f); m=M.get(f) or {}; w=L['world']; n=sum(x[2] for x in P)
    if p:
     q=Image.open(f'films/p/{ID[f]}').convert('RGB') if f in ID and f not in('Adult Supervision','Once upon a Time in the Middle East') else p
     if f in ID: q=q.resize((330,round(330*q.height/q.width)),Image.LANCZOS); open(f'films/t/{SL[f]}.webp','wb').write(enc(q,66))
    own=md=='o'
    if own: W0=FD.W0.get(f,max(410,round(660/r)))
    elif md=='s': W0=max(410,round(600/r))
    else: W0=min(620,max(412,round(550/(r*float(md)))))
    fx=FD.FX.get(f,.5); l0=-round((W0-390)*fx); push=max(0,min(70,round(W0*r-590))) if own else 0
    tb=min(0,max(-(390*r-243),95-fy*390*r)); s=390/W0; t1=f'translate({-l0}px,{tb:.1f}px) scale({s:.5f})'
    people=m.get('director') or []; g=lambda t:html.unescape(t); people=[g(x) for x in people]
    dd=[i.get('n') for c in D if c['c']=='Director' for k in 'pr' for i in c[k] if i['f']==f]; names=dd[0] if dd else ' and '.join(people[:2]); by=next((x for x in (f'A film by {names}',f'By {names}',names) if len(x)<=35),names) if names else {'Animated Short':'An animated short film','Documentary Short':'A documentary short film','Live Action Short':'A short film'}.get(SHORT.get(f),'A film')
    rt=re.match(r'(\d+)',m.get('runtime') or ''); mm=int(rt[1]) if rt else 0; tm=(f'{mm//60}h {mm%60}m' if mm%60 else f'{mm//60}h') if mm>=60 else f'{mm}m' if mm else ''
    gen=G.get(f) or genre(m.get('genre') or []) or ('Documentary' if any(c['c']=='Documentary Feature' and any(i['f']==f for k in 'pro' for i in c[k]) for c in D) else SHORT.get(f) or 'Drama')
    co=(m.get('country') or '').split(',')[0]; me=[x for x in (tm,co,gen) if x]
    if len(' · '.join(me))>44: me=[x for x in (tm,gen) if x]
    if not mm: me=['On the Academy’s shortlist'] if f in SHORT else me
    GN=(m.get('genre') or [])[:3]; GN=[{'Sci-Fi':'Science fiction','Biography':'True story'}.get(x,x) for x in GN] or [gen]
    a,bb=release(f); sc=[]
    z=RT.get(f,{}); tt=ID.get(f) or z.get('imdb'); im=z.get('im') or m.get('imdbRating'); mc=z.get('mc') or X.meta(f)
    if tt: sc.append((im,10,'IMDb',f'https://www.imdb.com/title/{tt}/'))
    if z.get('lbs'): sc.append((z.get('lb'),5,'Letterboxd',f'https://letterboxd.com/film/{z["lbs"]}/'))
    if mc: sc.append((mc,100,'Metacritic','https://www.metacritic.com/'+(f'movie/{z["mcs"]}/' if z.get('mcs') else 'search/'+__import__('urllib.parse',fromlist=['x']).quote(f)+'/')))
    lk=f'https://web.stremio.com/#/detail/movie/{tt}' if tt else 'https://web.stremio.com/#/search?search='+__import__('urllib.parse',fromlist=['x']).quote(f)
    if f in SHORT: a,bb='Short film','On the Academy’s shortlist'
    wn='Open <strong>Stremio</strong>'
    if not story: story=f'One of the 15 films on the Academy’s shortlist for {SHORT[f]}.' if f in SHORT else 'An Oscar nominee of 2027.'
    shows=[dict(name=nm,count=str(len(v)),items=[item(*z) for z in v]) for nm,T in (('Critics Choice',X.CC),('Golden Globes',X.GG)) for v in [T.get(f)] if v]
    ws=[g(x) for x in (m.get('writer') or people)[:2]]; wr=' and '.join(ws); wr=wr if len(wr)<=22 else (ws or [''])[0]; fill=lambda Z:[[c,nm or (wr if 'Screenplay' in c else ''),*z] for c,nm,*z in Z]; P2,R2=fill(P),fill(R); exp=[x for x in P2 if x[2]]
    def tickets():
        if n: o=(f'<div class="sg">{one.roles(exp,f,wr)}</div>' if any(one.split(exp,f)[:2]) else '')+one.craft2([x for x in P2 if x[2] or x[3]])
        else: o=one.craft2(P2)
        if R2:
            q=one.split(R2,f); o+=f'<div class="sg"><h3>{"Also in the running" if n else "In the running"}</h3>'+(one.roles(R2,f,wr) if any(q[:2]) else '')+(f'<div class="g2 w">{"".join(f"<div>{one.cic(c)}<span>{esc(c)}</span></div>" for c,*_ in one.order([z for z in q[2] if "Screenplay" not in z[0]]))}</div>' if q[2] else '')+'</div>'
        return o or '<div class="sg"><h3>Not nominated</h3></div>'
    cnt=n or len(P)+len(R); lab=('expected<br><strong>nomination'+('s' if n!=1 else '')+'</strong>') if n else 'Oscar<br><strong>nominations</strong>' if NW.NOM else 'in the<br><strong>running</strong>'; TK=one.won('Oscars',f)+tickets()
    import season
    shelf,sheet=season.shelf(f,cnt,('expected nomination'+('s' if n!=1 else '')) if n else 'Oscar nominations' if NW.NOM else 'in the running, not expected to be nominated',TK,[c['c'] for c in D for k in 'pro' for i in c[k] if i['f']==f],one,W,ic)
    c=X.cast(f); names=[g(x) for x in (m.get('cast') or [])]
    if c: ca='<ul class="ca3">'+''.join(f'<li><span>{esc(a_)}</span><b class="w">{W(b_)}</b></li>' for a_,b_ in c)+'</ul>'
    elif names: ca='<ul class="ca3 cc">'+''.join(f'<li><b class="w">{W(z)}</b></li>' for z in names)+'</ul>'
    else: ca=''
    isdoc='ocumentary' in gen; hd=('In the','film') if isdoc and not c else ('The','cast')
    if not ca: hd=('Director',''); ca='<ul class="ca3 cc">'+''.join(f'<li><b class="w">{W(z)}</b></li>' for z in people)+'</ul>' if people else ''
    lh=lg[2] if lg else 0; ty=f'<span class="ty">{title(f)}</span>'
    h1=f'<h1 class="lg" data-h="{lh}">'+(f'<img src="LOGO_" alt="{esc(f)}" style="width:{lg[1]}px;height:{lh}px">' if lg else ty)+'</h1>'
    A0=p or Image.open(io.BytesIO(base64.b64decode(json.load(open(q))['art'].split(',')[1]))).convert('RGB'); k0=A0.width/W0; box=lambda x:np.asarray(A0.crop([round(v*k0) for v in(x-l0,24,x-l0+40,64)]).convert('RGB').resize((8,8)),float)/255
    lu=max(np.median((box(x)**2.2)@[.2126,.7152,.0722]) for x in(18,332)) if not L['light'] else min(np.median((box(x)**2.2)@[.2126,.7152,.0722]) for x in(18,332)); ti='#1d1410' if lu>.3 else '#fff6ea'
    root=dict(ti=ti,p2=L['p2'],amr=rgb(L['am']),bg=L['bg'],am=L['am'],mu=L['mu'],li=L['li'],cr=L['cr'],rgb=rgb(L['bg']),fade=one.DT.K.fade(rgb(L['bg'])),tex=MO.tex(w,L['am']),ts='%dpx %dpx'%tuple(MO.W[w]['tex'][:2]),ic=MO.icon(w,L['am'],24,1.5),t1=t1)
    note='Expected nominations are predictions, December 2026. Official nominations come out January 21.'
    body=f'''<main id="scr"{' class="'+' '.join(['own']*own+['day']*L['light'])+'"' if own or L['light'] else ''} data-push="{push}"><div class="flow"><i class="sn s0"></i><i class="sn s1"></i>
<div class="pin"><div class="shot"><div class="im" role="img" aria-label="{esc(f)} poster" style="left:{l0}px;top:0px;width:{W0}px;height:{W0*r:.1f}px"></div><div class="sd"></div><div class="fd"></div></div></div><div class="tx"></div>
<div class="pin up"><div class="hw"><div class="hud"><div class="ix">{''.join(f'<button data-g="{x}" aria-label="{y}"></button>' for x,y in (('story','Story'),('you','You'),('oscars','Oscars'),('cast','Cast')))}</div><span class="nm" aria-hidden="true">Details</span></div></div><div class="tp"><button class="bk" aria-label="Back">{ic('M15 5l-7 7 7 7')}</button><button class="wl" aria-label="Add to watchlist">{ic('M6 3h12v18l-6-4-6 4zM12 7v6M9 10h6',22)}</button></div></div>
<p class="by">{esc(by)}</p>{h1}<p class="me">{esc(' · '.join(me))}</p>
<div class="po">{strip(f,P,R,L)}<div class="hr"></div></div>
<div class="de"><div class="car">
<section id="story" aria-label="Story"><div class="bd"><div class="ge"><i></i><span>{esc(' · '.join(GN))}</span><i></i></div><p class="st">{esc(story)}</p><div class="big3"><div class="sg top"><a class="wn" href="{lk}" target="_blank" rel="noopener">{ic('M7 17L17 7M8.500 7H17v8.500',24)}<span>{wn}</span></a><a class="av" href="{lk}" target="_blank" rel="noopener"><b>{W(a)}</b><span>{esc(bb)}</span></a></div>{one.trl(f)}<div class="sg mid"><div class="sc" style="grid-template-columns:repeat({len(sc)+1},1fr)">{''.join(f'<a href="{u}" target="_blank" rel="noopener">'+(f'<b>{v}<small>/{mx}</small></b>' if v else '<b class="nr" aria-hidden="true">'+ic('M7 17L17 7M8.500 7H17v8.500',22)+'</b>')+f'{nm}</a>' for v,mx,nm,u in sc)}<button data-g="you" class="ms" aria-label="My score"><b></b>My score</button></div></div></div>{shelf}{one.go('you','What did you think?')}</div></section>
<section id="you" aria-label="My diary"><div class="pat"></div><div class="bd"><div class="dia"><div class="dpo" role="img" aria-label="{esc(f)} poster"></div><div><h2 class="vd" aria-live="polite">What did you <strong>think?</strong></h2><div class="stars"></div><span class="l"><i>Tap a star</i></span></div></div><div class="ac dac"><button data-t="w">{ic(one.EYE)}<span>Watch</span></button><button data-t="l">{ic(one.HRT)}<span>Like</span></button></div><label class="rv"><textarea maxlength="2000" rows="1" aria-label="My review" placeholder="Write your review"></textarea><small class="svd" role="status"></small></label>{one.SHR.button()}{one.go('oscars','Oscars')}</div></section>
<section id="oscars" aria-label="Oscars"><div class="pic stg"></div><div class="pat"></div><i class="osc" aria-hidden="true"></i><div class="bd"><div class="hd3"><b class="big">{str(cnt)[:-1]}<strong>{str(cnt)[-1]}</strong></b><h2 class="w">{lab}</h2></div><div class="big3">{TK}</div><p class="sm">{note}</p>{one.go('cast','Cast')}</div></section>
<section id="cast" aria-label="Cast"><div class="pat"></div><div class="bd">{f'<h2 class="w">{hd[0]} <strong>{hd[1]}</strong></h2>{ca}' if ca else ''}<div class="ph{'' if b else ' np'}">{one.go('story','Back to the top')}</div></div></section></div>
</div></div></main>{sheet}'''
    if p:
        A=json.dumps(dict(art=uri(enc(p,74)),still=uri(enc(b,70)) if b else '',logo=lg[0] if lg else '',**({'mini':uri(open(f'films/t/{SL[f]}.webp','rb').read())} if md=='s' and f in ID else {})),separators=(',',':'))
        if not os.path.exists(f'{O}/{SL[f]}.json') or open(f'{O}/{SL[f]}.json').read()!=A: open(f'{O}/{SL[f]}.json','w').write(A)
    return f,L['bg'],os.path.getsize(f'{O}/{SL[f]}.json'),dict(t=f,slug=SL[f],bg=L['bg'],root=root,body=NW.words(body)),keep
def stage():
    "only the lights, no curtain: warm beams, see-through so it sits on any colour; and the golden glow around the statue"
    src=open('tools/backs.py').read().split("for k in 'od':")[0]; ns={}; exec(src,ns); body=open('tools/backs.py').read().split("for k in 'od':")[1]
    body="for k in 'o':"+body.split('    # C:')[0].replace("save(fade(A,bg),f'A-{k}')",'pass').replace("save(fade(C,bg,.02,.68),f'B-{k}')",'pass'); exec(body,ns)
    np=ns['np']; x=ns['x']; y=ns['y']; I=np.clip(np.clip(ns['B'],0,1.6)*.62+ns['pool']*1.1+ns['d']*np.clip(ns['B'],0,1)*1.6,0,.94)
    out=np.clip((y-.62)/.38,0,1)**1.2; top=np.clip(1-y/.16,0,1); edge=np.clip(1-np.maximum(out,top*.9),0,1); dark=0*edge; I=I*edge
    a=I+dark*(1-I); rgb=np.array([255,224,164.])*(I/np.maximum(a,1e-4))[...,None]+np.array([10,7,12.])*((dark*(1-I))/np.maximum(a,1e-4))[...,None]
    Image.fromarray(np.dstack([rgb.clip(0,255),a*255]).astype(np.uint8),'RGBA').save('home/stage-any.webp',quality=84,method=6)
    from PIL import ImageFilter
    H=340; o=Image.open('home/oscar.webp').convert('RGBA'); o=o.resize((round(o.width*H/o.height),H)); m=Image.new('L',(o.width+200,H+200),0); m.paste(o.getchannel('A'),(100,100))
    g=lambda r,k:np.asarray(m.filter(ImageFilter.GaussianBlur(r)),float)/255*k
    al=1-(1-np.clip(g(7,.95),0,1))*(1-np.clip(g(22,1.0),0,1))*(1-np.clip(g(46,1.15),0,1)); h=np.clip(g(7,1),0,1)[...,None]
    c=np.array([255,176,40.])*(1-h)+np.array([255,222,120.])*h
    Image.fromarray(np.dstack([c,al*255*.92]).astype(np.uint8),'RGBA').save('home/oscar-glow.webp',quality=86,method=6)
CSS=one.CSS+'''
.lg .ty{display:block;width:342px;margin:0 auto;font:200 46px/1.02 Fr,serif;letter-spacing:-.02em;color:var(--cr);text-wrap:balance}.lg .ty strong{font-weight:800}.lg .ty small{display:block;font:500 15px/20px Jost,sans-serif;letter-spacing:.02em;margin-bottom:3px;color:var(--mu)}.lg img{display:block;margin:0 auto}.by{white-space:nowrap}
.tr,.shf .tr,#oscars .osc{filter:none!important}.day #oscars .pic:after{background:linear-gradient(180deg,rgba(var(--rgb),.12),rgba(var(--rgb),0) 20% 66%,rgba(var(--rgb),.55) 84%,var(--bg) 97%)!important}#story .mid.mid{padding-bottom:22px}#oscars .sg:last-child,.pp .sg:last-child{padding-bottom:30px!important}.sg:last-child:has(>.nr){padding-bottom:24px!important}
#you .rv textarea{min-height:46px;transition:height .18s ease-out,border-color .2s}
.tp button{transition:color .2s}.on0 .tp button{color:var(--ti)!important}
.own .shot{height:calc(680px + max(0px,-1*var(--d,0px)))}.own .pin:not(.up){height:calc(1029px + 2*max(0px,-1*var(--d,0px)))}
#oscars .stg{background:url(STAGE_) center/cover}#cast .ph{background:center/cover no-repeat}.day #oscars .hd3 h2,.day #oscars .hd3 h2 *,.day #oscars .big,.day #oscars .big *{color:var(--cr)!important}#cast .ph.np{height:120px;background:none}#cast .ph.np:before{display:none}
.ca3.cc li{display:block!important;text-align:center!important}.ca3.cc b{display:block;text-align:center}
.sc>.ms:first-child{border-left:0!important}.nq{overflow:hidden;text-overflow:ellipsis}
.pz .car{display:none}
#wait{position:fixed;inset:0;display:flex;align-items:center;justify-content:center;text-align:center;font:400 17px/24px Jost,sans-serif;color:#fdf1de;padding:40px}'''
def patch(js):
    def r(a,b):
        nonlocal js
        assert js.count(a)==1,(js.count(a),a[:80]); js=js.replace(a,b)
    r("let OWN=false,PUSH=0,LH=0;","""let OWN=S.classList.contains('own'),PUSH=OWN?+S.dataset.push:0,LH=0;
// lettering of any height sits on the same line; a poster that already shows its title keeps the lettering back until the details
const wide=e=>{const r=document.createRange();r.selectNodeContents(e);return r.getBoundingClientRect().width};
function letter(){const t=$('.ty',lgE);if(t){let z=54;t.style.fontSize=z+'px';while(z>27&&(t.scrollWidth>342||t.offsetHeight>104)){z-=1;t.style.fontSize=z+'px'}}LH=t?t.offsetHeight:+lgE.dataset.h;lgE.style.top=629-LH+'px';byE.style.top=629-LH-13-16+'px';let q=.18;byE.style.letterSpacing='.18em';while(q>.02&&wide(byE)>346){q-=.02;byE.style.letterSpacing=q+'em'}q=13;while(q>10.5&&wide(meE)>346){q-=.25;meE.style.fontSize=q+'px'}}
// a long name never touches its label: the label takes a second line, and only then the name gets a little smaller
// all names are measured together, and only the long ones again: one by one it held up the opening
function names(){let L=[...document.querySelectorAll('.po .nq')].map(e=>({e,r:e.nextElementSibling,z:17}));L.forEach(q=>{q.e.style.fontSize='17px';if(q.r)q.r.style.fontSize='13.4px'});while(L.length){const w=L.map(q=>q.e.scrollWidth>q.e.clientWidth);L=L.filter((q,i)=>w[i]&&q.z>12.5);L.forEach(q=>{q.z-=.5;q.e.style.fontSize=q.z+'px';if(q.r)q.r.style.fontSize=Math.max(11.5,q.z*.79)+'px'})}}
// what depends on the letters is only done twice when the letters were not there yet
const again=f=>{document.fonts&&document.fonts.status!=='loaded'&&document.fonts.ready.then(f)};names();again(names);
// the details are left out while the poster grows; they get ready in the quiet moment after it, or at once when somebody is faster
S.classList.add('pz');const late=()=>{if(!S.classList.contains('pz'))return;S.classList.remove('pz');pats();grow();meas();mark();stage()};setTimeout(late,1250);
""")
    r("function glide(to,v0=2.5){","function glide(to,v0=2.5){late();")
    r("function rest(a){","function rest(a){a&&late();")
    r("fit();addEventListener('resize',fit);","letter();again(()=>{letter();where()});fit();addEventListener('resize',fit);")
    return js
SH='''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Film</title><style>:root{--bg:#2b0f0a}CSS_</style></head><body><div id="wait" role="status"></div><script type="text/plain" id="js">JS_</script><script>
(function(){var js=document.getElementById('js').textContent,on=false;// the letters are there before the first movie is
document.fonts&&document.fonts.load&&['200 20px Fr','800 20px Fr','400 16px Jost','italic 400 16px Instrument Serif'].forEach(function(q){document.fonts.load(q)});function ask(){if(!on)parent.postMessage({oscarsFilm:'get'},'*')}var h=location.hash;if(/^#[0-9a-f]{6}$/.test(h))document.documentElement.style.setProperty('--bg',h);
addEventListener('message',function(e){var d=e.data;if(!d||e.source!==parent||on)return;if(d.oscarsFilm==='none'){document.getElementById('wait').textContent='This film is not on your phone yet. Connect to the internet and open it again.';return}if(d.oscarsFilm!=='data')return;on=true;
var s=document.createElement('style'),k,c='';for(k in d.root)c+='--'+k+':'+d.root[k]+';';s.textContent=':root{'+c+'}'+(d.still?'#cast .ph{background-image:url('+d.still+')!important}':'')+'.shot .im{background-image:url('+d.art+')!important}.dpo{background-image:url('+(d.mini||d.art)+')!important}';document.head.appendChild(s);document.title=d.t;document.body.innerHTML=d.body.replace('LOGO_',d.logo);
s=document.createElement('script');s.textContent='const SLUG='+JSON.stringify(d.slug)+',START=0;'+js;document.body.appendChild(s);dispatchEvent(new Event('resize'));document.documentElement.style.removeProperty('--bg');var im=new Image,go=function(){if(go){go=0;parent.postMessage({oscarsFilm:'shown'},'*')}};im.src=d.art;setTimeout(function(){go&&go()},500);Promise.all([document.fonts.ready,im.decode?im.decode().catch(function(){}):0]).then(function(){go&&go()})});
ask();setTimeout(ask,600);setTimeout(ask,2500)})()</script></body></html>'''
CACHE=json.loads(open('films/cache.json').read()) if os.path.exists('films/cache.json') and '--fresh' not in sys.argv else {}
def main():
    os.makedirs(O,exist_ok=True); os.makedirs('films/t',exist_ok=True)
    if not os.path.exists('home/stage-any.webp'): stage()
    open(O+'/film.html','w').write(SH.replace('CSS_',CSS.replace('STAGE_',one.PNG('stage-any'))).replace('JS_',patch(one.JS)))
    if '--fresh' in sys.argv: sys.argv.remove('--fresh')
    todo=ALL
    if any(f not in ID and f not in CACHE and not os.path.exists(f'films/d/{SL[f]}.png') for f in ALL): import subprocess; subprocess.run([sys.executable,'tools/drawn.py'],check=True)
    if len(sys.argv)>1: todo=[f for f in todo if f in sys.argv[1:]]
    with ProcessPoolExecutor(4) as x: R=list(x.map(page,todo))
    CACHE.update({r[0]:r[4] for r in R}); json.dump(CACHE,open('films/cache.json','w'),ensure_ascii=False)
    if len(sys.argv)<2:
        for i in range(8): open(f'{O}/words-{i}.json','w').write(json.dumps({r[3]['slug']:r[3] for j,r in enumerate(R) if j%8==i},ensure_ascii=False,separators=(',',':')))
        V=[hashlib.sha256(open(f'{O}/words-{i}.json','rb').read()).hexdigest()[:8] for i in range(8)]
        json.dump({r[0]:[SL[r[0]],r[1],hashlib.sha256(open(f'{O}/{SL[r[0]]}.json','rb').read()).hexdigest()[:8],j%8,V[j%8]] for j,r in enumerate(R)},open('home/films-map.json','w'),ensure_ascii=False)
    print(len(R),'films',round(sum(r[2] for r in R)/1e6,1),'MB, largest',max(r[2] for r in R)//1000,'KB')
def picture(h):
    "the poster is written once into the page's own rules: read back from a variable it would be decoded on every frame"
    m=re.search(r'--art:(url\(data:[^)]*\));?',h); return h.replace(m[0],'',1).replace('</style></head>','.shot .im,.dpo,#cast .ph{background-image:'+m[1]+'!important}</style></head>',1)
def official(h,f):
    "The Odyssey and The Debut have a page of their own; only their strip is made here once the nominations are out"
    h=picture(h)
    # ratings of today
    z=RT[f]
    for nm,v in (('IMDb',z.get('im')),('Letterboxd',z.get('lb')),('Metacritic',z.get('mc'))):
        h,n=re.subn(r'<b>[^<]*(<small>/\d+</small></b>'+nm+')',lambda m:f'<b>{v}{m[1]}',h) if v else (h,1); assert n==1,(f,nm,n)
    if not NW.NOM: return NW.words(h)
    k={'The Odyssey':'o','The Debut':'d'}[f]; import details as DT; L=DT.F[k]; P,R=rows(f)
    h,n=re.subn(r'(<div class="po">)<a data-go.*?</a>',lambda m:m[1]+strip(f,P,R,dict(am=L['am'],mu=L['mu'])),h,count=1,flags=re.S); assert n==1; return NW.words(h)
if __name__=='__main__': main()
