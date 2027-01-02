"""sharp pictures of Home from 700 px up -> wide/src/hd-home/*.webp and list.json {"day":{film:[file,width]},"poster":{...}}; a file of wide/src/hd is used when it is the same picture"""
import sys,json,os,io,base64,hashlib
sys.path.insert(0,'wide'); import hd
from PIL import Image
O='wide/src/hd-home/'; os.makedirs(O,exist_ok=True); t=open('site/screens/home.html',encoding='utf-8').read()
def objs(n): i=t.find(n+'={'); return json.JSONDecoder().raw_decode(t[t.find('{',i):])[0]
im=lambda u: Image.open(io.BytesIO(base64.b64decode(u.split(',',1)[1]))).convert('RGB')
IMG,BG=objs('IMG'),objs('BG'); D=json.JSONDecoder().raw_decode(t[t.find('const D=')+8:])[0]; L=json.load(open('wide/src/hd/list.json')); F,_=hd.art()
OWN={'The Odyssey':('the-odyssey','assets/dcab9638_3e881d1b.jpeg'),'The Debut':('the-debut','assets/501ab8a7_b277bd04.png')}
U=["Wicker","Godzilla Minus Zero","Minotaur","Once upon a Time in Harlem","Werwulf","Behemoth!","Tender Loving Care","Elsinore","The Debut","Dune: Part Three","Artificial"]
def same(q,o,d=5.1): return abs(q.height/q.width-o.height/o.width)<.004 and hd.far(q,o)<d
def enc(q,name,width,kb,lo):
    w=min(width,q.width); i=q if w==q.width else q.resize((w,round(q.height*w/q.width)),Image.LANCZOS)
    for z in range(86,lo-1,-4):
        b=io.BytesIO(); i.save(b,'WEBP',quality=z,method=6); b=b.getvalue()
        if len(b)<=kb*1000: break
    open(O+name+'.webp','wb').write(b); return[f'hd-home/{name}.webp?v='+hashlib.sha256(b).hexdigest()[:8],i.width],len(b)//1000,z
R={'day':{},'poster':{}}
for kind,N,S,W,kb,lo in(('day',list(BG),BG,1600,250,58),('poster',sorted({c['p'][0]['f'] for c in D}|set(U)),IMG,620,90,62)):
    for f in N:
        if f not in S: continue
        o=im(S[f]); sl,src=OWN.get(f) or(F.SL[f],f'films/p/{F.ID[f]}')
        if sl in L and same(Image.open(f'wide/src/hd/{sl}.webp').convert('RGB'),o): R[kind][f]=[f'hd/{sl}.webp?v={L[sl][2]}',L[sl][0]]; print(kind,f,'hd',L[sl][:2]); continue
        q=Image.open(src).convert('RGB')
        if not same(q,o): print(kind,f,'NOT THE SAME',q.size,o.size,round(hd.far(q,o),1)); continue
        R[kind][f],k,z=enc(q,f'{kind}-{sl}',W,kb,lo); print(kind,f,'made',R[kind][f][1],k,'KB q',z)
json.dump(R,open(O+'list.json','w'),ensure_ascii=False,separators=(',',':'))
print(sum(os.path.getsize(O+x) for x in os.listdir(O))//1000,'KB in hd-home')
