# poster map: small copies for the cards. Kept once in the overview would be ideal; each page carries only the films it shows.
import json,hashlib,os,io,base64
from PIL import Image
films=json.load(open('pred/films.json'))['feat']; out={}; sizes=[]
for f in films:
    p='posters/'+hashlib.md5(f.encode()).hexdigest()[:10]
    if f in('The Odyssey','The Debut') or not os.path.exists(p): continue
    try: im=Image.open(p).convert('RGB')
    except Exception as e: print('bad',f,e); continue
    sizes.append((im.size,f)); w,h=im.size
    if not .55<w/h<.82: print('odd shape',f,im.size)
    im=im.resize((min(w,280),int(h*min(w,280)/w)),Image.LANCZOS); b=io.BytesIO(); im.save(b,'JPEG',quality=76,optimize=True); out[f]='data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
json.dump(out,open('home/posters.json','w')); print(len(out),'KB',sum(map(len,out.values()))//1024,'smallest',sorted(sizes)[:4]); print('without',[f for f in films if f not in out and f not in('The Odyssey','The Debut')])
