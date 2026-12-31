import re
s=open('tools/home.py').read(); i=s.index('\nIMG={'); s=s[:i]+"\nFONTS+=\"@font-face{font-family:Fr;font-weight:100 900;src:url(data:font/woff2;base64,%s)}\"%base64.b64encode(open('assets/fraunces.woff2','rb').read()).decode()"+s[i:]; open('tools/home.py','w').write(s)
s=open('tools/one.py').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
r("'''\nCSS=H.FONTS+H.OSC+CSS",r"""/* thin against heavy */
.w{font-family:Fr,serif;font-weight:300;letter-spacing:-.025em}.w strong{font-weight:800}
.bd h2.w{font-size:35px;line-height:40px;letter-spacing:-.045em;font-weight:250}.nr b.w{font-size:18.500px;line-height:24px}.g2.w>div{font-size:17px;line-height:22px;font-weight:550}.ca3 b.w{font-size:18px;line-height:24px}
#oscars .big{font-family:Fr,serif;font-weight:200;font-size:186px;letter-spacing:-.07em;margin-right:4px}#oscars .big strong{font-weight:850}#oscars .hd3 h2.w{font-size:30px;line-height:32px}
.go{font-family:Fr,serif;font-weight:300;font-size:16px;letter-spacing:-.02em}.go strong{font-weight:700}
#story .top{display:grid;grid-template-columns:132px 1fr;padding:0!important;min-height:100px}#story .top>*{display:flex;flex-direction:column;justify-content:center;padding:14px 18px}#story .wn{height:auto;align-items:flex-start;justify-content:center;gap:6px;border-right:2px dotted var(--bg);font:300 22px/24px Fr,serif;letter-spacing:-.03em;color:inherit}#story .wn strong{font-weight:800}#story .top .av{text-align:left}#story .top .av b{font:300 24px/27px Fr,serif;letter-spacing:-.035em}#story .top .av strong{font-weight:800}#story .top .av span{font-size:14px;line-height:18px;margin-top:5px}
#story .mid{padding:16px 10px 16px}#story .sc{grid-template-columns:repeat(4,1fr);margin:0}#story .sc a,#story .sc button{display:block;text-align:center;font:400 13px/18px Jost,sans-serif;color:inherit}#story .sc b{font:850 25px/30px Fr,serif;color:inherit;letter-spacing:-.04em;margin:0;height:30px}#story .sc small{font:250 13px/16px Fr,serif;opacity:1;letter-spacing:0}#story .sc button{border-left:1px solid color-mix(in srgb,var(--bg) 35%,transparent)}#story .sc button svg{display:block;margin:0 auto}
#story .nom{padding:14px 10px 16px;display:grid;grid-template-columns:1fr 1fr 1fr}.nom button{display:block;text-align:center;font:400 13px/17px Jost,sans-serif}.nom button+button{border-left:1px solid color-mix(in srgb,var(--bg) 35%,transparent)}.nom b{display:block;font:850 38px/42px Fr,serif;letter-spacing:-.05em}.nom b i{font-style:normal;font-weight:200}.sg button:active{opacity:.65}
.aw3{display:flex;align-items:center;gap:16px}.aw3>b{font:850 62px/60px Fr,serif;letter-spacing:-.07em}.aw3>b i{font-style:normal;font-weight:200}.aw3>span{font-size:22px;line-height:25px}.aw3 small{display:block;font:400 14px/18px Jost,sans-serif;letter-spacing:0}#more .big3+.big3{margin-top:16px}#more .sg.hd{padding-top:10px;padding-bottom:12px}#more .hd:last-child b{font-size:62px}
.dy3 b{font:850 27px/32px Fr,serif!important;letter-spacing:-.05em!important}.dy3 li b.th{font-weight:200!important}.dy3 div{font:300 19px/23px Fr,serif;letter-spacing:-.025em}#more .od b{font-size:46px!important;line-height:46px!important}#more .od li{grid-template-columns:72px 1fr auto}#more .od div{font-size:24px!important;font-weight:800}
#you .rr .l{font:300 20px/26px Fr,serif;letter-spacing:-.025em}#you .rr .l strong{font-weight:800}
'''
CSS=H.FONTS+H.OSC+CSS""")
r("def roles(rows,title,writer):","""def W(t):
    "thin first word, heavy last word"
    a,_,b=str(t).rpartition(' '); return (esc(a)+' ' if a else '')+f'<strong>{esc(b)}</strong>'
N2=lambda n:(lambda n:f'<i>{n[0]}</i>{n[1:]}' if len(n)>1 else n)(str(n))
def roles(rows,title,writer):""")
r("f'<li><b>{esc(a)}</b><span>{esc(b)}</span></li>' for a,b in L)","f'<li><b class=\"w\">{W(a)}</b><span>{esc(b)}</span></li>' for a,b in L)")
r('<div class="g2">{"".join(cell','<div class="g2 w">{"".join(cell')
r("def dates(f):",'''def noms(x,title):
    "every nomination from another award, printed on its own ticket"
    rows=[[y.split(' · ')[0],' · '.join(y.split(' · ')[1:]),1,0] for y in x['items']]; top,ppl,rest=split(rows,title)
    L=[(title,c) for c in top]+[(n,', '.join(c)) for n,c in ppl.items()]
    return f'<div class="big3"><div class="sg hd"><div class="aw3"><b>{N2(x["count"])}</b><span class="w">{W(x["name"])}<small>nominations</small></span></div></div><div class="sg"><ul class="nr">'+''.join(f'<li><b class="w">{W(a)}</b><span>{esc(b)}</span></li>' for a,b in L)+'</ul></div>'+('<div class="sg"><div class="g2 w">'+''.join(f'<div>{esc(c)}'+(f'<small>{esc(n)}</small>' if n else '')+'</div>' for c,n,*_ in rest)+'</div></div>' if rest else '')+'</div>'
def dates(f):''')
r('''<div class="sg">{li([x for c,x in L if c=="f"])}</div></div>''','''<div class="sg od">{li([x for c,x in L if c=="f"])}</div></div>''')
# story ticket
a=s.index('<div class="big3"><div class="sg av">'); b=s.index("{go('you','What did you think?')}")
old=s[a:b]; sc=old[old.index('<div class="sc">'):old.index('</div><a class="sg wn"')]; url=re.search(r'href="(https://web\.stremio[^"]*)"',old)[1]
sc=re.sub(r"<i style=.*?</i>","",sc); assert sc.endswith('</div>'); sc=sc[:-6]+'''<button data-g="you" class="ms" aria-label="My score"><b></b>My score</button></div>'''
s=s[:a]+'''<div class="big3"><div class="sg top"><a class="wn" href="'''+url+'''" target="_blank" rel="noopener">{ic('M8 5l11 7-11 7z',26) if 'Not' not in f['watch'] else ic('M7 17L17 7M8.500 7H17v8.500',24)}<span>{'Watch <strong>now</strong>' if 'Not' not in f['watch'] else 'Open <strong>Stremio</strong>'}</span></a><div class="av"><b>{W(f['watch'])}</b><span>{esc(f['note'] or 'on Stremio')}</span></div></div><div class="sg mid">'''+sc+'''</div><div class="sg nom"><button data-g="oscars"><b>{N2(f['ne'])}</b>Oscars<br>expected</button>{''.join(f'<button data-g="more"><b>{N2(x["count"])}</b>{esc(x["name"]).replace(" ","<br>",1)}</button>' for x in f['shows'][:2])}</div></div>'''+s[b:]
r('<h2>What did you think?</h2>','<h2 class="w">What did you <strong>think?</strong></h2>'); r('Your rating<i>','<span>My <strong>score</strong></span><i>')
r("<b class=\"big\">{f['ne']}</b><h2>expected<br>nominations</h2>","<b class=\"big\">{str(f['ne'])[:-1]}<strong>{str(f['ne'])[-1]}</strong></b><h2 class=\"w\">expected<br><strong>nominations</strong></h2>")
a=s.index('<h2>January awards</h2>'); b=s.index("{go('cast'",a)
s=s[:a]+'''<h2 class="w">Other <strong>awards</strong></h2>{''.join(noms(x,f['t']) for x in f['shows'])}<h2 class="w" style="margin:36px 0 14px">Still in <strong>January</strong></h2>{dates(f)}'''+s[b:]
r('<h2>Cast</h2>','<h2 class="w"><strong>Cast</strong></h2>'); r("<b>{esc(c[1])}</b></li>' for c in f['cast'])}</ul><div class=\"ph\"","<b class=\"w\">{W(c[1])}</b></li>' for c in f['cast'])}</ul><div class=\"ph\"")
r("<span>{t}</span>{ic(\"M5 12h14","<span>{W(t)}</span>{ic(\"M5 12h14")
# my score follows the stars
r("$('.rt b').textContent=r;","$('.rt b').textContent=r;$('.ms b').innerHTML=r?r+'<small>/5</small>':`<svg width=\"27\" height=\"27\" viewBox=\"0 0 24 24\" aria-hidden=\"true\"><path d=\"${ST}\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.6\" stroke-linejoin=\"round\"/></svg>`;$('.ms').setAttribute('aria-label',r?'My score: '+r+' of 5':'My score: not rated yet');")
r("'.rr .l i'","'.rr .l>i'")
open('tools/one.py','w').write(s)
t=open('tools/dt.js').read(); t=t.replace("await tap(P, '.ix [data-g=\"more\"]'); await tap(P, '[data-e=\"0\"]'); ok('award list opens', await P.locator('[data-e=\"0\"]+.in').isVisible());","ok('my score on the first ticket', /4.5/.test(await P.innerText('.ms'))); ok('other nominations listed', /Critics/.test(await P.innerText('#more')) && await P.locator('#more .nr li').count() > 5);"); open('tools/dt.js','w').write(t)
