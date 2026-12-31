import json,re,unicodedata
C=json.load(open('pred/list.json')); T={c['c']:c for c in json.load(open('pred/data.json'))}
k=lambda s:re.sub(r'^the|[^a-z0-9]','',re.sub(r'[^a-z0-9]','',unicodedata.normalize('NFKD',s.lower()))).replace('starwars','')
k2=lambda s:k(s).replace('themandalorian','mandalorian')
canon={k2(i['f']):i['f'] for c in C for i in c['p']+c['r']+c['o']}
AB={'International Feature':'International Feature','Makeup and Hairstyling':'Makeup & Hairstyling'}
def shorts():
    L=open('pred/b.txt').read().split('\n'); R={}
    for t,h in (('Best Animated Short','Best Animated Short Film'),('Best Documentary Short','Best Documentary Short Film'),('Best Live Action Short','Best Live Action Short Film')):
        i=L.index(h)+1; a=[]
        while not L[i].startswith('Best '): a.append(L[i].replace('Dense Macabre','Danse Macabre')); i+=1
        R[t]=[x for x in a if x!='—']
    return R
S=shorts(); out=[]
for c in C:
    n=c['c'][5:]; mine=[dict(i) for i in c['r']]; extra=0
    song=lambda i:i.get('n','') if '“' in i.get('n','') else ''
    act=n in('Director','Actor','Actress','Supporting Actor','Supporting Actress')
    key=lambda i:(k2(i['f']),re.sub(r'[^a-z]','',(i.get('n','') if act else song(i)).lower()))
    have={key(i) for i in c['p']+mine}
    if not mine:
        if c['c'] in S: cand=[{'f':x} for x in S[c['c']]]
        else:
            t=T[AB.get(n,n)]; cand=[{'f':canon.get(k2(f),f)}|({'n':'“'+a+'”'} if a and n=='Original Song' else {}) for a,f in t['p']+t['r']]
        ok={key(i):i for i in c['o']} if c['sc'] else None
        for i in cand:
            q=key(i)
            if q in have: continue
            if ok is not None:
                if q not in ok: continue
                i=ok[q]
            mine.append(dict(i)); have.add(q); extra=1
            if len(mine)==5: break
    rest=[i for i in c['o'] if key(i) not in have]
    # places: the ranked list from Dec 20 (shorts: The Awards Connection, December); the expected winner stays first
    if c['c'] in S: order=[(k2(x),'') for x in S[c['c']]]
    else: t=T[AB.get(n,n)]; order=[key({'f':f,'n':('“'+a+'”' if n=='Original Song' else a) if a else ''}) for a,f in t['p']+t['r']]
    rk=lambda i:order.index(key(i)) if key(i) in order else 99
    c['p'].sort(key=lambda i:(0 if i.get('w') else 1,rk(i))); mine.sort(key=rk)
    miss=[i['f'] for i in c['p'] if rk(i)==99]
    if miss: print('   unranked',miss)
    for i in c['p']+mine+rest: i['f']=canon.get(k2(i['f']),i['f'])
    out.append(dict(c=n.replace(' and ',' & '),g=c['g'],p=c['p'],r=mine,o=rest,s=c['sc'],x=extra))
    print(n,len(c['p']),len(mine),len(rest),c['sc'],'extra' if extra else '',[i['f'] for i in mine] if extra else '')
    assert len(mine)>0
json.dump(out,open('home/data.json','w'),ensure_ascii=False,separators=(',',':'))
