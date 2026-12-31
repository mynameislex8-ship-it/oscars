import json,subprocess,time,os,hashlib
R=json.load(open('pred/wiki.json')); os.makedirs('posters',exist_ok=True); n=0
for f,r in R.items():
    u=(r['img'] or '').split('?')[0]
    if not u or not u.lower().endswith(('.jpg','.jpeg','.png','.webp')): continue
    p='posters/'+hashlib.md5(f.encode()).hexdigest()[:10]
    if os.path.exists(p): continue
    for k in range(6):
        c=subprocess.run(['curl','-s','--max-time','20','-A','OscarsAppMockupBot/1.0 (personal, low-volume, automated client)','-o',p+'.t','-w','%{http_code} %header{retry-after}',u],capture_output=True,text=True).stdout.split()
        if c and c[0]=='200': os.rename(p+'.t',p); n+=1; print('ok',f,flush=True); time.sleep(1); break
        print(c,f,flush=True); time.sleep(int(c[1])+2 if len(c)>1 and c[1].isdigit() else 15)
print('DONE',n)
