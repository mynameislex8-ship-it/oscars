import base64,io,sys,numpy as np
from PIL import Image
import potrace
A='assets/'
def jpg(src,w,q):
    im=Image.open(A+src).convert('RGB')
    if im.width>w: im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    im.save('assets/'+src.split('.')[0]+'.opt.jpg',quality=q,optimize=True,progressive=True,subsampling=0); print(src,im.size)
jpg('52451d11_71b72545.png',1680,86); jpg('501ab8a7_b277bd04.png',1200,87)
im=Image.open(A+'6505fe2c_71149183.png'); a=np.array(im); m=a[...,3]>200
print('logo colour',np.median(a[m][:,:3],axis=0),im.size)
al=Image.fromarray(a[...,3]).resize((im.width*8,im.height*8),Image.LANCZOS)
p=potrace.Bitmap(np.array(al)>127).trace(turdsize=60,alphamax=1.0,opttolerance=.8)
f=lambda q:'%.1f %.1f'%(q.x/8,q.y/8); d=''
for c in p:
    d+='M'+f(c.start_point)
    for s in c.segments: d+=('L%sL%s'%(f(s.c),f(s.end_point)) if s.is_corner else 'C%s %s %s'%(f(s.c1),f(s.c2),f(s.end_point)))
    d+='Z'
c=np.median(a[m][:,:3],axis=0).astype(int)
open('assets/odyssey-logo.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d"><path fill="#%02x%02x%02x" fill-rule="evenodd" d="%s"/></svg>'%(*im.size,*c,d)); print(len(d))
