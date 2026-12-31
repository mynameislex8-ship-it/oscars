"""the whole awards season in one place: which show has named whom, and who won. The trophy shelf, the race and the calendar all read this.
Critics Choice and Golden Globes nominations: the saved Wikipedia pages. Everything later: home/news.json."""
import re,json,base64,html
import news as NW,facts as X
esc=html.escape
# key, name, short name, its nominations and its ceremony in the calendar
SHOWS=[('cc','Critics Choice','Critics',None,'Critics Choice Awards'),('gg','Golden Globes','Globes',None,'Golden Globes'),('ba','BAFTA','BAFTA','BAFTA nominations','BAFTA Film Awards'),('ac','Actor Awards','Actor','Actor Awards nominations','Actor Awards'),('os','Oscars','Oscars','Oscar nominations announced','The 99th Oscars')]
MN=['January','February','March']
def when(ev,short=0):
    import newhome as N
    e=next(e for e in N.EV if e[4]==ev); return (MN[e[0]-1][:3] if short else MN[e[0]-1])+' '+str(e[1])
def cere(k):
    "the day of the ceremony, and its start time in Brasilia time while it is still to come"
    import newhome as N,datetime
    b=next(x[4] for x in SHOWS if x[0]==k); e=next(e for e in N.EV if e[4]==b); d=datetime.date(2027,e[0],e[1])
    t='' if wins(k) else '<br>'+(N.TIME[b]+', Brasília time' if b in N.TIME else 'Time not confirmed yet')
    return f'<p class="cd3"><svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.500 2"/></svg><span><b>{d:%A}, {when(b)}</b>{t}</span></p>'
def noms(k):
    "film -> [(category, person)], or None while the show has not named anyone"
    if k in('cc','gg'): return X.CC if k=='cc' else X.GG
    ev=next(s[3] for s in SHOWS if s[0]==k); e=NW.get(ev,'nominations')
    if not e: return None
    R={}
    for c,f,n in e['rows']: R.setdefault(f,[]).append((c,n))
    return R
def wins(k): e=NW.get(next(s[4] for s in SHOWS if s[0]==k),'winners'); return e['rows'] if e else None
def oscar(c,k):
    "which Oscar categories an award of another show stands for"
    c=c.lower()
    if k=='os': return [c]
    if k=='ac' and re.search('cast|ensemble',c) and 'stunt' not in c: return ['picture']
    if re.search('young|comedy(?! or)|musical or comedy$(?<!picture – musical or comedy)|stunt|box office|breakthrough|rising|debut|outstanding british|british short',c) and not re.search('motion picture|actor in a|actor – ',c): return []
    if 'actor' in c or 'actress' in c:
        w='actress' if 'actress' in c or 'female' in c else 'actor'; return [('supporting ' if 'support' in c else '')+w]
    for a,b in (('director','director'),('original screenplay','original screenplay'),('adapted screenplay','adapted screenplay')):
        if a in c: return [b]
    if 'screenplay' in c: return ['original screenplay','adapted screenplay']
    for a,b in (('animated','animated feature'),('non-english|not in the english|foreign|international','international feature'),('documentary','documentary feature'),('cast','casting'),('cinematography','cinematography'),('edit','film editing'),('production design','production design'),('costume','costume design'),('make|hair','makeup & hairstyling'),('score','original score'),('song','original song'),('sound','sound'),('visual','visual effects')):
        if re.search(a,c): return [b]
    return ['picture'] if re.search('picture|best film|^film$',c) else []
n_=lambda s:re.sub(r'[^a-z0-9]','',X.re.sub(r'\(.*','',s).lower())
HAS={'cc':lambda c:not re.search('documentary|short',c),'gg':lambda c:c in('picture','director','actor','actress','supporting actor','supporting actress','original screenplay','adapted screenplay','animated feature','international feature','original score','original song'),'ac':lambda c:c in('picture','actor','actress','supporting actor','supporting actress'),'ba':lambda c:c!='original song' and 'short' not in c,'os':lambda c:True}
def mark(k,c,i):
    "n nominated, w won, - not nominated, . not announced yet"
    N=noms(k); W=wins(k)
    if N is None: return '.'
    who=n_(i.get('n') or '') if re.search('director|act|song',c) else ''
    hit=lambda cat,f,p:f==i['f'] and c in oscar(cat,k) and (not who or 'song' not in c and 'act' not in c and k!='os' or who in n_(p) or n_(p) in who and n_(p))
    if W and any(hit(a,f,p) for a,f,p in W): return 'w'
    return 'n' if any(hit(a,i['f'],p) for a,p in N.get(i['f'],[])) else '-'
def race(D):
    "per category: the shows that have this award, and one mark per show for every nominee"
    o=[]
    for c in D:
        n=c['c'].lower().replace('best ',''); K=[s[0] for s in SHOWS if HAS[s[0]](n)]
        o.append([K,[''.join(mark(k,n,i) for k in K) for i in c['p']]] if any(noms(k) is not None for k in K) else 0)
    return o
def head(): return {k:[nm,sh,'' if noms(k) is not None else when(a,1)] for k,nm,sh,a,b in SHOWS}
def top(k,n=5):
    N=noms(k); return sorted(((f,len(v)) for f,v in N.items()),key=lambda x:-x[1])[:n] if N else []
_b=lambda p:'data:image/webp;base64,'+base64.b64encode(open(p,'rb').read()).decode()
def css(ks=('os','cc','gg','ba','ac'),h=264):
    "the five drawn trophies, sized by --h (tools/trophies.py)"
    import io
    from PIL import Image
    o='.'+',.'.join('t-'+k for k in ks)+'{display:block;flex:none;height:var(--h);background:center/100% 100% no-repeat}'
    for k in ks:
        i=Image.open(f'home/dr-{k}.webp').convert('RGBA'); i=i.resize((round(i.width*h/i.height),h),Image.LANCZOS); b=io.BytesIO(); i.save(b,'WEBP',quality=86); o+=f'.t-{k}{{width:calc(var(--h)*{i.width/h:.3f});background-image:url(data:image/webp;base64,{base64.b64encode(b.getvalue()).decode()})}}'
    return o
# ---- the trophy shelf on a movie's page
SHCSS='''.shf{display:grid;margin:24px -24px 0;padding:0 16px;position:relative}.shf:before{content:"";position:absolute;left:0;right:0;top:132px;height:14px;background:linear-gradient(180deg,color-mix(in srgb,var(--am) 70%,var(--bg)) 0 1.5px,color-mix(in srgb,var(--bg) 62%,#000) 1.5px,color-mix(in srgb,var(--bg) 44%,#000));box-shadow:0 12px 18px -4px rgba(0,0,0,.38)}
.shf .tr{background:none;height:132px}.shf .tr i{--h:104px;filter:none}.shf .t-os{--h:116px!important}.shf .t-ba{--h:96px!important}.shf b{height:32px;margin-top:26px;font-size:27px;line-height:32px;white-space:nowrap}.shf b.dt{font-size:20px;font-weight:400;position:relative;top:3px}.shf button{min-width:0;color:inherit}.shf button:disabled{opacity:1}.shf .nm2{font-size:15px}
.shf .off .tr i,.pp.off .ph3 .tr i{filter:brightness(0);opacity:.26}.shf .off b,.shf .off .nm2{opacity:.78}.shf .won .tr i,.pp.won .ph3 .tr i{filter:drop-shadow(0 0 3px #fff0bd) drop-shadow(0 0 13px rgba(255,216,120,.95))}
.ph3{height:246px!important}.ph3 .tr i{--h:176px}.ph3 .cd3{display:flex;align-items:flex-start;gap:8px;margin-top:11px;font-size:16px;line-height:21px}.cd3 svg{flex:none;width:19px;height:19px;margin-top:1px;fill:none;stroke:currentColor;stroke-width:1.8;stroke-linecap:round}.cd3 b{font-weight:600}.ph3 .t-ba{--h:138px!important}.pp .say{font:400 17px/25px Jost,sans-serif;margin:0;padding:28px 0 8px}.ph3 .n3.dt{font-size:44px;line-height:48px}'''
def shelf(f,cnt,lab,body,cats,one,W,ic):
    "f: title. cnt, lab, body: the Oscars part as the page already makes it. Returns the shelf and its popups"
    L=[('os','Oscars','Oscars',str(cnt),lab,body,'' if cnt and str(cnt)!='0' else 'off')]; short=all(c.endswith('Short') for c in cats) if cats else False; doc=cats and 'Documentary Feature' in cats
    from calendar2 import WHAT
    for k,nm,sh,a,b in [SHOWS[i] for i in(1,0,2,3)]:
        N=noms(k); v=(N or {}).get(f,[])
        if not v and (short or doc and k!='ba'): continue
        if N is None: L.append((k,nm,sh,when(a,1),'',f'<p class="say">Nominations come out {when(a)}. The ceremony is on {when(b)}.</p>','off')); continue
        w=NW.won(nm,f); W_=wins(k)
        if not v: L.append((k,nm,sh,'0','nominations',f'<p class="say">Not nominated.'+('' if W_ else f' The ceremony is on {when(b)}.')+'</p>','off')); continue
        h=one.won(nm,f)+one.noms(dict(name=nm,count=str(len(v)),items=[NW.item(*z) for z in v]),f)
        L.append((k,nm,sh,f'{len(w)} of {len(v)}' if W_ else str(len(v)),'won' if W_ else 'nomination'+('s' if len(v)!=1 else ''),h,'won' if w else ''))
    if wins('os') is not None:
        w=NW.won('Oscars',f); t=L[0]; L[0]=(*t[:3],f'{len(w)} of {cnt}','won',t[5],'won' if w else t[6])
    num=lambda c:f'<b class="dt">{c}</b>' if re.match('[A-Z]',c) else f'<b>{one.N2(c)}</b>' if c.isdigit() else f'<b>{c}</b>'
    T=lambda k:f'<i class="t-{k}"></i>'
    A=f'<div class="shf" style="grid-template-columns:repeat({len(L)},1fr)" role="group" aria-label="Awards">'+''.join((f'<button disabled class="nopop {s}" aria-label="{esc(nm)}: {c} {esc(e) or "nominations"}">' if s=='off' else f'<button data-p="{i}" aria-haspopup="dialog" class="{s}" aria-label="{esc(nm)}: {c} {esc(e)}">')+f'<span class="tr" aria-hidden="true">{T(k)}</span>{num(c)}<span class="nm2">{sh}</span>'+'</button>' for i,(k,nm,sh,c,e,h,s) in enumerate(L))+'</div>'
    B='<div class="ov" hidden><div class="sh3" role="dialog" aria-modal="true" aria-label="Nominations"><button class="xx" aria-label="Close">'+ic('M5 5l14 14M19 5L5 19')+'</button><div class="sr">'+''.join('<div class="pp" hidden></div>' if s=='off' else f'<div class="pp {s}" hidden><div class="ph3"><span class="tr" aria-hidden="true">{T(k)}</span><div>{num(c).replace("<b>","<b class=n3>").replace("<b class=\"dt\"","<b class=\"n3 dt\"")}<h2>{W(nm)}</h2><p>{esc(e) if e else "nominations"}</p>{cere(k)}</div></div>{f"<div class=\"big3\">{h}</div>" if h else ""}</div>' for k,nm,sh,c,e,h,s in L)+'</div></div></div>'
    return A,B
if __name__=='__main__':
    D=json.load(open('home/data.json'))
    for c,r in zip(D,race(D)): print(c['c'],r)
