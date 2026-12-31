"full Wikipedia pages of every film, in batches"
import json,re,time,subprocess,urllib.parse,sys
UA='OscarsAppMockupBot/1.0 (personal, low-volume, automated client)'
def api(**p):
    p|={'format':'json','formatversion':'2'}; u='https://en.wikipedia.org/w/api.php?'+urllib.parse.urlencode(p)
    for n in range(40):
        o=subprocess.run(['curl','-s','--compressed','--max-time','40','-A',UA,'-w','\n%{http_code} %header{retry-after}',u],capture_output=True,text=True).stdout
        b,_,c=o.rpartition('\n'); c=c.split()
        if c and c[0]=='200': time.sleep(4); return json.loads(b)
        w=int(c[1]) if len(c)>1 and c[1].isdigit() else 10; print('wait',c,flush=True); time.sleep(w+1)
    raise SystemExit('gave up')
def pages(T):
    R={}
    for i in range(0,len(T),20):
        q=api(action='query',titles='|'.join(T[i:i+20]),redirects='1',prop='revisions',rvprop='content',rvslots='main')['query']
        mp={x['from']:x['to'] for x in q.get('normalized',[])+q.get('redirects',[])}; pg={p['title']:p for p in q['pages'] if 'revisions' in p}
        for t in T[i:i+20]:
            a=t
            for _ in range(3): a=mp.get(a,a)
            if a in pg: R[t]=[a,pg[a]['revisions'][0]['slots']['main']['content']]
    return R
if __name__=='__main__':
    W=json.load(open('pred/wiki.json')); D=json.load(open('home/data.json')); F=[]
    for c in D:
        for k in 'pr':
            for i in c[k]:
                if i['f'] not in F: F.append(i['f'])
    R=pages([W[f]['t'] for f in F if f in W]); out={f:R[W[f]['t']] for f in F if f in W and W[f]['t'] in R}
    miss=[f for f in F if f not in out]; c={f:[f+s for s in(' (2026 film)',' (film)',' (2025 film)',' (2026 short film)',' (short film)','')] for f in miss}
    c.setdefault('x',[]); R=pages([t for v in c.values() for t in v])
    for f,v in c.items():
        for t in v:
            if t in R and re.search(r'\{\{\s*Infobox film',R[t][1],re.I) and re.search(r'\b202[567]\b',R[t][1][:4000]): out[f]=R[t]; break
    json.dump(out,open('films/wt.json','w'),ensure_ascii=False)
    A=pages(["32nd Critics' Choice Awards","84th Golden Globe Awards","84th Golden Globes"," 32nd Critics Choice Awards","83rd Golden Globes"]); json.dump(A,open('films/aw.json','w'),ensure_ascii=False)
    print(len(F),'films',len(out),'pages'); print('none',[f for f in F if f not in out]); print({k:len(v[1]) for k,v in A.items()})
