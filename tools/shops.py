"three old cinema shops around the green marquee -> vhs/shop-1..3.html, vhs/shops.png (top) and vhs/shops2.png (further down)"
import re,subprocess
from PIL import Image
H=open('home/movies.html').read(); MQ=open('home/marquee.txt').read()
def svg(w,h,b): return "url(\"data:image/svg+xml,"+f"<svg xmlns='http://www.w3.org/2000/svg' width='{w}' height='{h}'>{b}</svg>".replace('%','%25').replace('#','%23').replace('<','%3C').replace('>','%3E')+'")'
# old picture-house wallpaper: stacked fans, like the one over the sign
fan=svg(64,64,"<g fill='none' stroke='#d9b45c' stroke-opacity='.17' stroke-width='1.3'>"+''.join(f"<path d='M{x-32} {y}a32 32 0 0 1 64 0M{x-22} {y}a22 22 0 0 1 44 0M{x-12} {y}a12 12 0 0 1 24 0M{x} {y}v-32M{x} {y}l-17-27M{x} {y}l17-27'/>" for x,y in((32,32),(0,64),(64,64)))+'</g>')
grain="repeating-linear-gradient(.6deg,rgba(20,6,0,.26) 0 1px,transparent 1px 4px,rgba(255,205,150,.07) 4px 5px,transparent 5px 11px)"
base=f'''#app,.scr{{background:#0c2f28;--nv:#2b0f0a}}.wall{{background:linear-gradient(#0c2f28 0 300px,rgba(12,47,40,0) 380px),{fan} 50% 0/64px 64px,#0f3a31;padding-bottom:28px}}
.mq{{position:relative;height:290px;background:radial-gradient(300px 260px at 50% 130px,#2d7a66,#174c40 58%,#0c2f28)}}.mqs{{display:block;position:absolute;left:0;top:10px}}.osc{{display:block;background:url(OSCPIC) center/100% 100% no-repeat;height:var(--h);width:calc(var(--h)*.3194)}}.mq .osc{{position:absolute;--h:84px;left:50%;top:48px;transform:translateX(-50%);filter:drop-shadow(0 4px 5px rgba(0,0,0,.45))}}.mq h1{{position:absolute;left:32px;width:326px;top:154px;height:78px;margin:0;display:flex;align-items:center;justify-content:center;font:300 48px/48px Fr,serif;letter-spacing:-.02em;color:#1d120c;gap:.2em}}.mq h1 strong{{font-weight:700}}
.fd{{margin:0 20px;height:48px;border-radius:24px;background:#f5ecd8;color:#14302a;box-shadow:none}}.fd input::placeholder{{color:#4e625b}}.fd:focus-within{{box-shadow:0 0 0 2px #0c2f28,0 0 0 4px #f0d58c}}
.sg{{border:0;box-shadow:none}}.tp:focus-visible{{outline-color:#f0d58c}}
.fl{{background:linear-gradient(rgba(0,0,0,.45),transparent 60px),{svg(48,48,"<path d='M24 3l21 21-21 21L3 24z' fill='none' stroke='#d9b45c' stroke-opacity='.5' stroke-width='1.5'/><path d='M24 15l9 9-9 9-9-9z' fill='#d9b45c' fill-opacity='.55'/>")} 50% 0/48px 48px,#6d1420;color:#fbead0}}.fl p{{background:#6d1420;box-shadow:0 0 0 12px #6d1420}}.fl b{{color:#f0d58c}}'''
OSC=re.search(r'\.osc\{[^}]*url\((data:[^)]+)\)',open('/home/user/oscars/screens/movies.html').read()).group(1); base=base.replace('OSCPIC',OSC)
V={}
# 1 letter boards from the box office, walnut shelves
V[1]=f'''.ai{{margin-top:26px}}.sg{{margin:0 14px -2px;height:56px;padding:0 16px;background:repeating-linear-gradient(transparent 0 17px,rgba(60,35,10,.13) 17px 18px) 0 1px,linear-gradient(#fffaf0,#f3e3bd);box-shadow:inset 0 0 0 1px #3a0a12,0 0 0 6px #8f1f2b,0 0 0 7.500px #f0d58c,0 9px 10px 5px rgba(0,0,0,.35);z-index:3}}.sg h2{{font:700 28px/56px Fr,serif;letter-spacing:-.01em;color:#1d120c}}.sg span{{color:#5c0f19;font-weight:500;font-size:15px}}
.un{{margin-top:0;background:linear-gradient(rgba(12,4,0,.82),rgba(12,4,0,.4) 42%,rgba(12,4,0,.62)),{grain},#5a2f18;box-shadow:none;padding-top:4px}}.bo{{background:{grain},linear-gradient(#9a5c34,#5f3219);box-shadow:0 12px 14px rgba(0,0,0,.5)}}.bo i{{top:auto;bottom:0;height:3px;background:linear-gradient(90deg,#a9803a,#f0d58c 40%,#c99d4e);box-shadow:none}}'''
# 2 red velvet cabinets in gold frames with a brass plate
V[2]=f'''.ai{{margin:34px 12px 0;border:7px solid;border-image:linear-gradient(150deg,#f0d58c,#a9803a 45%,#f0d58c 70%,#a9803a) 1;box-shadow:0 14px 18px rgba(0,0,0,.45);background:#3d0a12}}.sg{{height:58px;padding:0 14px;background:linear-gradient(#741622,#560f19)}}.sg:after{{content:"";position:absolute;left:0;right:0;bottom:-15px;height:16px;background:{svg(22,16,"<path d='M0 0h22v5a11 11 0 0 1-22 0z' fill='#560f19'/><path d='M0 5a11 11 0 0 0 22 0' fill='none' stroke='#f0d58c' stroke-width='1.8'/>")} 50% 0/22px 16px repeat-x;pointer-events:none}}.sg h2{{font:700 29px/58px Fr,serif;color:#f0d58c}}.sg span{{color:#fbead0}}
.un{{background:linear-gradient(rgba(20,0,4,.55),rgba(20,0,4,0) 45%,rgba(20,0,4,.4)),repeating-linear-gradient(90deg,#4a0b15 0,#8d1c2a 11px,#a3283a 15px,#701421 23px,#4a0b15 30px);box-shadow:none}}.rw{{padding:0 8px;height:362px}}.bo{{height:20px;background:linear-gradient(#f3dc9a,#b98d42 45%,#8a6428);box-shadow:none}}.bo i{{display:none}}'''
# 3 the shop on the corner: striped awnings and painted boards
V[3]=f'''.wall{{background:linear-gradient(#0c2f28 0 300px,rgba(12,47,40,0) 380px),#174c40}}.ai{{margin-top:28px}}.sg{{margin:0 24px;height:50px;justify-content:center;gap:12px;background:#0c2f28;box-shadow:inset 0 0 0 1.500px #0c2f28,inset 0 0 0 3px #d9b45c;border-radius:4px 4px 0 0;z-index:1}}.sg h2{{font:700 27px/50px Fr,serif;color:#f0d58c}}.sg span{{color:#fbead0}}
.un{{margin:0 14px;background:linear-gradient(rgba(12,4,0,.75),rgba(12,4,0,.3) 45%,rgba(12,4,0,.55)),{grain},#5a2f18;box-shadow:none;padding-top:42px;border:solid #0c2f28;border-width:0 6px}}.un:before{{content:"";position:absolute;z-index:3;left:-16px;right:-16px;top:0;height:54px;background:linear-gradient(rgba(255,255,255,.14),transparent 30%,rgba(0,0,0,.14) 72%,rgba(0,0,0,.02) 73%),{svg(48,54,"<path d='M0 0h24v42a12 12 0 0 1-24 0z' fill='#8f1f2b'/><path d='M24 0h24v42a12 12 0 0 1-24 0z' fill='#f5ecd8'/>")} -1px 0/48px 54px repeat-x;-webkit-mask:linear-gradient(#000,#000) 0 0/100% 40px no-repeat,{svg(24,54,"<path d='M0 0h24v42a12 12 0 0 1-24 0z'/>")} -1px 0/24px 54px repeat-x;filter:drop-shadow(0 6px 5px rgba(0,0,0,.5))}}.rw{{padding:0 8px;height:350px}}.bo{{margin:0 8px;height:22px;background:{grain},linear-gradient(#9a5c34,#5f3219);box-shadow:0 10px 12px rgba(0,0,0,.45)}}.bo i{{display:none}}'''
import sys
if __name__=='__main__':
    mq=MQ.replace('class="sg"','class="mqs"')
    for k,c in V.items():
        p=re.sub(r'<header class="shop">.*?</header>',lambda m:mq,H,flags=re.S); open(f'vhs/shop-{k}.html','w').write(p.replace('</style>',base+c.replace('.500px','.5px')+'</style>',1))
    open('tools/shops.js','w').write("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();await Promise.all([1,2,3].map(async k=>{const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2});await p.goto('file://'+process.cwd()+'/vhs/shop-'+k+'.html');await p.waitForTimeout(1800);await p.screenshot({path:'vhs/shop-'+k+'.png'});await p.evaluate(()=>{s.scrollTop=700});await p.waitForTimeout(300);await p.screenshot({path:'vhs/shop-'+k+'2.png'})}));await b.close()})()")
    subprocess.run(['node','tools/shops.js'],check=True)
    for t,n in(('','shops'),('2','shops2')):
        O=Image.new('RGB',(3*800-20,1688),'#fff')
        for i,k in enumerate('123'): O.paste(Image.open(f'vhs/shop-{k}{t}.png'),(i*800,0))
        O.save(f'vhs/{n}.png')
