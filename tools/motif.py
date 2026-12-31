# One "look" per film: colours + a world. Any new film needs only: poster, title, genre (world is picked from genre unless named).
import urllib.parse,colorsys
from PIL import Image
u=lambda s:"url('data:image/svg+xml,"+urllib.parse.quote(s,safe="/:=,;+*()!$@ ").replace("'","%27")+"')"
def svg(w,h,body,vb=None,par=''): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="{vb or f"0 0 {w} {h}"}"{par}>{body}</svg>'
# icon: 24x24 line art. band: (tile width, 14 high). edge: 390x44 shape that the panel colour is cut into. tex: tile
W={
'sea':dict(icon='<path d="M3 16h18l-3 4.500H6zM12 16V3M12 4c4.500 1.500 6.500 5 6.500 9H12M12 5.500C8.500 7 7 9.500 6.500 13H12"/>',
 band=(18,'<path d="M0 13H15V1H3V9H11V5H7"/>'),
 edge='<path opacity=".45" d="M0 20q24-20 49 0t49 0 49 0 49 0 49 0 49 0 49 0 49 0V44H0z"/><path d="M-24 30q24-18 49 0t49 0 49 0 49 0 49 0 49 0 49 0 49 0 49 0V44H-24z"/>',
 tex=(64,32,'<path d="M0 16q16-14 32 0t32 0M0 32q16-14 32 0t32 0M0 0q16-14 32 0t32 0"/>')),
'stage':dict(icon='<path d="M4 4.500c5 2 11 2 16 0v7c0 5-3.500 8.500-8 9.500-4.500-1-8-4.500-8-9.500zM7.500 10q1.500-1.500 3 0M13.500 10q1.500-1.500 3 0M8 14q4 4.500 8 0"/>',
 band=(18,'<circle cx="9" cy="7" r="3.600" class="f"/>'),
 edge='<path opacity=".45" d="M0 44V24'+''.join(f'q19.500-26 39 0' for _ in range(10))+'V44z"/><path d="M0 44V34'+''.join('q9.750-16 19.500 0' for _ in range(20))+'V44z"/>',
 tex=(44,44,'<path d="M4 0v44M15 0v44M24 0v44M38 0v44"/>')),
'space':dict(icon='<circle cx="12" cy="12" r="5"/><path d="M6.500 15.500C3.500 18 2.500 20 3.500 20.500c1.500 1 6.500-2 11-6.500s7-9 6-10.500c-.7-.8-3 .3-6 2.800"/>',
 band=(26,'<circle cx="4" cy="7" r="1.300" class="f"/><path d="M15 3v8M11 7h8"/>'),
 edge='<path opacity=".45" d="M0 34Q195-22 390 34V44H0z"/><path d="M0 44Q195 0 390 44z"/>',
 tex=(70,70,'<circle cx="10" cy="14" r="1" class="f"/><circle cx="48" cy="8" r="1.600" class="f"/><circle cx="30" cy="44" r="1" class="f"/><path d="M58 46v10M53 51h10"/>')),
'desert':dict(icon='<circle cx="12" cy="9" r="4"/><path d="M12 1.500v1.500M4.500 9H6M18 9h1.500M6.700 3.700l1 1M17.300 3.700l-1 1M2 20c4-5 7-5 10-2.500s6 1.500 10-1.500"/>',
 band=(24,'<path d="M0 12L12 2l12 10M6 12l6-5 6 5"/>'),
 edge='<path opacity=".45" d="M0 26C70-4 120 8 200 26s130 4 190-14V44H0z"/><path d="M0 34c90 10 130-22 210-14s120 22 180 4V44H0z"/>',
 tex=(90,30,'<path d="M0 20C25 0 45 0 90 20"/>')),
'fight':dict(icon='<path d="M6 13V8c0-3 2-4.500 6-4.500S18.500 5 18.500 9v4c0 2-1 3-2 4H8c-1.500-1-2-2-2-4zM6 11C4 11 3.500 8 6 7.500M8 17v3.500h8.500V17M10 9h5"/>',
 band=(28,'<path d="M0 2h28M0 7h28M0 12h28"/>'),
 edge='<path d="M0 8h390v3H0zM0 20h390v3H0zM0 32h390V44H0z"/>',
 tex=(40,40,'<path d="M0 40L40 0"/>')),
'horror':dict(icon='<path d="M18 14.500A8 8 0 1 1 10 3.500a6.500 6.500 0 0 0 8 11zM15 4l-1.500 5M19 5l-1.500 5"/>',
 band=(14,'<path d="M0 1l7 12 7-12"/>'),
 edge='<path opacity=".45" d="M0 44V26l12-20 12 22 14-26 14 28 12-18 14 20 16-30 14 28 12-16 14 20 14-28 14 24 14-18 12 20 16-30 14 28 14-18 12 18 14-26 14 26 12-18 14 20 14-28 14 26 12-14 10 12V44z"/><path d="M0 44V38l18-14 16 14 20-16 18 16 20-12 18 12 22-18 18 18 20-12 18 12 22-16 18 16 20-14 18 14 22-12 18 12 20-16 18 16 20-10 14 8V44z"/>',
 tex=(80,60,'<path d="M10 0l-8 60M30 0l-8 60M50 0l-8 60"/>')),
'play':dict(icon='<path d="M12 3l2.700 5.700 6.300.8-4.600 4.300 1.200 6.200L12 17l-5.600 3 1.200-6.200L3 9.500l6.300-.8z"/>',
 band=(30,'<circle cx="5" cy="7" r="3"/><path d="M14 11l4-8 4 8zM26 3l3 8"/>'),
 edge='<path opacity=".45" d="M0 30Q50-6 110 24T230 18 390 22V44H0z"/><path d="M0 34Q80 8 160 32T390 28V44H0z"/>',
 tex=(56,56,'<circle cx="10" cy="12" r="5"/><path d="M34 8l6 10H28zM12 38h12M42 36v12"/>')),
'love':dict(icon='<path d="M12 20S3.500 15 3.500 9.200A4.300 4.300 0 0 1 12 7a4.300 4.300 0 0 1 8.500 2.200C20.500 15 12 20 12 20z"/>',
 band=(26,'<path d="M0 7q6.500-9 13 0q-6.500 9-13 0zM13 7h13"/>'),
 edge='<path opacity=".45" d="M0 18q97 30 195 8T390 14V44H0z"/><path d="M0 30q110 22 210 2t180 0V44H0z"/>',
 tex=(48,48,'<path d="M24 4q14 14 0 32q-14-18 0-32z"/>')),
'city':dict(icon='<path d="M3 21V9h6v12M9 21V3h7v18M16 21v-9h5v9M1.500 21h21M11.500 7h2M11.500 11h2M11.500 15h2"/>',
 band=(24,'<path d="M0 1h24M0 7h24M0 13h24M6 1v6M18 7v6"/>'),
 edge='<path opacity=".45" d="M0 44V22h22V8h26v18h20V12h30v16h24V4h20v22h28V14h26v14h22V6h28v20h26V12h24v16h24V8h26v18h22V16h22V44z"/><path d="M0 44V34h34V24h24v10h38V20h22v14h44V26h28v8h36V22h24v12h44V26h26v8h36V24h34V44z"/>',
 tex=(40,52,'<path d="M8 8h10v14H8zM24 8h10v14H24zM8 32h10v14H8z"/>')),
'real':dict(icon='<path d="M3 9h12v10H3zM15 12.500l6-3v9l-6-3M6.500 9a2.500 2.500 0 1 1 0-5 2.500 2.500 0 0 1 0 5zM12 9a2 2 0 1 1 0-4 2 2 0 0 1 0 4z"/>',
 band=(18,'<rect x="4" y="3" width="10" height="8" rx="2"/>'),
 edge='<path d="M0 44V18h390V44z"/><path opacity=".45" d="'+''.join(f'M{x} 6h12v8h-12z' for x in range(6,390,22))+'"/>',
 tex=(60,44,'<rect x="5" y="5" width="50" height="34" rx="3"/>')),
}
GENRE=[('Horror','horror'),('Musical','stage'),('Music','stage'),('Documentary','real'),('Science fiction','space'),('Animated','play'),('Sport','fight'),('Boxing','fight'),('Western','desert'),('Crime','city'),('Thriller','city'),('Romance','love'),('Epic','sea'),('Family','play'),('Adventure','desert'),('Comedy','play'),('Drama','love')]
def world(genres): return next((w for g,w in GENRE if any(g.lower() in x.lower() for x in genres)),'love')
def stroke(c,sw): return f'<g fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">'
def cls(b,c): return b.replace('class="f"',f'fill="{c}" stroke="none"')
def icon(w,c,n=24,sw=1.5): return u(svg(n,n,stroke(c,sw)+W[w]['icon']+'</g>','0 0 24 24'))
def band(w,c): t,b=W[w]['band']; return u(svg(t,14,stroke(c,1.4)+cls(b,c)+'</g>')),t
def edge(w,c): return u(svg(390,44,f'<g fill="{c}">{W[w]["edge"]}</g>'))
def tex(w,c): a,h,b=W[w]['tex']; return u(svg(a,h,stroke(c,1.3)+cls(b,c)+'</g>'))
def swatches(path,n=6):
    im=Image.open(path).convert('RGB').resize((90,134)).quantize(24,kmeans=2); p=im.getpalette(); cs=[(c,tuple(p[i*3:i*3+3])) for c,i in im.getcolors()]
    sc=lambda r:(lambda h,l,s:s*(1-abs(2*l-1))+.35*l)(*colorsys.rgb_to_hls(*[x/255 for x in r]))
    pick=[]
    for c,r in sorted(cs,key=lambda x:-(x[0]**.35)*sc(x[1])):
        if all(sum((a-b)**2 for a,b in zip(r,q))>55**2 for q in pick): pick.append(r)
        if len(pick)==n: break
    return ['#%02x%02x%02x'%r for r in sorted(pick,key=lambda r:sum(r))]
def palette(path):
    "background, light, accent and muted colour for a film nobody has styled by hand"
    s=swatches(path,6); H=[(colorsys.rgb_to_hls(*[int(x[i:i+2],16)/255 for i in(1,3,5)]),x) for x in s]
    hx=lambda h,l,sa:'#%02x%02x%02x'%tuple(round(v*255) for v in colorsys.hls_to_rgb(h,l,sa))
    sat=[a for a in H if a[0][2]>.18] or H; d=min(sat,key=lambda a:abs(a[0][1]-.25))[0]; a=max(sat,key=lambda a:a[0][2]*(1-abs(a[0][1]-.6)))[0]
    return dict(bg=hx(d[0],.11,min(.6,d[2])),cream=hx(a[0],.93,.6),amber=hx(a[0],.72,max(.65,a[2])),muted=hx(a[0],.78,.3),line=hx(d[0],.3,.45),card=hx(d[0],.16,.5))
