import re,json,unicodedata
t=open('pred/a.txt').read(); t=t[t.index('\nBest Picture\n')+1:t.index('That works out to')]
cats=[]
cur=None;mode=None
for l in t.split('\n'):
    if re.match(r'Best ',l) and not re.match(r'\d',l): cur={'c':l[5:],'p':[],'r':[]}; cats.append(cur); mode=None
    elif l.startswith('Predicted'): mode='p'
    elif l.startswith('Other'): mode='r'
    elif l.startswith('Dropped'): mode=None
    elif mode and (m:=re.match(r'\d+\.\s*(.*?)\s*\((?:PR|Previous).*',l)):
        x=m[1].replace('Journer','Journey').replace('’',"'")
        s=re.match(r'“(.*?)” from (.*)',x)
        if s: it=[s[1],s[2]]
        elif cur['c'] in('Director','Actress','Actor','Supporting Actress','Supporting Actor'): it=x.split(', ',1)
        else: it=[None,x]
        cur[mode].append([it[0],it[1].strip().replace('La bola negra','La Bola Negra')])
src=open('t/2-shortlists.html').read(); d=re.search(r'const data = (\[.*?\n  \]);',src,re.S)[1]
sl={}
for a,b in re.findall(r"\['([^']+)', '((?:[^'\\]|\\.)*)'\]",d): sl[a]=b.replace("\\'","'").split('|')
M={'International Feature Film':'International','Documentary Feature':'Documentary','Casting':'Casting','Cinematography':'Cinematography','Makeup & Hairstyling':'Makeup & hair','Original Score':'Score','Original Song':'Song','Sound':'Sound','Visual Effects':'Visual effects'}
k=lambda s:re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',s.lower()).replace('star wars: the ','').replace('star wars: ',''))
kk=lambda s:re.sub('^the','',k(s))
for c in cats:
    c['c']={'International Feature Film':'International Feature'}.get(c['c'],c['c'])
    key=M.get({'International Feature':'International Feature Film'}.get(c['c'],c['c']))
    if not key: continue
    L=sl[key]; film=[re.sub(r' \([^)]*\)$','',x.split(' · ')[-1]) if key in('International','Song') else x for x in L]
    have={kk(i[1]) for i in c['p']+c['r']}
    miss=[i for i in c['p']+c['r'] if kk(i[1]) not in {kk(f) for f in film}]
    if miss: print('NOT ON SHORTLIST',c['c'],miss)
    c['s']=len(L); c['a']=[f for f in film if kk(f) not in have]
    if len(c['a'])+len(c['p'])+len(c['r'])!=len(L): print('COUNT',c['c'],len(L),len(c['a']),len(c['p']),len(c['r']))
for n,key in(('Documentary Short','Doc short'),('Live Action Short','Live short'),('Animated Short','Animated short')): cats.append({'c':n,'p':[],'r':[],'s':len(sl[key]),'a':sl[key]})
json.dump(cats,open('pred/data.json','w'),ensure_ascii=False,separators=(',',':'))
for c in cats: print(c['c'],len(c['p']),len(c['r']),c.get('s'),len(c.get('a',[])))
from collections import Counter
print(Counter(i[1] for c in cats for i in c['p']).most_common(6))
