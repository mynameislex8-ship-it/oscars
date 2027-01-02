"""where the tape and the ticket are in the finished picture: bl/bin/python tools/tape_mask.py SCENE → s3/mask/SCENE.png (red: tape, green: ticket, 270 wide)"""
import sys,os,numpy as np
SC=sys.argv[1]; sys.argv=['x',SC,'tr/none.png','1080','1']; src=open('tools/story3d.py').read(); exec(src[:src.index('R=S.render; R.engine')])
R=S.render; R.resolution_x,R.resolution_y=1080,1920; bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get()
TP=globals().get('TAPE'); own=set(o.name for o in TP.children_recursive); tk=set([TKT['o'].name]+[o.name for o in TKT['e'].children_recursive])
c=S.camera; k=c.data; M=c.matrix_world; u=k.sensor_height/2/k.lens; W2,H2=(135,240) if SC in("p2","p3") else (270,480); m=np.zeros((H2,W2,3),np.uint8); M3=M.to_3x3(); o0=M.translation
skip=set()
for y_ in range(H2):
    for x_ in range(W2):
        sx,sy=(x_+.5)/W2,(y_+.5)/H2; d=(M3@Vector(((sx-.5)*2*u*9/16+k.shift_x*2*u,(.5-sy)*2*u+k.shift_y*2*u,-1))).normalized(); p=o0
        for _ in range(6):
            hit,lo,no,ix,ob,_m=S.ray_cast(dg,p,d)
            if not hit: break
            n=ob.name
            if n in own: m[y_,x_,0]=255; break
            if n in tk: m[y_,x_,1]=255; break
            if n.startswith(('haze','s3/t/')) or not ob.visible_camera: p=lo+d*.002; continue # air and sheets of light
            break
os.makedirs('s3/mask',exist_ok=True); from PIL import Image; Image.fromarray(m).save(f's3/mask/{SC}.png'); print('mask',SC,(m[...,0]>0).mean().round(3),(m[...,1]>0).mean().round(3))
