"every film as a worn rental tape: twelve kinds of box, each film's own lettering, faces and colours -> vhs/sp/<slug>.webp + vhs/sp.json ; python3 tools/spines.py [slug,slug]"
import sys,json,io,base64,os,html,hashlib,subprocess,colorsys,re; sys.path.insert(0,'tools')
import numpy as np
from PIL import Image
import films as F, home as H, motif as MO, paint as PT
esc=html.escape; H0=440; M=json.load(open('home/films-map.json')); SH=json.load(open('films/shorts.json')) if os.path.exists('films/shorts.json') else {}
uri=lambda b,t='webp':f'data:image/{t};base64,'+base64.b64encode(b).decode()
def wear(w,h,seed):
    r=np.random.default_rng(seed); y,x=np.mgrid[0:h,0:w].astype(float); e=np.minimum(np.minimum(x,w-1-x),np.minimum(y,h-1-y))
    def nz(s): return np.asarray(Image.fromarray((r.random((max(2,h//s),max(2,w//s)))*255).astype(np.uint8)).resize((w,h),Image.BICUBIC),float)/255
    big,mid,fin,dot=nz(70),nz(18),nz(5),nz(2); f=.55*mid+.45*fin
    hit=lambda d,k=.09:np.clip((d-f)/k,0,1)
    cor=np.min([np.hypot(x-cx,(y-cy)*.8) for cx,cy in((0,0),(w,0),(0,h),(w,h))],0)
    a=np.maximum(hit(.62-e/(4+11*np.clip(big-.5,0,1))),hit(.95-cor/(24+18*r.random())))
    torn=np.zeros((h,w))
    for _ in range(2 if seed%3 else 1): # a patch where a sticker took the print with it
        cx,cy=r.choice([0,w]),r.integers(int(h*.15),int(h*.85)); d=np.hypot((x-cx)/r.uniform(18,38),(y-cy)/r.uniform(20,52)); torn=np.maximum(torn,hit(1.02-d,.05)*(d<1.3))
    a=np.maximum(a,torn); lines=np.zeros((h,w))
    for _ in range(9): x0,y0,L,s=r.integers(0,w),r.integers(0,h),r.integers(40,340),r.uniform(-.07,.07); d=np.abs(x-x0-(y-y0)*s-2*mid); lines=np.maximum(lines,np.where((d<.8)&(y>y0)&(y<y0+L)&(fin>.42),r.uniform(.2,.6),0))
    if seed%2: y0=r.integers(int(h*.3),int(h*.8)); d=np.abs(y-y0-x*r.uniform(-.25,.25)-9*mid); lines=np.maximum(lines,np.where((d<1.3)&(fin>.4),.7,0))
    speck=np.where((dot>.955)&(fin>.66),.42,0)+np.where((dot<.03)&(mid>.66),.25,0); al=np.clip(np.maximum(np.maximum(a*.94,lines),speck),0,1)
    tone=226+22*fin-26*np.clip(torn,0,1)*(mid>.5); o=np.zeros((h,w,4),np.uint8); o[...,0]=np.clip(tone+6,0,255); o[...,1]=np.clip(tone,0,255); o[...,2]=np.clip(tone-14,0,255); o[...,3]=(al*255).astype(np.uint8); b=io.BytesIO(); Image.fromarray(o,'RGBA').save(b,'WEBP',quality=84); return uri(b.getvalue())
def rgb(h): return tuple(int(h[i:i+2],16)/255 for i in(1,3,5))
def mix(a,b,t): a,b=rgb(a),rgb(b); return '#%02x%02x%02x'%tuple(round(255*(x*(1-t)+y*t)) for x,y in zip(a,b))
def lum(h): return sum(k*v**2.2 for k,v in zip((.2126,.7152,.0722),rgb(h)))
def con(a,b): a,b=sorted((lum(a),lum(b))); return (b+.05)/(a+.05)
def deep(h,l=.16): a,b,s=colorsys.rgb_to_hls(*rgb(h)); return '#%02x%02x%02x'%tuple(round(255*v) for v in colorsys.hls_to_rgb(a,l,min(.8,s)))
FT=dict(anton='anton-latin-400',bebas='bebas-neue-latin-400',abril='abril-fatface-latin-400',slab='alfa-slab-one-latin-400',lime='limelight-latin-400',bung='bungee-latin-400',type='special-elite-latin-400',right='righteous-latin-400',script='yellowtail-latin-400',osw='oswald-latin-700',play='playfair-display-latin-900',arch='archivo-black-latin-400',rub='rubik-mono-one-latin-400')
def file(p,t='webp'): return uri(open(p,'rb').read(),t)
def trim(im):
    b=im.getbbox(); return im.crop(b) if b else im
def info(f):
    sl={'The Odyssey':'odyssey','The Debut':'debut'}.get(f) or M[f][0]; m=F.M.get(f) or {}; s=SH.get(f) or {}; z=dict(f=f,sl=sl)
    if sl in('odyssey','debut'):
        c=PT.make(*PT.C[f]); z.update(bg=c['bg'],am='#ffcf8a' if sl=='odyssey' else '#ffd978',cr='#fff6e2',logo='',art=file('films/b/'+F.ID[f]),still=file('films/b/'+F.ID[f]))
        import newhome as N; p=N.P.get(f) or 'posters/'+hashlib.md5(f.encode()).hexdigest()[:10]; im=Image.open(p).convert('RGB'); im.thumbnail((700,900)); b=io.BytesIO(); im.save(b,'WEBP',quality=88); z['art']=uri(b.getvalue()); z['poster']=z['art']
    else:
        j=json.load(open(f'out/films/{sl}.json')); L=F.CACHE[f]['L']; z.update(bg=L['bg'],am=L['am'],cr=L['cr'],logo=j['logo'],art=j['art'],still=j['still'] or j['art'],poster=j.get('mini') or j['art'])
    if sl=='godzilla-minus-zero': z['logo']=''
    z['asp']=0; z['mono']=False
    if z['logo']:
        im=trim(Image.open(io.BytesIO(base64.b64decode(z['logo'].split(',')[1]))).convert('RGBA')); b=io.BytesIO(); im.save(b,'WEBP',quality=92); z['logo']=uri(b.getvalue()); z['asp']=im.width/im.height; a=np.asarray(im,float); k=a[...,3]>200; z['mono']=bool(k.any() and a[...,:3][k].std(0).max()<26); z['lc']='#%02x%02x%02x'%tuple(int(v) for v in np.median(a[...,:3][k],0)) if k.any() else z['cr']
    d=m.get('director') or ([re.sub(r' et al$','',re.split(', ',s['dir'])[0])] if s.get('dir') else []); z['d']=[d] if isinstance(d,str) else d; z['cast']=[c for c in (m.get('cast') or [])][:4]; t=str(m.get('runtime') or s.get('min') or ''); z['t']=re.sub(r'\D','',t); z['g']=F.G.get(f) or F.genre(m.get('genre') or []); return z
CUT=json.load(open('vhs/cuts.json')) if os.path.exists('vhs/cuts.json') else {}
def cut(z):
    if z['sl'] not in CUT: return None
    im=Image.open(f"vhs/cut/{z['sl']}-{CUT[z['sl']]}.webp").convert('RGBA'); a=np.asarray(im.getchannel('A')); a=a>110; ys=np.where(a.mean(1)>.03)[0]; xs=np.where(a.mean(0)>.03)[0]
    im=im.crop((xs[0],ys[0],xs[-1]+1,ys[-1]+1)); im.thumbnail((500,500)); z['ca']=im.width/im.height; b=io.BytesIO(); im.save(b,'WEBP',quality=88); return uri(b.getvalue())
FONT={}
def font(z):
    if z['sl'] in FONT: return FONT[z['sl']]
    g=(z['g'] or '').lower(); n=int(hashlib.md5(z['sl'].encode()).hexdigest()[:4],16)
    for k,v in(('horror',('type','abril','anton')),('anim',('bung','right','slab')),('docu',('osw','arch','type','anton')),('rom',('script','play','abril')),('comedy',('slab','right','arch','lime')),('thriller',('anton','osw','rub')),('crime',('anton','osw')),('sci',('rub','bebas')),('drama',('play','abril','lime','bebas','script'))):
        if k in g: return v[n%len(v)]
    return ('anton','play','slab','lime','osw','abril','right')[n%7]
def ink(z,ground,*want):
    for c in (*want,z['am'],z['cr'],'#fff6e2','#1c0f0b'):
        if c and con(c,ground)>=3.2: return c
    return '#fff6e2' if lum(ground)<.3 else '#1c0f0b'
def T(z,x,y,w,h,ground,rot=90,col=None,fs=None,words=False,max_=1.5,out=0,sp=0,al='c'):
    "the title filling a box; the film's own lettering when it has one that can be read there"
    keep=col=='keep'; col=None if keep else col
    use=z['logo'] and not fs and (z['asp']>1.7 or not rot)
    if use:
        natural=con(z['lc'],ground)>=3 and not col
        if not col and (natural or not z['mono']): 
            if not keep and con(z['lc'],ground)<2.2 and not z['mono']: use=False
            else: inner=f'<img src="{z["logo"]}" data-a="{z["asp"]}">'
        else: c=col or ink(z,ground); inner=f'<i class="mk" data-a="{z["asp"]}" style="background:{c};-webkit-mask:url({z["logo"]}) 0 0/100% 100%"></i>'
    if not use:
        c=col or ink(z,ground); fn=fs or font(z); t=z['f'] if fn=='script' else z['f'].upper() if fn not in('play','type','abril') else z['f']
        st=f'font-family:{fn};letter-spacing:{sp}em;'+(f'color:transparent;-webkit-text-stroke:{out}px {c}' if out else f'color:{c}'); t2='<br>'.join(f'<span class="w1">{esc(q)}</span>' for q in t.split()) if words else esc(t); inner=f'<span class="tx{" ws" if words else ""}" style="{st}">{t2}</span>'
    return f'<div class="fit" data-r="{rot}" data-m="{max_}" data-al="{al}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px">{inner}</div>'
P=lambda u,x,y,w,h,pos='50% 25%',ex='':f'<i class="p" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background-image:url({u});background-position:{pos};{ex}"></i>'
def small(t,x,y,w,fs,c,ex=''): return f'<span class="sm" style="left:{x}px;top:{y}px;width:{w}px;font-size:{fs}px;color:{c};{ex}">{t}</span>'
def vert(t,x,y,h,fs,c,fn='osw',ex=''): return f'<span class="vt" style="left:{x}px;top:{y}px;height:{h}px;font:{fs}px/1 {fn};color:{c};{ex}">{esc(t)}</span>'
STAT='<svg viewBox="0 0 20 40" fill="currentColor"><circle cx="10" cy="4" r="3.1"/><path d="M6 8.500h8l1.200 6-2.200 3.500.6 7-1 7h-5.200l-1-7 .6-7-2.200-3.500z"/><path d="M5 33h10v2.500H5zM3.500 36h13v4h-13z"/></svg>'
def mark(x,y,s,c,g): return f'<span class="mk0" style="left:{x}px;top:{y}px;width:{s}px;height:{s}px;background:{c};color:{g}">{STAT}</span>'
def vhs(c,g,x,y,w=34,kind=0): return f'<span class="vhs k{kind}" style="left:{x}px;top:{y}px;width:{w}px;--c:{c};--g:{g}">VHS</span>'
def num(z,w,y,kind,c=None):
    n=z['n']
    if not n: return ''
    if kind=='price': return f'<b class="st price" style="top:{y}px;left:{w/2-21}px;--r:{(-5,4,-3)[n%3]}deg"><em>{n}</em>expected</b>'
    if kind=='kind': return f'<b class="st kind" style="top:{y}px;left:{w/2-24}px;--r:{(-4,3,5)[n%3]}deg">EXPECTED<br>TO GET<em>{n}</em></b>'
    if kind=='gold': return f'<b class="st gold" style="top:{y}px;left:{w/2-22}px;--r:{(-9,7,12)[n%3]}deg"><svg viewBox="0 0 44 44"><path d="{BURST}" fill="#e9bd4f"/><circle cx="22" cy="22" r="17" fill="none" stroke="#7a5312" stroke-width=".8"/></svg><em>{n}</em></b>'
    return f'<b class="st red" style="top:{y}px;left:{w/2-20}px;--r:{(3,-4,6)[n%3]}deg"><em>{n}</em>expected</b>'
import math
BURST='M'+'L'.join(f'{22+(21.5 if i%2 else 18.8)*math.cos(i*math.pi/18):.1f} {22+(21.5 if i%2 else 18.8)*math.sin(i*math.pi/18):.1f}' for i in range(36))+'z'
STAR='M'+'L'.join(f'{50+(49 if i%2==0 else 24)*math.sin(i*math.pi/5):.1f} {52-(49 if i%2==0 else 24)*math.cos(i*math.pi/5):.1f}' for i in range(10))+'z'
def bar(w,h,seed,c='#1b1410'):
    r=np.random.default_rng(seed); y=0; s=''
    while y<h: a=r.choice([1,1.4,2,2.8]); s+=f'<path d="M0 {y:.1f}h{w}v{min(a,h-y):.1f}H0z"/>'; y+=a+r.choice([1,1.3,2])
    return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" fill="{c}">{s}</svg>'
no=lambda z:'%04d'%(z['i']*37%9000+1001)
last=lambda z:(z['d'] or ['Oscars'])[0]
def cutout(k,z,w,h,bottom):
    a=Image.open(io.BytesIO(base64.b64decode(k.split(',')[1]))); a=a.width/a.height; h=min(h,w*2/a); return f'<img class="ct" src="{k}" style="height:{h:.0f}px;bottom:{bottom}px">'
def cream(z): return mix('#f7ecd4',z['bg'],.07)
# ------- the kinds of box
def star(z):
    w=66; g=(cream(z),mix(z['bg'],'#ffffff',.5),cream(z),'#f3c93f')[(z['i']//2)%4]; c=z['bg'] if con(z['bg'],g)>3 else deep(z['bg'],.22); k=cut(z); red='#b3202c' if con(c,'#b3202c')>1.3 else c
    s=mark(18,10,30,c,g)+small('OSCARS<br>HOME VIDEO',0,43,w,6.4,'#2a1712')+f'<svg style="left:5px;top:56px;width:56px;height:58px" viewBox="0 0 100 102"><path d="{STAR}" fill="#e6b84a"/></svg>'+small('A film by<br>'+esc(last(z)).replace(' ','<br>',1),10,75,46,6.8,'#3b1708','line-height:7.4px;font-weight:600;transform:rotate(-6deg)')
    b=300 if k else 392; return w,g,s+T(z,6,120,w-12,b-(160 if k and z['n'] else 128),g,col=c if z['mono'] or not z['logo'] else None)+(cutout(k,z,w,H0-b+14,-3)+num(z,w,b-34,'gold') if k else num(z,w,380,'gold')),bool(k)
def wide(z):
    w=108; g=deep(z['bg'],.13); z=dict(z,cr=ink(z,g,z['cr']),am=ink(z,g,z['am'])); s=P(z['still'],9,12,90,92,'78% 40%' if z['sl']=='odyssey' else '50% 25%',ex='box-shadow:0 0 0 1px rgba(255,255,255,.5)'); s+=T(z,9,118,90,128,g,rot=0,words=True,max_=3)
    s+=small('WRITTEN BY AND DIRECTED BY'[15:]+'<br>'+esc(last(z)).upper(),9,250,90,6.6,z['cr'],'text-align:left;letter-spacing:.03em;white-space:nowrap')+f'<i style="left:9px;top:268px;width:90px;height:1px;background:{z["am"]}"></i>'
    s+=small('<br>'.join(esc(c) for c in z['cast'][:4]),9,274,90,7.6,z['cr'],'text-align:left;line-height:10px;opacity:.86'); s+=small(f'VHS&ensp;{no(z)}',9,322,90,9,z['am'],'text-align:left;font-family:osw')
    s+=(f'<span class="big" style="left:0;top:338px;width:{w}px;color:{z["am"]}">{z["n"]}</span>'+small('expected nomination'+'s'*(z['n']>1),0,398,w,7.6,z['cr'])) if z['n'] else mark(39,350,32,z['am'],g); return w,g,s,False
def name(z):
    w=58; who=(z['cast'] or z['d'] or ['Oscars'])[0]; k='#0d0b0c'; s=P(z['still'],0,0,w,150,'50% 22%','-webkit-mask:linear-gradient(#000 58%,transparent)')
    s+=vert(who.upper(),w/2+1,112,218,17,'#fff','osw')if 0 else f'<div class="fit" data-r="90" data-m="1" data-al="s" style="left:35px;top:112px;width:12px;height:206px"><span class="tx" style="font-family:osw;color:#fff">{esc(who.upper())}</span></div>'
    s+=T(z,8,112,21,206,k,col=ink(z,k,z['bg'] if con(z['bg'],k)>3.2 else None),fs=font(z) if not(z['logo'] and z['asp']>4) else None,al='s'); s+=num(z,w,326,'price') or small('Not for<br>resale',0,336,w,8,'#fff'); s+=f'<span class="mk0" style="left:{w/2-11}px;top:374px;width:22px;height:34px;color:#fff;border-radius:0">{STAT}</span>'; return w,k,s,False
def circ(z):
    w=66; g=z['bg']; c=z['am'] if con(z['am'],g)>3 else ink(z,g); s=f'<i style="left:0;top:0;width:{w}px;height:78px;background:{c}"></i>'+P(z['still'],8,14,50,50,'50% 25%','border-radius:50%')+small('A FILM BY<br><b>'+esc(last(z)).upper()+'</b>',2,84,w-4,6.6,ink(z,g,z['cr']),'line-height:8.4px')
    s+=T(z,6,108,38 if z['cast'] else w-12,238,g); s+=''.join(vert('  '.join(z['cast'][:3]).upper(),w-14,112,230,7,ink(z,g,z['cr']),'osw','letter-spacing:.05em') for _ in [0] if z['cast']); s+=num(z,w,350,'red') or small('Color',0,366,w,8,ink(z,g,z['cr'])); s+=vhs(g,ink(z,g,z['cr']),16,398,34,1); return w,g,s,False
def full(z):
    w=68; dk=lum(z['bg'])<.3; g=z['bg']; s=P(z['still'],0,0,w,H0,('50% 30%','42% 40%','58% 30%')[z['i']%3])+f'<i style="left:0;top:0;width:{w}px;height:{H0}px;background:linear-gradient({g}cc,{g}00 24%,{g}22 55%,{g}f2 86%)"></i>'
    s+=T(z,7,60,w-14,250,'#2a211d' if dk else '#d9d2c4',col=None if z['logo'] and not z['mono'] and z['asp']<9 else '#fff6e2' if dk else '#1c0f0b').replace('class="fit"','class="fit gl"' if dk else 'class="fit"'); c=ink(z,g,z['cr']); s+=mark(w/2-13,14,26,c,g); s+=num(z,w,330,'kind') or small('Be kind<br>please rewind',4,340,w-8,8.4,c); s+=vhs(c,g,17,398,34,0); return w,g,s,False
def label(z):
    w=62; k='#141113'; c=ink(z,k,z['bg'] if con(z['bg'],k)>3 else z['am']); s=small('VHS',0,12,w,17,c,'font-family:arch')+small('NO '+no(z),0,36,w,7.4,c)+T(z,5,54,w-10,246,k,col=c,fs='arch' if not z['logo'] or z['asp']<=2.4 else None,out=1.6 if len(z['f'])<10 else 0)
    s+=f'<b class="lb" style="left:{w/2-21}px;top:308px;--r:{(-1.5,2,1)[z["i"]%3]}deg">'+(f'<em>{z["n"]}</em><small>EXPECTED</small>' if z['n'] else '<small>PROPERTY OF<br>OSCARS VIDEO</small>')+bar(30,38,z['i'])+'</b>'; s+=mark(w/2-12,404-6,24,c,k); return w,k,s,False
def band(z):
    w=66; g=mix(z['bg'],'#ffffff',.62 if lum(z['bg'])<.35 else .3); c=deep(z['bg'],.24); c2='#b3202c' if con('#b3202c',g)>3.4 else c; s=P(z['still'],0,0,w,86)+f'<i style="left:0;top:86px;width:{w}px;height:30px;background:#f4c62f"></i>'+vhs('#c01a2b','#f4c62f',16,91,34,0)
    s+=T(z,6,126,w-26,216,g,col=c2 if z['mono'] or not z['logo'] else None)+vert((z['g'] or 'Film').upper(),w-13,128,212,7,c,'osw','letter-spacing:.08em'); s+=num(z,w,346,'red') or f'<svg style="left:17px;top:350px;width:32px;height:34px" viewBox="0 0 32 34">'+''.join(f'<path d="M0 {i*4.4}h32v{3.6-i*.4}H0z" fill="{c}"/>' for i in range(8))+'</svg>'; s+=small('OSCARS<br>VIDEO',0,398,w,7.6,c,'font-family:osw;line-height:9px'); return w,g,s,False
def worn(z):
    w=72; g=z['bg']; k=cut(z); c=ink(z,g,z['cr']); s=mark(w/2-13,12,26,c,g)+small('OSCARS HOME VIDEO',0,42,w,6,c); b=300 if k else 372; s+=T(z,5,56,w-10,204 if k else 310,g,fs=None); s+=cutout(k,z,w,138 if z['n'] else 150,20)+num(z,w,b-36,'price') if k else num(z,w,374,'gold'); s+=small(f'VHS {no(z)} HI-FI',0,418,w,6.6,c,'font-family:osw'); s+=f'<svg class="torn" style="left:0;top:{(66,140,96)[z["i"]%3]}px;width:{w}px;height:26px" viewBox="0 0 72 26"><path d="M0 3l7-2 5 4 8-1 4 5-6 4 1 5-9 1-4 5-6-2z" fill="#efe6d2" opacity=".85"/></svg>'; return w,g,s,bool(k)
def two(z):
    w=66; g=mix(z['bg'],'#ffffff',.45 if lum(z['bg'])<.3 else .12); s='#150d0c'; q=small('OSCARS<br><b style="font-size:6px">HOME VIDEO</b>',0,9,w,10,s,'font-family:arch;line-height:9px')+P(z['still'],7,32,52,64,ex='box-shadow:0 0 0 1px #150d0c')+T(z,6,104,w-12,190,g,col=s if z['mono'] or not z['logo'] else None,max_=1.8)+P(z['art'],7,302,52,64,'50% 32%','box-shadow:0 0 0 1px #150d0c')+vhs('#c01a2b',g,16,374,34,0)+small(f'{no(z)}<br>'+(f'<b>{z["n"]} EXPECTED</b>' if z['n'] else 'CLOSED CAPTIONED'),0,394,w,7.2,s,'line-height:8.6px'); return w,g,q,False
def ornate(z):
    w=84; k=cut(z); k=k if k and z['ca']<1 else None; lt=z['i']%3==0; g=mix('#f3dfae',z['bg'],.06) if lt else deep(z['bg'],.17); c='#1d1210' if lt else ink(z,g,z['am']); s=small('A VIDEOCASSETTE BY',0,10,w,6,c)+small('OSCARS',0,17,w,13,c,'font-family:abril')+f'<i style="left:7px;top:36px;width:70px;height:{398-36}px;border:1.2px solid {c};border-radius:3px"></i><i style="left:9.500px;top:38.500px;width:65px;height:{398-41}px;border:.6px solid {c};border-radius:2px"></i>'; s+=T(z,14,48,56,112 if k or z['still'] else 300,g,rot=0,words=True,max_=2.2,col=c if z['mono'] or not z['logo'] else None)
    s+=f'<i style="left:14px;top:176px;width:56px;height:206px;border-radius:28px 28px 0 0;background:{z["bg"] if lt else z["am"]}"></i>'+cutout(k,z,w*.92,214,57) if k else P(z['still'],14,170,56,170,'50% 30%','border-radius:28px 28px 0 0'); s+=(num(z,w,352,'gold')); s+=small(f'M{no(z)} HI-FI',0,404,w,8,c,'font-family:osw'); return w,g,s,bool(k)
def stripes(z):
    w=54; g='#17151a'; h=colorsys.rgb_to_hls(*rgb(z['bg']))[0]; q=[ '#%02x%02x%02x'%tuple(round(255*v) for v in colorsys.hls_to_rgb((h+d)%1,.58,.78)) for d in(-.1,-.04,.03,.1,.17)]; s=''.join(f'<i style="left:{6+i*8.4}px;top:0;width:8.4px;height:{70+i*14}px;background:{x};border-radius:0 0 4.2px 4.2px"></i>' for i,x in enumerate(q))+T(z,8,148,w-16,206,g,col='#fff6e2' if z['mono'] or not z['logo'] else None)
    s+=small(f'T-{z["t"] or "120"}',0,362,w,17,ink(z,g,q[2],q[3],q[1]),'font-family:arch')+small('HIGH GRADE',0,383,w,6.4,'#fff6e2')+vhs('#fff6e2',g,11,396,32,1)+(num(z,w,116-8,'gold') if z['n'] else ''); return w,g,s,False
def pattern(z):
    w=64; g=z['bg']; W=MO.world([z['g'] or 'Drama']); t=MO.W[W]['tex']; c=cream(z); i=deep(z['bg'],.2); s=f'<i style="left:0;top:0;width:{w}px;height:{H0}px;background:{MO.tex(W,z["am"])} 0 0/{t[0]*.72:.0f}px {t[1]*.72:.0f}px"></i><i style="left:7px;top:86px;width:{w-14}px;height:252px;background:{c};border-radius:3px;box-shadow:0 0 0 2px {g},0 0 0 3px {c}"></i>'+P(z['still'],7,14,w-14,62,ex=f'border-radius:3px;box-shadow:0 0 0 2px {g},0 0 0 3px {c}')
    s+=T(z,12,94,w-24,236,c,col=i if z['mono'] or not z['logo'] else None); s+=num(z,w,350,'red') or mark(w/2-15,352,30,c,i); s+=vhs(c,i,15,398,34,0); return w,g,s,False
KINDS=dict(star=star,wide=wide,name=name,circ=circ,full=full,label=label,band=band,worn=worn,two=two,ornate=ornate,stripes=stripes,pattern=pattern)
WISH=json.load(open('vhs/wish.json')) if os.path.exists('vhs/wish.json') else {}
def pick(zs):
    used={k:0 for k in KINDS}; last_=[]
    for z in zs:
        k=cut(z); c=[q for q in KINDS if q not in last_[-(3 if k and q in('star','worn','ornate') else 5):]]; low=bool(z['logo']) and z['asp']<=2.1; k=cut(z)
        def sc(q):
            s=used[q]*1.0
            if q in('star','worn','ornate') and not k: s+=2.4 if q!='ornate' else 1.2
            if k and q in('star','worn','ornate'): s-=3.2
            if q=='ornate' and z['logo'] and z['asp']>2.9: s+=4
            if low and q not in('wide','ornate'): s+=1.6
            if low and q in('wide','ornate'): s-=1.5
            if q in('wide',) and not low: s+=1.5
            if q=='name' and (not z['cast'] or re.search('nimated|ocument',z['g'] or '')): s+=9
            if q=='circ' and not z['d']: s+=2
            return s+int(hashlib.md5((q+z['sl']).encode()).hexdigest()[:3],16)/4096*.8
        q=WISH.get(z['sl']) or min(c,key=sc); z['k']=q; used[q]+=1; last_.append(q)
    return used
CSS='*{box-sizing:border-box}body{margin:0;background:transparent}'+''.join(f"@font-face{{font-family:{k};src:url({file('vhs/fonts/'+v+'-normal.woff2','x').replace('image/x','font/woff2')})}}" for k,v in FT.items())+f'''
.sp{{position:absolute;left:0;height:{H0}px;overflow:hidden;font-family:osw;border-radius:1.5px}}.sp>*{{position:absolute}}.p{{background-size:cover}}.fit{{display:flex;align-items:center;justify-content:center}}.fit>*{{flex:none;transform-origin:50% 50%}}.tx{{font-size:60px;line-height:1;white-space:nowrap;text-align:center}}.w1{{display:inline-block}}.gl{{filter:drop-shadow(0 0 3px rgba(0,0,0,.55))}}
.sm{{text-align:center;font-family:osw;font-weight:400;line-height:1.15}}.vt{{writing-mode:vertical-rl;white-space:pre;overflow:hidden}}.mk0{{border-radius:50%;display:flex;align-items:center;justify-content:center}}.mk0 svg{{height:74%;display:block}}
.vhs{{text-align:center;font:13px/17px arch;letter-spacing:-.03em;background:var(--c);color:var(--g)}}.vhs.k1{{background:none;color:var(--g);border:1.4px solid var(--g);border-radius:9px;line-height:15px;font-size:11px}}
.st{{transform:rotate(var(--r));text-align:center;font-family:osw;box-shadow:0 1px 2px rgba(0,0,0,.45);color:#2a1712;font-weight:400;z-index:3}}.st em{{display:block;font-style:normal}}.price{{width:42px;height:36px;background:#fbf8ef;font-size:6.6px;line-height:8px;padding-top:2px;border-radius:2px}}.price em{{font:21px/22px type;color:#33408f}}.red{{width:40px;height:40px;border-radius:50%;background:#d9202e;color:#fff;font-size:6.2px;line-height:7px;padding-top:5px}}.red em{{font:20px/20px arch}}.kind{{width:48px;height:56px;background:#fdfbf3;font-size:7.4px;line-height:8.6px;padding-top:5px;border-radius:9px;border:1.4px solid #1d1210}}.kind em{{font:25px/24px arch;color:#1d1210;margin-top:1px}}.gold{{width:44px;height:44px;box-shadow:none;filter:drop-shadow(0 1px 1.5px rgba(0,0,0,.5))}}.gold svg{{position:absolute;inset:0}}.gold em{{position:relative;font:19px/44px abril;color:#4a2f06}}
.big{{text-align:center;font:62px/60px bebas}}.ct{{left:50%;transform:translateX(-50%);max-width:none;filter:drop-shadow(0 0 3px rgba(0,0,0,.25))}}.lb{{width:42px;padding:5px 6px 6px;background:#d8bd8e;color:#1b1410;transform:rotate(var(--r));text-align:center;font-weight:400;box-shadow:0 1px 2px rgba(0,0,0,.5);z-index:3}}.lb em{{display:block;font:24px/24px type}}.lb small{{display:block;font:6.4px/8px osw;margin-bottom:4px}}.lb svg{{display:block}}
.ht{{background:radial-gradient(circle,rgba(0,0,0,.42) .5px,transparent .75px) 0 0/2px 2px,radial-gradient(circle,rgba(255,255,255,.2) .5px,transparent .8px) 1px 1px/2px 2px;mix-blend-mode:overlay}}.wr{{inset:0;background-size:100% 100%;z-index:5}}.sd{{inset:0;z-index:6;background:linear-gradient(90deg,rgba(0,0,0,.38),rgba(255,255,255,.17) 7%,rgba(255,255,255,.04) 20%,rgba(255,255,255,0) 74%,rgba(0,0,0,.3)),linear-gradient(rgba(255,255,255,.12),transparent 2%,transparent 96%,rgba(0,0,0,.35))}}.nt{{left:50%;bottom:0;width:58%;height:11px;transform:translateX(-50%);border-radius:50% 50% 0 0/100% 100% 0 0;background:#0a0808;z-index:7}}'''
JS='''const P=document.querySelectorAll('.fit');document.fonts.ready.then(async()=>{await Promise.all([...document.fonts].map(f=>f.load()));for(const e of P){const c=e.firstElementChild,r=+e.dataset.r,W=e.offsetWidth,H=e.offsetHeight,L=r?H:W,T=r?W:H,m=+e.dataset.m;
if(c.dataset.a){const a=+c.dataset.a;let w=Math.min(L,T*a),h=w/a;if(!r&&0)0;c.style.display='block';c.style.width=w+'px';c.style.height=h+'px';let k=Math.min(m,T/h,1.22);c.style.transform=(r?'rotate(90deg) ':'')+'scaleY('+k+')';if(e.dataset.al==='s')c.style.translate='0 '+(-(H-w)/2)+'px';continue}
if(c.classList.contains('ws')){const ws=[...c.querySelectorAll('.w1')];c.style.lineHeight='.98';let tot=0;ws.forEach(x=>{x.style.fontSize=Math.min(150,60*L/x.offsetWidth)+'px';x.style.lineHeight='.92'});if(c.offsetHeight>T){const k=T/c.offsetHeight;ws.forEach(x=>x.style.fontSize=parseFloat(x.style.fontSize)*k+'px')}c.querySelectorAll('br').forEach(b=>b.remove());ws.forEach(x=>x.style.display='block');const k=Math.min(m*.6,T/c.offsetHeight);c.style.transform='scaleY('+Math.max(1,k)+')'+(c.offsetHeight>T?' scale('+T/c.offsetHeight+')':'');continue}
const cs=document.createElement('canvas').getContext('2d'),s=getComputedStyle(c);cs.font='60px '+s.fontFamily;const M=cs.measureText(c.textContent),ink=M.actualBoundingBoxAscent+M.actualBoundingBoxDescent,w=c.offsetWidth;let k=Math.min(L/w,T/ink*1),ky=Math.min(m,T/(ink*k));const mid=(M.actualBoundingBoxAscent-M.actualBoundingBoxDescent)/2,base=(M.fontBoundingBoxAscent-M.fontBoundingBoxDescent)/2,sh=mid-base;c.style.transform=(r?'rotate(90deg) ':'')+'scale('+k+','+k*ky+') translateY('+sh+'px)';if(e.dataset.al==='s')c.style.translate='0 '+(-(H-w*k)/2)+'px'}window.OK=1})'''
def order():
    import movies as MV; return MV.L
if __name__=='__main__':
    only=set(sys.argv[1].split(',')) if len(sys.argv)>1 else None; L=order(); zs=[]
    for i,x in enumerate(L):
        if x['f'] not in M and x['f'] not in('The Odyssey','The Debut'): continue
        z=info(x['f']); z['n']=x['n']; z['i']=i; zs.append(z)
    sys.modules['spines']=sys.modules['__main__']; import tapes as TP; miss=[z['sl'] for z in zs if z['sl'] not in TP.A and z['f'] in F.ID]; print(len(zs),'no design of its own:',miss); WR=[wear(int(w*2.25),990,i) for i,w in enumerate((62,66,68,72,76,84,96))]; os.makedirs('vhs/sp',exist_ok=True); os.makedirs('vhs/h',exist_ok=True); out={}
    for z in zs:
        w,g,s,_=TP.A.get(z['sl'],TP.generic)(z); out[z['f']]=dict(sl=z['sl'],w=w,bg=g)
        if only and z['sl'] not in only: continue
        open(f"vhs/h/{z['sl']}.html",'w').write(f'<!DOCTYPE html><meta charset="utf-8"><style>{CSS}</style><div class="sp" style="width:{w}px;background:{g}">{s}<i class="wr" style="background-image:url({WR[z["i"]%7]})"></i><i class="sd"></i><i class="nt"></i></div><script>{JS}</script>')
    json.dump(out,open('vhs/sp.json','w'),ensure_ascii=False)
    open('tools/spines.js','w').write("const {chromium}=require('playwright'),fs=require('fs');(async()=>{const S=Object.values(JSON.parse(fs.readFileSync('vhs/sp.json'))),q=process.argv[2]?process.argv[2].split(','):0,L=S.filter(x=>!q||q.includes(x.sl)),b=await chromium.launch();let i=0;await Promise.all([0,1,2,3].map(async()=>{const c=await b.newContext({viewport:{width:120,height:440},deviceScaleFactor:2.25});for(;i<L.length;){const x=L[i++],p=await c.newPage();p.on('pageerror',e=>console.log(x.sl,e.message));await p.goto('file://'+process.cwd()+'/vhs/h/'+x.sl+'.html');await p.waitForFunction(()=>window.OK,{timeout:9000}).catch(()=>console.log('slow',x.sl));await p.screenshot({path:'vhs/sp/'+x.sl+'.png',clip:{x:0,y:0,width:x.w,height:440},omitBackground:true});await p.close()}}));await b.close()})()")
    subprocess.run(['node','tools/spines.js']+([sys.argv[1]] if only else []),check=True)
    import glob
    for z in zs:
        p=f"vhs/sp/{z['sl']}.png"
        if os.path.exists(p): Image.open(p).convert('RGB').save(p[:-3]+'webp',quality=80,method=5); os.remove(p)
    print(round(sum(os.path.getsize(p) for p in glob.glob('vhs/sp/*.webp'))/1e6,2),'MB')
    fs=[f"vhs/sp/{z['sl']}.webp" for z in zs]; R=[]; row=[]; W=0
    for p in fs:
        im=Image.open(p); im=im.resize((im.width*600//990,600),3)
        if W+im.width>1560: R.append(row); row=[]; W=0
        row.append(im); W+=im.width+2
    R.append(row)
    for k in range(0,len(R),2):
        O=Image.new('RGB',(1560,1210),'#222'); 
        for j,r in enumerate(R[k:k+2]):
            x=0
            for im in r: O.paste(im,(x,j*608)); x+=im.width+2
        O.save(f'vhs/sheet-{k//2}.png')
    print(len(R),'rows')
