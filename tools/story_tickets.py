"""A real cinema ticket for every movie: its lettering (or the house type), a dark band for the gold stars, a stub with the score. → s3/t/tk-*.png"""
import sys,math,re,base64; sys.path.insert(0,'tools')
import story_page as P,home as H
W,HH,SW=316,150,74; MW=W-SW
L=[('The Odyssey',4,1,''),('Dune: Part Three',3,1,''),('Backrooms',3.5,1,''),('The Invite',4.5,1,''),('You Can See Everything',4.5,1,''),('The Odyssey',4,0,'-type'),('Dune: Part Three',3,0,'-type'),('Backrooms',3.5,0,'-type'),('The Invite',4.5,0,'-type'),('You Can See Everything',4.5,0,'-type')]
def nm(t):
    if ': ' in t: a,b=t.split(': ',1); return f'<strong>{a}</strong><small>{b}</small>'
    p=t.split(' '); return (' '.join(p[:-1])+f' <strong>{p[-1]}</strong>') if len(p)>1 else f'<strong>{t}</strong>'
for f,v,logo,x in L:
    d=P.G[f] if f in P.G else P.get(f); P.G[f]=d; day=d.get('day'); ink=P.shade(d['bg'],.62) if not day else P.shade(d['am'],.95); two='#c5401a' if f=='The Odyssey' else '#8f2f14' if f.startswith('Dune') else '#5a4a12' if f=='Backrooms' else '#b8202a' if f=='The Invite' else '#2d718b'; paper='#f6e7c6'
    s=d['s']; e_='svg' if s=='odyssey' else 'png'; q_=f'story/a/{s}-l.{e_}'; import os; src=('data:image/'+('svg+xml' if e_=='svg' else 'png')+';base64,'+base64.b64encode(open(q_,'rb').read()).decode()) if os.path.exists(q_) else ''; r=14.8; g=(MW-38-2*r)/4; y=111
    if f.startswith('Dune') and logo: ti=P.DUNE.replace('#2d1408',ink).replace('width="300"','width="172"').replace('margin-top:14px','margin:0 auto')
    elif logo and 'ty' not in d: k=min(182,d['lw']*.86); ti=f'<div style="width:{k}px;height:{44 if f!="You Can See Everything" else 46}px;margin:0 auto;background:{ink};-webkit-mask:url({src}) center/contain no-repeat;mask:url({src}) center/contain no-repeat"></div>'
    else: ti=f'<div class="ty"{" style=\'font-size:29px;line-height:27px\'" if len(f)>18 and ": " not in f else ""}>{nm(f)}</div>'
    SP=P.SP; hole=''.join(f'<circle cx="{4+i*8}" cy="{q}" r="2.5"/>' for i in range(40) for q in(0,HH)); em=''.join(f'<polygon points="{SP(19+r+i*g,y+1,r*.93)}" fill="none" stroke="{paper}" stroke-opacity=".62" stroke-width="1.1" stroke-linejoin="round"/>' for i in range(5) if i+1>v)
    n=str(int(v)) if v>=1 else ''
    svg=f'''<svg width="{W}" height="{HH}" viewBox="0 0 {W} {HH}" style="position:absolute;inset:0"><defs><mask id="m"><rect width="{W}" height="{HH}" fill="#fff"/><g fill="#000">{hole}<circle cx="0" cy="75" r="9"/><circle cx="{W}" cy="75" r="9"/><circle cx="{MW}" cy="0" r="7"/><circle cx="{MW}" cy="{HH}" r="7"/></g></mask><filter id="g" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".09 .5" numOctaves="4" seed="7" result="n"/><feColorMatrix values="0 0 0 0 .35 0 0 0 0 .22 0 0 0 0 .08 .9 0 0 0 -.42"/></filter><filter id="w" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".55" numOctaves="3" seed="3"/><feColorMatrix values="0 0 0 0 .96 0 0 0 0 .90 0 0 0 0 .78 0 2.6 0 0 -1.62"/></filter></defs>
<g mask="url(#m)"><rect width="{W}" height="{HH}" fill="{paper}"/><rect width="{W}" height="{HH}" filter="url(#g)" opacity=".35"/>
<rect x="{MW}" width="{SW}" height="{HH}" fill="{two}"/><rect x="9" y="85" width="{MW-20}" height="52" rx="2" fill="{ink}"/>
<rect x="9" y="11" width="{MW-20}" height="68" fill="none" stroke="{ink}" stroke-width="1.1"/><rect x="12" y="14" width="{MW-26}" height="62" fill="none" stroke="{ink}" stroke-width=".5"/>
{''.join(f'<polygon points="{SP(cx,cy,3.6)}" fill="{two}"/>' for cx in(20,MW-19) for cy in(23,67))}{em}
<rect x="{MW+10}" y="12" width="{SW-21}" height="{HH-24}" fill="none" stroke="{paper}" stroke-opacity=".85" stroke-width="1"/>
<text x="{MW+SW/2-1}" y="{92 if v%1==0 else 88}" text-anchor="middle" fill="{paper}" style="font:400 {78 if v%1==0 else 60}px 'Instrument Serif';letter-spacing:-.04em">{n}{'<tspan style="font-size:30px" dy="-18">½</tspan>' if v%1 else ''}</text>
<text x="{MW+SW/2-1}" y="118" text-anchor="middle" fill="{paper}" style="font:500 12px Jost;letter-spacing:.02em">of 5</text>
<rect width="{W}" height="{HH}" filter="url(#w)" opacity=".30"/></g><path d="M{MW} 10V{HH-9}" stroke="{paper}" stroke-width="1.7" stroke-dasharray=".1 4.6" stroke-linecap="round"/></svg>'''
    open(f'story/tk-{s}{x}.html','w').write(f'<!DOCTYPE html><meta charset="utf-8"><style>{H.FONTS}*{{margin:0;box-sizing:border-box}}body{{background:transparent;width:{W}px;height:{HH}px;overflow:hidden;position:relative}}.t{{position:absolute;left:14px;width:{MW-30}px;top:14px;height:62px;display:flex;align-items:center;justify-content:center;text-align:center;color:{ink}}}.ty{{font:300 35px/31px Fr,serif;letter-spacing:-.045em;text-wrap:balance}}.ty strong{{font-weight:800}}.ty small{{display:block;font-size:20px;line-height:21px;letter-spacing:-.02em}}</style>{svg}<div class="t"><div>{ti}</div></div>')
