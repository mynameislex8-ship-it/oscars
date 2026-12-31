import re,json,glob
get=lambda h,n:json.loads(re.search(r'<script type="__bundler/%s">\n?(.*?)</script>'%n,h,re.S)[1])
def put(h,n,o):
    j=json.dumps(o,ensure_ascii=False,separators=(',',':')).replace('</','<\\u002F').replace('<!--','<\\u0021--')
    return re.sub(r'(<script type="__bundler/%s">\n?).*?(\s*</script>)'%n,lambda m:m[1]+j+m[2],h,count=1,flags=re.S)
SER="font-family:'Instrument Serif',serif;"
AR='<svg width="14" height="14" sc-camel-view-box="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="flex:none"><path d="M4 12h16M14 6l6 6-6 6"></path></svg>'
F={'o':dict(k='6505fe2c',href='Film.dc.html',am='#ffc06a',mu='#e0b9a0',ln='#7a3b22',ln2='#5a2a1a',rgb='43,15,10',bg='#2b0f0a',main=[('Christopher Nolan','director, screenplay'),('Matt Damon','actor'),('Hathaway · Morton','supporting actress'),('John Leguizamo','supporting actor')],n=17,s=7,noms=[('Director','Christopher Nolan'),('Actor','Matt Damon'),('Supporting Actress','Anne Hathaway, Samantha Morton'),('Supporting Actor','John Leguizamo')]),
 'd':dict(k='501ab8a7',href='Debut.dc.html',am='#ffd978',mu='#f2c4bd',ln='#a8434a',ln2='#93303a',rgb='92,15,18',bg='#5c0f12',main=[('Julianne Moore','actress'),('Paul Giamatti','supporting actor'),('Jesse Eisenberg','screenplay')],n=6,s=3,noms=[('Actress','Julianne Moore'),('Supporting Actor','Paul Giamatti'),('Original Screenplay','Jesse Eisenberg'),('Original Song','This City May Have Chewed Me Up')])}
def block(o,f):
    am,mu,ln,ln2=f['am'],f['mu'],f['ln'],f['ln2']; B=lambda S,h,st,inner:(S,f'<a href="{f["href"]}" style="position:absolute;left:24px;right:24px;top:{522+S}px;box-sizing:border-box;height:{h}px;text-decoration:none;color:inherit;{st}">{inner}</a>')
    cnt=f'<div style="display:flex;align-items:center;justify-content:center;gap:6px;font-size:12px;line-height:16px;letter-spacing:.02em;color:{mu}">{f["n"]} expected noms · {f["s"]} shortlists {AR}</div>'
    if o=='D': # big number with the main awards beside it
        row=lambda n,l:f'<div style="display:flex;align-items:baseline;gap:7px;white-space:nowrap;{SER}line-height:23px"><span style="font-size:19px">{n}</span><span style="font-size:14px;font-style:italic;color:{am}">{l}</span></div>'
        return B(26,170,'display:flex;align-items:center;justify-content:center;gap:22px;padding:4px 0 8px',
         f'<div style="flex:none;display:flex;flex-direction:column;align-items:center"><div style="{SER}font-size:150px;line-height:112px;height:120px;letter-spacing:-.03em;color:{am}">{f["n"]}</div><div style="display:flex;align-items:center;gap:5px;white-space:nowrap;font-size:12px;line-height:16px;color:{mu}">{f["s"]} shortlists {AR}</div></div><div style="flex:none"><div style="{SER}font-size:25px;line-height:28px;margin-bottom:5px;white-space:nowrap">expected nominations</div><div style="{SER}font-size:19px;line-height:23px">Best Picture</div>{"".join(row(n,l) for n,l in f["main"])}</div>')
    if o=='A': # billing block, as at the foot of a film poster
        it=''.join(f'<span style="display:inline-block;white-space:nowrap;margin:0 5px"><span style="font-size:13.5px;font-style:italic;color:{am}">{l.lower()}</span>&nbsp;<span style="font-size:17px;text-transform:uppercase;letter-spacing:.015em">{n}</span></span> ' for l,n in [('Nominee','')][:0]+f['noms'])
        return B(44,152,'display:flex;flex-direction:column;justify-content:space-between;text-align:center;padding:4px 0 12px',f'<div style="{SER}line-height:23px;text-wrap:balance"><span style="display:block;font-size:24px;line-height:28px;font-style:italic;margin-bottom:2px">Best Picture</span>{it}</div>{cnt}')
    if o=='B': # big number beside the names
        return B(44,152,'display:flex;align-items:center;justify-content:center;gap:20px;padding:0 0 6px',
         f'<div style="{SER}font-size:136px;line-height:104px;height:112px;letter-spacing:-.03em;color:{am}">{f["n"]}</div><div><div style="{SER}font-size:30px;line-height:31px">expected<br>nominations</div><div style="{SER}font-style:italic;font-size:19px;line-height:24px;margin-top:4px;color:{am}">including Best Picture</div><div style="display:flex;align-items:center;gap:6px;font-size:13px;line-height:18px;margin-top:4px;color:{mu}">{f["s"]} shortlists {AR}</div></div>')
    rows=''.join(f'<div style="display:flex;align-items:baseline;gap:8px;height:27px;line-height:27px"><span style="flex:none;font-size:13px;color:{am}">{l}</span><span aria-hidden="true" style="flex:1;min-width:12px;border-bottom:1.5px dotted {mu};opacity:.45;transform:translateY(-3px)"></span><span style="flex:none;{SER}font-size:19px">{n}</span></div>' for l,n in [(l,n.replace('Anne Hathaway, Samantha Morton','Hathaway · Morton')) for l,n in f['noms']])
    return B(22,172,'display:flex;flex-direction:column;justify-content:space-between;padding:0 0 10px',f'<div><div style="{SER}font-style:italic;font-size:28px;line-height:34px;text-align:center">Best Picture</div>{rows}</div>{cnt}')
def apply(t,o,f):
    S,b=block(o,f)
    def one(p,r,fl=0):
        nonlocal t
        t,c=re.subn(p,r,t,flags=fl); assert c==1,(o,c,p)
    one(r'<a href="[^"]*" style="position:absolute;left:24px;right:24px;top:522px.*?</a>',lambda m:b,re.S)
    one(r'\n  <div style="position:absolute;left:24px;right:24px;top:720px.*?</button></div>',lambda m:'',re.S)
    one(r'width: 390px; height: 440px; overflow: hidden',f'width: 390px; height: {440+S}px; overflow: hidden')
    one(r'top: 344px; width: 390px; height: 96px;([^"]*?)linear-gradient\(180deg, rgba\([^)]*\), #\w+\)',lambda m:f'top: {344+S-24}px; width: 390px; height: 121px;{m[1]}linear-gradient(180deg, rgba({f["rgb"]},0), rgba({f["rgb"]},.75) 62%, {f["bg"]})')
    one(r'top: 428px; text-align',f'top: {428+S}px; text-align')
    one(r'top: (457|449)px;',lambda m:f'top: {int(m[1])+S}px;')
    one(r'top: 496px; text-align',f'top: {496+S}px; text-align')
    one(r'top: 673px; height: 44px; display: flex;',f'top: 716px; height: 60px; border-top: 1px solid {f["ln"]}; border-bottom: 1px solid {f["ln"]}; display: flex;')
    return t
if __name__=='__main__':
    for x,f in F.items():
        h=open(glob.glob('new/%s*.html'%f['k'])[0]).read()
        for o in 'ABC': open(f'opt/{o}-{x}.html','w').write(put(h,'template',apply(get(h,'template'),o,f)))
