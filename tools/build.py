import re,json,base64,gzip,glob,os,sys
A='assets/'; b64=lambda p:base64.b64encode(open(p,'rb').read()).decode()
s=lambda x:f"M{x+27} 11C{x+23} 7.6 {x+19} 6.7 {x+15} 6.7C{x+8} 6.7 {x+4.3} 9.6 {x+4.3} 14C{x+4.3} 25 {x+26} 18.6 {x+26} 30C{x+26} 35.4 {x+21.5} 38.3 {x+15} 38.3C{x+9} 38.3 {x+4.5} 36.4 {x+1.5} 32.6"
e=lambda x:f"M{x+31} 6.75H{x+4.3}V38.25H{x+31}M{x+4.3} 22.2H{x+28.5}"
y=lambda x:f"M{x+3} 2.5L{x+17.7} 25L{x+32.4} 2.5M{x+17.7} 23V42.5"
D="M0 6.75H36M18 6.75V42.5M64.7 2.5V42.5M91 2.5V42.5M64.7 22.2H91"+e(123)+"M210.8 22.5a16.9 16.4 0 1 0 33.8 0a16.9 16.4 0 1 0 -33.8 0M282 6.75H292.5C304 6.75 311 13 311 22.5S304 38.25 292.5 38.25H282Z"+y(333)+s(391)+s(445)+e(502)+y(557)
LOGO='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 592 45"><path d="%s" fill="none" stroke="#8faed6" stroke-width="8.5" stroke-linejoin="miter"/></svg>'%D
open(A+'logo2.svg','w').write(LOGO)
LOGO_URI='data:image/svg+xml;base64,'+base64.b64encode(LOGO.encode()).decode()
ART='data:image/jpeg;base64,'+b64(A+'dcab9638_3e881d1b.jpeg')
DP='data:image/jpeg;base64,'+b64(A+'501ab8a7_b277bd04.opt.jpg')
DW='data:image/jpeg;base64,'+b64(A+'52451d11_71b72545.opt.jpg')
DL='data:image/png;base64,'+b64(A+'501ab8a7_917c3ce5.png')

def ico(d,n,style='flex:none'):
    return f'<svg width="{n}" height="{n}" sc-camel-view-box="0 0 24 24" fill="none" stroke="currentColor" stroke-width="{2 if n<20 else 1.8}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="{style}"><path d="{d}"></path></svg>'
NE='M7 17L17 7M8.500 7H17v8.500'; RT='M4 12h16M14 6l6 6-6 6'; BK='M15 5l-7 7 7 7'

class T:
    def __init__(s,t,name): s.t=t; s.n=name
    def r(s,a,b,count=1):
        c=s.t.count(a)
        if c!=count: sys.exit(f'{s.n}: expected {count} got {c}: {a[:110]}')
        s.t=s.t.replace(a,b); return s
def base(t,cream,amber,bg):
    css=f'''
button,a{{-webkit-tap-highlight-color:transparent}}
a,button{{transition:opacity .16s ease-out,color .16s ease-out}}
a:active,button:active{{opacity:.6}}
:focus-visible{{outline:2px solid {amber};outline-offset:2px}}
textarea::placeholder{{color:{cream};opacity:.72}}
::selection{{background:{amber};color:{bg}}}
*{{scrollbar-width:none}}*::-webkit-scrollbar{{display:none}}
</style>'''
    i=t.t.index('body{margin:0}'); j=t.t.index('</style>',i); t.t=t.t[:j]+css.lstrip('\n')+t.t[j+8:]
    # in this overview the screens are separate frames: a tap on an in-app link brings the right screen into view
    nav='''<script>document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href$=".dc.html"]');if(!a||window.parent===window)return;e.preventDefault();window.parent.postMessage({oscarsScreen:a.getAttribute('href')},'*')},true)</script>'''
    t.r('</head>\n<body>',nav+'\n</head>\n<body>')
def chevron(t): t.t,c=re.subn(r'(justify-content: center; text-decoration: none); font-size: 26px">‹</a>',lambda m:m[1]+'">'+ico(BK,24)+'</a>',t.t); assert c==1,t.n
def like(t,cream):
    t.r("toggleLike: ()","liked: !!f.liked, likeLabel: f.liked ? 'LIKED' : 'LIKE', likeFill: f.liked ? '#ff9248' : 'none', likeColor: f.liked ? '#ff9248' : '%s',\ntoggleLike: ()"%cream)

def categories(t):
    base(t,'#fbead0','#ffc06a','#2b0f0a')
    t.r("</style>\n</helmet>","input::placeholder{color:#e0b9a0;opacity:1}input[type=search]{-webkit-appearance:none;appearance:none;border-radius:0}</style>\n</helmet>")
    t.r('height: 130px; pointer-events: none; background: linear-gradient(180deg, rgba(43,15,10,0.92), rgba(43,15,10,0))','height: 150px; pointer-events: none; background: linear-gradient(180deg, #2b0f0a 0, #2b0f0a 50px, rgba(43,15,10,0.6) 84px, rgba(43,15,10,0))')
    t.r('font: inherit; font-size: 15px; height: 44px; width: 300px','font: inherit; font-size: 16px; padding: 0; height: 44px; width: 300px')
    t.r('stroke-width="2" aria-hidden="true"><circle','stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><circle')
    t.r('top: 490px; height: 44px; display: flex; align-items: center;','top: 486px; height: 44px; display: flex; align-items: center; gap: 8px;')
    t.r('SHORTLISTS →</a>','SHORTLISTS '+ico(RT,16)+'</a>')
    t.r('top: 540px; height: 44px','top: 526px; height: 44px').r('<span aria-hidden="true">→</span></a>',ico(RT,22)+'</a>')
    t.r('top: 596px; height: 140px; overflow-y: auto; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 4px 12px; align-content: start; font-size: 13px; line-height: 20px',
        'top: 571px; box-sizing: border-box; height: 173px; overflow-y: auto; display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 0 12px; align-content: start; padding: 4px 0 28px; font-size: 14px; line-height: 28px; color: #e0b9a0; -webkit-mask-image: linear-gradient(180deg, #000 calc(100% - 36px), transparent); mask-image: linear-gradient(180deg, #000 calc(100% - 36px), transparent)')
    dot='<span aria-hidden="true" style="display: inline-block; flex: none; width: 5px; height: 5px; border-radius: 50%; background: #ffc06a"></span>'
    n=t.t.count(' •</a>'); assert n==12
    t.t=re.sub(r'<a href="Results.dc.html" style="text-decoration: none">([^<]*) •</a>',lambda m:f'<a href="Results.dc.html" style="display: flex; align-items: center; gap: 7px; min-height: 28px; text-decoration: none">{m[1]} {dot}</a>',t.t)
    t.r('top: 750px; white-space: nowrap; font-size: 11px; color: #e0b9a0">• Shortlist out','top: 749px; display: flex; align-items: center; gap: 6px; white-space: nowrap; font-size: 11.5px; line-height: 16px; color: #e0b9a0">'+dot+'<span>Shortlist out').r('March 14, 2027</div>','March 14, 2027</span></div>')
    i=t.t.index('<nav style="position: absolute; left: 24px'); j=t.t.index('</nav>',i)+6; links=''
    for h,w in (('Main','Home'),('Mood','Moods'),('Picks','My picks'),('Soon','Soon')):
        on=h=='Main'; links+=f'<a href="{h}.dc.html" style="flex: 1; height: 42px; border-radius: 22px; border: 1px solid {"#ffc06a" if on else "#8f4c2e"}; background: {"#ffc06a" if on else "#2b0f0a"}; color: {"#2b0f0a" if on else "#fbead0"}; display: flex; align-items: center; justify-content: center; white-space: nowrap; text-decoration: none">{w}</a>'
    t.t=t.t[:i]+'<nav aria-label="Main" style="position: absolute; left: 24px; right: 24px; bottom: 22px; display: flex; gap: 8px; font-size: 14px; font-weight: 500">'+links+'</nav>'+t.t[j:]

def shortlists(t):
    base(t,'#fbead0','#ffc06a','#2b0f0a')
    t.r('left: 24px; top: 24px; height: 44px; display: flex; align-items: center; text-decoration: none; font-size: 15px">← BACK','left: 16px; top: 24px; height: 44px; padding: 0 10px 0 0; display: flex; align-items: center; gap: 4px; text-decoration: none; font-size: 14px">'+ico(BK,24)+'BACK')
    t.r('top: 152px; display: flex; gap: 6px; overflow-x: auto','top: 152px; display: flex; gap: 8px; overflow-x: auto; padding-right: 24px')
    t.r('padding: 0 14px; border: 1px solid #7a3b22','padding: 0 16px; border: 1px solid #7a3b22')
    t.r('top: 220px; font-size: 12px','top: 218px; font-size: 13px; line-height: 18px')
    t.r('width: 22px; flex: none; font-size: 12px; color: #e0b9a0','width: 22px; flex: none; font-size: 12px; font-variant-numeric: tabular-nums; color: #e0b9a0',3)
    ti="font-size: 22px; line-height: 1.1\">{{ film.title }}</span>"
    parts=t.t.split(ti); assert len(parts)==4
    arrow=lambda d:ti.replace('font-size: 22px','flex: 1; min-width: 0; text-wrap: pretty; font-size: 22px')+'<span aria-hidden="true" style="flex: none; align-self: center; display: flex; color: #e0b9a0">'+ico(d,16)+'</span>'
    t.t=parts[0]+arrow(RT)+parts[1]+arrow(RT)+parts[2]+arrow(NE)+parts[3]
    t.r("pick: () => this.setState({ sel: i })","pick: () => { this.setState({ sel: i }); const l = document.querySelector('[data-films]'); if (l) l.scrollTop = 0; }")
    t.r('top: 244px; height: 508px; overflow-y: auto"','top: 244px; height: 516px; overflow-y: auto" data-films="1"')

def detail(t,cream,amber,bg,debut):
    base(t,cream,amber,bg); chevron(t); like(t,cream)
    rgb='92,15,18' if debut else '43,15,10'
    t.r(f'height: 202px; pointer-events: none; background: linear-gradient(180deg, rgba({rgb},0.75) 0%, rgba({rgb},0) 30%, rgba({rgb},0) 55%, {bg} 100%)',
        f'height: 202px; pointer-events: none; background: linear-gradient(180deg, rgba({rgb},0.86) 0%, rgba({rgb},0.55) 26%, rgba({rgb},0) 46%, rgba({rgb},0.4) 76%, {bg} 100%)')
    if debut: t.r('margin: -25px 0 0 -89px','margin: 0 0 0 -89px')
    else:
        t.r("'/_blob/fdd54a889d5481a49c61f4b96f12a249'","'"+ART+"'")
        t.r('height: 200px; object-fit: cover; object-position: 0 22%','height: 200px; object-fit: cover; object-position: 0 24%')
    t.r('top: 140px; margin: 0; text-align: center','top: 134px; margin: 0; text-align: center')
    t.r('top: 200px; text-align: center; font-size: 12px','top: 201px; text-align: center; font-size: 13px; line-height: 18px')
    t.r('top: 222px; bottom: 0; overflow-y: auto; padding: 4px 24px 32px','top: 231px; bottom: 0; overflow-y: auto; padding: 0 24px 40px')
    t.r('min-height:56px','min-height:64px',3).r('aria-pressed="{{ logOpen }}"','aria-expanded="{{ logOpen }}"')
    t.r('font:15px Jost','font:16px Jost')
    t.r('<p style="margin: 0 0 8px; font-size: 13px; font-weight: 300; line-height: 19px;','<p style="margin: 16px 0 10px; font-size: 15px; font-weight: 400; line-height: 22px;')
    t.r('margin: 0 0 12px; font-size: 11px;','margin: 0 0 14px; font-size: 12px;')
    t.r('min-height: 32px; display: inline-block; line-height: 32px','min-height: 44px; display: inline-block; line-height: 44px')
    t.r("font-family: 'Instrument Serif', serif; font-size: 18px; color: "+cream+'">{{ score.value','font-family: \'Instrument Serif\', serif; font-size: 22px; color: '+cream+'">{{ score.value')
    t.r('height: 44px; display: flex; align-items: center; padding: 0 18px' if not debut else 'height: 44px; flex: none; display: flex; align-items: center; padding: 0 18px','height: 44px; flex: none; display: flex; align-items: center; gap: 6px; padding: 0 18px')
    t.r('STREMIO ↗','STREMIO '+ico(NE,16))
    if debut: t.r('<div style="font-size: 11px; color: #f2c4bd">{{ film.watchNote','<div style="font-size: 12px; line-height: 17px; color: #f2c4bd">{{ film.watchNote')
    t.t=re.sub(r'\n\s*<div style="display: flex; align-items: center; justify-content: space-between">\n\s*(<h2 .*?</h2>)\s*</div>',r'\n      \1',t.t,count=1)
    t.r('width: 100%; height: 52px; display: flex;','width: 100%; height: 52px; margin-top: 24px; display: flex;')
    t.r('font-size: 13px; font-weight: 300; line-height: 21px','font-size: 14px; font-weight: 400; line-height: 22px; text-wrap: pretty')
    t.r('font-size: 18px; line-height: 22px">{{ nom }}','font-size: 18px; line-height: 22px; text-wrap: pretty">{{ nom }}')
    t.r('width: 46px; flex: none;','width: 46px; flex: none; font-variant-numeric: tabular-nums;')

def poster(t,cream,amber,debut):
    base(t,cream,amber,'#5c0f12' if debut else '#2b0f0a'); chevron(t); like(t,cream)
    rgb='92,15,18' if debut else '43,15,10'
    t.r(f'linear-gradient(180deg, rgba({rgb},0.85), rgba({rgb},0))',f'linear-gradient(180deg, rgba({rgb},0.88) 0%, rgba({rgb},0.72) 45%, rgba({rgb},0) 100%)')
    if debut:
        t.t,c=re.subn(r'top: 460px; width: 220px','top: 449px; width: 220px',t.t); assert c==1
        t.t,c=re.subn(r'(<h1 [^>]*><img src=")[^"]*"',lambda m:m[1]+DL+'"',t.t); assert c==1
        t.t,c=re.subn(r'src="[^"]*" alt="The Debut poster"',lambda m:'src="'+DP+'" alt="The Debut poster"',t.t); assert c==1
    else:
        t.r("'/_blob/fdd54a889d5481a49c61f4b96f12a249'","'"+ART+"'")
        t.t,c=re.subn(r'src="[^"]*" alt="" style="position: absolute; left: 24px; top: 476px',lambda m:'src="'+LOGO_URI+'" alt="" style="position: absolute; left: 24px; top: 457px',t.t); assert c==1
    t.r('top: 442px; text-align: center; font-size: 11px; letter-spacing: 0.22em','top: 428px; text-align: center; font-size: 12px; line-height: 16px; letter-spacing: 0.18em')
    t.r('top: 512px; text-align: center; font-size: 12px','top: 496px; text-align: center; font-size: 13px; line-height: 18px')
    t.r('top: 43px; text-align: center; font-size: 13px','top: 42px; text-align: center; font-size: 14px')
    t.r('top:532px;height:126px;','top:522px;box-sizing:border-box;height:147px;').r('padding:5px 0;border-top','padding:7px 0 8px;border-top')
    t.r('font-size:9px;letter-spacing:.16em','font-size:11px;line-height:15px;letter-spacing:.08em',4)
    t.r('gap:5px 10px','gap:6px 10px')
    t.r('font-size:10px;letter-spacing:.08em;opacity:.85','font-size:12px;line-height:16px;letter-spacing:.02em;display:flex;align-items:center;gap:6px;color:'+('#f2c4bd' if debut else '#e0b9a0'))
    t.r('shortlists →</div>','shortlists '+ico(RT,14)+'</div>')
    t.r('top: 666px; height: 44px','top: 673px; height: 44px')
    t.r('position:absolute;left:24px;right:24px;top:716px','position:absolute;left:24px;right:24px;top:720px')
    t.r('<div sc-camel-on-mouse-leave="{{ leave }}" style="display: flex">','<div sc-camel-on-mouse-leave="{{ leave }}" style="display: flex; margin-right: -7px">')
    t.r('top: 780px; display: flex','top: 784px; display: flex')
    for w,j in (('HOME','flex-start'),('DETAILS','flex-end')):
        t.t,c=re.subn(r'justify-content: center; (text-decoration: none; font-size: 13px">%s</a>)'%w,r'justify-content: %s; \1'%j,t.t); assert c==1

LK={'__name__':'lk'}; exec(open('tools/looks.py').read(),LK)
OPT={'__name__':'opt'}; exec(open('tools/options.py').read(),OPT)
_poster=poster
def poster(t,cream,amber,debut):
    _poster(t,cream,amber,debut); t.t=OPT['apply'](t.t,'D',OPT['F']['d' if debut else 'o']); t.t=LK['poster'](t.t,LK['F']['d' if debut else 'o'])
_detail=detail
def detail(t,cream,amber,bg,debut):
    _detail(t,cream,amber,bg,debut); t.t=LK['detail'](t.t,LK['F']['d' if debut else 'o'])

def watch(t):
    base(t,'#fbead0','#ffc06a','#2b0f0a'); chevron(t)
    t.t,c=re.subn(r'<div style="([^"]*)">WHERE TO WATCH</div>',r'<div style="\1; pointer-events: none">WHERE TO WATCH</div>',t.t); assert c==1
    t.r('left: 16px; top: 24px','left: 16px; top: 24px')
    t.r('line-height: 40px; color: #ffc06a">Buy or rent','line-height: 40px; margin-bottom: 10px; color: #ffc06a">Buy or rent')
    t.r('<span aria-hidden="true">↗</span></a></sc-for>',ico(NE,16)+'</a></sc-for>').r('<span aria-hidden="true">↗</span></a>',ico(NE,18)+'</a>')
    t.r('font-size: 12px; font-weight: 500; color: #ffc06a','font-size: 13px; font-weight: 500; color: #ffc06a',2)
    t.r('font-size: 14px; line-height: 20px; margin-top: 4px','font-size: 15px; line-height: 22px; margin-top: 6px; text-wrap: pretty')
    t.r('font-size: 12px; color: #e0b9a0">Brazil','font-size: 13px; color: #e0b9a0">Brazil')
    t.r('font-size: 13px; line-height: 18px">{{ row.main }}','font-size: 14px; line-height: 20px; margin-top: 2px">{{ row.main }}').r('font-size: 12px; line-height: 18px; color: #e0b9a0">{{ row.note','font-size: 13px; line-height: 19px; color: #e0b9a0">{{ row.note')

O=('#fbead0','#ffc06a','#2b0f0a'); V=('#fff3e2','#ffd978','#5c0f12')
FN={'dcab9638':categories,'8cdcae28':shortlists,'44f98eed':lambda t:detail(t,*O,False),'52451d11':lambda t:detail(t,*V,True),
 '6505fe2c':lambda t:poster(t,*O[:2],False),'501ab8a7':lambda t:poster(t,*V[:2],True),'d8901c94':watch}
get=lambda h,n:json.loads(re.search(r'<script type="__bundler/%s">\n?(.*?)</script>'%n,h,re.S)[1])
def put(h,n,o):
    j=json.dumps(o,ensure_ascii=False,separators=(',',':')).replace('</','<\\u002F').replace('<!--','<\\u0021--')
    return re.sub(r'(<script type="__bundler/%s">\n?).*?(\s*</script>)'%n,lambda m:m[1]+j+m[2],h,count=1,flags=re.S)
os.makedirs('new',exist_ok=True); outs={}
from rating import move
raw=lambda k:open(glob.glob('un/%s*.html'%k)[0]).read()
RAWMAP=[('sc-camel-view-box','viewBox'),('sc-camel-on-click','onClick'),('sc-camel-on-mouse-leave','onMouseLeave'),('sc-camel-on-mouse-enter','onMouseEnter')]
full={}; TT={}
for k,fn in FN.items(): TT[k]=T(get(raw(k),'template'),k); fn(TT[k])
for a,b,c,l,g in (('6505fe2c','44f98eed',O[1],'#8f4c2e','Film.dc.html'),('501ab8a7','52451d11',V[1],'#a8453f','Debut.dc.html')): TT[a].t,TT[b].t=move(TT[a].t,TT[b].t,c,l,g)
import one
ONE={'6505fe2c':('o',0),'501ab8a7':('d',0),'44f98eed':('o',1),'52451d11':('d',1)}
ONE={k:one.make(f,TT[{'o':'6505fe2c','d':'501ab8a7'}[f]].t,st) for k,(f,st) in ONE.items()}
import films as FI
ONE={k:FI.official(h,'The Odyssey' if k in('6505fe2c','44f98eed') else 'The Debut') for k,h in ONE.items()}
for k,h in ONE.items(): open(f'home/one-{k}.html','w').write(h)
for k in FN:
    h=raw(k); t=TT[k]
    if k=='52451d11': t.t=t.t.replace('71b72545-27ea-45ec-8bf5-c5ee1fca33c5',DW)
    full[k]=t.t; man=get(h,'manifest')
    for a in [a for a in man if a not in t.t and man[a]['mime'].startswith('image')]: del man[a]
    outs[k]=put(put(h,'template',t.t),'manifest',man)
for k,src,uid in (('49034927','6505fe2c','f3d76ba1'),('fe148b0b','501ab8a7','ebe26808')):
    h=raw(k); man=get(h,'manifest'); a=[x for x in man if x.startswith(uid)][0]
    inner=gzip.decompress(base64.b64decode(man[a]['data'])).decode() if man[a]['compressed'] else base64.b64decode(man[a]['data']).decode()
    x=full[src]; body=x[x.index('<div style="width: 390px'):x.rindex('</x-dc>')]; logic=x[x.index('<script type="text/x-dc"'):]; logic=logic[:logic.index('</script>')]
    for p,q in RAWMAP: body=body.replace(p,q)
    i=inner.index('<div style="width: 390px'); j=inner.rindex('</x-dc>'); inner=inner[:i]+body+inner[j:]
    i=inner.index('<script type="text/x-dc"'); j=inner.index('</script>',i); inner=inner[:i]+logic+inner[j:]
    assert '/_blob/' not in inner
    man[a]={'mime':'text/html','compressed':True,'data':base64.b64encode(gzip.compress(inner.encode(),9)).decode()}
    t=T(get(h,'template'),k); base(t,*(O if k=='49034927' else V))
    outs[k]=put(put(h,'manifest',man),'template',t.t)
for k,h in outs.items(): open('new/'+os.path.basename(glob.glob('un/%s*.html'%k)[0]),'w').write(h)
# outer page
H=open('page/index.html').read(); M=get(H,'manifest')
for f in glob.glob('new/*.html'):
    k=os.path.basename(f)[:-5]; assert k in M; M[k]={'mime':'text/html','compressed':True,'data':base64.b64encode(gzip.compress(open(f,'rb').read(),9)).decode()}
k=[k for k in M if k.startswith('dcab9638')][0]
M[k]={'mime':'text/html','compressed':True,'data':base64.b64encode(gzip.compress(open('home/bold3.html','rb').read(),9)).decode()}
for q,h in ONE.items():
    k=[k for k in M if k.startswith(q)][0]; M[k]={'mime':'text/html','compressed':True,'data':base64.b64encode(gzip.compress(h.encode(),9)).decode()}
o=T(get(H,'template'),'outer')
o.r('<h2>Categories</h2>','<h2>Home</h2>').r('title="Categories"','title="Home"')
# new screens, placed right after the home page
import uuid
sec=''
for title,fn in (('Moods','mood'),('My predictions','picks'),('My ratings','ratings'),('Movies','movies')):
    k=str(uuid.uuid5(uuid.NAMESPACE_URL,'oscars/'+fn)); M[k]={'mime':'text/html','compressed':True,'data':base64.b64encode(gzip.compress(open('home/'+fn+'.html','rb').read(),9)).decode()}
    H=re.sub(r'(<script type="__bundler/page_order">\s*\[)',lambda m:m[1]+'"'+k+'",',H,count=1)
    sec+=f'<section class="board"><h2>{title}</h2><iframe src="about:blank#{k}" title="{title}" width="390" height="844" loading="eager" style="width:390px;height:844px;border-radius:44px"></iframe></section>\n'
o.r('<section class="board"><h2>Shortlists</h2>',sec+'<section class="board"><h2>Shortlists</h2>')
o.r('body{margin:0;padding:48px;display:flex;flex-direction:column;align-items:flex-start;gap:48px}','body{margin:0;padding:48px;display:flex;flex-flow:row wrap;justify-content:center;align-items:flex-start;gap:48px}\n@media (max-width:485px){body{padding:24px 0}.board h2{padding:0 24px}}')
o.r('color:#6b6a68}','color:#5f5e5b}')
# every other film: one real page beside this board, filled in with the film that was tapped
FM=json.load(open('home/films-map.json'))
import shutil; shutil.rmtree('out/board',ignore_errors=True); os.makedirs('out/board/films'); shutil.copytree('home/stories','out/board/stories')
for i,(k,v) in enumerate(sorted(FM.items())): v.append(i%14)
for i in range(14): open(f'out/board/films/pictures-{i}.json','w').write(json.dumps({v[0]:json.load(open(f'out/films/{v[0]}.json')) for v in FM.values() if v[5]==i},separators=(',',':')))
for x in [f'words-{i}.json' for i in range(8)]+['film.html']: shutil.copy('out/films/'+x,'out/board/films/'+x)
o.t=re.sub(r'(<iframe [^>]*></iframe></section>)(?!.*</section>)',lambda m:m[1]+'\n<section class="board"><h2 id="fh">Any other movie: Digger</h2><iframe id="ff" src="films/film.html" title="Digger" width="390" height="844" style="width:390px;height:844px;border-radius:44px"></iframe></section>',o.t,count=1,flags=re.S)
assert 'id="ff"' in o.t
for k in ('49034927','fe148b0b','8cdcae28'):   # two rating previews and the old shortlists page, which the person deleted
    o.t,c=re.subn(r'<section class="board"><h2>[^<]*</h2><iframe src="about:blank#%s[^>]*></iframe></section>\s*'%k,'',o.t); assert c==1
    u=[x for x in M if x.startswith(k)][0]; del M[u]; H=re.sub(r'(<script type="__bundler/page_order">)(.*?)(</script>)',lambda m:m[1]+json.dumps([x for x in json.loads(m[2]) if x!=u])+m[3],H,count=1,flags=re.S)
files={'Main':0,'Mood':1,'Picks':2,'Ratings':3,'Soon':3,'Movies':4,'Film':5,'Poster':6,'Watch':7,'Debut':8,'DebutPoster':9}
o.r('</body>','''<script>
(function(){var FB=%s,cur='digger';
// the words of a film and its pictures come separately: only the words change with the news
var PK={};function get(u,v){return fetch('films/'+u+'.json'+(window.FILMV?'?v='+v:'')).then(function(r){if(!r.ok)throw 0;return r.json()})}
function data(s){var m=FB[s],k='words-'+m[3];PK[k]=PK[k]||get(k,m[4]).catch(function(){PK[k]=0;throw 0});return Promise.all([PK[k],get('pictures-'+m[5],0)]).then(function(r){return Object.assign({oscarsFilm:'data'},r[0][s],r[1][s])}).catch(function(){return{oscarsFilm:'none'}})}
function film(s,go){var m=FB[s],x=document.getElementById('ff'),y;if(!m||!x)return;cur=s;y=x.cloneNode(false);y.title=m[0];y.src='films/film.html'+m[1];x.replaceWith(y);document.getElementById('fh').textContent='Any other movie: '+m[0];if(go)y.parentNode.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth',block:'start',inline:'center'})}
window.addEventListener('message',function(e){var x=document.getElementById('ff');if(!x||!e.data||e.data.oscarsFilm!=='get'||e.source!==x.contentWindow)return;var s=cur;data(s).then(function(j){if(s===cur)x.contentWindow.postMessage(j,'*')})});
window.addEventListener('message',function(e){var s=e.data&&e.data.oscarsCover;if(!s||!FB[s]||![].some.call(document.querySelectorAll('.board iframe'),function(x){return x.contentWindow===e.source}))return;data(s).then(function(j){if(j.art)e.source.postMessage({oscarsCover:s,img:j.mini||j.art},'*')})});
var order=%s;window.addEventListener('message',function(e){var h=e.data&&e.data.oscarsScreen;if(typeof h!=='string')return;
var f=[].slice.call(document.querySelectorAll('.board iframe'));if(!f.some(function(x){return x.contentWindow===e.source}))return;f=f.filter(function(x){return x.className!=='under'});
var z=/^film-([a-z0-9-]+)[.]dc[.]html$/.exec(h);if(z){film(z[1],true);return}
h=h.replace('.dc.html','');// a film always opens on its poster; only the way back from Where to watch returns to the details
if((h==='Film'||h==='Debut')&&f[order.Watch].contentWindow!==e.source)h=h==='Film'?'Poster':'DebutPoster';var i=order[h];if(i===undefined)return;
f[i].parentNode.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'auto':'smooth',block:'start',inline:'center'});
var at={Film:1,Debut:1,Poster:0,DebutPoster:0}[h];if(at!==undefined)f[i].contentWindow.postMessage({oscarsShow:at,now:1},'*')})})()
'''%(json.dumps({v[0]:[k,v[1],*v[2:]] for k,v in FM.items()},ensure_ascii=False),json.dumps(files))+open('tools/store.js').read()+'''</script>
</body>''')
assert H.count('<title>Oscars app screens</title>')==1
H=H.replace('<title>Oscars app screens</title>','<title>Oscars app screens</title>\n  <meta name="claude:search" content="Overview board of nine phone screens for an Oscars film app: home page with categories and an awards calendar, film details, posters, where to watch and star ratings. The screens are tappable, so you can like, rate, review and switch lists. Dark brown and deep red look with film posters, serif titles and amber accents. Also: mobile app mockup, UI design, awards season tracker.">',1)
H=put(put(H,'manifest',M),'template',o.t); os.makedirs('out',exist_ok=True); open('out/index.html','w').write(H); open('out/board/index.html','w').write(H); print('MB',round(len(H)/1e6,2))
