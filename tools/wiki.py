import json,re,time,subprocess,urllib.parse
UA='OscarsAppMockupBot/1.0 (personal, low-volume, automated client)'
def api(**p):
    p|={'format':'json','formatversion':'2'}
    u='https://en.wikipedia.org/w/api.php?'+urllib.parse.urlencode(p)
    for n in range(40):
        o=subprocess.run(['curl','-s','--compressed','--max-time','30','-A',UA,'-w','\n%{http_code} %header{retry-after}',u],capture_output=True,text=True).stdout
        b,_,c=o.rpartition('\n'); c=c.split()
        if c and c[0]=='200': print('ok',flush=True); time.sleep(5); return json.loads(b)
        w=int(c[1]) if len(c)>1 and c[1].isdigit() else 30
        print('wait',c,flush=True); time.sleep(w+3)
    raise SystemExit('gave up')
F=json.load(open('pred/films.json'))['feat']
cand={f:[f+s for s in (' (2026 film)',' (film)',' (2025 film)','')] for f in F}
cand['La Bola Negra']+=['La bola negra (film)','La bola negra','The Black Ball (film)']
allt=[t for v in cand.values() for t in v]; info={}
for i in range(0,len(allt),20):
    d=api(action='query',titles='|'.join(allt[i:i+20]),redirects='1',prop='extracts|pageimages',exintro='1',explaintext='1',exlimit='20',piprop='original|name',pilicense='any',pilimit='50')['query']
    mp={x['from']:x['to'] for x in d.get('normalized',[])+d.get('redirects',[])}
    pg={p['title']:p for p in d['pages'] if not p.get('missing')}
    for t in allt[i:i+20]:
        a=t
        for _ in range(3): a=mp.get(a,a)
        if a in pg: info[t]=pg[a]
R={}
for f,v in cand.items():
    for t in v:
        p=info.get(t); e=(p or {}).get('extract','')
        if p and re.search(r'\b(2025|2026|2027)\b',e[:700]) and re.search(r'\bfilm\b|documentary',e[:500]):
            R[f]=dict(t=p['title'],e=e[:900],img=p.get('original',{}).get('source'),pi=p.get('pageimage')); break
json.dump(R,open('pred/wiki.json','w'),ensure_ascii=False,indent=0)
print(len(R),'of',len(F)); print('MISSING',[f for f in F if f not in R]); print('NOIMG',[f for f in R if not R[f]['img']])
for f,r in R.items(): print('-',f,'|',r['t'],'|',r['pi'],'|',re.sub(r'\s+',' ',r['e'])[:230])
