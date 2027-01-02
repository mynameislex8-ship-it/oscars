"""the printed poster in full size for the movies whose page uses a scene (their JSON has only a 330 px 'mini'). films/p/{ID} -> wide/src/img/p/{slug}.webp, loaded only when that tape stands in front on iPad or PC"""
import json,glob,os
from PIL import Image
os.makedirs('wide/src/img/p',exist_ok=True); ID=json.load(open('films/ids.json')); SL={v[0]:f for f,v in json.load(open('home/films-map.json')).items()}; n=0
for g in sorted(glob.glob('site/films/*.json')):
    s=os.path.basename(g)[:-5]
    if '"mini"' not in open(g).read(): continue
    f=SL[s]; p=f"films/p/{ID[f]}"; i=Image.open(p).convert('RGB'); w=min(820,i.width); o=f'wide/src/img/p/{s}.webp'
    i.resize((w,round(i.height*w/i.width)),Image.LANCZOS).save(o,quality=76,method=6); n+=os.path.getsize(o); print(s,i.size,os.path.getsize(o))
print('all',n)
