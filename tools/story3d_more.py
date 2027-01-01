"""More worlds with a ticket of their own."""
import numpy as np
def soft(*a,**k): o=area(*a,**k); o.visible_glossy=False; return o
def bloom(x,y,z,R_,col,dark,layers=4,n=7,tilt=.0,seed=1): # a flower of thin frilled petals
    q=random.Random(seed); m=bump(mat('pet'+col,hexc(col),.75,Subsurface_Weight=.25),60,.004,3)
    for l in range(layers):
        rr=R_*(1-l*.2); up=.10+l*.22
        for a in range(n):
            A=a*6.283/n+l*.45; Q=[]; g=lambda u,w_: (lambda rad,ang: (x+rad*math.cos(ang),y+rad*math.sin(ang)*.95-tilt*rad,z+rad*up*2.1*w_**1.3+.012*math.sin(u*25+a)*w_+.02*l))(rr*(.10+.90*w_)*(1+.05*math.sin(u*21)),A+(u-.5)*6.283/n*1.25*(.35+.65*w_))
            for k in range(10):
                for j in range(6): Q.append([g(k/10,j/6),g((k+1)/10,j/6),g((k+1)/10,(j+1)/6),g(k/10,(j+1)/6)])
            quads(Q,m)
def facets(R_,nu,nv,m,loc): # a mirror ball: every little mirror sits a bit crooked
    rn=random.Random(3); P=[]
    for j in range(nv):
        t0,t1=math.pi*(j+.06)/nv,math.pi*(j+.94)/nv; k=max(4,int(nu*math.sin((t0+t1)/2)))
        for i in range(k):
            a0,a1=2*math.pi*(i+.05)/k,2*math.pi*(i+.95)/k; w1,w2=rn.gauss(0,.012),rn.gauss(0,.012); q=[]
            for t,a,e in((t0,a0,w1),(t0,a1,-w1),(t1,a1,-w2),(t1,a0,w2)): r_=R_*(1+e); q.append((loc[0]+r_*math.sin(t)*math.cos(a),loc[1]+r_*math.sin(t)*math.sin(a),loc[2]+r_*math.cos(t)))
            P.append(q[::-1])
    quads(P,m,'mirrors'); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=48,v_segments=24,radius=R_*.965); o=obj('core',bm,[mat('core',(.02,.02,.022,1),.5)]); o.location=loc
def beam(a,b,r0,r1,col,e): # light you can see in the haze
    a,b=Vector(a),Vector(b); L_=(b-a).length; bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=False,segments=64,radius1=r0,radius2=r1,depth=L_); m=bpy.data.materials.new('bm'); m.use_nodes=True; t=m.node_tree; A=t.nodes.new; out=[n for n in t.nodes if n.type=='OUTPUT_MATERIAL'][0]; tr=A('ShaderNodeBsdfTransparent'); em=A('ShaderNodeEmission'); em.inputs[0].default_value=hexc(col); em.inputs[1].default_value=e; lw=A('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.35; iv=A('ShaderNodeMath'); iv.operation='SUBTRACT'; iv.inputs[0].default_value=1; t.links.new(lw.outputs['Facing'],iv.inputs[1]); pw=A('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=2.2; t.links.new(iv.outputs[0],pw.inputs[0]); mu=A('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=.17; t.links.new(pw.outputs[0],mu.inputs[0]); mx=A('ShaderNodeMixShader'); t.links.new(mu.outputs[0],mx.inputs[0]); t.links.new(tr.outputs[0],mx.inputs[1]); t.links.new(em.outputs[0],mx.inputs[2]); t.links.new(mx.outputs[0],out.inputs[0]); o=obj('beam',bm,[m]); o.location=(a+b)/2; o.rotation_euler=(b-a).to_track_quat('Z','Y').to_euler(); o.visible_shadow=False; return o
def g1(): # Club Kid: the dance floor, the lights of the poster, and a juice box
    world(.10,(.7,.5,.9)); rn=random.Random(6); bk=box_(17,.05,9.6,(0,8.2,3.7),pic('s3/t/club.png',17,9.6,.80),0); PAL=['#ffd21f','#ff6a3d','#e0358b','#7a3bd1','#1fa38a','#ff9a4a','#f45fc0','#2b2350','#1a1426','#1a1426']
    Mt=[]
    for c in PAL: m=shine(hexc(c),1.05 if c not in('#1a1426','#2b2350') else .25); m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.07; m.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=1; Mt.append(m)
    for i in range(-9,10):
        for j in range(-6,15): box_(.60,.60,.06,(i*.64+.1,j*.64,-.035),rn.choice(Mt),.012,seg=2)
    box_(14,14,.04,(0,2.5,-.06),mat('gr',(.006,.006,.008,1),.3),0)
    facets(.62,64,34,mat('mir',(.92,.92,.95,1),.05,1),(.95,1.5,2.52)); box_(.014,.014,4,(.95,1.5,5.1),mat('wr',(.02,.02,.02,1),.5),0)
    for a,b,c in(((-3.6,5,6.2),(-1.5,1.2,-.1),'#ffd21f'),((-1.6,6,6.6),(-2.6,2.4,-.1),'#e0358b'),((3.8,5.4,6.2),(1.9,1.6,-.1),'#7a3bd1'),((1.0,6.4,6.6),(2.9,3.2,-.1),'#1fd0b0'),((0,6.4,6.8),(.3,3.4,-.1),'#ff7a3d')): beam(a,b,.06,.62,c,3.2)
    sb=bump(mat('spk',(.018,.017,.022,1),.6),90,.004,3); cn=mat('cone',(.05,.05,.055,1),.35); rim=mat('rim',(.6,.6,.64,1),.2,1); grn=mat('dust',hexc('#e0358b'),.3,Coat_Weight=.6)
    def speaker(x,y,z,w_,h_,rz,big):
        g=bpy.data.objects.new('g',None); C.objects.link(g); g.location=(x,y,z); g.rotation_euler=(0,0,math.radians(rz)); box_(w_,.55,h_,(0,0,h_/2),sb,.025,g); 
        for cz,r_ in((h_*.34,w_*.36),(h_*.78,w_*.19)):
            for pts,m_ in(([(r_*1.06,0),(r_*1.08,.02),(r_,.03)],rim),([(r_,.02),(r_*.45,-.07),(r_*.40,-.05)],cn),([(r_*.42,-.05),(r_*.30,.0),(0,.02)],grn)): o=lathe(pts,m_,(0,0,0),64); o.parent=g; o.location=(0,-.277,cz); o.rotation_euler=(math.radians(90),0,0)
        return g
    speaker(1.22,.55,0,.92,1.35,-16,1); speaker(-1.62,1.3,0,.95,1.75,14,1); speaker(-1.58,1.3,1.75,.80,1.05,10,1)
    put(tape('club-kid',4,.6),0,0,h/2,rz=-19); jb=mat('jb',(1,1,1,1),.4); o=box_(.34,.24,.52,(1.10,.44,1.35+.262),printed('juice','s3/t/juice.png','X',.34,.52,rough=.35,wear=0),.012); o.rotation_euler=(0,0,math.radians(-14)); wire([(1.14,.48,1.84),(1.15,.48,2.00),(1.17,.47,2.08),(1.25,.43,2.14)],.014,mat('straw',hexc('#fff6ea'),.35))
    Q={c:[] for c in PAL[:7]}
    for i in range(150):
        x,y,z=rn.uniform(-2.2,2.2),rn.uniform(-1.5,2.2),rn.uniform(.05,3.3)
        if y<.15 and abs(x)<.95 and z<2.0: continue
        a=Vector((rn.gauss(0,1),rn.gauss(0,1),rn.gauss(0,1))).normalized(); b=a.cross(Vector((rn.gauss(0,1),rn.gauss(0,1),rn.gauss(0,1)))).normalized(); p=Vector((x,y,z)); u,v_=a*rn.uniform(.018,.04),b*rn.uniform(.010,.020); Q[rn.choice(PAL[:7])].append([tuple(p-u-v_),tuple(p+u-v_),tuple(p+u+v_),tuple(p-u+v_)])
    for c,q in Q.items(): quads(q,mat('cf'+c,hexc(c),.35))
    area((-2.6,-4.6,3.2),(0,0,1),2.2,150,(1,.95,.92)); area((3.2,-2.6,1.4),(0,0,.9),1.6,70,hexc('#ff5fb0')[:3]); area((-2.8,2.0,2.6),(0,0,1),1.4,120,hexc('#ffc23a')[:3]); cam((.35,-6.2,1.05),(0,0,1.0),50,roll=-4)
def cloth(P0,P1,z0,z1,pinch,m,n=180,k=60): # a curtain tied to the side
    V=[]
    for j in range(k+1):
        t=j/k; z=z1+(z0-z1)*t; pu=math.exp(-((t-.60)/.16)**2); row=[]
        for i in range(n+1):
            u=i/n; w_=1-pinch*pu-.10*pinch*t; x=P0[0]+(P1[0]-P0[0])*u*w_; row.append((x,P0[1]+.085*math.sin(u*math.pi*17+.5*math.sin(t*4))*(1-.25*pu)+.03*math.sin(u*9+t*3),z))
        V.append(row)
    a=np.array(V); return field(a[...,0],a[...,1],a[...,2],m)
def g2(): # Coward: a small theatre of sandbags behind the trenches
    skyb([(-.2,'#1d2a28'),(0,'#c9c3a6'),(.10,'#93a9a6'),(.35,'#56777d'),(1,'#24414a')],.62,1.2); rn=random.Random(8); nr=np.random.default_rng(2); x=np.linspace(-5,5,420); y=np.linspace(-5,9,520); X,Y=np.meshgrid(x,y); Z=.05*np.sin(X*1.7+Y)+.05*np.sin(Y*2.3-X*.8)+.022*np.sin(X*7+2*np.sin(Y*3))+.016*np.sin(Y*11+X*4)+.008*nr.standard_normal(X.shape)-.10; mu=bump(mat('mud',hexc('#4a3a28'),.55,Specular_IOR_Level=.5),9,.03,8); field(X,Y,Z,mu)
    wd=wood('#8a6b46','#4b3520',1.0,.8)
    for i in range(-9,10): o=box_(.30,2.3,.07,(i*.335+rn.uniform(-.01,.01),-.35,-.02+rn.uniform(-.008,.008)),wd,.012); o.rotation_euler=(rn.uniform(-.01,.01),0,rn.uniform(-.02,.02))
    B=[]
    for q,c in enumerate(('#a08e69','#8d7d5b','#b19d76')): m=mat('bag%d'%q,hexc(c),.95,Specular_IOR_Level=.1,Sheen_Weight=.3); bump(m,95,.006,2); B.append(m)
    me=[]
    for q in range(6):
        bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=40,v_segments=22,radius=1)
        for v in bm.verts:
            c=v.co; f=lambda s,p: math.copysign(abs(s)**p,s); c.x,c.y,c.z=.40*f(c.x,.55),.24*f(c.y,.62),.145*f(c.z,.62); nn=NO.noise(Vector((c.x*4+q*7,c.y*4,c.z*5))); c.x*=1+.07*nn; c.y*=1+.10*nn; c.z*=1+.22*nn*(.4+abs(c.x)); c.z-=.030*math.cos(c.x*4)
        o=obj('bag',bm,[B[q%3]]); me.append(o.data); C.objects.unlink(o)
    def bag(x,y,z,rz): o=bpy.data.objects.new('bag',rn.choice(me)); C.objects.link(o); o.location=(x,y,z); o.rotation_euler=(rn.uniform(-.06,.06),rn.uniform(-.07,.07),rz+rn.uniform(-.10,.10))
    for s_ in(-1,1):
        for r_ in range(13):
            for k in range(3): bag(s_*(1.34+k*.74+(.16 if r_%2 else 0)-max(0,r_-9)*.12),.95+rn.uniform(-.03,.03),.08+r_*.245,0)
        for r_ in range(4): bag(s_*(1.50+.08*(r_%2)),.30,.08+r_*.245,1.5)
    for r_ in range(3):
        for k in range(-3,4): bag(k*.72+(.3 if r_%2 else 0),.98,3.18+r_*.245,0)
    box_(4.6,.20,.16,(0,1.0,3.02),wd,.02); [box_(.15,.15,3.1,(s_*1.04,.98,1.5),wd,.02) for s_ in(-1,1)]; rd=mat('cur',hexc('#a51d1b'),.9,Sheen_Weight=.9,Sheen_Roughness=.4,Sheen_Tint=(1,.5,.45,1))
    cloth((-1.0,1.02),(-.18,1.02),.0,2.95,.52,rd); cloth((1.0,1.02),(.18,1.02),.0,2.95,.52,rd); cloth((-1.0,.92),(1.0,.92),2.52,2.98,.0,rd,n=260,k=16); box_(4,.1,4,(0,1.9,1.6),mat('dk',hexc('#16221f'),.9),0)
    st=mat('wi',(.05,.05,.05,1),.5,.8)
    for x0,x1,z in((-5,5,4.2),(-5,5,4.5)):
        P=[]; 
        for k in range(260): t=k/259; P.append((x0+(x1-x0)*t,1.1+.10*math.cos(k*.9),z-.1*math.sin(t*3.1)+.10*math.sin(k*.9)))
        wire(P,.009,st)
    gl_=mat('gl',(1,1,1,1),0,IOR=1.2,Transmission_Weight=1); br=mat('lm',hexc('#3f4a3a'),.45,.6); lx,ly=1.02,-.55; box_(.62,.46,.40,(lx,ly-.02,.22),wd,.014); lathe([(0,0),(.14,0),(.15,.03),(.13,.10),(.07,.12),(.07,.15)],br,(lx,ly,.42)); lathe([(.075,.15),(.11,.22),(.11,.34),(.07,.43)],gl_,(lx,ly,.42)); lathe([(.07,.43),(.10,.44),(.05,.52),(0,.53)],br,(lx,ly,.42)); lathe([(0,.16),(.022,.19),(.030,.24),(.014,.31),(0,.35)],shine((1,.55,.18,1),40),(lx,ly,.42),24); wire([(lx-.13,ly,.78),(lx-.12,ly,1.02),(lx,ly,1.10),(lx+.12,ly,1.02),(lx+.13,ly,.78)],.008,br); l=bpy.data.lights.new('p','POINT'); l.energy=46; l.color=(1,.62,.28); l.shadow_soft_size=.06; o=bpy.data.objects.new('p',l); C.objects.link(o); o.location=(lx-.02,ly-.04,.74)
    pr=mat('pop',hexc('#d8261c'),.7,Subsurface_Weight=.2); pg=mat('pg',hexc('#4d6a3a'),.7); pk=mat('pk',(.01,.01,.012,1),.6)
    for x_,y_,z_ in((-1.16,-.42,.98),(-1.32,-.30,1.20),(-1.02,-.60,.78),(1.28,-.34,1.12),(-1.40,-.52,.86)):
        wire([(x_+.05,y_,-.05),(x_+.02,y_+.02,z_*.5),(x_,y_,z_)],.008,pg); Q=[]
        for a in range(5):
            for k in range(7):
                for j in range(5): f=lambda u,w_:(x_+(.015+.105*w_)*math.cos(a*1.257+u*1.5-.75),y_+(.015+.105*w_)*math.sin(a*1.257+u*1.5-.75)*.8-.02*w_,z_+.045*w_**.6+.008*math.sin(u*14+a)); Q.append([f(k/7,j/5),f((k+1)/7,j/5),f((k+1)/7,(j+1)/5),f(k/7,(j+1)/5)])
        quads(Q,pr); dots([(x_,y_-.01,z_+.02,.022)],pk,2)
    for n_,(x0,x1,y_,z_) in enumerate(((-1.5,1.5,.62,2.62),)): # paper flags the soldiers cut out
        F={c:[] for c in('#e9dfc2','#a51d1b','#2f5a55')}; L_=[]
        for k in range(19): t=k/18; L_.append((x0+(x1-x0)*t,y_,z_-.42*math.sin(t*math.pi)))
        wire(L_,.007,wd)
        for k in range(16):
            t=(k+.9)/17.5; x=x0+(x1-x0)*t; z=z_-.42*math.sin(t*math.pi); c=('#e9dfc2','#a51d1b','#2f5a55')[k%3]; w_=.075; F[c].append([(x-w_,y_-.005,z),(x+w_,y_-.005,z),(x+.006,y_-.02-.02*(k%2),z-.21),(x-.006,y_-.02-.02*(k%2),z-.21)])
        for c,q in F.items(): quads(q,mat('fl'+c,hexc(c),.9))
    put(tape('coward',3.5,.6),0,0,h/2+.03,rz=-18); area((-2.7,-4.6,3.3),(0,0,1),2.4,150,(1,.95,.88)); area((0,-1.6,3.9),(0,.9,1.4),.9,55,(1,.72,.42)); area((3.2,-3.0,2.2),(0,0,1),1.8,40,(.7,.88,1)); cam((.3,-6.4,1.25),(0,0,1.1),50,roll=2)
def g3(): # La Bola Negra: the black ball goes down behind the lake like a sun, gold falls
    skyb([(-.25,'#2a0d14'),(-.02,'#f7b9a6'),(.05,'#f4a39c'),(.20,'#dd7d80'),(.42,'#94404f'),(.8,'#3f1524')],.95); rn=random.Random(5)
    bpy.ops.mesh.primitive_plane_add(size=1); o=bpy.context.object; m=o.modifiers.new('o','OCEAN'); m.geometry_mode='GENERATE'; m.repeat_x=4; m.repeat_y=6; m.spatial_size=9; m.resolution=m.viewport_resolution=13; m.wave_scale=.10; m.choppiness=.9; m.wind_velocity=3.5; m.time=2; m.random_seed=3; m.use_normals=False; o.location=(-18,-8.2,0); w_=mat('wat',hexc('#1a0a10'),.07,IOR=1.33,Coat_Weight=.3); o.data.materials.append(w_)
    bb=mat('bola',(.003,.003,.004,1),.10,Coat_Weight=1,Coat_Roughness=.04); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=192,v_segments=96,radius=2.55); o=obj('ball',bm,[bb]); o.location=(.05,8.4,1.55)
    G=[]; g_=[]
    for s_ in range(30):
        x0,y0,z0=rn.uniform(-2.9,2.9),rn.uniform(1.2,4.6),rn.uniform(4.4,6.6); ln=rn.uniform(1.2,3.6)
        for k in range(rn.randint(40,90)): t=rn.random()**.8; G.append((x0+rn.gauss(0,.010+.02*t),y0+rn.gauss(0,.02),z0-ln*t,.006+.010*rn.random()**3*(1.3-t)))
        G.append((x0,y0,z0-ln,.022))
    for s_ in range(150): a=rn.uniform(0,6.28); q=rn.uniform(.9,3.0); g_.append((q*math.cos(a),q*math.sin(a)*.8+.4,.02+rn.random()**2*.4,.004+.007*rn.random()**2))
    dots([p for p in G if p[2]>.03],shine((1,.62,.16,1),9),1); dots(g_,shine((1,.62,.2,1),7),1)
    wb=mat('wb',(.86,.80,.74,1),.14,Coat_Weight=.7)
    for x,y,r_ in((-1.34,-.20,.16),(1.40,.05,.16),(1.72,.70,.15),(-1.75,.55,.15)): bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=64,v_segments=32,radius=r_); o=obj('wball',bm,[wb]); o.location=(x,y,r_*.5)
    put(tape('la-bola-negra',5,.6),0,0,h/2-.10,rx=-5,ry=6,rz=-18); soft((-2.6,-4.5,2.8),(0,0,.9),2.4,190,(1,.94,.90)); soft((3.2,-2.4,1.6),(0,0,.8),1.6,70,(1,.70,.66)); soft((-2.6,2.4,3.0),(0,0,1),1.6,120,(1,.66,.55)); cam((.3,-6.0,.85),(0,0,.95),50,roll=-3)
def p1(): world_of(g1,45,0,lambda: ticket3d('club-kid',3,.5,.69,.86,4,12,.03,-4,sink=.0,glow=.34,v=4,pic='-own'))
def p2(): world_of(g2,45,0,lambda: ticket3d('coward',3,.5,.69,.86,-4,14,.03,4,sink=.0,glow=.28,v=3.5,pic='-own'))
def p3(): world_of(g3,45,0,lambda: ticket3d('la-bola-negra',3,.5,.69,.86,4,10,.03,-4,sink=.010,glow=.34,v=5,pic='-own'))
def _p(f):
    def g():
        global SIDE,STORY
        SIDE=-1; STORY=True; f()
    return g
p1,p2,p3=_p(p1),_p(p2),_p(p3)
