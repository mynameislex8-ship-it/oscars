import sys,os,json,shutil; sys.path.insert(0,'tools'); import films as F,pal,motif as MO
from PIL import Image
L=['Digger','La Bola Negra','Toy Story 5','Hoppers','I Love Boosters','Wuthering Heights','Primetime','Fatherland','Possible Love','Dune: Part Three']; base=F.look
for m in 'ABC':
    d=f'pal/{m}/films'; shutil.rmtree(f'pal/{m}',ignore_errors=True); os.makedirs(d); F.O=d; F.CACHE={}; C={}
    def look(f,p,m=m):
        o=base(f,p); o.update(pal.make(Image.open(p),m,Image.open(f'films/l/{F.ID[f]}') if os.path.exists(f'films/l/{F.ID[f]}') and f!='Digger' and f not in F.FD.TYPE else None)); C[f]=o; return o
    F.look=look; W={}
    for f in L:
        r=F.page(f)[3]
        if m=='B':
            q=f"films/l/{F.ID[f]}"
            if os.path.exists(q) and f not in('Toy Story 5','I Love Boosters'):
                r['body']+='<style>.lg img{filter:brightness(0)}.lg{opacity:1}</style>'
        W[r['slug']]=r
    for i in range(8): open(f'{d}/words-{i}.json','w').write(json.dumps(W if i==0 else {}))
    shutil.copy('out/films/film.html',d); json.dump(C,open(f'pal/{m}.json','w'))
print(json.dumps({m:{f:[v['bg'],v['am']] for f,v in json.load(open(f'pal/{m}.json')).items()} for m in 'ABC'},indent=0))
