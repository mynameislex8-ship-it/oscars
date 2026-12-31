"three ways to show the movies as video tapes -> vhs/A.png B.png C.png"
import sys,json,io,base64,os,html; sys.path.insert(0,'tools')
import numpy as np, films as F, one, home as H
from PIL import Image,ImageFilter
rng=np.random.default_rng(4)
def wear(w,h,seed,n=1):
    "scuffed edges, creases and dust, see-through"
    r=np.random.default_rng(seed); y,x=np.mgrid[0:h,0:w]; e=np.minimum(np.minimum(x,w-1-x),np.minimum(y,h-1-y)).astype(float)
    def nz(s):
        t=Image.fromarray((r.random((max(2,h//s),max(2,w//s)))*255).astype(np.uint8)).resize((w,h),Image.BICUBIC); return np.asarray(t,float)/255
    a=np.clip((nz(3)*.6+nz(9)*.6-.45-e/7),0,1)*1.6
    a+=np.clip(nz(26)*nz(2)-.62,0,1)*.9
    for _ in range(5):
        x0=r.integers(0,w); y0=r.integers(0,h); L=r.integers(20,110); d=np.abs(x-x0-(y-y0)*r.uniform(-.06,.06)); a+=np.where((d<.8)&(y>y0)&(y<y0+L),r.uniform(.08,.25),0)
    o=np.zeros((h,w,4)); o[...,:3]=(255,248,232); o[...,3]=np.clip(a,0,.85)*255; b=io.BytesIO(); Image.fromarray(o.astype(np.uint8),'RGBA').save(b,'WEBP',quality=70); return F.uri(b.getvalue())
WV=[wear(140,640,i) for i in range(5)]; WH=[wear(760,150,20+i) for i in range(5)]
esc=html.escape; MAP=json.load(open('home/films-map.json')); N={}
for c in F.D:
    for i in c['p']: N[i['f']]=N.get(i['f'],0)+1
def film(f):
    j=json.load(open(f'{F.O}/{F.SL[f]}.json')); k=F.CACHE[f]; L=k['L']; asp=0
    if j['logo']: im=Image.open(io.BytesIO(base64.b64decode(j['logo'].split(',')[1]))); asp=im.width/im.height
    m=F.M.get(f) or {}; return dict(f=f,art=j['art'],still=j['still'] or j['art'],logo=j['logo'],asp=asp,L=L,n=N.get(f,0),g=F.G.get(f) or F.genre(m.get('genre') or []),t=(m.get('runtime') or '').replace(' min',''),d=(m.get('director') or [''])[0])
T=[film(f) for f in ('La Bola Negra','Wild Horse Nine','Dune: Part Three','Possible Love','Digger','The Invite','Mouse','Project Hail Mary','Club Kid','Wuthering Heights','Fjord','Hoppers','Minotaur','Musk','Toy Story 5','The Devil Wears Prada 2','Primetime','Forgotten Island','Backrooms','Wildwood','Werwulf','Coward')]
W=lambda t:one.W(t)
def title(z,L,th,vert):
    "lettering of the film when it is long enough, else its name in the app's own letters"
    if z['logo'] and z['asp']>2.7:
        w=min(L,th*z['asp']); h=w/z['asp']; q=f'<img src="{z["logo"]}" style="width:{w:.0f}px;height:{h:.0f}px">'
    else:
        t=z['f']; fs=min(th*1.0,L/(len(t)*.4)); q=f'<span style="font:700 {fs:.0f}px/1 Fr,serif;letter-spacing:-.015em;color:{z["L"]["am"] if fs>22 else z["L"]["cr"]};white-space:nowrap">{esc(t)}</span>'
    return f'<div class="ti" style="{"transform:translate(-50%,-50%) rotate(90deg);" if vert else "transform:translate(0,-50%);left:0;"}">{q}</div>'
bar=lambda s:'<svg viewBox="0 0 44 20" width="44" height="20">'+''.join(f'<path d="M{x} 0v20" stroke="#1b1410" stroke-width="{w}"/>' for x,w in zip(range(2,44,3),[1,2,1,1.6,.8,2,1,1.8,.9,1.2,2,.8,1.6,1,2]))+'</svg>'
def spine(z,i,w,h,big=1):
    L=z['L']; tag=z['n']>0; v=i%4; v=0 if v==3 and tag else v; v=2 if v==1 and tag else v; ph=round(w*(.92 if h<300 else 1.12)); top=26; s=''
    if v in(0,3): s+=f'<i class="p" style="left:5px;right:5px;top:{top}px;height:{ph}px;background-image:url({z["still"]})"></i>'
    if v==1: s+=f'<i class="p" style="left:0;right:0;bottom:0;height:{round(h*.42)}px;background-image:url({z["art"]});background-position:50% 30%;-webkit-mask:linear-gradient(transparent,#000 45%)"></i>'
    if v==3: s+=f'<i class="p" style="left:5px;right:5px;bottom:46px;height:{round(ph*.8)}px;background-image:url({z["art"]})"></i>'
    a=top+(ph+10 if v in(0,3) else 6); b=h-((96 if tag else 42) if v in(0,2) else round(h*.3) if v==1 else 56+round(ph*.8)); s+=f'<div style="position:absolute;left:0;right:0;top:{a}px;height:{b-a}px">{title(z,b-a-6,w-16,1)}</div>'
    n=f'<b class="st" style="--r:{[-4,3,-2,5][i%4]}deg">{z["n"]}<small>expected</small></b>' if tag else ''
    return f'<div class="sp" style="width:{w}px;height:{h}px;background:{L["bg"]};color:{L["cr"]}">{s}<span class="hi">{"HI-FI" if i%3 else "OSCARS"}</span><span class="vh" style="color:{L["bg"] if v!=1 else "#fff"};background:{L["cr"] if v!=1 else "rgba(0,0,0,.45)"}">VHS</span>{n}<i class="w" style="background-image:url({WV[i%5]})"></i><i class="sh"></i></div>'
def lying(z,i,h):
    L=z['L']; v=i%3; iw=round(h*1.25); s=f'<i class="p" style="{"right" if v==1 else "left"}:10px;top:7px;bottom:7px;width:{iw}px;background-image:url({z["still"]})"></i>'; l,r=(20,iw+20) if v==1 else (iw+22,16); room=358-l-r-(52 if z['n'] else 34)
    x=f'<b class="st ly" style="--r:{[-5,4,-3][i%3]}deg;{"right:"+str(iw+16)+"px" if v==1 else "right:14px"}">{z["n"]}</b>' if z['n'] else ''
    return f'<div class="ly" style="height:{h}px;background:{L["bg"]};color:{L["cr"]};margin-left:{[0,7,2,11,4,0,9][i%7]}px">{s}<div style="position:absolute;left:{l}px;top:0;bottom:16px;width:{room}px">{title(z,room,h*.46,0)}</div><span class="g" style="left:{l}px">{esc(z["g"])}</span>{x}<i class="w" style="background-image:url({WH[i%5]})"></i><i class="sh"></i></div>'
nav=H.NAV.replace('class="on" aria-current="page"','').replace('<a href="Movies.dc.html"','<a class="on" href="Movies.dc.html"')
import re; src=open('app/screens/movies.html').read(); css=re.search(r'<style>(.*?)</style>',src,re.S)[1]; nav=re.search(r'<nav.*?</nav>',src,re.S)[0]
wood='repeating-linear-gradient(91deg,rgba(0,0,0,.10) 0 1px,transparent 1px 7px,rgba(255,220,160,.05) 7px 8px,transparent 8px 19px),linear-gradient(#5d3219,#3d1d0d)'
CSS=css+f'''#app{{width:390px;height:844px;position:relative;overflow:hidden;background:#1d0e08}}
.sp{{position:relative;flex:none;overflow:hidden;border-radius:2px;box-shadow:-3px 0 5px rgba(0,0,0,.35)}}.p{{position:absolute;background-size:cover;background-position:50% 22%}}.w,.sh{{position:absolute;inset:0;background-size:100% 100%}}.sp .sh{{background:linear-gradient(90deg,rgba(0,0,0,.4),rgba(255,255,255,.16) 9%,rgba(255,255,255,0) 26% 78%,rgba(0,0,0,.36))}}
.ti{{position:absolute;left:50%;top:50%}}.ti img{{display:block}}.hi{{white-space:nowrap;position:absolute;left:0;right:0;top:8px;text-align:center;font:600 9.5px/12px Jost,sans-serif;letter-spacing:.06em}}.vh{{position:absolute;left:50%;transform:translateX(-50%);bottom:14px;padding:1px 6px;font:800 13px/18px Jost,sans-serif;letter-spacing:.02em;border-radius:2px}}
.st{{position:absolute;left:50%;bottom:44px;transform:translateX(-50%) rotate(var(--r));background:#f6efdd;color:#a51c2c;font:700 24px/22px Fr,serif;text-align:center;padding:5px 6px 4px;border-radius:2px;box-shadow:0 1px 3px rgba(0,0,0,.4);min-width:38px}}.st small{{display:block;font:500 8.5px/10px Jost,sans-serif;color:#2a1810}}
.ly{{position:relative;width:366px}}.gx .ly{{overflow:hidden;border-radius:3px;box-shadow:0 5px 7px -2px rgba(0,0,0,.6)}}.ly .sh{{background:linear-gradient(rgba(255,255,255,.2),rgba(255,255,255,0) 14% 72%,rgba(0,0,0,.42))}}.g{{position:absolute;bottom:9px;font:500 12.5px/16px Jost,sans-serif}}.st.ly{{position:absolute;left:auto;width:auto;top:50%;bottom:auto;transform:translateY(-50%) rotate(var(--r));font-size:28px;line-height:28px;padding:6px 6px 5px;border-radius:2px;margin:0}}
.sf{{height:18px;background:{wood};box-shadow:inset 0 2px 0 rgba(255,210,150,.25),0 12px 18px rgba(0,0,0,.65);position:relative;z-index:2}}.rw{{display:flex;align-items:flex-end;padding:0 0 0 14px;gap:1px;background:linear-gradient(rgba(0,0,0,.62),rgba(0,0,0,.18) 30%,rgba(0,0,0,.35))}}
.bk{{position:absolute;inset:0;background:{wood};filter:brightness(.62)}}h1.m{{margin:0;font:300 40px/44px Fr,serif;letter-spacing:-.02em;color:#fff3dc}}h1.m strong,h2.k strong{{font-weight:800}}h2.k{{margin:0;font:300 23px/28px Fr,serif;color:#fff3dc}}.fi{{display:flex;gap:8px;overflow:hidden}}.fi span{{flex:none;height:38px;padding:0 15px;border-radius:19px;border:1px solid rgba(240,213,140,.45);font:500 15px/36px Jost,sans-serif;color:#f5ecd8}}.fi .o{{background:#f0d58c;color:#2b1409}}'''
chips='<div class="fi"><span class="o">All</span><span>Drama</span><span>Comedy</span><span>Animated</span><span>Shorts</span></div>'; se='<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#fff3dc" stroke-width="2" stroke-linecap="round"><circle cx="10.500" cy="10.500" r="6.500"/><path d="M15.500 15.500L21 21"/></svg>'
top=f'<div style="position:relative;z-index:3;padding:46px 18px 14px"><div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:12px"><h1 class="m">All <strong>movies</strong></h1>{se}</div>{chips}</div>'
wd=[62,54,68,56,72,58,64,54,60,66]
def row(z,o,h): return '<div class="rw">'+''.join(spine(t,i+o,wd[(i+o)%10],h-[0,6,0,10,3,0,8][(i+o)%7]) for i,t in enumerate(z))+'</div><div class="sf"></div>'
lab=lambda a,b:f'<div style="position:relative;z-index:3;padding:11px 18px 8px;display:flex;justify-content:space-between;align-items:baseline;background:rgba(0,0,0,.18)"><h2 class="k">{a} <strong>{b}</strong></h2></div>'
A=f'<div class="bk"></div>{top}<div style="position:relative">{lab("Most","expected")}{row([T[0],T[1],T[2],T[4],T[7],T[3],T[5]],0,276)}{lab("More on the","shelf")}{row([T[12],T[14],T[13],T[15],T[16],T[17],T[18]],1,270)}</div>'
B=f'<div class="bk"></div>{top}<div class="gx" style="position:relative;padding:0 6px;display:flex;flex-direction:column;gap:2px">'+''.join(lying(t,i,[78,72,84,74,80][i%5]) for i,t in enumerate([T[0],T[1],T[7],T[10],T[8],T[9],T[14],T[11],T[13]]))+'</div>'
z=T[0]; cover=f'''<div style="position:absolute;left:50px;top:170px;width:290px;height:404px;perspective:1300px"><div style="position:absolute;inset:0;transform-style:preserve-3d;transform:rotateY(24deg) rotateZ(-1deg)"><div style="position:absolute;left:62px;top:0;width:252px;height:404px;background:url({z['art']}) 50% 30%/cover;border-radius:2px;overflow:hidden;outline:1px solid transparent;-webkit-mask:linear-gradient(#000,#000);box-shadow:26px 30px 44px rgba(0,0,0,.65)"><i class="w" style="background-image:url({WV[1]})"></i><b class="st" style="--r:7deg;left:auto;right:14px;bottom:16px;transform:rotate(7deg);font-size:46px;line-height:42px;padding:8px 11px 7px">12<small style="font-size:12px;line-height:14px">expected<br>nominations</small></b></div><div style="position:absolute;left:0;top:0;transform-origin:100% 50%;transform:rotateY(-68deg)">{spine(z,2,62,404)}</div></div></div>'''
C=f'<div class="bk"></div>{top}<div style="position:absolute;left:0;right:0;top:158px"><div class="rw" style="padding:0;margin-left:-14px;gap:2px">'+''.join(spine(t,i+1,[60,66,56,64,60,58,64][i],430-[0,7,0,4,9,0,5][i]).replace('class="sp" style="','class="sp" style="filter:brightness(.42) saturate(.8);') for i,t in enumerate([T[9],T[3],T[8],T[2],T[15],T[13],T[6]]))+f'</div><div class="sf"></div></div>{cover}<div style="position:absolute;left:20px;right:20px;top:628px;display:flex;justify-content:space-between;align-items:center;color:#fff3dc"><div><h2 class="k" style="font-size:32px;line-height:36px">La Bola <strong>Negra</strong></h2><span style="font:400 15px/22px Jost,sans-serif;color:#e8cfa8">Epic queer drama, 2h 39m</span></div><span style="height:48px;padding:0 20px;border-radius:24px;background:#f0d58c;color:#2b1409;font:500 16px/48px Jost,sans-serif">Open movie</span></div><p style="position:absolute;left:0;right:0;top:708px;text-align:center;margin:0;font:400 14px/20px Jost,sans-serif;color:#c9a980">Swipe along the shelf</p>'
for k,h in dict(A=A,B=B,C=C).items(): open(f'vhs/{k}.html','w').write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div id="app">{h}{nav}</div></body></html>')
import subprocess; open('tools/vhs.js','w').write("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();for(const k of 'ABC'){const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2});await p.goto('file://'+process.cwd()+'/vhs/'+k+'.html');await p.waitForTimeout(900);await p.screenshot({path:'vhs/'+k+'.png'})}await b.close()})()"); subprocess.run(['node','tools/vhs.js'],check=True)
O=Image.new('RGB',(3*800,1688),'#000')
for i,k in enumerate('ABC'): O.paste(Image.open(f'vhs/{k}.png'),(i*810,0))
O.save('vhs/all.png')
