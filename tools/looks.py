import sys,io,base64; sys.path.insert(0,'tools'); import motif as m
from PIL import Image,ImageFilter
def frames(path,n=4,ratio=1.5):
    "pick n lively, non-overlapping close-ups from any poster"
    im=Image.open(path).convert('RGB'); W,H=im.size; w=int(W*.5); h=int(w/ratio)
    e=im.convert('L').filter(ImageFilter.FIND_EDGES).resize((100,int(100*H/W))); g=e.load(); k=100/W; got=[]; C=[]
    for y in range(int(H*.17),int(H*.80)-h,int(H*.03)):
        for x in range(int(W*.02),W-w,int(W*.06)):
            s=sum(g[i,j] for i in range(int(x*k),int((x+w)*k),2) for j in range(int(y*k),min(e.size[1],int((y+h)*k)),2)); C.append((s,x,y))
    for s,x,y in sorted(C,reverse=True):
        if all(max(0,min(x,a)+w-max(x,a))*max(0,min(y,b)+h-max(y,b))<.22*w*h for a,b in got): got.append((x,y))
        if len(got)==n: break
    out=[]
    for x,y in sorted(got,key=lambda p:p[1]):
        b=io.BytesIO(); im.crop((x,y,x+w,y+h)).resize((480,int(480/ratio)),Image.LANCZOS).save(b,'JPEG',quality=80); out.append('data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode())
    return out
F={'o':dict(world='sea',poster='assets/dcab9638_3e881d1b.jpeg',genre='Epic · Action · Fantasy',short='Epic fantasy',bg='#2b0f0a',amber='#ffc06a',muted='#e0b9a0',line='#7a3b22',n=17,s=7),
 'd':dict(world='stage',poster='assets/501ab8a7_b277bd04.opt.jpg',genre='Musical · Comedy · Drama',short='Musical comedy',bg='#5c0f12',amber='#ffd978',muted='#f2c4bd',line='#a8434a',n=6,s=3)}
def fade(rgb,a=0): return 'linear-gradient(180deg, '+', '.join(f'rgba({rgb},{(k/12)**2*(3-2*k/12):.3f}) {a+(100-a)*k/12:.1f}%' for k in range(13))+')'
def poster(t,f):
    def r(a,b):
        nonlocal t; assert t.count(a)==1,(t.count(a),a[:90]); t=t.replace(a,b)
    i=t.index('<div style="position: absolute; left: 0; top: 346px'); j=t.index('</div>',i)+6; w,tx=f['world'],m.W[f['world']]['tex']; bw=m.W[f['world']]['band'][0]
    rgb=','.join(str(int(f['bg'][k:k+2],16)) for k in(1,3,5))
    t=t[:i]+(f'<div style="position: absolute; left: 0; top: 320px; width: 390px; height: 147px; pointer-events: none; background: {fade(rgb)}"></div>'
     f'<div aria-hidden="true" style="position: absolute; left: 0; top: 451px; width: 390px; height: 393px; pointer-events: none; background-color: {f["bg"]}"></div>'
     f'<div aria-hidden="true" style="position: absolute; left: 0; top: 540px; width: 390px; height: 304px; opacity: .09; pointer-events: none; background-image: {m.tex(w,f["amber"])}; background-size: {tx[0]}px {tx[1]}px; -webkit-mask-image: linear-gradient(180deg, transparent, #000 45%); mask-image: linear-gradient(180deg, transparent, #000 45%)"></div>')+t[j:]
    r(f'top: 716px; height: 60px; border-top: 1px solid {f["line"]};','top: 720px; height: 58px;')
    r('  <nav style="position: absolute',f'  <div aria-hidden="true" style="position: absolute; left: {(390-int(342/(bw*12/14))*bw*12/14)/2:.1f}px; top: 709px; width: {int(342/(bw*12/14))*bw*12/14:.1f}px; height: 12px; pointer-events: none; background-image: {m.band(w,f["amber"])[0]}; background-size: {bw*12/14:.3f}px 12px; background-repeat: repeat-x"></div>\n  <nav style="position: absolute')
    r('left:24px;right:24px;top:548px','left:24px;right:24px;top:541px')
    n=t.count('· United States'); assert n>=1; t=t.replace('· United States','· United States · '+f['short']); r("text-transform: uppercase; color: %s\">{{ film.meta }}"%f['amber'],"white-space: nowrap; text-transform: uppercase; color: %s\">{{ film.meta }}"%f['amber'])
    return compact(t,f)
G=88 # height handed from the nominations block to the picture
def compact(t,f):
    import re
    def r(a,b,c=1):
        nonlocal t; assert t.count(a)==c,(t.count(a),a[:90]); t=t.replace(a,b)
    d=f['world']=='stage'
    r('width: 390px; height: 466px; overflow: hidden',f'width: 390px; height: {466+G}px; overflow: hidden')
    if d: r('width: 450px; max-width: none; height: auto; margin: -66px 0 0 -30px','width: 488px; max-width: none; height: auto; margin: -70px 0 0 -49px')
    else: r('width: 450px; max-width: none; height: auto; margin: -56px 0 0 -30px','width: 474px; max-width: none; height: auto; margin: -50px 0 0 -42px')
    r('top: 320px; width: 390px; height: 147px',f'top: 336px; width: 390px; height: 194px')
    r('top: 451px; width: 390px; height: 393px',f'top: 529px; width: 390px; height: 315px'); r('top: 540px; width: 390px; height: 304px',f'top: 440px; width: 390px; height: 404px')
    r('top: 454px; text-align: center',f'top: {454+G}px; text-align: center'); r('top: 522px; text-align: center',f'top: {522+G+10}px; text-align: center')
    if d: r('top: 475px; width: 220px',f'top: {475+G+4}px; width: 220px')
    else: r('top: 483px; width: 342px',f'top: {483+G+3}px; width: 342px')
    i=t.index('left:24px;right:24px;top:541px'); j=t.index('</a>',i); b=t[i:j]
    def q(a,z):
        nonlocal b; assert a in b,a; b=b.replace(a,z)
    q('top:541px','top:658px'); q('height:170px','height:112px'); q('padding:4px 0 8px','padding:0'); q('gap:22px','gap:20px' if not d else 'gap:28px')
    q('font-size:150px;line-height:112px;height:120px','font-size:92px;line-height:68px;height:70px')
    m_=re.search(r'<div style="[^"]*font-size:25px[^"]*">expected nominations</div>',b); assert m_; b=b.replace(m_[0],'')
    k=b.index('</div>',b.index('font-size:92px'))+6
    b=b[:k]+'<div style="font-family:\'Instrument Serif\',serif;font-size:15.5px;line-height:18px;margin:5px 0 3px;white-space:nowrap">expected nominations</div>'+b[k:]
    q('font-size:19px','font-size:17px'); q('line-height:23px','line-height:22.4px'); q('font-size:14px;font-style:italic','font-size:13.4px;font-style:italic;line-height:18px')
    r('top: 709px;','top: 724px;'); r('top: 720px; height: 58px;','top: 738px; height: 52px;')
    r('top: 784px; display: flex','top: 790px; display: flex')
    return t[:i]+b+t[j:]
def tally(f,n):
    s=28 if n<=9 else 25; return f'<div aria-hidden="true" style="width: {min(n,9 if n>9 else n)*(s+6)}px; max-width: 100%; height: {(s+6)*(1 if n<=9 else 2)}px; margin: 6px 0 8px; display: flex; flex-wrap: wrap; gap: 6px">'+''.join(f'<span style="width: {s}px; height: {s}px; flex: none; background-image: {m.icon(f["world"],f["amber"],s,1.6)}"></span>' for _ in range(n))+'</div>'
def detail(t,f):
    import re
    t,c=re.subn(r'<div style="([^"]*)">DETAILS</div>',r'<div style="\1; pointer-events: none">DETAILS</div>',t); assert c==1
    def r(a,b,c=1):
        nonlocal t; assert t.count(a)==c,(t.count(a),a[:90]); t=t.replace(a,b)
    w=f['world']; rgb=','.join(str(int(f['bg'][k:k+2],16)) for k in(1,3,5)); d=w=='stage'
    if d: r('width: 390px; height: 200px; overflow: hidden','width: 390px; height: 240px; overflow: hidden'); r('margin: 0 0 0 -89px','margin: -8px 0 0 -89px')
    else: r('width: 390px; height: 200px; display: block"><img','width: 390px; height: 240px; display: block"><img'); r('width: 390px; height: 200px; object-fit: cover; object-position: 0 24%','width: 390px; height: 240px; object-fit: cover; object-position: 0 27%')
    i=t.index('<div style="position: absolute; left: 0; top: 0; width: 390px; height: 202px'); j=t.index('</div>',i)+6; tx=m.W[w]['tex']
    t=t[:i]+(f'<div style="position: absolute; left: 0; top: 0; width: 390px; height: 240px; pointer-events: none; background: linear-gradient(180deg, rgba({rgb},.86) 0%, rgba({rgb},.5) 24%, rgba({rgb},0) 44%)"></div><div style="position: absolute; left: 0; top: 104px; width: 390px; height: 137px; pointer-events: none; background: {fade(rgb)}"></div>'
      f'<div aria-hidden="true" style="position: absolute; left: 0; top: 170px; width: 390px; height: 674px; opacity: .09; background-position: 0 {270%tx[1]}px; pointer-events: none; -webkit-mask-image: linear-gradient(180deg, transparent, #000 110px); mask-image: linear-gradient(180deg, transparent, #000 110px); background-image: {m.tex(w,f["amber"])}; background-size: {tx[0]}px {tx[1]}px"></div>')+t[j:]
    r('top: 134px; margin: 0; text-align: center','top: 230px; margin: 0; text-align: center'); r('top: 201px; text-align: center; font-size: 13px','top: 292px; text-align: center; font-size: 13px')
    ic=f'<span aria-hidden="true" style="width: 24px; height: 24px; flex: none; background-image: {m.icon(w,f["amber"],24,1.5)}"></span>'
    r('<div style="position: absolute; left: 0; right: 0; top: 231px; bottom: 0;',f'<div style="position: absolute; left: 0; right: 0; top: 313px; height: 28px; display: flex; align-items: center; justify-content: center; gap: 12px; font-family: \'Instrument Serif\', serif; font-style: italic; font-size: 21px; line-height: 28px">{ic}<span>{f["genre"]}</span>{ic}</div>\n  <div style="position: absolute; left: 0; right: 0; top: 352px; bottom: 0;')
    # border drawn from the film's own pattern
    i=t.index('<svg width="288" height="14"'); j=t.index('</svg>',i)+6; bw=m.W[w]['band'][0]
    t=t[:i]+f'<div aria-hidden="true" style="height: 14px; margin: 0 auto 14px; width: {288//bw*bw}px; background-image: {m.band(w,f["amber"])[0]}; background-size: {bw}px 14px"></div>'+t[j:]
    r('<span style="font-size: 28px">expected nominations</span></div>','<span style="font-size: 28px">expected nominations</span></div>')
    return t
