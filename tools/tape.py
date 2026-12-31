"""One tape for the whole app: the box in the hand from the Movies page, used again on Home, and the standing box in the Moods lists."""
import json,base64,io,re
from PIL import Image
_b=lambda b:base64.b64encode(b).decode()
def spine(sl,h=660,q=70):
    i=Image.open(f'vhs/sp/{sl}.webp').convert('RGBA'); i=i.resize((round(i.width*h/i.height),h),Image.LANCZOS); b=io.BytesIO(); i.save(b,'WEBP',quality=q,method=6); return 'data:image/webp;base64,'+_b(b.getvalue())
def facts(F):
    "every fact about these movies that the Movies page has"
    return {x['f']:{k:x[k] for k in('f','ds','yt','yf','g','w','bg','bi','t','mn')} for x in json.load(open('home/tapes.json')) if x['f'] in F}
WEAR=''.join(f".w{i}{{background-image:url(data:image/webp;base64,{_b(open(f'vhs/wear-{i}.webp','rb').read())})}}" for i in range(3))
_m=open('tools/movies.py').read()
CSS=_m[_m.index('.pl{position:absolute;inset:0;z-index:8'):_m.index('@media (prefers-reduced-motion:reduce){.tp')].replace('z-index:8','z-index:20',1)+WEAR
_j=_m[_m.index("const CO={},ask"):_m.index("json.dump")if"json.dump"in _m[_m.index("const CO={},ask"):] else None]
_j=_j[:_j.index("if(e.key==='ArrowLeft')next(-1)});")+len("if(e.key==='ArrowLeft')next(-1)});")]
# names of its own, because Home already uses .sl and .bx
CSS=re.sub(r'\.(sl|bx)(?![\w-])',r'.z\1',CSS)
_j=re.sub(r"'\.bx'","'.zbx'",_j).replace("el.className='sl'","el.className='zsl'").replace('class="bx"','class="zbx"')
assert "'sl'" not in _j and _j.count('zbx')>=2
def js(host,shade):
    "host: the element that holds the tapes. shade: what happens to the clock strip when a tape is in the hand"
    j=_j.replace("$('g').","%s."%host).replace("$('pl')","PL")
    a="ask(f);return{f,b,el"; assert j.count(a)==1
    j=j.replace(a,"if(IMG[f])el.querySelector('.fr').style.cssText='background:url(\"'+IMG[f]+'\") 50% 0/100% 92% no-repeat,'+x.bg;if(IMG[f])el.querySelector('.gt').remove();if(b.dataset.w)el.querySelector('.mt').insertAdjacentHTML('beforebegin','<p class=\"wh\">'+b.dataset.w+'</p>');"+a)
    return """{const PL=document.createElement('div');PL.className='pl';PL.id='pl';PL.setAttribute('role','dialog');PL.setAttribute('aria-hidden','true');PL.setAttribute('aria-label','Tape');(document.getElementById('app')||document.body).appendChild(PL);let cur='',btn=null,busy=0,S3=[];const $=i=>document.getElementById(i),calm=matchMedia('(prefers-reduced-motion:reduce)').matches,byF=TPF,SP=TPS,FRONT={},hue=()=>{%s};
"""%shade+j+"\n}"
# a box standing by itself, for lists: width, height and the spine come from the movie
BOX=""".v3{position:relative;flex:none;display:block;width:132px;height:184px;perspective:900px}.v3 .b3{position:absolute;left:14px;top:0;width:116px;height:184px;transform-style:preserve-3d;transform:rotateY(25deg)}.v3 .b3>*{position:absolute;top:0;height:184px;backface-visibility:hidden;-webkit-backface-visibility:hidden}.v3 .f3{left:0;width:116px;overflow:hidden;border-radius:0 2px 2px 0;background:var(--bg);transform:translateZ(calc(var(--d)/2))}.v3 .f3 .po{position:absolute!important;left:0;top:0;width:100%!important;height:169px!important;border-radius:0!important;box-shadow:none!important}.v3 .f3 .po img{height:100%;object-fit:cover}.v3 .f3 em{position:absolute;left:0;right:0;bottom:0;height:15px;padding:0 9px;display:flex;justify-content:space-between;align-items:center;background:var(--bg);color:var(--bi);font:italic 900 9px/1 Jost,sans-serif}.v3 .f3 em u{font:600 7px/1 Jost,sans-serif;text-decoration:none}.v3 .f3 .wr{position:absolute;inset:0;background-size:100% 100%}.v3 .s3{left:50%;width:var(--d);margin-left:calc(var(--d)/-2);transform:rotateY(-90deg) translateZ(58px)}.v3:after{content:"";position:absolute;left:4px;right:0;bottom:-7px;height:12px;background:radial-gradient(50% 50% at 50% 50%,rgba(10,2,6,.55),transparent);z-index:-1}"""
BOXJS=r"""const box3=f=>{const x=TPF[f];if(!x)return po(f,132);const d=Math.round(x.w*184/440);return `<span class="v3" style="--d:${d}px;--bg:${x.bg};--bi:${x.bi}"><span class="b3"><span class="f3">${po(f,116)}<em>VHS<u>${x.mn?x.mn+' min':''}</u></em><span class="wr w${([...f].reduce((a,c)=>a*31+c.charCodeAt(0)|0,7)>>>0)%3}"></span></span><img class="s3" src="${TPS[f]}" alt="" style="width:${d}px"></span></span>`};"""
def data(F,h=660,q=70):
    S=json.load(open('vhs/sp.json')); X=facts(F); return 'const TPF=%s,TPS=%s;'%(json.dumps(X,ensure_ascii=False,separators=(',',':')),json.dumps({f:spine(S[f]['sl'],h,q) for f in X},ensure_ascii=False))
