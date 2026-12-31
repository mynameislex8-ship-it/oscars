"cast, release and the other awards, read from the saved Wikipedia pages"
import json,re
import sys; sys.path.insert(0,'tools'); import news as NW
W=json.load(open('films/wt.json')); A=json.load(open('films/aw.json')); D=json.load(open('home/data.json'))
clean=lambda s:re.sub(r'\s+',' ',re.sub(r"'''?|<[^>]+>",'',re.sub(r'\[\[(?:[^\]|]*\|)?([^\]]*)\]\]',r'\1',re.sub(r'\{\{(?:nowrap|ill|interlanguage link|small|sortname)\|([^|}]*)[^}]*\}\}',r'\1',re.sub(r'\{\{(?:efn|refn|sfn|cn|citation|cite|r\||snd|spaced)[^{}]*(?:\{\{[^{}]*\}\}[^{}]*)*\}\}','',re.sub(r'<ref[^>/]*/>|<ref.*?</ref>|<!--.*?-->','',s,flags=re.S)),flags=re.I)))).strip(' ,;')
F=[]
for c in D:
    for k in 'pro':
        for i in c[k]:
            if i['f'] not in F: F.append(i['f'])
n_=lambda s:re.sub(r'[^a-z0-9]','',s.lower().replace('’',"'").replace('ñ','n').replace('star wars',''))
BY={n_(f):f for f in F}; BY[n_('The Mandalorian and Grogu')]='Star Wars: The Mandalorian and Grogu'
def cast(f):
    if f not in W: return []
    t=W[f][1]; m=re.search(r'\n==+ *(Voice cast|Cast|Cast and characters|Voices)[^=\n]*==+(.*?)(?=\n==[^=])',t,re.S|re.I)
    if not m: return []
    o=[]
    z=re.sub(r'(\n\* *[^\n]*?)(?: as)?:? *\n\*\* *(?:as )?',r'\1 as ',m[2])
    for l in re.findall(r'\n\* *([^\n]+)',z):
        l=clean(l); q=re.match(r"(.{3,40}?),? (?:as|voices?) (?:the voice of )?(.+)",l)
        if not q: continue
        r=re.sub(r'\b(Dr|Mr|Mrs|Ms|St|Sr|Jr)\.',r'\1',q[2]); r=re.split(r'[,:;(–—]| who |(?<=[a-z]{3})\. | (?:an?|the) (?=[a-z])',r)[0].strip(' .')
        if len(r)>28: r=re.split(r' / | and |/',r)[0].strip()
        r=re.sub(r'^"|"$','',r) if r.count('"')==1 else r; r=re.sub(r'"([^"]+)"',r'“\1”',r)
        if r and len(r)<=34 and not re.match(r'(Young |Himself|Herself|\d+-year)',r,re.I) and q[1].strip() not in [x[1] for x in o]: o.append((r[0].upper()+r[1:],q[1].strip()))
    return o[:8]
def awards(t):
    "film -> [category · person]"
    i=t.find('===Film'); t=t[i if i>0 else 0:]; j=re.search(r'\n===? *(Television|Films? with multiple|Multiple)',t); t=t[:j.start()] if j else t; R={}
    for b in re.split(r'\{\{Award category',t)[1:]:
        h,_,b2=b.partition('\n'); c=clean(h.split('|',2)[2].rstrip('}').rstrip()) if h.count('|')>1 else clean(h); c=re.sub(r'\}+$|\|.*','',c)
        for l in re.findall(r'(?:^|\n)\*+ *([^\n]+)',b2):
            for lk in re.findall(r"''+\[\[([^\]]*)\]\]''+|''+([^'\[\]]+(?:'[^'\[\]]+)*)''+",l):
                nm=(lk[0].split('|')[-1] if lk[0] else lk[1]); f=BY.get(n_(nm))
                if not f and lk[0]: f=BY.get(n_(re.sub(r'\(.*','',lk[0].split('|')[0])))
                if not f: continue
                p=clean(l); p=re.split(r'\s[–—-]\s',p); a=''
                if len(p)>1: a=p[1] if n_(nm) in n_(p[0]) else p[0]
                a=re.sub(r"\s+as\s.*",'',a); 
                if re.match(r'^\(',p[-1]) or c.endswith('Language') : a=''
                R.setdefault(f,[]).append((c,a.strip()))
                break
    return R
CC=awards(A["32nd Critics' Choice Awards"][1]); GG=awards(A['84th Golden Globe Awards'][1])
def meta(f):
    if f not in W: return None
    m=re.search(r'Metacritic (?:film )?prose\|(\d+)',W[f][1]) or re.search(r'Metacritic.{0,400}?(\d+) out of 100',W[f][1],re.S); return m and m[1]
def date(f):
    if f not in W: return None
    m=re.search(r'\{\{ *(?:Film|Start) date[^}]*?\|(20\d\d)\|(\d+)(?:\|(\d+))?',W[f][1],re.I); return m and (int(m[1]),int(m[2]),int(m[3] or 0))
if __name__=='__main__':
    print('CC',{f:len(v) for f,v in CC.items()}); print('GG',{f:len(v) for f,v in GG.items()})
    print(CC['The Odyssey'],GG['The Odyssey'],CC['Obsession'],GG.get('Toy Story 5'),sep='\n')
    for f in F[:87]: print(f,'|',meta(f),date(f),cast(f)[:8])
