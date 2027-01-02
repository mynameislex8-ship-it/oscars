"""The story picture as a real 3D photograph (Blender): a VHS in its sleeve with foil stars. bl/bin/python tools/story3d.py SCENE OUT W SAMPLES"""
import bpy,bmesh,sys,json,math,random
from mathutils import Vector,Matrix
from shapely.geometry import Polygon,LineString
from shapely.ops import triangulate
N,OUT,W,SM=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); T={v['sl']:v for v in json.load(open('s3/t/list.json')).values()}
bpy.ops.wm.read_factory_settings(use_empty=True); S=bpy.context.scene; C=S.collection; w,h=1.16,1.84
hexc=lambda c:tuple((lambda x:x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4)(int(c[i:i+2],16)/255) for i in(1,3,5))+(1,)
def mat(n,col=(1,1,1,1),rough=.5,metal=0,**k):
    m=bpy.data.materials.new(n); m.use_nodes=True; p=m.node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value=col; p.inputs['Roughness'].default_value=rough; p.inputs['Metallic'].default_value=metal
    for a,b in k.items(): p.inputs[a.replace('_',' ')].default_value=b
    return m
def bump(m,scale,dist,detail=4,sock='Object',stretch=None,strength=1):
    t=m.node_tree; L=t.links; n=t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=detail; c=t.nodes.new('ShaderNodeTexCoord'); L.new(c.outputs[sock],n.inputs['Vector']); b=t.nodes.new('ShaderNodeBump'); b.inputs['Distance'].default_value=dist; b.inputs['Strength'].default_value=strength; L.new(n.outputs[0],b.inputs['Height']); L.new(b.outputs[0],t.nodes['Principled BSDF'].inputs['Normal']); return m
def printed(n,img,ax,sx,sz,x0=0,z0=0,rough=.34,wear=1):
    "printed, laminated card: the picture lies flat over the face; where the edge is bent the white of the card shows a little"
    m=mat(n,rough=rough,Coat_Weight=.12,Coat_Roughness=.16,Specular_IOR_Level=.28); t=m.node_tree; L=t.links; A=t.nodes.new; c=A('ShaderNodeTexCoord'); s=A('ShaderNodeSeparateXYZ'); L.new(c.outputs['Object'],s.inputs[0]); cb=A('ShaderNodeCombineXYZ')
    for o,i,k,z in((ax,'X',sx,x0),('Z','Y',sz,z0)):
        q=A('ShaderNodeMath'); q.operation='MULTIPLY_ADD'; q.inputs[1].default_value=1/k; q.inputs[2].default_value=.5+z; L.new(s.outputs[o],q.inputs[0]); L.new(q.outputs[0],cb.inputs[i])
    i=A('ShaderNodeTexImage'); i.image=bpy.data.images.load('//'+img if 0 else bpy.path.abspath(__import__('os').path.abspath(img))); i.interpolation='Cubic'; i.extension='EXTEND'; L.new(cb.outputs[0],i.inputs[0])
    bv=A('ShaderNodeBevel'); bv.samples=6; bv.inputs[0].default_value=.016; g=A('ShaderNodeNewGeometry'); d=A('ShaderNodeVectorMath'); d.operation='DOT_PRODUCT'; L.new(bv.outputs[0],d.inputs[0]); L.new(g.outputs['True Normal'],d.inputs[1])
    nz=A('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=9; nz.inputs['Detail'].default_value=9; L.new(c.outputs['Object'],nz.inputs['Vector']); r=A('ShaderNodeMapRange'); r.inputs[1].default_value=.97; r.inputs[2].default_value=.84; L.new(d.outputs['Value'],r.inputs[0]); r2=A('ShaderNodeMapRange'); r2.inputs[1].default_value=.53; r2.inputs[2].default_value=.60; L.new(nz.outputs[0],r2.inputs[0]); mu=A('ShaderNodeMath'); mu.operation='MULTIPLY'; L.new(r.outputs[0],mu.inputs[0]); L.new(r2.outputs[0],mu.inputs[1]) if wear else setattr(mu.inputs[1],'default_value',0)
    mx=A('ShaderNodeMix'); mx.data_type='RGBA'; L.new(mu.outputs[0],mx.inputs[0]); L.new(i.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=(.82,.76,.66,1); L.new(mx.outputs[2],t.nodes['Principled BSDF'].inputs['Base Color'])
    return bump(m,2.2,.006,2)
def sleeve_front(sl,t):
    "the worn front: picture with the rubbed edges, and their height for the light"
    import os; P_=globals().get('COVER',{}).get(sl) or f's3/t/{sl}-fw.png'
    if not os.path.exists(P_): return printed(sl+'f',f's3/t/{sl}-f.png','X',w,h)
    m=printed(sl+'f',P_,'X',w,h,rough=.36); t_=m.node_tree; L=t_.links; A=t_.nodes.new; p=t_.nodes['Principled BSDF']; im=[n for n in t_.nodes if n.type=='TEX_IMAGE'][0]; src=im.inputs[0].links[0].from_socket; k=t.get('wr',0); N_=[]
    for q in('h','w'): i=A('ShaderNodeTexImage'); i.image=bpy.data.images.load(os.path.abspath(f's3/t/wear-{k}-{q}.png')); i.image.colorspace_settings.name='Non-Color'; i.interpolation='Cubic'; i.extension='EXTEND'; L.new(src,i.inputs[0]); N_.append(i)
    old=p.inputs['Normal'].links[0].from_socket; b=A('ShaderNodeBump'); b.inputs['Distance'].default_value=.010; b.inputs['Strength'].default_value=.9; L.new(N_[0].outputs[0],b.inputs['Height']); L.new(old,b.inputs['Normal']); L.new(b.outputs[0],p.inputs['Normal'])
    r=A('ShaderNodeMapRange'); r.inputs[3].default_value=.34; r.inputs[4].default_value=.95; L.new(N_[1].outputs[0],r.inputs[0]); L.new(r.outputs[0],p.inputs['Roughness']); c=A('ShaderNodeMapRange'); c.inputs[3].default_value=.22; c.inputs[4].default_value=0; L.new(N_[1].outputs[0],c.inputs[0]); L.new(c.outputs[0],p.inputs['Coat Weight']); return m
def obj(n,bm,mats,smooth=True):
    me=bpy.data.meshes.new(n); bm.to_mesh(me); bm.free(); o=bpy.data.objects.new(n,me); C.objects.link(o)
    for m in mats: me.materials.append(m)
    if smooth:
        for p in me.polygons: p.use_smooth=True
        me.set_sharp_from_angle(angle=math.radians(40)) if hasattr(me,'set_sharp_from_angle') else None
    return o
def boxm(x,y,z,b,seg=4):
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.scale(bm,vec=(x,y,z),verts=bm.verts); bmesh.ops.bevel(bm,geom=bm.edges[:],offset=b,segments=seg,profile=.5,affect='EDGES') if b else None; return bm
_m={}
def one(k,f):
    if k not in _m: _m[k]=f()
    return _m[k]
def foil():
    m=mat('foil',hexc('#f0b73f'),.2,1); t=m.node_tree; L=t.links; A=t.nodes.new; c=A('ShaderNodeTexCoord'); oi=A('ShaderNodeObjectInfo'); v=A('ShaderNodeVectorMath'); v.operation='ADD'; L.new(c.outputs['Object'],v.inputs[0]); L.new(oi.outputs['Location'],v.inputs[1])
    a=A('ShaderNodeTexNoise'); a.inputs['Scale'].default_value=7; a.inputs['Detail'].default_value=3; b=A('ShaderNodeTexNoise'); b.inputs['Scale'].default_value=34; b.inputs['Detail'].default_value=5
    for q in(a,b): L.new(v.outputs[0],q.inputs['Vector'])
    bv=A('ShaderNodeBevel'); bv.samples=6; bv.inputs[0].default_value=.008; u=A('ShaderNodeBump'); u.inputs['Distance'].default_value=.010; L.new(a.outputs[0],u.inputs['Height']); L.new(bv.outputs[0],u.inputs['Normal']); u2=A('ShaderNodeBump'); u2.inputs['Distance'].default_value=.0016; L.new(b.outputs[0],u2.inputs['Height']); L.new(u.outputs[0],u2.inputs['Normal']); p=t.nodes['Principled BSDF']; L.new(u2.outputs[0],p.inputs['Normal'])
    r=A('ShaderNodeMapRange'); r.inputs[3].default_value=.12; r.inputs[4].default_value=.30; L.new(b.outputs[0],r.inputs[0]); L.new(r.outputs[0],p.inputs['Roughness']); return m
def outline(r,inner=.47): return Polygon([( (r if k%2==0 else r*inner)*math.sin(k*math.pi/5),(r if k%2==0 else r*inner)*math.cos(k*math.pi/5)) for k in range(10)])
def star(par,x,z,r,rot,half=False,seed=0,y=0):
    "a real sticker: white die-cut paper, and on it the pressed foil with five ridges"
    rnd=random.Random(seed); foilm,pap=one('foil',foil),one('pap',lambda:bump(mat('pap',(.86,.83,.76,1),.6),60,.0015)); core=outline(r*.93); pp=core.buffer(r*.062,join_style='round'); keep=None
    if half:
        L=[(r*.04+rnd.uniform(-.035,.035)*r+.05*r*math.sin(q*.9),-1.3*r+q*.13*r) for q in range(21)]; keep=Polygon([(-2*r,-2*r),(L[0][0],-2*r)]+L+[(L[-1][0],2*r),(-2*r,2*r)]); inner=Polygon([(-2*r,-2*r),(L[0][0]-.05*r,-2*r)]+[(a-.045*r-rnd.uniform(0,.05)*r,b) for a,b in L]+[(L[-1][0]-.05*r,2*r),(-2*r,2*r)])
    g=bpy.data.objects.new('star',None); C.objects.link(g); g.parent=par; g.matrix_local=Matrix.Translation((x,-y-.0005,z))@Matrix.Rotation(math.radians(90),4,'X')@Matrix.Rotation(math.radians(-rot),4,'Z')
    p2=pp.intersection(keep) if half else pp; bm=bmesh.new(); pts=list(p2.exterior.coords)[:-1]; f=bm.faces.new([bm.verts.new((a,b,0)) for a,b in pts]); q=bmesh.ops.extrude_face_region(bm,geom=[f]); bmesh.ops.translate(bm,vec=(0,0,.0035),verts=[e for e in q['geom'] if isinstance(e,bmesh.types.BMVert)]); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); o=obj('paper',bm,[pap],False); o.parent=g
    V=list(core.exterior.coords)[:-1]; bm=bmesh.new(); H=r*.17; vs={}
    def vert(a,b,c):
        k=(round(a,5),round(b,5)); 
        if k not in vs: vs[k]=bm.verts.new((a,b,c))
        return vs[k]
    for k in range(10):
        A,B=V[k],V[(k+1)%10]; tri=Polygon([(0,0),A,B]); det=A[0]*B[1]-A[1]*B[0]; zf=lambda a,b:.0045+H*(1-((a*B[1]-b*B[0])/det+(A[0]*b-A[1]*a)/det)); q=tri.intersection(inner) if half else tri
        for part in(getattr(q,'geoms',None) or [q]):
            if part.is_empty or part.geom_type!='Polygon' or part.area<1e-7: continue
            c=[vert(a,b,zf(a,b)) for a,b in list(part.exterior.coords)[:-1]]
            if len(set(c))>2:
                try: bm.faces.new(c)
                except ValueError: pass
    bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
    if sum(f.normal.z for f in bm.faces)<0: bmesh.ops.reverse_faces(bm,faces=bm.faces)
    o=obj('foil',bm,[foilm],False); o.parent=g
LAY={5:[[.155,.72,.95,-14],[.335,-.66,1.06,7],[.52,.70,.97,-6],[.70,-.66,1.04,12],[.875,.66,.95,-10]],4:[[.175,.62,1,-12],[.39,-.58,1.1,7],[.61,.62,1,-6],[.825,-.55,1.06,12]],3:[[.2,.42,1.06,-10],[.5,-.42,1.2,6],[.8,.42,1.06,-7]],2:[[.31,.1,1.1,-9],[.70,-.1,1.1,8]],1:[[.5,0,1.2,-7]]}
def tape(sl,v=0,y=.6,k=.185,hollow=False):
    t=T[sl]; d=t['w']/440*h; e=bpy.data.objects.new(sl,None); C.objects.link(e); bm=boxm(w,d,h,.014)
    if hollow:
        bm.faces.ensure_lookup_table(); q=min(bm.faces,key=lambda f:f.calc_center_median().z); bmesh.ops.inset_region(bm,faces=[q],thickness=.010,depth=0); bmesh.ops.translate(bm,vec=(0,0,.05),verts=q.verts)
    o=obj('sleeve',bm,[sleeve_front(sl,t),printed(sl+'s',f's3/t/{sl}-s1.png','Y',-d,h),bump(mat(sl+'p',hexc(t['bg']),.4,Coat_Weight=.4),2.2,.006,2),printed(sl+'r',f's3/t/{sl}-s1.png','Y',d,h)]); o.parent=e
    for p in o.data.polygons:
        n=p.normal; p.material_index=0 if n.y<-.5 else 1 if n.x<-.7 else 3 if n.x>.7 else 2
    from shapely import affinity as AF
    n=math.ceil(v); k=.23; G=LAY.get(n,[])
    while G: # as big as they can be without touching each other or leaving the cover
        r=w*k; P=[AF.translate(AF.rotate(outline(r*c).buffer(r*.01),-ro,origin=(0,0)),(a-.5)*w,-b*r) for a,b,c,ro in G]
        if all(P[i].distance(P[j])>.014 for i in range(n) for j in range(i)) and all(abs(q.bounds[0])<w/2-.022 and q.bounds[2]<w/2-.022 for q in P): break
        k-=.002
    for i,(a,b,c,ro) in enumerate(LAY.get(n,[])): star(e,(a-.5)*w,h/2-y*h-b*r,r*c,ro,i+1>v,i*7+len(sl),d/2)
    e['d']=d; return e
def put(e,x=0,y=0,z=0,rx=0,ry=0,rz=0): e.location=(x,y,z); e.rotation_euler=[math.radians(a) for a in(rx,ry,rz)]; return e
def paper(c,rough=.85): return bump(mat('paper'+c,hexc(c),rough,Specular_IOR_Level=.25),90,.0022,8)
def sweep(c,back=3.2,rad=1.1):
    "one sheet of coloured paper: floor that bends up into the wall"
    bm=bmesh.new(); P=[(-14,0),(back-rad,0)]+[(back-rad+rad*math.sin(a),rad-rad*math.cos(a)) for a in [math.pi/2*i/24 for i in range(1,25)]]+[(back,14)]; prev=None
    for y,z in P:
        a,b=bm.verts.new((-14,y,z)),bm.verts.new((14,y,z))
        if prev: bm.faces.new((prev[0],prev[1],b,a))
        prev=(a,b)
    o=obj('sweep',bm,[paper(c)]); o.visible_glossy=False; return o  # the foil mirrors the studio, not the floor
def area(loc,to,size,e,col=(1,1,1),sy=None):
    l=bpy.data.lights.new('a','AREA'); l.energy=e; l.size=size; l.color=col; l.shape='RECTANGLE'; l.size_y=sy or size; o=bpy.data.objects.new('a',l); C.objects.link(o); o.location=loc; o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def sun(d,e,ang=1.2,col=(1,.95,.86)):
    l=bpy.data.lights.new('s','SUN'); l.energy=e; l.angle=math.radians(ang); l.color=col; o=bpy.data.objects.new('s',l); C.objects.link(o); o.rotation_euler=Vector(d).to_track_quat('-Z','Y').to_euler(); return o
def cam(loc,to,lens=70,fs=None,fo=None,roll=0):
    c=bpy.data.cameras.new('c'); c.lens=lens; c.sensor_fit='VERTICAL'; c.sensor_height=36; o=bpy.data.objects.new('c',c); C.objects.link(o); o.location=loc; o.rotation_euler=((Vector(to)-Vector(loc)).to_track_quat('-Z','Y')@__import__('mathutils').Quaternion((0,0,1),math.radians(roll))).to_euler(); S.camera=o
    if fs: c.dof.use_dof=True; c.dof.aperture_fstop=fs; c.dof.focus_distance=(Vector(fo or to)-Vector(loc)).length
def lathe(pts,m,loc,seg=72,smooth=True):
    bm=bmesh.new(); V=[bm.verts.new((a,0,b)) for a,b in pts]; E=[bm.edges.new((V[i],V[i+1])) for i in range(len(V)-1)]; bmesh.ops.spin(bm,geom=V+E,cent=(0,0,0),axis=(0,0,1),dvec=(0,0,0),angle=2*math.pi,steps=seg,use_merge=True); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); o=obj('l',bm,[m],smooth); o.location=loc; return o
def dots(P,m,sub=1):
    "many small balls in one mesh: drops, sand, crumbs"
    import numpy as np
    if len(P)>400:
        b=bmesh.new(); bmesh.ops.create_icosphere(b,subdivisions=max(1,sub),radius=1); b.verts.ensure_lookup_table(); V=np.array([v.co[:] for v in b.verts]); F=np.array([[v.index for v in f.verts] for f in b.faces]); b.free(); Q=np.array(P,float); n=len(Q); vv=(V[None]*Q[:,3][:,None,None]+Q[:,None,:3]).reshape(-1,3); ff=(F[None]+np.arange(n)[:,None,None]*len(V)).reshape(-1,3); me=bpy.data.meshes.new('dots'); me.from_pydata(vv.tolist(),[],ff.tolist()); me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool)); o=bpy.data.objects.new('dots',me); C.objects.link(o); me.materials.append(m); return o
    bm=bmesh.new()
    for x,y,z,q in P:
        v=bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=q)['verts']; bmesh.ops.translate(bm,vec=(x,y,z),verts=v)
    return obj('dots',bm,[m])
def shine(c,e): m=mat('sh',c,.5); p=m.node_tree.nodes['Principled BSDF']; p.inputs['Emission Color'].default_value=c; p.inputs['Emission Strength'].default_value=e; return m
def skyb(stops,e=1,foilsky=None):
    "a sky in bands of colour, from the horizon up"
    q=bpy.data.worlds.new('w'); S.world=q; q.use_nodes=True; t=q.node_tree; L=t.links; A=t.nodes.new; b=t.nodes.get('Background'); b.inputs[1].default_value=e; co=A('ShaderNodeTexCoord'); x=A('ShaderNodeSeparateXYZ'); L.new(co.outputs['Generated'],x.inputs[0]); m=A('ShaderNodeMapRange'); m.inputs[1].default_value=-1; L.new(x.outputs['Z'],m.inputs[0]); rp=A('ShaderNodeValToRGB'); R_=rp.color_ramp; R_.elements[0].position=(stops[0][0]+1)/2; R_.elements[0].color=hexc(stops[0][1]); R_.elements[1].position=(stops[-1][0]+1)/2; R_.elements[1].color=hexc(stops[-1][1])
    for z,c in stops[1:-1]: k=R_.elements.new((z+1)/2); k.color=hexc(c)
    L.new(m.outputs[0],rp.inputs[0]); L.new(rp.outputs[0],b.inputs[0])
    if foilsky: # shiny things mirror warm light and dark gaps, not the blue
        nz=A('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=2.6; nz.inputs['Detail'].default_value=1; L.new(co.outputs['Generated'],nz.inputs['Vector']); r3=A('ShaderNodeValToRGB'); q3=r3.color_ramp.elements; q3[0].position=.38; q3[0].color=(.10,.05,.02,1); q3[1].position=.60; q3[1].color=(1,.95,.86,1); L.new(nz.outputs[0],r3.inputs[0]); b2=A('ShaderNodeBackground'); b2.inputs[1].default_value=foilsky; L.new(r3.outputs[0],b2.inputs[0]); lp=A('ShaderNodeLightPath'); mxs=A('ShaderNodeMixShader'); L.new(lp.outputs['Is Glossy Ray'],mxs.inputs[0]); L.new(b.outputs[0],mxs.inputs[1]); L.new(b2.outputs[0],mxs.inputs[2]); L.new(mxs.outputs[0],[x for x in t.nodes if x.type=='OUTPUT_WORLD'][0].inputs[0])
def world(e,c=(1,1,1)): 
    q=bpy.data.worlds.new('w'); S.world=q; q.use_nodes=True; b=q.node_tree.nodes.get('Background'); b.inputs[1].default_value=e
    t=q.node_tree; L=t.links; A=t.nodes.new; co=A('ShaderNodeTexCoord'); x=A('ShaderNodeSeparateXYZ'); L.new(co.outputs['Generated'],x.inputs[0]); rp=A('ShaderNodeValToRGB'); L.new(x.outputs['Z'],rp.inputs[0]); R_=rp.color_ramp; R_.elements[0].position=0; R_.elements[0].color=(.16,.11,.07,1); R_.elements[1].position=.75; R_.elements[1].color=(1,.98,.95,1); k=R_.elements.new(.28); k.color=(.50,.42,.34,1)
    m=A('ShaderNodeMapRange'); m.inputs[1].default_value=-1; L.new(x.outputs['Z'],m.inputs[0]); L.new(m.outputs[0],rp.inputs[0]); L.new(rp.outputs[0],b.inputs[0])
    # what the foil mirrors: a studio with bright panels and dark gaps
    nz=A('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=3.4; nz.inputs['Detail'].default_value=1.5; L.new(co.outputs['Generated'],nz.inputs['Vector']); r3=A('ShaderNodeValToRGB'); q3=r3.color_ramp; q3.elements[0].position=.40; q3.elements[0].color=(.05,.03,.02,1); q3.elements[1].position=.60; q3.elements[1].color=(1,.96,.90,1); z3=q3.elements.new(.50); z3.color=(.34,.28,.22,1); L.new(nz.outputs[0],r3.inputs[0])
    b2=A('ShaderNodeBackground'); b2.inputs[1].default_value=min(2.1,.6+e*2.6); L.new(r3.outputs[0],b2.inputs[0]); lp=A('ShaderNodeLightPath'); mxs=A('ShaderNodeMixShader'); L.new(lp.outputs['Is Glossy Ray'],mxs.inputs[0]); L.new(b.outputs[0],mxs.inputs[1]); L.new(b2.outputs[0],mxs.inputs[2]); L.new(mxs.outputs[0],[x for x in t.nodes if x.type=='OUTPUT_WORLD'][0].inputs[0])
def still(o,loc,cols): o.matrix_world=Matrix.Translation(loc)@Matrix([[cols[j][i] for j in range(3)] for i in range(3)]).to_4x4(); return o
def lying(sl,z,x=0,y=0,rz=0):
    "flat on its back, spine to the camera"
    e=tape(sl); e.matrix_world=Matrix.Translation((x,y,z+e['d']/2))@Matrix.Rotation(math.radians(rz),4,'Z')@Matrix(((0,0,-1),(1,0,0),(0,-1,0))).to_4x4(); return z+e['d']
def text(t,size,depth,m,bev=.012):
    c=bpy.data.curves.new('t','FONT'); c.body=t; c.font=bpy.data.fonts.load(__import__('os').path.abspath('s3/t/bold.ttf')); c.size=size; c.extrude=depth/2; c.bevel_depth=bev; c.bevel_resolution=4; c.align_x='CENTER'; c.resolution_u=24; o=bpy.data.objects.new('t',c); C.objects.link(o); c.materials.append(m); return o
def cassette(e,out):
    "the black tape itself, half out of its sleeve"
    L,Wd,D=1.80,1.09,.235; g=bpy.data.objects.new('cas',None); C.objects.link(g); g.parent=e; g.location=(0,0,-h/2+L/2-out); f=-D/2
    def add(bm,m,loc,smooth=True): o=obj('k',bm,[m],smooth); o.parent=g; o.location=loc; return o
    blk=bump(mat('blk',(.012,.012,.013,1),.42),160,.0018); add(boxm(Wd,D,L,.018),blk,(0,0,0)); ribm=mat('rib',(.02,.02,.022,1),.3)
    for i in range(9): add(boxm(.016,.008,L*.9,.003,2),ribm,(Wd/2-.035-i*.0001-(.0 if i%2 else 0)-i*.022,f,0))
    win=mat('win',(.03,.022,.018,1),.06,Coat_Weight=1); reel=mat('reel',(.045,.022,.012,1),.22); wht=mat('wht',(.8,.79,.75,1),.38)
    for q in(-1,1):
        z=q*L*.262; add(boxm(.56,.006,.46,.02),win,(-.06,f,z))
        for r,dp,m,ve in((.215,.010,reel,96),(.125,.016,wht,64),(.085,.018,blk,48)):
            bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=ve,radius1=r,radius2=r-.004,depth=dp); bmesh.ops.rotate(bm,matrix=Matrix.Rotation(math.radians(90),3,'X'),verts=bm.verts); add(bm,m,(-.06,f-dp/2,z))
        for k in range(6):
            a=k*math.pi/3+.3; o=add(boxm(.024,.02,.036,.004,2),wht,(-.06+.072*math.sin(a),f-.012,z+.072*math.cos(a))); o.rotation_euler=(0,a,0)
    lb=printed('lab','s3/t/label.png','X',.60,.36,rough=.55,wear=0); o=add(boxm(.60,.004,.36,.006,2),lb,(-.06,f-.001,0))
    return g
exec(open('tools/story3d_worlds.py').read()); exec(open('tools/story3d_any.py').read()); exec(open('tools/story3d_hard.py').read()); exec(open('tools/story3d_mesh.py').read()); exec(open('tools/story3d_more.py').read()); exec(open('tools/story3d_club.py').read()); exec(open('tools/story3d_new.py').read())
TEAM={'f':'A','i':'B','j':'C','r':'D'}.get(N[0])
if TEAM: exec(open(f'tools/story3d_team{TEAM}.py').read())
(globals()[N] if N[0] in 'ahkvmnopqtwefijr' else globals()['s'+N])()
R=S.render; R.engine='CYCLES'; y=S.cycles; y.samples=SM; y.use_denoising=True; y.denoiser='OPENIMAGEDENOISE'; y.use_adaptive_sampling=True; y.adaptive_threshold=.015; y.max_bounces=7; y.caustics_reflective=False; y.sample_clamp_indirect=6
S.view_settings.view_transform='Khronos PBR Neutral'; R.resolution_x=W; R.resolution_y=W*16//9; R.image_settings.file_format='PNG'; R.image_settings.color_mode='RGBA'; R.film_transparent=R.film_transparent or bool(__import__('os').environ.get('BOX') and 0); R.filepath=__import__('os').path.abspath(OUT); R.threads_mode='AUTO'; bpy.ops.render.render(write_still=True)
