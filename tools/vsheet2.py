from PIL import Image; import numpy as np,cv2
def wood(w,h,c,s=1): r=np.random.default_rng(s); n=cv2.GaussianBlur(r.standard_normal((h,w)).astype(np.float32),(0,0),sigmaX=1.4,sigmaY=90); n/=n.std(); m=cv2.GaussianBlur(r.standard_normal((h,w)).astype(np.float32),(0,0),sigmaX=60,sigmaY=200); m/=m.std(); g=r.standard_normal((h,w)); a=np.array(c)*(1+n*.035+m*.03+g*.012)[...,None]; return Image.fromarray(a.clip(0,255).astype('uint8'))

import sys; sys.path.insert(0,'tools'); import v2
o=wood(1290,1700,(34,40,112),3); rot=(-3,4,-4,2,-3,5,-2,-6,3,-4,4,-2)
for i,k in enumerate(v2.A): a=Image.open(f'v2/a-{k}.png').rotate(rot[i],Image.BICUBIC).resize((432,432),Image.LANCZOS); o.paste(a,(i%3*425+6,i//3*422+6),a)
o.save('v2/folha-a.jpg',quality=94); o=wood(1290,1660,(196,148,36),5); r=np.random.default_rng(9)
for i,k in enumerate(v2.B): a=Image.open(f'v2/b-{k}.png').rotate(float(r.uniform(-6,6)),Image.BICUBIC).resize((338,338),Image.LANCZOS); o.paste(a,(int(i%4*312+10+r.uniform(-9,9)),int(i//4*326+8+r.uniform(-9,9))),a)
o.save('v2/folha-b.jpg',quality=94)
a=Image.open('v2/folha-a.jpg'); b=Image.open('v2/folha-b.jpg'); o=Image.new('RGB',(1560,1010),'#333'); o.paste(a.resize((766,1010),3),(0,0)); o.paste(b.resize((785,1010),3),(775,0)); o.save('tr/ck.jpg',quality=93)
