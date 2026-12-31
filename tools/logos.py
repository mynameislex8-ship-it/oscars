import json,os,subprocess
from PIL import Image,ImageDraw
ID=json.load(open('films/ids.json')); L=list(ID); o=Image.new('RGB',(1890,9*132+600),'#3a1a12'); d=ImageDraw.Draw(o)
from concurrent.futures import ThreadPoolExecutor
M=json.load(open('films/meta.json'))
def g(f):
    p=f'films/l/{ID[f]}'
    if not os.path.exists(p) and (M[f] or {}).get('logo'): subprocess.run(['curl','-sfL','--max-time','20','-o',p,M[f]['logo']])
with ThreadPoolExecutor(6) as x: list(x.map(g,L))
for j,f in enumerate(L):
    p=f'films/l/{ID[f]}'; x,y=j%9*210,j//9*178
    if os.path.exists(p):
        im=Image.open(p).convert('RGBA'); b=im.getchannel('A').getbbox(); im=im.crop(b); im.thumbnail((196,140)); o.paste(im,(x+5,y+18),im)
    d.text((x+4,y+3),f[:32],fill='#ffc06a')
o.save('films/logos.png')
