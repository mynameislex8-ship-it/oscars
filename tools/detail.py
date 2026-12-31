"fine detail shared by every page: grain, inner gold lines, ornaments, tab icons"
import base64,io,random
from PIL import Image
random.seed(4); im=Image.new('LA',(180,180)); px=im.load()
for y in range(180):
    for x in range(180):
        v=random.gauss(0,1); px[x,y]=(255 if v>0 else 0,min(24,int(abs(v)*6.5)))
f=io.BytesIO(); im.save(f,'WEBP',quality=40,alpha_quality=40,method=6); NOISE='data:image/webp;base64,'+base64.b64encode(f.getvalue()).decode()
DIA="url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 22 10'%3E%3Cpath d='M5 0l5 5-5 5-5-5z' fill='%23C'/%3E%3Cpath d='M15 2.500l2.500 2.500-2.500 2.500-2.500-2.500z' fill='%23C'/%3E%3C/svg%3E\")"
dia=lambda c:DIA.replace('%23C','%23'+c)
GRAIN=lambda sel:f'{sel}:after{{content:"";position:absolute;inset:0;z-index:30;pointer-events:none;background:url({NOISE}) 0 0/180px 180px}}'
TAB={'Movies':'<path d="M3.500 10h17v10h-17z"/><path class="k" d="M3.300 9.800L2.700 6.500 18.900 3.300l.7 3.300z"/><path d="M7 5.700l1.700 3M11.500 4.800l1.700 3M16 3.900l1.500 2.700M7 14h10M7 17h6"/>','Main':'<path d="M3 6.500h18v12.500H3z"/><path d="M3 7l9 7 9-7"/><circle class="k" cx="12" cy="13.800" r="2.300"/>','Mood':'<path d="M4.500 4.500c5-1.700 10-1.700 15 0 .8 7-1 12.500-7.500 16-6.500-3.500-8.300-9-7.500-16z"/><path d="M7.800 9.800c1-.9 2.200-.9 3.200 0M13 9.800c1-.9 2.200-.9 3.200 0M8.700 13.800c2 1.900 4.600 1.900 6.600 0"/>','Picks':'<path class="k" d="M12 2.500a2.100 2.100 0 0 1 1 3.900l2 2-.8 4.300h-.9L13 16h-2l-.3-3.300h-.9L9 8.400l2-2a2.100 2.100 0 0 1 1-3.900z"/><path d="M8.500 18h7M7.500 21h9M9.500 18v3M14.500 18v3"/>','Soon':'<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="6"/><path d="M12 3v18M3 12h18"/><path class="k" d="M12 12V6a6 6 0 0 1 6 6z"/>'}
CSS=f'''
h1,h2.w{{font-family:Fr,serif!important;font-weight:300!important}}h1 strong,h2 strong{{font-family:Fr,serif;font-weight:800}}
/* tab bar */
nav{{height:88px!important;padding:0 14px!important;gap:0!important;background:var(--nv,#2b0f0a)!important;box-shadow:0 -1px 0 rgba(230,203,126,.3),0 -14px 24px -10px rgba(0,0,0,.45)}}nav a,nav a.on{{position:relative;height:66px!important;border:0!important;border-radius:0!important;background:none!important;flex-direction:column;gap:3px;font-size:12.5px!important;font-weight:500;color:#f5ecd8!important;opacity:.78;transition:opacity .15s}}nav a.on{{color:#e6cb7e!important;opacity:1}}nav a svg{{width:27px;height:27px;fill:none;stroke:currentColor;stroke-width:1.500;stroke-linecap:round;stroke-linejoin:round}}nav a.on .k{{fill:currentColor}}nav a.on:before{{content:"";position:absolute;top:-1px;left:50%;width:34px;height:3px;margin-left:-17px;border-radius:0 0 3px 3px;background:#e6cb7e;box-shadow:0 2px 10px rgba(230,203,126,.8)}}nav a:active svg{{transform:scale(.9)}}
/* rooms: a fine line inside the edge, and an ornament after each title */
.rm:after{{content:"";position:absolute;left:7px;right:7px;top:7px;height:120px;border:1px solid var(--l);border-bottom:0;border-radius:26px 26px 0 0;opacity:.6;pointer-events:none;-webkit-mask-image:linear-gradient(#000 25%,transparent);mask-image:linear-gradient(#000 25%,transparent)}}
.big,.gr,.sheet.bl .fs,.cal h3,.pr h2{{display:flex!important;align-items:center;gap:14px;max-width:none!important}}.big:after,.gr:after,.sheet.bl .fs:after,.cal h3:after,.pr h2:after{{content:"";flex:1 1 36px;min-width:36px;height:10px;margin-top:.18em;background:{dia('bda15b')} 0 50%/22px 10px no-repeat,linear-gradient(90deg,#bda15b,rgba(189,161,91,0)) 28px 50%/calc(100% - 28px) 1px no-repeat}}.r1.rm .fs:after,.r5.rm .fs:after,.r2 .big:after{{background:{dia('14223a')} 0 50%/22px 10px no-repeat,linear-gradient(90deg,#14223a,rgba(20,34,58,0)) 28px 50%/calc(100% - 28px) 1px no-repeat}}
.po:after{{content:"";position:absolute;inset:0;border-radius:inherit;pointer-events:none;box-shadow:inset 0 0 0 1px rgba(255,246,222,.2),inset 0 1px 0 rgba(255,255,255,.35)}}
.gls:before{{content:"";position:absolute;inset:6px;z-index:1;border:1px solid rgba(255,244,214,.5);border-radius:5px;pointer-events:none}}
.it,.f,.nx,.pr,.fl,.tk{{transition:transform .15s ease-out}}a.f:active,a.nx:active,.it:active,.pr:active,a.fl:active{{transform:scale(.98)}}
@media (prefers-reduced-motion:no-preference){{.it.wd .po{{transition:transform .3s cubic-bezier(.2,.8,.2,1)}}}}
'''+GRAIN('#app')
import re
def _z(n): return round(16+(n-16)*.7) if 18.4<n<70 else n
def small(css):
    "one calmer type scale for every page: big serif sizes come down, small text stays"
    def pair(m):
        a,b=float(m[2]),float(m[4]); k=_z(a); return m[0] if k==a else f'{m[1]}{k}px{m[3]}{round(b*k/a+(1 if a<30 else 0))}px'
    css=re.sub(r"(font:[^;{}]*?)([\d.]+)px(/)([\d.]+)px",pair,css); css=re.sub(r"(font-size:)([\d.]+)px(;line-height:)([\d.]+)px",pair,css)
    css=re.sub(r"(font-size:)([\d.]+)px(?!;line-height:[\d.]+px)",lambda m:f'{m[1]}{_z(float(m[2]))}px',css); return re.sub(r"(font:[^;{}/]*?)([\d.]+)px(/[\d.]+ )",lambda m:f'{m[1]}{_z(float(m[2]))}px{m[3]}',css)
