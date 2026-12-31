"a rehearsal with MADE-UP results in a separate folder; it never touches the real app"
import os,shutil,json,sys,subprocess
R=os.path.abspath('reh/'+sys.argv[1]); shutil.rmtree(R,ignore_errors=True); subprocess.run([sys.executable,'tools/snapshot.py',R],check=True)
P=json.load(open('home/predictions.json')); rows=[]; win=[]
for c in P:
    p=c['p'][:]; 
    if c['r']: p[-1]=c['r'][0]
    rows+=[[c['c'],i['f'],i.get('n') or ''] for i in p]; w=p[1]; win.append([c['c'],w['f'],w.get('n') or ''])
E=[dict(event='Golden Globes',date='2027-01-10',kind='winners',source='https://example.com',rows=[['Best Motion Picture – Drama','The Odyssey',''],['Best Director','The Odyssey','Christopher Nolan'],['Best Motion Picture – Musical or Comedy','The Debut',''],['Best Television Series','','A TV show'],['Best Actress in a Motion Picture – Drama','Rose','Sandra Hüller']]),dict(event='Oscar nominations announced',date='2027-01-21',kind='nominations',source='https://example.com',rows=rows)]
if sys.argv[1]=='B': E.append(dict(event='The 99th Oscars',date='2027-03-14',kind='winners',source='https://example.com',rows=win))
json.dump(dict(checked='2027-01-22',events=E),open(R+'/home/news.json','w'),ensure_ascii=False)
