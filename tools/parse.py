import re,json
L=open('docx/list.txt').read().split('\n')
end=next(i for i,l in enumerate(L) if l=='[[Heading2]]Sources')
G=None;C=[];c=None
def split(s):
    s=s.replace('Steal This Story, Please!','Steal This Story@ Please!')
    return [x.strip().rstrip('.').replace('@',',') for x in re.split(r', (?![^(]*\))',s) if x.strip()]
ACT={'Best Director','Best Actor','Best Actress','Best Supporting Actor','Best Supporting Actress'}
def item(x,cat):
    x=x.strip()
    if m:=re.match(r'“(.*?)”(?:, | \()(.*?)\)?$',x): return dict(f=m[2],n='“'+m[1]+'”')
    if cat in ACT:
        if m:=re.match(r'(.*) \((.*)\)$',x): return dict(f=m[2],n=m[1])
        a,b=x.split(', ',1); return dict(f=b,n=a)
    if cat=='Best International Feature' and (m:=re.match(r'(.*) \((.*)\)$',x)): return dict(f=m[1],n=m[2])
    return dict(f=x)
for l in L[6:end]:
    if l.startswith('[[Heading2]]'): G=l[12:]
    elif l.startswith('[[Heading3]]'):
        t=re.sub(r' \(.*','',l[12:]); c=dict(c=t,g=G,p=[],r=[],s=[]); C.append(c)
    elif l.startswith('[[ListParagraph]]') and c:
        x=l[17:]; w=x.startswith('★'); c['p'].append(item(x.lstrip('★ '),c['c'])|({'w':1} if w else {}))
    elif l.startswith('Also in the running: '):
        x=l[21:]; x=re.split(r'\. Kalshi|, which',x)[0]; c['r']=[item(i,c['c']) for i in split(x)]
    elif m:=re.match(r'(Shortlist \((\d+)\)|Rest of the shortlist): (.*)',l):
        s=[item(i,c['c']) for i in split(m[3])]
        if m[2]: assert len(s)==int(m[2]),(c['c'],len(s),m[2])
        else: s=[{k:v for k,v in i.items() if k!='w'} for i in c['p']]+s
        c['s']=s
    elif l.strip(): print('SKIP',l)
k=lambda i:(i['f'].lower(),i.get('n') if i.get('n','').startswith('“') else '')
for c in C:
    if c['s']:
        S={k(i) for i in c['s']}
        for i in c['p']+c['r']:
            if k(i) not in S: print('NOT SHORTLISTED',c['c'],i)
        used={k(i) for i in c['p']+c['r']}; c['o']=[i for i in c['s'] if k(i) not in used]
    else: c['o']=[]
    c['sc']=len(c.pop('s')); print(c['c'],len(c['p']),len(c['r']),c['sc'],len(c['o']))
json.dump(C,open('pred/list.json','w'),ensure_ascii=False,indent=0)
from collections import Counter
F=Counter(i['f'] for c in C for i in c['p']+c['r']+c['o']); short={i['f'] for c in C if 'Short' in c['c'] for i in c['p']+c['o']}
json.dump(dict(feat=[f for f in F if f not in short],short=sorted(short)),open('pred/films.json','w'),ensure_ascii=False)
print(len(F),len(short)); print([f for f in F if f not in short])
print(Counter(i['f'] for c in C for i in c['p']).most_common(12))
