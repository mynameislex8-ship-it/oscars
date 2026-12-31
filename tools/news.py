"""what really happened: home/news.json holds nominations and winners, and everything in the app follows from it.
{"checked":"2027-01-11","events":[{"event":"Golden Globes","date":"2027-01-10","kind":"winners","source":"https://...","rows":[["Best Director","The Odyssey","Christopher Nolan"], ...]}]}
event: exactly a name from the calendar (newhome.EV). kind: nominations or winners. row: [category, film, person or song ('' if none)]"""
import json,re,sys,datetime
J=json.load(open('home/news.json')); PRE=json.load(open('home/predictions.json')); E=J['events']
get=lambda ev,kind:next((e for e in E if e['event']==ev and e['kind']==kind),None)
NOM=get('Oscar nominations announced','nominations'); WIN=get('The 99th Oscars','winners')
SHOW={'BAFTA':'BAFTA Film Awards','Actor Awards':'Actor Awards','Critics Choice':'Critics Choice Awards','Golden Globes':'Golden Globes','Oscars':'The 99th Oscars'}
key=lambda c,f,n:(f+'|'+n) if n and c in('Director','Actor','Actress','Supporting Actor','Supporting Actress','Original Song') else f
bare=lambda s:s.strip('“”"').lower().replace('’',"'")
def data():
    "the 24 categories: predictions until the nominations are out, then the real nominees, then the winners"
    D=json.loads(json.dumps(PRE))
    if not NOM: return D
    for c in D:
        old=c['p']+c['r']+c['o']; new=[]
        for cat,f,n in NOM['rows']:
            if cat!=c['c']: continue
            i=next((x for x in old if bare(key(cat,x['f'],x.get('n') or ''))==bare(key(cat,f,n))),None); i=dict(i) if i else {'f':f,**({'n':n} if n else {})}
            i.pop('w',None); new.append(i)
        rank={id(x):k for k,x in enumerate(old)}; pos=lambda x:next((k for k,y in enumerate(old) if y['f']==x['f'] and y.get('n')==x.get('n')),99); new.sort(key=pos)
        _=[{k:v for k,v in x.items() if k!='w'} for x in old if not any(y['f']==x['f'] and y.get('n')==x.get('n') for y in new)]
        if WIN:
            w=[(f,n) for cat,f,n in WIN['rows'] if cat==c['c']]
            for x in new:
                if any(bare(key(c['c'],x['f'],x.get('n') or ''))==bare(key(c['c'],*z)) for z in w): x['w']=1
            new.sort(key=lambda x:-x.get('w',0))
        elif new: new[0]['w']=1
        c['p'],c['r'],c['o'],c['s']=new,[],[],0   # the person's wish: what was not nominated leaves the app; what they saved about it stays on the phone
    return D
def won(show,film):
    e=get(SHOW[show],'winners'); return [item(c,n) for c,f,n in e['rows'] if f==film] if e else []
def item(c,p):
    c=re.sub(r' in a (Motion Picture|Musical)','',re.sub(r'^Best ','',c)); c=re.sub('^Outstanding Performance by an? ','',c).replace('Cast in a Motion Picture','Cast').replace(' in a Leading Role',''); c=re.sub(r'^(.*?) in a Supporting Role',r'Supporting \1',c).replace(' – ',', ').replace('Male Actor','Actor').replace('Female Actor','Actress').replace('Hair and Makeup','Makeup & Hairstyling')
    return c+(' · '+re.sub(r'\s*\(.*','',p).strip('"“”') if p and not c.startswith(('Motion','Picture')) else '')
def words(h):
    "expected becomes official, in every text of the app"
    if not NOM: return h
    for a,b in (('Expected nominations are predictions, December 2026. Official nominations come out January 21.','These are the official nominations, announced January 21.'),('expected<br><strong>nomination','Oscar<br><strong>nomination'),('expected<br>nominations','Oscar<br>nominations'),('expected nomination','nomination'),('expected Oscar nomination','Oscar nomination'),('Also expected','Also nominated'),('Predicted nominees','Nominees'),('See all and runners-up','See all nominees'),('Runners-up','Not nominated'),('In the running for ','Not nominated for '),('in the running, not expected to be nominated','not nominated'),('You and the experts agree on','You guessed')): h=h.replace(a,b)
    if WIN: h=h.replace('Expected winner','Winner')
    return h
def save(): json.dump(data(),open('home/data.json','w'),ensure_ascii=False,separators=(',',':'))
save()
def check():
    import newhome as N,facts as X
    bad=[]; cal={e[4] for e in N.EV}; cats={c['c']:c for c in PRE}; films=set(X.F)
    for e in E:
        if e['event'] not in cal: bad.append('not in the calendar: '+e['event'])
        if e['kind'] not in('nominations','winners'): bad.append('kind: '+e['kind'])
        try: datetime.date.fromisoformat(e['date'])
        except Exception: bad.append('date: '+e['date'])
        if not e.get('source','').startswith('http'): bad.append('no source: '+e['event'])
        if not e['rows']: bad.append('no rows: '+e['event'])
        for r in e['rows']:
            if len(r)!=3: bad.append('row: %r'%r); continue
            if r[1] not in films: print('NOTE a film without a page:',r[1],'in',e['event'])
            if e in(NOM,WIN) and r[0] not in cats: bad.append('category name: '+r[0])
    if NOM:
        for c in cats:
            n=sum(r[0]==c for r in NOM['rows']); k=10 if c=='Picture' else 5
            if n!=k: bad.append(f'{c}: {n} nominees, expected {k}')
    if WIN and NOM:
        for c in cats:
            w=[r for r in WIN['rows'] if r[0]==c]
            if not w: bad.append('no winner: '+c)
            for r in w:
                if not any(q[0]==c and bare(key(*q))==bare(key(*r)) for q in NOM['rows']): bad.append('winner was not a nominee: %r'%r)
    print('\n'.join('FAULT '+b for b in bad) or 'news fine: %d events'%len(E)); return not bad
if __name__=='__main__':
    sys.path.insert(0,'tools'); sys.exit(0 if check() else 1)
