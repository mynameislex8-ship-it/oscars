from PIL import Image; import numpy as np,cv2
def wood(w,h,c,s=1): r=np.random.default_rng(s); n=cv2.GaussianBlur(r.standard_normal((h,w)).astype(np.float32),(0,0),sigmaX=1.4,sigmaY=90); n/=n.std(); m=cv2.GaussianBlur(r.standard_normal((h,w)).astype(np.float32),(0,0),sigmaX=60,sigmaY=200); m/=m.std(); g=r.standard_normal((h,w)); a=np.array(c)*(1+n*.035+m*.03+g*.012)[...,None]; return Image.fromarray(a.clip(0,255).astype('uint8'))
O='sad holy smile tender aviso cult trash hot bleak long queer bad doc camp rom scary twist boring dez slow'.split(); o=wood(1290,1660,(12,112,112)); r=np.random.default_rng(6)
for i,k in enumerate(O): a=Image.open(f'vrd/{k}.png').rotate(float(r.uniform(-7,7)),Image.BICUBIC).resize((338,338),Image.LANCZOS); o.paste(a,(int(i%4*312+10+r.uniform(-9,9)),int(i//4*326+8+r.uniform(-9,9))),a)
o.save('vrd/folha.jpg',quality=94)

n='chorei destruiu dormi oscar uau duasvezes rialto obra sempal pulei supere nada'.split(); o=wood(1290,1700,(120,24,38),3); rot=(-4,2,3,-6,0,0,7,-5,4,-3,-5,2)
for i,k in enumerate(n): a=Image.open(f'vst/{k}.png').rotate(rot[i],Image.BICUBIC).resize((432,432),Image.LANCZOS); o.paste(a,(i%3*425+6,i//3*422+6),a)
o.save('vst/folha.jpg',quality=94)
