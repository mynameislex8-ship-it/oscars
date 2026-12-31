"""Gold Derby decides the order (the person's wish). home/goldderby.json: per category the ranking as far as it is known, with its date.
What Gold Derby does not show keeps the order of home/predictions.thatcher.json behind it. Writes home/predictions.json."""
import json,datetime,copy,sys
B=json.load(open('home/predictions.thatcher.json')); G=json.load(open('home/goldderby.json'))['cats']; S={c['c']:c for c in B}
assert not set(G)-set(S),set(G)-set(S); bad=[]
day=lambda s:(lambda d:d.strftime('%B ')+str(d.day))(datetime.date.fromisoformat(s))
for c in B:
    k=10 if c['c']=='Picture' else 5; old=c['p']+c['r']; pool=old+c['o']; g=G.get(c['c']); new=[]; known={x['f'] for d in B for q in 'pro' for x in d[q]}
    for x in pool: x.pop('w',None)
    for e in (g or {}).get('rank',[]):
        f,_,n=e.partition('|'); m=[x for x in pool if x['f']==f and (not n or x.get('n')==n) and x not in new]
        if m: new.append(m[0])
        elif f in known and not (old and old[0].get('n')): new.append({'f':f})
        else: bad.append(c['c']+': '+e)
    rest=[x for x in old if x not in new]; al=new+rest; al[0]['w']=1; c['p'],c['r']=al[:k],al[k:]; c['o']=[x for x in c['o'] if x not in new]
    base='The Awards Connection, December' if c['c'].endswith('Short') else 'Todd Thatcher, December 20'
    c['src']=('Order: '+base if not g else ('First place' if len(g['rank'])==1 else 'First %d places'%len(g['rank']) if len(g['rank'])<k else 'Order')+': Gold Derby, '+day(g['date'])+('. The others: '+base if len(g['rank'])<k else ''))+'.'
if bad: sys.exit('not found: '+'; '.join(bad))
json.dump(B,open('home/predictions.json','w'),ensure_ascii=False,separators=(',',':'))
print('order fine'); 
if __name__=='__main__' and '-v' in sys.argv:
    for c in B: print(c['c'],'|',', '.join(x['f'] for x in c['p']),'||',', '.join(x['f'] for x in c['r'][:4]),'|',c['src'])
