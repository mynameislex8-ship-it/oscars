"""Ten ideas that work for every movie: the tape, its colour, its stars."""
import glob as GL,os as OS_
from PIL import Image as PI
BG=lambda sl,d=1:'#%02x%02x%02x'%tuple(int(int(({'the-invite':'#1f5364','odyssey':'#e97935'}.get(sl) or {'rose':'#cdae45','fatherland':'#5a5f66','dune-part-three':'#f4be59','backrooms':'#c8b64e','fjord':'#1f5f86','you-can-see-everything':'#2d718b'}[sl])[i:i+2],16)*d) for i in(1,3,5))
gold=lambda r=.16:one('gold%s'%r,lambda:bump(mat('gold',hexc('#f0b73f'),r,1),9,.004,3))
def ray(pg,a,c): 
    l=LineString([c,(c[0]+9*math.sin(a),c[1]+9*math.cos(a))]).intersection(pg.exterior); q=[l] if l.geom_type=='Point' else [g for g in getattr(l,'geoms',[]) if g.geom_type=='Point']; return max((math.hypot(g.x-c[0],g.y-c[1]) for g in q),default=.01)
def puff(r,H,m,half=False,wr=0,par=None,rim=.12,n=240,k=22,back=True):
    "a full, inflated star (or its left half); flat side to -y"
    pg=outline(r*.93,.52).buffer(r*rim*.6,join_style='round'); c=(0,0)
    if half: pg=pg.intersection(Polygon([(-9,-9),(0,-9),(0,9),(-9,9)])); c=(-.24*r,0)
    bm=bmesh.new(); R_=[ray(pg,i*2*math.pi/n,c) for i in range(n)]; F=[]
    for sd in((1,-1) if back else (1,)):
        ce=bm.verts.new((c[0],-sd*H,c[1])); ring=None
        for j in range(1,k+1):
            t=math.sin(j/k*math.pi/2); f=(max(0,1-t**2.3))**.55; row=[bm.verts.new((c[0]+t*R_[i]*math.sin(i*2*math.pi/n),-sd*H*f*(R_[i]/max(R_))**(.55*t)*(1+wr*t**3*math.sin(i*2*math.pi/n*46)),c[1]+t*R_[i]*math.cos(i*2*math.pi/n))) for i in range(n)]
            for i in range(n):
                i2=(i+1)%n
                bm.faces.new((ce,row[i],row[i2]) if ring is None else (ring[i],row[i],row[i2],ring[i2]))
            ring=row
    bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-4); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); o=obj('puff',bm,[m]); 
    for p in o.data.polygons: p.use_smooth=True
    if par: o.parent=par
    return o
def stars_on(par,v,n_w,x0,z0,r,y=0,wave=.22,rot=9): # a row of stickers
    n=math.ceil(v)
    for i in range(n): star(par,x0+(i-(n-1)/2)*n_w,z0+(wave*r if i%2 else -wave*r),r*(1+.05*math.sin(i*5)),(-1 if i%2 else 1)*rot+3*math.sin(i*9),i+1>v,i*7+3,y)
def spine_up(p,x,y,z,dx=None):
    q=PI.open(p).size; d=q[0]/q[1]*h if dx is None else dx; m=printed('sp'+OS_.path.basename(p),p,'X',d,h,rough=.4,wear=0); o=obj('sp',boxm(d-.004,w,h,.010,2),[m]); o.location=(x+d/2,y+w/2,z+h/2); return d
def box_(x,y,z,loc,m,b=.01,par=None,seg=3): o=obj('bx',boxm(x,y,z,b,seg),[m],b>0); o.location=loc; o.parent=par; return o
def wood(c,c2,sc=1.2,rough=.45):
    m=mat('wood'+c,hexc(c),rough,Coat_Weight=.25,Coat_Roughness=.25); t=m.node_tree; L=t.links; A=t.nodes.new; co=A('ShaderNodeTexCoord'); mp=A('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.35*sc,3*sc,6*sc); L.new(co.outputs['Object'],mp.inputs[0]); n=A('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=3; n.inputs['Detail'].default_value=8; n.inputs['Distortion'].default_value=1.2; L.new(mp.outputs[0],n.inputs['Vector']); r=A('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.33; r.color_ramp.elements[1].position=.68; r.color_ramp.elements[0].color=hexc(c2); r.color_ramp.elements[1].color=hexc(c); L.new(n.outputs[0],r.inputs[0]); L.new(r.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color']); return m

def a1(): # the shelf of the video shop; the stars stick on the shelf under it
    sl='you-can-see-everything'; v=4.5; world(.25); rn=random.Random(11); P=[p for p in GL.glob('s3/sp/*.png') if sl not in p]; P.sort(); rn.shuffle(P); wd=wood('#b9793f','#7d4a22'); rail=mat('rail',hexc('#f6ecd6'),.5); k=0
    for r_ in range(-1,4):
        z=r_*2.42; box_(9,1.5,.12,(0,.60,z-.06),wd,.012); box_(9,.05,.36,(0,-.17,z-.16),rail,.012); x=-3.3
        while x<3.2:
            if r_==1 and -.98<x<.55: x=.84; 
            if r_==1 and x<-.95 and x+.31>-.84: x=.84
            d=spine_up(P[k%len(P)],x,rn.uniform(0,.05),z); x+=d+.006; k+=1
    box_(9,.06,13,(0,1.32,3),mat('bk',hexc('#4a2a14'),.8),0); e=put(tape(sl),0,.10,2.42+h/2+.0,rx=-2,rz=7); g=bpy.data.objects.new('g',None); C.objects.link(g); g.location=(0,-.196,2.42-.16); stars_on(g,v,.40,0,0,.215,0,.10,8)
    area((-2.6,-5,6.4),(0,0,3),3,330,(1,.93,.84)); area((2.5,-5,1.5),(0,0,2.6),2.4,70,(.8,.88,1)); cam((.55,-7.9,3.3),(.02,0,3.02),55,5,(0,-.1,3),-4)
def a2(): # the video recorder: the tape goes in, the display shows the stars
    sl='odyssey'; v=4; c=BG(sl); sweep(c,3.2); world(.5); blk=bump(mat('vb',(.016,.016,.018,1),.34,Coat_Weight=.15),240,.0008); sil=mat('sil',(.42,.42,.44,1),.3,.9); dk=mat('dk',(.004,.004,.005,1),.12,Coat_Weight=.6); gl=shine((.10,1,.62,1),1.6); dim=mat('dim',(.012,.06,.045,1),.4)
    box_(4.3,3.4,1.02,(0,1.7,.57),blk,.04); [box_(.5,.5,.06,(x,.5,.03),dk,.02) for x in(-1.7,1.7)]; box_(4.2,.03,.02,(0,-.005,.46),sil,.004); box_(2.06,.06,.36,(-.05,-.002,.84),dk,.02)
    d0=box_(2.9,.03,.34,(-.05,-.006,.235),dk,.015)
    for i in range(5):
        o=puff(.125,.006,gl if i+1<=v else dim,back=False,n=80,k=6); o.location=(-.05+(i-2)*.36,-.024,.235)
    for i in range(3): box_(.24,.05,.10,(1.68,-.01,.94-.18*i),sil,.012)
    for i in range(2): q=lathe([(0,0),(.10,0),(.098,.05),(.085,.06),(0,.06)],sil,(0,0,0),48); q.location=(-1.72,-.0,.82-i*.32); q.rotation_euler=(math.radians(90),0,0)
    e=bpy.data.objects.new('cs',None); C.objects.link(e); g=cassette(e,0); g.location=(0,0,0); e.matrix_world=Matrix.Translation((-.05,-.16,.84))@Matrix.Rotation(math.radians(90),4,'Y')@Matrix.Rotation(math.radians(-90),4,'X')@Matrix.Identity(4); e.matrix_world=Matrix.Translation((-.05,-.12,.84))@Matrix(((0,0,1),(1,0,0),(0,-1,0))).to_4x4()
    put(tape(sl),-.03,.62,1.08+h/2,rx=-4,rz=-16); sun((-.55,.75,-.55),2.3,1); area((-3,-5,4),(0,0,1.4),2.8,150); area((3.5,-3.6,1),(0,0,1),1.8,34,(1,.9,.8)); cam((.8,-7.0,2.7),(-.02,.1,1.42),58,roll=5)
def a3(): # as many tapes as stars; the last one is cut in half
    sl='backrooms'; v=3.5; sweep('#2b2a86',5); world(.55); n=math.ceil(v)
    for i in range(n):
        e=tape(sl); d=e['d']; half=i+1>v
        if half:
            ob=[q for q in e.children if q.name.startswith('sleeve')][0]; bm=bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,0),plane_no=(.22,0,-1),clear_outer=True); ed=[x for x in bm.edges if x.is_boundary]; q=bmesh.ops.contextual_create(bm,geom=ed); ob.data.materials.append(mat('in',(.02,.02,.022,1),.4)); [setattr(f,'material_index',3) for f in q['faces']]; bm.to_mesh(ob.data); bm.free(); [setattr(p,'use_smooth',False) for p in ob.data.polygons]
        star(e,0,.42 if half else -.28,.36,-8+i*6,half,i+2,d/2)
        put(e,(-.58,.60,-.52,.58)[i],(-.9,-.3,.35,1.0)[i],(.95,1.72,3.02,3.72)[i],rx=(4,-8,6,-6)[i],ry=(-11,9,-7,16)[i],rz=(22,-18,20,-14)[i])
    sun((-.5,.75,-.6),2.6,.8); area((-3,-6,5),(0,0,2),3,230); area((3.6,-4,1),(0,0,2),2,50,(1,.85,.75)); cam((0,-10.5,1.7),(.03,0,2.34),70)
def a4(): # the cinema: the tape has the best seat, the stars sit behind it
    sl='rose'; v=3.5; world(.06,(1,.7,.6)); ve=mat('ve',hexc('#a30f18'),.85,Sheen_Weight=1.0,Sheen_Roughness=.35,Sheen_Tint=(1,.45,.4,1)); bump(ve,26,.010,4); dk=mat('sd',(.02,.012,.010,1),.35); br=gold(.25)
    fl=mat('fl',hexc('#3a0a10'),.95)
    for r_ in range(5):
        y=r_*2.0; z=r_*1.72; box_(16,2.1,1.8,(0,y+.35,z-.9),fl,.01)
        for c_ in range(-2,3):
            x=c_*1.78+(.0 if r_%2==0 else .0); g=bpy.data.objects.new('g',None); C.objects.link(g); g.location=(x,y,z); box_(1.46,1.2,.34,(0,-.05,.62),ve,.12,g,6); o=box_(1.50,.36,1.95,(0,.68,1.42),ve,.16,g,7); o.rotation_euler=(math.radians(-9),0,0)
            for s_ in(-1,1): box_(.16,1.25,.16,(s_*.89,-.02,1.05),dk,.05,g,5); box_(.10,1.0,1.0,(s_*.89,.05,.5),dk,.03,g)
    put(tape(sl),0,.16,.79+h/2,rx=-10,rz=-7); n=math.ceil(v); pos=[(-1.78,1),(0,1),(1.78,1),(-.0,2),(1.78,2)] if n>3 else [(-1.78,1),(0,1),(1.78,1)]; pos=[(-1,1),(0,1),(1,1),(-1,2),(1,2)] if n!=4 else [(-1,1),(1,1),(-1,2),(0,2)]; pos=[(-1,1),(0,1),(1,1),(0,2),(1,2)] if n==4 else pos
    for i in range(n):
        c_,r_=pos[i]; o=puff(.68,.20,gold(.14),i+1>v); o.location=(c_*1.78*(.78 if r_==1 else .86)*0+c_*1.78*.0+(c_*1.78 if r_==2 else c_*1.78*1.0)*(1),r_*2.0+.16,r_*1.72+.80+.60); o.rotation_euler=(math.radians(-10),0,math.radians(-5*c_))
    area((0,-4.5,9),(0,1,2.4),1.8,800,(1,.86,.68)); area((-3.4,-5,3),(0,0,1.5),2,80,(1,.8,.66)); area((3,7,8),(0,4,2),2,160,(1,.55,.45)); cam((.0,-10.2,5.0),(0,.9,3.0),50,6,(0,0,1.8),3)
def a5(): # the tape unrolls and writes the stars
    sl='rose'; v=3.5; sweep('#f8b93d',60); world(.55); n=math.ceil(v); rb=mat('rb',hexc('#3a170a'),.34,Coat_Weight=.15); g=bpy.data.objects.new('g',None); C.objects.link(g)
    e=tape(sl,0,hollow=True); e.rotation_euler=(math.radians(-90),0,0); e.parent=g; e.location=(0,0,.16); g.location=(.34,-1.42,0); g.rotation_euler=(0,0,math.radians(194)); g.rotation_euler=(0,0,math.radians(-12))
    for o in e.children: pass
    Q=[(-.62,.62,.50,-10),(.62,1.02,.50,10),(-.55,1.82,.52,-4),(.66,2.22,.50,12),(-.2,3.0,.5,0)]
    if n<=3: Q=[(-.45,.9,.66,-8),(.5,1.75,.66,10),(-.3,2.7,.6,-5)]
    pts=[(.95,-.35),(.3,.0),(-.9,.05)]; Z=.07
    path=[]
    for i in range(n):
        x,y,r,ro=Q[i]; a=math.radians(-ro); ol=[]
        for k in range(5,(10 if i+1>v else 15)+1): q=r if k%2==0 else r*.47; p,z=q*math.sin(k*math.pi/5),q*math.cos(k*math.pi/5); ol.append((x+p*math.cos(a)-z*math.sin(a),y+p*math.sin(a)+z*math.cos(a)))
        path.append(ol)
    def rib(pp,cyc=False):
        c=bpy.data.curves.new('r','CURVE'); c.dimensions='3D'; c.extrude=.055; c.bevel_depth=.006; c.twist_mode='Z_UP'; s_=c.splines.new('NURBS'); s_.points.add(len(pp)-1); s_.order_u=3; s_.use_endpoint_u=not cyc; s_.use_cyclic_u=cyc; s_.resolution_u=8
        for k,p in enumerate(pp): s_.points[k].co=(p[0],p[1],Z,1)
        o=bpy.data.objects.new('r',c); C.objects.link(o); c.materials.append(rb)
    start=(.30,-.62); prev=[start,(.10,-.25)]
    for ol in path:
        a=ol[0]; rib(prev+[((prev[-1][0]+a[0])/2+.10,(prev[-1][1]+a[1])/2-.04),a]); dn=[p for k,p in enumerate(ol)]; big=[]
        for k in range(len(dn)-1):
            A,B=dn[k],dn[k+1]; L_=max(1,int(math.hypot(A[0]-B[0],A[1]-B[1])/.03)); big+=[(A[0]+(B[0]-A[0])*t/L_,A[1]+(B[1]-A[1])*t/L_) for t in range(L_)] if math.hypot(A[0]-B[0],A[1]-B[1])<.9 else [A]
        rib(big+[dn[-1]]); prev=[ol[5],(ol[5][0]+.04,ol[5][1]+.06)]
    sun((.5,-.5,-.70),2.7,.8); area((-2.5,2.6,5),(0,.4,0),2.4,110); cam((0,-.5,10.4),(.02,.40,0),62,roll=0)
def a6(): # foil balloons carry the tape away
    sl='the-invite'; v=4.5; skyb([(-.5,'#9fd0ea'),(0,'#cfe9f4'),(.35,'#4fa5d8'),(1,'#1c5fa8')],1.0,1.5); rn=random.Random(3); n=math.ceil(v); e=put(tape(sl),.0,0,1.05,rx=5,ry=7,rz=-17); top=Vector((.08,0,1.95)); m=gold(.07); P=[(-.72,.15,3.35,.60,-14),(.66,.0,3.55,.62,12),(-.12,-.35,4.10,.62,3),(-.92,.45,4.55,.56,-9),(.85,.35,4.70,.54,14)]
    for i in range(n):
        x,y,z,r,ro=P[i]; o=puff(r,r*.36,m,i+1>v,.03); o.location=(x,y,z); o.rotation_euler=(math.radians(rn.uniform(-8,8)),math.radians(ro),math.radians(rn.uniform(-16,16))); b=Vector((x-(.2*r if i+1>v else 0),y,z-r*.62)); c=bpy.data.curves.new('s','CURVE'); c.dimensions='3D'; c.bevel_depth=.006; s_=c.splines.new('NURBS'); s_.points.add(3); s_.use_endpoint_u=True
        for k,p in enumerate((b,b.lerp(top,.4)+Vector((.05,0,-.12)),b.lerp(top,.8)+Vector((-.03,0,-.05)),top)): s_.points[k].co=(*p,1)
        q=bpy.data.objects.new('s',c); C.objects.link(q); c.materials.append(mat('st',(.9,.86,.8,1),.5))
    def cloud(cx,cy,cz,s,nn):
        bm=bmesh.new()
        for k in range(nn): a=rn.uniform(0,6.28); u=rn.random()**.6; q=s*rn.uniform(.22,.5)*(1.15-u*.7); V=bmesh.ops.create_icosphere(bm,subdivisions=3,radius=q)['verts']; bmesh.ops.translate(bm,vec=(cx+1.9*s*u*math.cos(a),cy+.9*s*u*math.sin(a),cz+rn.random()*.5*s*(1-u)),verts=V)
        o=obj('cl',bm,[mat('cl',(1,1,1,1),1,Subsurface_Weight=.6,Subsurface_Scale=.25,Specular_IOR_Level=0)]); r=o.modifiers.new('r','REMESH'); r.mode='VOXEL'; r.voxel_size=.045*s; r.use_smooth_shade=True; t=bpy.data.textures.new('c','CLOUDS'); t.noise_scale=.34*s; t.noise_depth=4; d=o.modifiers.new('d','DISPLACE'); d.texture=t; d.strength=.17*s; d.mid_level=.5
    for c_ in((-1.5,1.0,-1.1,1.0,60),(1.6,.6,-1.25,1.1,60),(0,-.6,-1.75,1.1,60),(2.1,5,2.2,.9,40),(-2.6,6,4.2,1.0,40),(-.4,2.5,-1.3,1.3,70)): cloud(*c_)
    sun((-.45,.72,-.5),3.6,1.2,(1,.95,.86)); area((-3,-5,2),(0,0,1.6),2.6,110); cam((.3,-11.5,.9),(.0,0,2.42),66,roll=-4)
def a7(): # the walk of fame: the stars are set in the pavement
    sl='fatherland'; v=2; world(.35,(1,.9,.85)); n=math.ceil(v)
    def terr(nm,c,c2,c3):
        m=mat(nm,hexc(c),.22,Coat_Weight=.35,Coat_Roughness=.08); t=m.node_tree; L=t.links; A=t.nodes.new; co=A('ShaderNodeTexCoord'); vo=A('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=26; L.new(co.outputs['Object'],vo.inputs['Vector']); r=A('ShaderNodeMapRange'); r.inputs[1].default_value=.30; r.inputs[2].default_value=.34; r.inputs[3].default_value=1; r.inputs[4].default_value=0; L.new(vo.outputs['Distance'],r.inputs[0]); se=A('ShaderNodeSeparateColor'); L.new(vo.outputs['Color'],se.inputs[0]); rp=A('ShaderNodeValToRGB'); rp.color_ramp.interpolation='CONSTANT'; rp.color_ramp.elements[0].color=hexc(c); rp.color_ramp.elements[1].position=.55; rp.color_ramp.elements[1].color=hexc(c2); k=rp.color_ramp.elements.new(.8); k.color=hexc(c3); L.new(se.outputs[0],rp.inputs[0]); mx=A('ShaderNodeMix'); mx.data_type='RGBA'; L.new(r.outputs[0],mx.inputs[0]); mx.inputs[6].default_value=hexc(c); L.new(rp.outputs[0],mx.inputs[7]); L.new(mx.outputs[2],t.nodes['Principled BSDF'].inputs['Base Color']); return m
    gr=terr('gr','#2b2a2d','#6a666a','#b9b2aa'); pk=terr('pk','#d9666a','#f2a59c','#8c2e3a'); br=gold(.22); box_(40,60,.1,(0,10,-.05),gr,0)
    for j in range(-2,9): box_(40,.022,.006,(0,j*1.75-3.57,.001),br,0)
    for x in(-1.25,1.25,-3.9,3.9): box_(.022,60,.006,(x,10,.001),br,0)
    def flat(pg,z,m,loc):
        bm=bmesh.new(); f=bm.faces.new([bm.verts.new((a,b,0)) for a,b in list(pg.exterior.coords)[:-1]]); q=bmesh.ops.extrude_face_region(bm,geom=[f]); bmesh.ops.translate(bm,vec=(0,0,z),verts=[g for g in q['geom'] if isinstance(g,bmesh.types.BMVert)]); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); o=obj('fl',bm,[m],False); o.location=loc
    for i in range(5):
        a=outline(.86); on=i+1<=v; hf=i<v<i+1; L0=(0,-.95-(n-1-i)*1.75,0)
        if on or hf:
            if hf: a=a.intersection(Polygon([(-9,-9),(0,-9),(0,9),(-9,9)]))
            flat(a.buffer(.035,join_style='mitre'),.004,br,L0); flat(a,.006,pk,L0)
    put(tape(sl),.02,.25,h/2,rx=0,rz=17); sun((-.75,.45,-.42),3.6,.8,(1,.86,.70)); area((-2.6,-4.5,3),(0,-.5,.9),2.4,130); cam((-.35,-7.0,3.3),(.0,-.95,.56),60,roll=-4)
def a8(): # the museum: the tape in a glass case, the stars on the brass plate
    sl='dune-part-three'; v=3; c='#7d1420'; world(.10); wl=bump(mat('wl',hexc(c),.8),14,.006,4); box_(16,.2,10,(0,2.6,4),wl,0); wh=mat('mb',(.80,.78,.74,1),.25,Coat_Weight=.3); t=wh.node_tree; 
    A=t.nodes.new; co=A('ShaderNodeTexCoord'); nz=A('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=1.7; nz.inputs['Detail'].default_value=9; nz.inputs['Distortion'].default_value=2.4; t.links.new(co.outputs['Object'],nz.inputs['Vector']); rp=A('ShaderNodeValToRGB'); E_=rp.color_ramp.elements; E_[0].position=.47; E_[0].color=(.82,.80,.76,1); E_[1].position=.53; E_[1].color=(.82,.80,.76,1); k=E_.new(.50); k.color=(.36,.34,.33,1); t.links.new(nz.outputs[0],rp.inputs[0]); t.links.new(rp.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color'])
    box_(16,12,.1,(0,-1,-.05),wood('#6b3d1e','#3d200e',.8,.25),0); box_(1.9,1.5,1.75,(0,0,.87),wh,.02); box_(2.1,1.7,.14,(0,0,1.80),wh,.03); box_(2.1,1.7,.12,(0,0,.06),wh,.03); br=gold(.24); z0=1.87
    gl=mat('gl',(1,1,1,1),0,IOR=1.08,Transmission_Weight=1); 
    for x,y,a,b in((0,-.72,1.84,.02),(0,.72,1.84,.02),(-.91,0,.02,1.42),(.91,0,.02,1.42)): box_(a,b,2.3,(x,y,z0+1.15),gl,0)
    box_(1.84,1.46,.02,(0,0,z0+2.31),gl,0)
    for x in(-.92,.92):
        for y in(-.73,.73): box_(.035,.035,2.33,(x,y,z0+1.165),br,.006)
    for y in(-.73,.73): box_(1.87,.035,.035,(0,y,z0+2.33),br,.006)
    for x in(-.92,.92): box_(.035,1.46,.035,(x,0,z0+2.33),br,.006)
    put(tape(sl),0,.05,z0+h/2+.12,rx=-3,rz=17); box_(1.2,.6,.12,(0,.05,z0+.06),mat('vl',hexc('#1b1b22'),.9,Sheen_Weight=.6),.03)
    box_(1.62,.03,.56,(0,-.765,1.16),br,.012); dk=mat('en',hexc('#3a1d06'),.5,.6); n=math.ceil(v)
    for i in range(n): o=puff(.21,.06,gold(.1),i+1>v,n=80,k=10); o.location=((i-(n-1)/2)*.43 if n<4 else (i-(n-1)/2)*.31,-.775,1.16)
    for s_ in(-1,1): lathe([(0,0),(.30,0),(.30,.03),(.06,.08),(.035,.12),(.035,1.35),(.06,1.38),(.085,1.45),(.06,1.53),(0,1.55)],br,(s_*1.85,-1.5,0))
    c_=bpy.data.curves.new('rp','CURVE'); c_.dimensions='3D'; c_.bevel_depth=.055; s_=c_.splines.new('NURBS'); s_.points.add(4); s_.use_endpoint_u=True
    for k,p in enumerate(((-1.85,-1.5,1.33),(-1.1,-1.5,.72),(0,-1.5,.42),(1.1,-1.5,.72),(1.85,-1.5,1.33))): s_.points[k].co=(*p,1)
    q=bpy.data.objects.new('rp',c_); C.objects.link(q); c_.materials.append(mat('rp',hexc('#e8dcc0'),.8,Sheen_Weight=1))
    area((-.9,-3.0,6.6),(0,0,2.7),.7,330,(1,.90,.76)); area((2.8,-4.5,3),(0,0,2),1.6,60,(.8,.86,1)); area((0,1.0,7),(0,2.5,3.2),.8,120,(1,.82,.62)); cam((.9,-9.4,2.5),(0,0,2.18),66,roll=0)
def a9(): # a snow globe with the tape in gold snow
    sl='odyssey'; v=4; sweep('#f98ba0',4); world(.6); rn=random.Random(8); n=math.ceil(v); gls=mat('gls',(1,1,1,1),0,IOR=1.07,Transmission_Weight=1); z0=2.15; R_=1.52
    bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=128,v_segments=64,radius=R_); o=obj('gb',bm,[gls]); o.location=(0,0,z0); [setattr(p,'use_smooth',True) for p in o.data.polygons]; o.visible_shadow=False
    base=mat('bs',hexc('#6d0f2c'),.18,Coat_Weight=.8); lathe([(0,0),(1.62,0),(1.66,.05),(1.62,.14),(1.46,.20),(1.34,.55),(1.30,.72),(1.36,.80),(1.34,.90),(1.20,.96),(0,.96)],base,(0,0,0),128); [lathe([(a,b),(a+.035,b+.03),(a,b+.06)],gold(.15),(0,0,0),128) for a,b in((1.47,.17),(1.335,.76))]
    lathe([(0,.20),(.5,.17),(.95,.06),(1.12,-.04),(0,-.04)],bump(mat('sn',(.95,.96,1,1),.7,Subsurface_Weight=.4),16,.03,5),(0,0,.98),96); put(tape(sl),0,.05,1.08+h/2*.98,rx=-3,rz=15).scale=(.94,)*3
    P=[]; 
    while len(P)<330:
        x,y,z=[rn.uniform(-1.4,1.4) for _ in range(3)]
        if math.sqrt(x*x+y*y+z*z)<1.38 and z>-.85: P.append((x,y,z+z0,.007+.012*rn.random()**2))
    dots(P,gold(.15),1)
    for i in range(n):
        a=(i-(n-1)/2)*math.radians(17.5); g=bpy.data.objects.new('g',None); C.objects.link(g); q=puff(.20,.06,gold(.12),i+1>v,n=100,k=10); q.location=(1.41*math.sin(a),-1.41*math.cos(a),.42); q.rotation_euler=(math.radians(-20)*0,0,a)
    sun((-.5,.75,-.6),2.6,1.0); area((-3,-4.5,5),(0,0,2),2.2,170); area((3,-4,1.5),(0,0,1.6),1.6,44,(1,.9,.95)); cam((.3,-9.6,2.5),(0,0,1.86),68,roll=-3)
def a10(): # the old TV plays the movie, the tape stands on top, the stars stick on it like a child stuck them there
    sl='backrooms'; v=3.5; sweep('#0f5d57',3.6); world(.42); q=PI.open('films/b/tt26657236').convert('RGB'); H_=q.height; q.crop((q.width-int(H_*1.3),0,q.width,H_)).resize((1040,800)).save('s3/t/tvm.png'); body=bump(mat('tvb',hexc('#f0a92e'),.32,Coat_Weight=.4),200,.0006); bz=mat('bz',(.02,.02,.022,1),.28)
    box_(2.75,1.9,2.15,(0,1.0,1.42),body,.16,seg=8); box_(1.98,.1,1.60,(-.27,.045,1.52),bz,.05,seg=5)
    m=mat('scr',(0,0,0,1),.06,Coat_Weight=1); t=m.node_tree; L=t.links; A=t.nodes.new; co=A('ShaderNodeTexCoord'); se=A('ShaderNodeSeparateXYZ'); L.new(co.outputs['Object'],se.inputs[0]); cb=A('ShaderNodeCombineXYZ')
    for o,j,z in(('X','X',1.78),('Z','Y',1.38)): u=A('ShaderNodeMath'); u.operation='MULTIPLY_ADD'; u.inputs[1].default_value=1/z; u.inputs[2].default_value=.5; L.new(se.outputs[o],u.inputs[0]); L.new(u.outputs[0],cb.inputs[j])
    im=A('ShaderNodeTexImage'); im.image=bpy.data.images.load(OS_.path.abspath('s3/t/tvm.png')); L.new(cb.outputs[0],im.inputs[0]); wv=A('ShaderNodeTexWave'); wv.bands_direction='Z'; wv.inputs['Scale'].default_value=16; L.new(co.outputs['Object'],wv.inputs[0]); mr=A('ShaderNodeMapRange'); mr.inputs[3].default_value=.9; mr.inputs[4].default_value=1.9; L.new(wv.outputs[0],mr.inputs[0]); p=t.nodes['Principled BSDF']; L.new(im.outputs[0],p.inputs['Emission Color']); L.new(mr.outputs[0],p.inputs['Emission Strength']); box_(1.78,.16,1.38,(-.27,.03,1.52),m,.075,seg=10)
    sil=mat('sil',(.5,.5,.52,1),.25,1)
    for i in range(2): k=lathe([(0,0),(.15,0),(.145,.07),(.12,.09),(0,.09)],sil,(0,0,0),48); k.location=(1.04,.05,2.10-.42*i); k.rotation_euler=(math.radians(90),0,0)
    for i in range(6): box_(.40,.04,.025,(1.04,.05,1.25-.075*i),bz,.008)
    for x in(-1.0,1.0): 
        for y in(.4,1.6): o=lathe([(0,0),(.05,0),(.085,.36),(0,.36)],wood('#8a5228','#55300f'),(x,y,0),32)
    for s_ in(-1,1): o=lathe([(0,0),(.014,0),(.010,1.7),(.03,1.72),(0,1.76)],sil,(.45+s_*.05,1.5,2.5),20); o.rotation_euler=(math.radians(-6),math.radians(s_*27),0)
    put(tape(sl),-.42,.62,2.495+h/2,rx=-3,rz=15); g=bpy.data.objects.new('g',None); C.objects.link(g); n=math.ceil(v)
    for i in range(n): star(g,(-1.0,-.46,.10,.66,1.10)[i],(.60,.545,.61,.56,.9)[i],.22,(-14,9,-6,15,5)[i],i+1>v,i*5+1,-.045)
    sun((-.55,.75,-.55),2.0,1); area((-3,-5,5),(0,0,2),2.6,170); area((3.5,-4,1.5),(0,0,1.6),2,44,(1,.88,.76)); cam((.75,-9.8,2.7),(-.02,.3,2.26),62,roll=3)
