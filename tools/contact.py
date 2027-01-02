"""does the tape stand on something? the gap under every lower corner, without rendering: bl/bin/python tools/contact.py SCENE
gap in cm (1 unit = 10.3 cm): minus = sunk in, plus = in the air"""
import sys; SC=sys.argv[1]; sys.argv=['x',SC,'tr/none.png','1080','1']; src=open('tools/story3d.py').read(); exec(src[:src.index('R=S.render; R.engine')])
e=TAPE; bpy.context.view_layer.update(); tape_=set(e.children_recursive)|{e}
box=[]
for o in e.children_recursive:
    if o.type=='MESH' and o.name.startswith(('sleeve','k')) and max(o.dimensions)>1.5 and o.name[:2] not in {n[:2] for n,_ in box}: box.append((o.name,o))
skip=tape_|{o for o in S.objects if o.type!='MESH'}|{o for o in S.objects if o.name.startswith(('tk','T_','star','crown')) or not o.visible_camera and False}
hid=[]
for o in tape_:
    if not o.hide_viewport: o.hide_viewport=True; hid.append(o)
T=globals().get('TKT') or {}; 
for o in [T.get('o'),T.get('e')]:
    if o:
        for q in [o]+list(o.children_recursive):
            if not q.hide_viewport: q.hide_viewport=True; hid.append(q)
M={n:[o.matrix_world@Vector(c) for c in o.bound_box] for n,o in box}
bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get()
from bpy_extras.object_utils import world_to_camera_view as wv
for n,P in M.items():
    for p in sorted(P,key=lambda p:p.z)[:4]:
        z=p.z+.45; hit=None
        for _ in range(12):
            ok,loc,nr,i,ob,_m=S.ray_cast(dg,Vector((p.x,p.y,z)),Vector((0,0,-1)))
            if not ok: break
            if max(ob.dimensions)>.5: hit=(loc.z,ob.name); break
            z=loc.z-.001
        v=wv(S,S.camera,p); print('CONTACT',SC,n[:8],'screen %2d%% %2d%%'%(v.x*100,(1-v.y)*100),'gap %s cm'%('%+.1f'%((p.z-hit[0])*10.3) if hit else 'nothing below'),hit[1] if hit else '')
