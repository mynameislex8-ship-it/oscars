import json,subprocess,os
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw
R=json.load(open('films/cine.json')); R['Linda Perry: Let It Die Here']['hit']=[['tt29267789','','2024']]
ID={f:r['hit'][0][0] for f,r in R.items() if r['hit']}; json.dump(ID,open('films/ids.json','w'),ensure_ascii=False)
def g(a):
    i,k,o=a
    if not os.path.exists(o):
        for h in ('images','live'):
            subprocess.run(['curl','-sfL','--max-time','25','-o',o,f'https://{h}.metahub.space/{k}/{i}/img'],capture_output=True)
            if os.path.exists(o): break
with ThreadPoolExecutor(8) as p: list(p.map(g,[(i,k,f'films/{d}/{i}') for i in ID.values() for k,d in(('poster/big','p'),('logo/medium','l'))]))
s=[]
for f,i in ID.items():
    try: a=Image.open(f'films/p/{i}').size
    except Exception: a=None
    try: b=Image.open(f'films/l/{i}').size
    except Exception: b=None
    s.append((f,i,a,b,bool(R[f]['meta'])))
print([x for x in s if not x[2]],'\nno logo',[x[0] for x in s if not x[3]],'\nno meta',[x[0] for x in s if not x[4]]); print(sorted({x[2] for x in s if x[2]}))
L=[x for x in s if x[2]]
for n in range(0,len(L),30):
    o=Image.new('RGB',(10*190,3*300),'#222'); d=ImageDraw.Draw(o)
    for j,x in enumerate(L[n:n+30]):
        im=Image.open(f'films/p/{x[1]}').convert('RGB'); im.thumbnail((184,276)); o.paste(im,(j%10*190,j//10*300)); d.text((j%10*190+2,j//10*300+278),x[0][:30],fill='white')
    o.save(f'films/sheet{n//30}.png')
