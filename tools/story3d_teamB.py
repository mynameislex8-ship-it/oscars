# team B: scenes i1, i2, i3; helpers of story3d_new.py are all there
def tape_at(x,y,z,rx,ry,rz,side): # where a point of the tape really ends up (the world turns and moves it afterwards)
    return Matrix.Translation((x-side*.27,y,z))@Matrix.Rotation(math.radians(rz*1.55),4,'Z')@Matrix.Rotation(math.radians(ry),4,'Y')@Matrix.Rotation(math.radians(rx),4,'X')
def rocks_(m,seeds,cube=.75,nm='rk_'): # broken stones, each from a cube that was hit
    O=[]
    for s_ in seeds:
        rn=random.Random(s_); bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.subdivide_edges(bm,edges=bm.edges[:],cuts=6,use_grid_fill=True); pl=[(Vector((rn.gauss(0,1),rn.gauss(0,1),rn.gauss(0,1))).normalized(),rn.uniform(.36,.62)) for _ in range(7)]; o3=Vector((s_*3.1,s_*1.7,0)); sc=(1,rn.uniform(.5,.95),rn.uniform(.35,.8))
        for v in bm.verts:
            c=v.co.lerp(v.co.normalized()*.62,1-cube)
            for n_,d_ in pl:
                e=c.dot(n_)-d_
                if e>0: c-=n_*e
            c+=c.normalized()*(.05*NO.noise(c*2.3+o3)+.025*NO.noise(c*7+o3)+.012*NO.noise(c*17+o3)); v.co=Vector((c.x*sc[0],c.y*sc[1],c.z*sc[2]))
        O.append(obj(nm,bm,[m]))
    return O
def strew(O,P,rn): # (x,y,z,size)
    for x,y,z,k in P: o=rn.choice(O).copy(); C.objects.link(o); o.location=(x,y,z); o.scale=(k,k,k); o.rotation_euler=(rn.uniform(0,6.3),rn.uniform(0,6.3),rn.uniform(0,6.3))
    for o in O: o.hide_render=True
def grainy(n,c,c2,sc,ro=.9,**k): # stone or earth in two tones, rough at three sizes
    m=mat(n,hexc(c),ro,**k); t=m.node_tree; A=t.nodes.new; bump(m,sc,.06/ (sc/6),10); co=A('ShaderNodeTexCoord'); nz=A('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=sc*.55; nz.inputs['Detail'].default_value=9; nz.inputs['Roughness'].default_value=.65; rp=A('ShaderNodeValToRGB'); E_=rp.color_ramp.elements; E_[0].position=.36; E_[0].color=hexc(c2); E_[1].position=.62; E_[1].color=hexc(c); t.links.new(co.outputs['Object'],nz.inputs['Vector']); t.links.new(nz.outputs[0],rp.inputs[0]); t.links.new(rp.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color']); return m
def aged(name,tones,sc=4,ro=(.55,.92),worn=.7,edge='#e6e2d8',dust=.6,dustc='#b9b4a8',bev=.010,grain=None,cracks=0,pits=.4,chips=0,metal=0,deep=.02,ao=.10,spec=.35):
    "a surface with a life behind it: tones, stains, grain, cracks, dirt in the corners, rubbed edges, dust on what looks up"
    m=mat(name,hexc(tones[2]),ro[1],metal,Specular_IOR_Level=spec); t,A,L,q,co,noise,ramp,mixc,math_,bmp=nodes_(m); oi=A('ShaderNodeObjectInfo'); cb=A('ShaderNodeCombineXYZ'); rnd=math_('MULTIPLY',oi.outputs['Random'],23.0); [L(rnd,cb.inputs[k]) for k in(0,1,2)]; va=A('ShaderNodeVectorMath'); va.operation='ADD'; L(co.outputs['Object'],va.inputs[0]); L(cb.outputs[0],va.inputs[1]); V=va.outputs[0]
    def mp(x,y,z,v=V): k=A('ShaderNodeMapping'); k.inputs['Scale'].default_value=(x,y,z); L(v,k.inputs[0]); return k.outputs[0]
    n1=noise(sc,11,.64,.5,V); col=ramp(n1,*[(p_,hexc(c)) for p_,c in zip((.26,.40,.52,.64,.80),tones)]); hs=[]
    col=mixc(.55,col,ramp(noise(sc*.33,5,.55,.8,V),(.34,g_(.42)),(.62,g_(1))),'MULTIPLY'); fine=noise(sc*16,5,.6,0,V); col=mixc(.42,col,ramp(fine,(.34,g_(.45)),(.66,g_(1))),'MULTIPLY'); col=mixc(.30,col,ramp(oi.outputs['Random'],(0,g_(.55)),(1,g_(1))),'MULTIPLY')
    if grain: # fibres or streaks along one direction
        k=dict(x=(.9,26,26),y=(26,.9,26),z=(26,26,.9))[grain[0]]; f=noise(grain[1],9,.62,.35,mp(*k)); g1=ramp(f,(.34,g_(.16)),(.47,g_(.62)),(.62,g_(1))); col=mixc(grain[2],col,g1,'MULTIPLY'); hs.append((g1,grain[3]))
        f2=ramp(noise(grain[1]*.5,3,.5,.2,mp(*[v*.45 if v>1 else v*.6 for v in k])),(.300,g_(0)),(.325,g_(1))); col=mixc(grain[2],col,f2,'MULTIPLY'); hs.append((f2,grain[3]*1.6))
    if cracks: w=A('ShaderNodeTexNoise'); w.inputs['Scale'].default_value=sc*.9; w.inputs['Detail'].default_value=7; L(V,w.inputs['Vector']); vm=A('ShaderNodeMix'); vm.data_type='VECTOR'; vm.inputs[0].default_value=.22; L(V,vm.inputs[4]); L(w.outputs[1],vm.inputs[5]); v=A('ShaderNodeTexVoronoi'); v.feature='DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value=cracks; L(vm.outputs[1],v.inputs['Vector']); k=ramp(v.outputs[0],(0,g_(.04)),(.012,g_(.55)),(.030,g_(1))); gate=ramp(noise(sc*.5,3,.5,0,V),(.44,g_(1)),(.56,g_(0))); k=mixc(gate,k,g_(1)); col=mixc(.92,col,k,'MULTIPLY'); hs.append((k,deep*.8))
    v=A('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=sc*9; L(V,v.inputs['Vector']); pt=ramp(math_('ADD',v.outputs[0],math_('MULTIPLY',noise(sc*1.3,4,.5,0,V),.8)),(.44,g_(0)),(.60,g_(1))); col=mixc(pits,col,pt,'MULTIPLY'); hs.append((pt,deep*.30))
    ge=A('ShaderNodeNewGeometry')
    if bev: bv=A('ShaderNodeBevel'); bv.samples=4; bv.inputs[0].default_value=bev; dp=A('ShaderNodeVectorMath'); dp.operation='DOT_PRODUCT'; L(bv.outputs[0],dp.inputs[0]); L(ge.outputs['Normal'],dp.inputs[1]); ed=ramp(dp.outputs['Value'],(.86,g_(1)),(.985,g_(0))); base_n=bv.outputs[0]
    else: ed=ramp(ge.outputs['Pointiness'],(.505,g_(0)),(.56,g_(1))); base_n=None
    wm=math_('MULTIPLY',ed,ramp(noise(sc*5,7,.6,0,V),(.40,g_(0)),(.54,g_(1)))); col=mixc(math_('MULTIPLY',wm,worn),col,hexc(edge))
    if chips: c=ramp(noise(sc*2.2,8,.7,.4,V),(.655,g_(0)),(.675,g_(1))); col=mixc(math_('MULTIPLY',c,chips),col,hexc(edge)); hs.append((c,-deep*.5))
    a_=A('ShaderNodeAmbientOcclusion'); a_.inputs['Distance'].default_value=ao; a_.samples=6; col=mixc(1,col,ramp(a_.outputs['AO'],(.25,g_(.05)),(.62,g_(.40)),(.97,g_(1))),'MULTIPLY')
    sx=A('ShaderNodeSeparateXYZ'); L(ge.outputs['Normal'],sx.inputs[0]); du=math_('MULTIPLY',ramp(sx.outputs[2],(.45,g_(0)),(.85,g_(1))),ramp(math_('ADD',math_('MULTIPLY',noise(sc*1.1,8,.62,.3,co.outputs['Object']),.75),math_('MULTIPLY',fine,.30)),(.40,g_(0)),(.60,g_(1)))); du=math_('MULTIPLY',du,dust); col=mixc(du,col,hexc(dustc)); L(col,q.inputs['Base Color'])
    gl=math_('ADD',math_('MULTIPLY',noise(sc*2.1,7,.6,0,V),.9),math_('MULTIPLY',du,.6)); L(ramp(gl,(.28,g_(ro[0])),(.72,g_(ro[1]))),q.inputs['Roughness'])
    if metal: L(ramp(du,(0,g_(metal)),(.6,g_(0))),q.inputs['Metallic'])
    n=bmp(n1,deep,base_n)
    for h_,d_ in hs: n=bmp(h_,d_,n)
    n=bmp(fine,deep*.16,n); L(bmp(noise(sc*44,4,.6,0,V),deep*.05,n),q.inputs['Normal']); return m
def grey_(e): # the black tape in a black and white world
    for o in e.children_recursive:
        for m in (o.data.materials if o.type=='MESH' or o.type=='FONT' else []):
            if not m or not m.use_nodes or m.get('gy'): continue
            m['gy']=1; t=m.node_tree
            for n in [n for n in t.nodes if n.type=='TEX_IMAGE' and n.image and n.image.colorspace_settings.name!='Non-Color']:
                L=[(k.to_node,k.to_socket) for k in n.outputs[0].links]; hs=t.nodes.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value=0; t.links.new(n.outputs[0],hs.inputs['Color'])
                for _,so in L: t.links.new(hs.outputs[0],so)
            for n in t.nodes:
                if n.type=='BSDF_PRINCIPLED' and not n.inputs['Base Color'].is_linked: c=n.inputs['Base Color'].default_value; v=.2126*c[0]+.7152*c[1]+.0722*c[2]; n.inputs['Base Color'].default_value=(v,v,v,1)
def last(nm): return [q for q in bpy.data.objects if q.name.startswith(nm)][-1]

def i1(): # Fatherland: the bombed church on the way home, and the organ that still plays
    skyb([(-.3,'#1c1c1c'),(-.02,'#8f8f8e'),(.10,'#e9e9e7'),(.35,'#cfcfcd'),(1,'#8b8b8a')],.42,1.0); rn=random.Random(21); nr=np.random.default_rng(9)
    st=aged('B1st',('#3b3a38','#6a6864','#8c8a84','#a9a69e','#cbc8bf'),3.2,bev=0,cracks=2.6,pits=.55,deep=.05,dust=.55,ao=.16); wl=aged('B1wall',('#2a2927','#4b4945','#66635d','#817d75','#a5a097'),1.6,(.8,.96),bev=0,cracks=1.3,pits=.5,deep=.08,dust=.3,ao=.35); fl=aged('B1fl',('#1b1a19','#2f2d2b','#45423e','#5f5b55','#8a857b'),3.0,(.75,.97),bev=0,cracks=0,pits=.6,deep=.035,dust=.75,ao=.14)
    t=wl.node_tree; A=t.nodes.new; co=A('ShaderNodeTexCoord'); bt_=A('ShaderNodeTexBrick'); bt_.inputs['Scale'].default_value=1; bt_.inputs['Brick Width'].default_value=.27; bt_.inputs['Row Height'].default_value=.12; bt_.inputs['Mortar Size'].default_value=.010; bt_.inputs['Mortar Smooth'].default_value=.4; bt_.inputs['Color1'].default_value=(1,1,1,1); bt_.inputs['Color2'].default_value=(.50,.50,.50,1); bt_.inputs['Mortar'].default_value=(.20,.20,.20,1); mu_=A('ShaderNodeMix'); mu_.data_type='RGBA'; mu_.blend_type='MULTIPLY'; nz=A('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=.9; nz.inputs['Detail'].default_value=8; rp=A('ShaderNodeValToRGB'); rp.color_ramp.elements[0].position=.44; rp.color_ramp.elements[1].position=.50; pb=t.nodes['Principled BSDF']; sk=pb.inputs['Base Color'].links[0].from_socket; t.links.new(co.outputs['Object'],bt_.inputs['Vector']); t.links.new(co.outputs['Object'],nz.inputs['Vector']); t.links.new(nz.outputs[0],rp.inputs[0]); t.links.new(rp.outputs[0],mu_.inputs[0]); t.links.new(sk,mu_.inputs[6]); t.links.new(bt_.outputs[0],mu_.inputs[7]); t.links.new(mu_.outputs[2],pb.inputs['Base Color']) # courses of brick where the plaster has gone
    nx,ny=420,620; x=np.linspace(-4.5,4.5,nx); y=np.linspace(-5.7,9,ny); X,Y=np.meshgrid(x,y); N=lambda f,s_: smooth_noise(nx,ny,f,s_); hp=.62*np.exp(-((X+1.5)/.75)**2-((Y-1.2)/1.3)**2)+.55*np.exp(-((X-1.55)/.7)**2-((Y-.9)/1.2)**2)+.30*np.exp(-((X-.1)/1.1)**2-((Y-.35)/.45)**2)+1.0*np.clip((Y-3.2)/3.5,0,1); fr_=.22+.78*np.clip((Y+.9)/1.2,0,1); Zg=hp+fr_*(.10*N(9,1)+.06*N(26,2)+.045*N(70,3)+.030*N(150,4)+.016*N(260,5))-.05*fr_-.045*(1-fr_); gz=lambda a,b: max(.028 if b<-1.0 else -9,float(Zg[min(ny-1,max(0,int(round((b+5.7)/14.7*(ny-1))))),min(nx-1,max(0,int(round((a+4.5)/9*(nx-1)))))])); field(X,Y,Zg,fl)
    tl1=aged('B1t1',('#403e3a','#625f59','#7c7870','#948f85','#b3ada1'),2.6,(.42,.85),worn=.6,cracks=1.5,chips=.5,deep=.014,dust=.55,bev=.012); tl2=aged('B1t2',('#0b0b0b','#151514','#1f1e1d','#2c2b29','#45433f'),2.6,(.36,.80),worn=.75,edge='#8d8a83',cracks=1.5,chips=.5,deep=.014,dust=.42,bev=.012) # what is left of the chequered floor
    box_(7.2,4.9,.02,(0,-3.40,.008),fl,0) # dust up to the edge of the slabs: a joint is a hairline, not a ditch
    for j in range(13):
        for i in range(-7,8):
            a,b=i*.46+.02,-5.5+j*.46
            if rn.random()<.07 or (b>-1.0 and rn.random()<.45): continue
            o=box_(.4578,.4578,.06,(a,b,-.004+rn.gauss(0,.006)*.35),(tl1,tl2)[(i+j)%2],.006); o.rotation_euler=[v*.22 for v in((rn.gauss(0,.012),rn.gauss(0,.012),rn.gauss(0,.012)) if rn.random()<.8 else (rn.gauss(0,.05),rn.gauss(0,.05),rn.gauss(0,.05)))]
    O=rocks_(st,range(1,10)); P=[]
    for _ in range(620):
        a,b=rn.uniform(-3.2,3.2),-5.2+11.5*rn.random()**.9; k=.035+.30*rn.random()**4.2; 
        if abs(a)<.72 and -.9<b<.25: k=min(k,.07)
        if b<-2.6: k=min(k,.055+.10*rn.random()**3)
        if abs(a)<1.0 and -3.4<b<-.6 and k>.09: continue
        if abs(a-.03)<.75 and -4.35<b<-3.75 and k>.02: continue
        P.append((a,b,gz(a,b)+k*.10,k))
    P+=[(-.98,.15,.20,.50),(-1.30,-.35,.12,.34),(1.02,.05,.18,.44),(1.26,-.5,.08,.30),(-.55,-.40,.03,.20),(.62,-.36,.03,.24),(.10,-.48,.02,.16),(-1.5,1.4,.7,.62),(1.65,1.5,.7,.66),(-.80,-3.75,-.01,.13),(.90,-3.5,-.01,.15),(-.45,-4.42,-.02,.05)]
    P=P[:-12]+[(a,b,gz(a,b)+k*.14,k) for a,b,_,k in P[-12:]]; brk=aged('B1bk',('#35322f','#534e49','#6b655e','#827b72','#a59d91'),7,(.8,.97),worn=.8,cracks=5,chips=.75,deep=.016,dust=.55,bev=.010,ao=.06); BO=[]
    for q in(1,2,3):
        bm=boxm(.215,.10,.065,.004,2)
        for v in bm.verts: v.co+=v.co.normalized()*.010*NO.noise(v.co*19+Vector((q*7,0,0)))
        BO.append(obj('brk_',bm,[brk]))
    for _ in range(330):
        a,b=rn.uniform(-2.2,2.2),-5+6.3*rn.random(); k=rn.uniform(.45,.8) if b<-2.4 else rn.uniform(.8,1.15)
        if (abs(a)<.75 and -.9<b<.2) or (abs(a)<.9 and -3.3<b<-2.2) or (abs(a-.03)<.78 and -4.4<b<-3.7): continue
        o=rn.choice(BO).copy(); C.objects.link(o); o.location=(a,b,gz(a,b)+.022*k); o.scale=(k,k,k); o.rotation_euler=(rn.gauss(0,.28),rn.gauss(0,.28),rn.uniform(0,6.3))
    for o in BO: o.hide_render=True
    strew(O,P,rn); P2=[(a,b,gz(a,b)+.0,rn.uniform(.010,.035)) for a,b in [(rn.uniform(-2.2,2.2),-5+6.5*rn.random()) for _ in range(1900)]]; strew([o.copy() for o in O if not C.objects.link(o) ] if 0 else rocks_(st,(11,12)),P2,rn)
    ch=aged('B1ch',('#050505','#0c0c0b','#151413','#262421','#4a4640'),6,(.45,.9),worn=.5,edge='#6f6a61',grain=('z',1.0,.7,.02),cracks=9,deep=.03,dust=.45,bev=.014)
    for a,b,L_,r_,w_ in(((-2.0,1.9,.25),(.55,-.62,.52),2.3,0,.13),((1.0,2.3,.5),(.75,-.35,.60),2.1,0,.12),((.5,1.5,.45),(-.95,-.1,.34),1.9,0,.11)): d=Vector(b).normalized(); o=box_(w_,w_*1.15,L_,Vector(a)+d*L_/2,ch,.012); o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
    # the wall with its window, broken off above
    cu=bpy.data.curves.new('B1w','CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; cu.extrude=.30; cu.bevel_depth=.012
    jag=[]; a=6.0
    while a>-6.0: jag.append((a,5.1+1.0*math.cos(a*.55+.5)+rn.uniform(-.28,.28)-(1.9 if 1.5<a<4 else 0))); a-=rn.uniform(.10,.34)
    def arch(c,wd,z0,zs,zt): L_=[(c-wd,z0),(c-wd,zs)]; n=16; R_=[(c-wd+(wd)*math.sin(i/n*math.pi/2)**1.0*1.0,zs+(zt-zs)*math.sin(i/n*math.pi/2)**.8) for i in range(1,n+1)]; return L_+[(c-wd+wd*(1-math.cos(i/n*math.pi/2)),zs+(zt-zs)*math.sin(i/n*math.pi/2)) for i in range(1,n+1)]+[(c+wd-wd*(1-math.cos(i/n*math.pi/2)),zs+(zt-zs)*math.sin(i/n*math.pi/2)) for i in range(n-1,-1,-1)]+[(c+wd,z0)]
    for Q in [[(-6,-1),(6,-1)]+jag]+[arch(c,w_,1.2,zs,zt) for c,w_,zs,zt in((-.15,1.05,3.3,5.1),(-3.1,.62,2.9,4.1),(2.9,.60,2.6,3.3))]:
        s_=cu.splines.new('POLY'); s_.points.add(len(Q)-1); s_.use_cyclic_u=True
        for p_,q in zip(s_.points,Q): p_.co=(q[0],q[1],0,1)
    o=bpy.data.objects.new('B1w',cu); cu.materials.append(wl); C.objects.link(o); o.location=(0,9.3,0); o.rotation_euler=(math.radians(90),0,0)
    for a,zt in((-.62,4.55),(.32,3.9)): box_(.10,.16,zt-1.2,(a,9.3,(zt+1.2)/2),wl,.02)
    for a,w_,hh in((-4.9,.9,7),(4.7,.9,5.2)): box_(w_,1.2,hh,(a,6.6,hh/2),wl,.03)
    # the organ: towers of pipes, some fallen
    tin=aged('B1tin',('#5c5c5b','#8f8f8d','#bdbcb9','#d8d7d3','#efeeea'),1.5,(.10,.40),worn=.5,bev=0,grain=('z',.7,.30,.0016),pits=.10,chips=.10,deep=.004,dust=.45,metal=1.0,ao=.07,spec=.5)
    wv_={k:aged('B1w'+k,('#0d0c0b','#1c1a18','#2d2a26','#454038','#6a6358'),3.2,(.34,.82),worn=.75,edge='#a39b8c',grain=(k,1.0,.75,.012),cracks=0,pits=.35,deep=.010,dust=.55,bev=.012,ao=.12) for k in 'xyz'}; wd=wv_['z']; dk=mat('B1dk',(.008,.008,.008,1),.9)
    def pipe(a,b,z0,L_,r_,ry=0,rx=0):
        g=bpy.data.objects.new('pipe',None); C.objects.link(g); g.location=(a,b,z0); g.rotation_euler=(rx,ry,0)
        for Q,m in(([(0,0),(r_*.16,0),(r_*.92,r_*3.6),(r_,r_*3.9),(r_*1.03,r_*4.0),(r_,r_*4.1)],tin),([(r_,r_*4.1),(r_,L_),(r_*1.05,L_),(r_*1.05,L_+.02),(r_*.93,L_+.02),(r_*.93,L_-.30),(0,L_-.30)],tin)): q=lathe(Q,m,(0,0,0),28); q.parent=g
        q=box_(r_*1.05,r_*.25,r_*.50,(0,-r_*.98,r_*4.45),dk,r_*.05,g); q=lathe([(0,0),(r_*.60,0),(r_*.60,.006),(0,.01)],tin,(0,-r_*1.0,r_*5.0),24); q.parent=g; q.rotation_euler=(math.radians(80),0,0); q.scale=(1,1.5,1); return g
    tr_=mat('B1tr',hexc('#4c4a47'),.95); bump(tr_,9,.03,8)
    for a in(-.80,-.15,.50): wire([(a,9.2,1.2),(a,9.2,3.6)],.055,tr_)
    for c,w_ in((-.475,.33),(.175,.33)): wire([(c-w_,9.2,3.5),(c-w_*.8,9.2,3.9),(c,9.2,4.25),(c+w_*.8,9.2,3.9),(c+w_,9.2,3.5)],.05,tr_)
    wire([(-.15+.30*math.cos(t_),9.2,4.52+.30*math.sin(t_)) for t_ in [k*.45 for k in range(14)]],.05,tr_,True); [wire([(-.15,9.2,4.52),(-.15+.28*math.cos(t_),9.2,4.52+.28*math.sin(t_))],.03,tr_) for t_ in [k*math.pi/3 for k in range(6)]]
    yo=4.3; K=[]
    for c,n,r_,zt,cv in((-1.62,5,.110,3.42,1),(-.80,7,.066,3.02,-1),(-.02,5,.130,3.62,1),(.78,7,.066,3.06,-1),(1.60,5,.110,3.30,1)): # tower, field, tower, field, tower
        for i in range(n):
            u=(i-(n-1)/2)/((n-1)/2); a=c+u*r_*2.06*(n-1)/2; b=yo-(.28*(1-u*u) if cv>0 else 0); top=zt-(.50*u*u if cv>0 else .26*(1-abs(u))-.04*i*(1 if c<0 else -1)); K.append((a,b,1.98 if cv>0 else 2.10,top,r_))
    for k,(a,b,z0,top,r_) in enumerate(K):
        if k in(8,20): continue
        pipe(a,b,z0,top-z0,r_,math.radians({5:3,15:-4,21:5,26:7}.get(k,rn.uniform(-.5,.5))))
    for c,w_ in((-1.62,1.30),(-.02,1.5),(1.60,1.30)): box_(w_,.8,.16,(c,yo+.08,1.91),wd,.03); box_(w_*.94,.7,.08,(c,yo+.06,2.02),wd,.02)
    box_(4.7,.6,2.0,(0,yo+.40,.95),wd,.02); box_(4.7,.12,.14,(0,yo+.05,2.06),wd,.02); [box_(.52,.03,.70,(a_,yo+.085,1.38),wd,.02) or box_(.38,.03,.56,(a_,yo+.065,1.38),wd,.03) for a_ in np.arange(-2.1,2.2,.60)]
    for c in(-3.02,-1.50,-.95+.38-.55+.02,.92-.30+.42,1.50-.02,2.96): pass
    for c,z1 in((-2.36,3.5),(-1.17,3.15),(-.44,3.45),(.42,3.50),(1.16,2.95),(2.34,3.2)): box_(.085,.20,z1-1.9,(c,yo-.03,(z1+1.9)/2),wd,.02); lathe([(.05,0),(.07,.03),(.03,.07),(.05,.11),(.045,.14),(.012,.27),(0,.28)],wd,(c,yo-.03,z1),16)
    pipe(-1.75,1.0,.55,1.9,.10,math.radians(74),math.radians(-38))
    A_,B_=Vector((1.62,.62,0)),Vector((1.02,2.25,0)) # the second one: both ends down on the heap
    A_.z,B_.z=gz(A_.x,A_.y)+.075,gz(B_.x,B_.y)+.075; hi=max(gz(*(A_.lerp(B_,u)).xy)-(A_.lerp(B_,u).z-.085) for u in np.linspace(0,1,15)); print('fallen pipe ends',A_.z,B_.z,'heap above its line',round(hi,3)); pg=pipe(0,0,0,1.8,.085); pg.location=A_+Vector((0,0,max(0,hi)*.95)); pg.rotation_euler=(B_-A_).to_track_quat('Z','Y').to_euler()
    print('first pipe',.55,gz(-1.75,1.0))
    iv=aged('B1iv',('#8f8b80','#b7b2a5','#cec9bc','#dcd8cc','#ece8dd'),5,(.20,.55),worn=.25,edge='#f4f1e8',grain=('y',.9,.16,.0012),cracks=7,pits=.10,chips=.0,deep=.0022,dust=.30,bev=.006,ao=.035,spec=.5); eb=aged('B1eb',('#040404','#070707','#0b0b0b','#121211','#22211f'),6,(.18,.5),worn=.6,edge='#57534c',grain=('y',1.0,.4,.0015),pits=.1,deep=.002,dust=.35,bev=.006,ao=.03,spec=.5); kg=bpy.data.objects.new('B1kb',None); C.objects.link(kg); kg.location=(.06,-4.02,.105); kg.rotation_euler=(.30,-.05,.16); box_(1.30,.30,.035,(0,.04,-.030),wd,.006,kg); box_(1.30,.05,.085,(0,.205,.012),wd,.006,kg); [box_(.045,.34,.10,(s_*.66,.04,.0),wd,.008,kg) for s_ in(-1,1)]
    nk=27; kw=1.24/nk
    for i in range(nk):
        x_=-.62+kw*(i+.5); 
        if i in(6,19,20): continue
        o=box_(kw*.93,.205,.022,(x_,.02+(.02 if i==11 else 0),.004),iv,.003,kg); o.rotation_euler=(-.11 if i in(4,14,23) else rn.gauss(0,.008),rn.gauss(0,.01),.09 if i==11 else rn.gauss(0,.004))
        if i%7 not in(2,6) and i not in(18,5,25): box_(kw*.52,.125,.030,(x_+kw/2,.060,.026),eb,.004,kg)
    for _ in range(26): a_,b_=rn.uniform(-.6,.6),rn.uniform(-.12,.12); o=rn.choice(O).copy(); C.objects.link(o); o.hide_render=False; o.parent=kg; o.location=(a_,b_,.022); k_=rn.uniform(.008,.022); o.scale=(k_,k_,k_); o.rotation_euler=(rn.uniform(0,6),0,0)
    for o in list(S.objects): # the grain runs along the board
        if o.type=='MESH' and len(o.data.materials)==1 and o.data.materials[0]==wd: bb=o.dimensions; k_='xyz'[max(range(3),key=lambda a:bb[a])]; o.data.materials[0]=wv_[k_]
    for m in bpy.data.materials: # the film is black and white: so is every stone
        if not m.name.startswith('B1') or not m.use_nodes: continue
        for n in m.node_tree.nodes:
            C_=[e.color for e in n.color_ramp.elements] if n.type=='VALTORGB' else [k.default_value for k in n.inputs if k.type=='RGBA'] if n.type in('MIX','BSDF_PRINCIPLED') else []
            for c in C_: v=.2126*c[0]+.7152*c[1]+.0722*c[2]; c[0]=v; c[1]=v; c[2]=v
    # light through the window, dust in it
    notfor(spot((2.2,17,11.5),(-.2,1.2,.6),60000,(1,1,1),19,.35,.35),None) if 0 else spot((3.4,15,11.0),(-.1,.4,.7),34000,(1,1,1),17,.35,.25); notfor(spot((2.6,.6,5.6),(-.1,-2.2,0),620,(1,1,1),30,.55,.06),None) if 0 else 0
    for a,z,rt,w_,k,e,yy in((1.55,4.9,27,1.5,5.8,.46,3.4),(.35,5.0,24,.9,5.8,.28,3.2),(2.5,4.4,31,1.1,5.0,.36,1.9),(1.9,4.2,29,.7,5.0,.16,-.9)):
        lightsheet('s3/t/teamB-beam.png',w_,k,(0,0,0),e); o=last('s3/t/teamB-beam'); q=math.radians(rt); o.rotation_euler=(0,q,0); o.location=(a-k/2*math.sin(q),yy,z-k/2*math.cos(q)); o.visible_glossy=False
    haze(9,11,7,(0,5.0,3.0),.010,(1,1,1),.5,.5); dots([(rn.uniform(-2.2,2.2),rn.uniform(.5,4.0),rn.uniform(.6,3.6),rn.uniform(.0018,.0050)) for _ in range(420)],shine((1,1,1,1),.5),1)
    e_=put(tape('fatherland',4,.6),0,0,h/2-.13,rx=-11,ry=-8,rz=19)
    grey_(e_); notfor(soft((-3.8,-1.2,4.4),(0,4.3,2.6),1.1,210,(1,1,1)),e_); notfor(spot((3.6,6.8,4.6),(-.4,4.0,2.4),2200,(1,1,1),60,.7,.2),e_); spot((2.9,2.6,3.6),(.1,0,1.2),900,(1,1,1),40,.7,.15); spot((-2.8,2.4,2.8),(-.2,0,1.2),420,(1,1,1),40,.7,.15)
    onlyfor(soft((-2.3,-4.5,2.8),(0,0,1.0),1.5,128,(1,1,1)),e_); soft((-2.3,-4.5,2.8),(0,0,1.0),1.5,24,(1,1,1)); onlyfor(soft((2.8,-3.2,1.5),(.2,0,1),1.5,34,(1,1,1)),e_); onlyfor(soft((-.6,-4.9,2.0),(0,0,1.0),1.6,48,(1,1,1)),e_)
    notfor(spot((3.6,-.9,3.3),(-.1,-3.5,.0),880,(1,1,1),52,.7,.10),e_); notfor(spot((-3.4,1.4,2.6),(.2,-.6,.2),420,(1,1,1),60,.8,.15),e_); view(.66,1.04,13,-3)

def plumage(): # black that is not black: blue and violet where the light grazes, barbs, dusty tips, dark between the feathers
    m=mat('B2crow',(.006,.007,.011,1),.5,Specular_IOR_Level=.55); t,A,L,q,co,noise,ramp,mixc,math_,bmp=nodes_(m); k=A('ShaderNodeMapping'); k.inputs['Scale'].default_value=(60,9,60); L(co.outputs['Object'],k.inputs[0]); barb=noise(2.2,4,.6,.2,k.outputs[0]); big=noise(5,6,.6,.4)
    col=ramp(big,(.30,hexc('#07080b')),(.48,hexc('#10131c')),(.62,hexc('#1b1e2b')),(.80,hexc('#2c2b33'))); col=mixc(.6,col,ramp(barb,(.38,g_(.35)),(.62,g_(1))),'MULTIPLY')
    fr=A('ShaderNodeLayerWeight'); fr.inputs[0].default_value=.42; sh=ramp(big,(.35,hexc('#16324f')),(.52,hexc('#242447')),(.68,hexc('#17404f'))); col=mixc(math_('MULTIPLY',ramp(fr.outputs[1],(.30,g_(0)),(.95,g_(1))),.38),col,sh)
    a_=A('ShaderNodeAmbientOcclusion'); a_.inputs['Distance'].default_value=.035; a_.samples=6; col=mixc(1,col,ramp(a_.outputs['AO'],(.20,g_(.08)),(.90,g_(1))),'MULTIPLY'); L(col,q.inputs['Base Color']); L(ramp(math_('ADD',math_('MULTIPLY',barb,.5),math_('MULTIPLY',big,.5)),(.36,g_(.26)),(.64,g_(.62))),q.inputs['Roughness']); n=bmp(barb,.0030); L(bmp(noise(60,4),.0015,n),q.inputs['Normal']); return m
def crow_(flap,seed): # one crow, its feathers one by one; forward is +y
    rn=random.Random(seed); bm=bmesh.new(); bk=one('B2crow',plumage); be=one('B2beak',lambda: mat('B2beak',(.02,.02,.022,1),.28)); ey=one('B2eye',lambda: mat('B2eye',(.10,.05,.02,1),.05))
    def tube(Pp,seg=18): # (y,z,rx,rz)
        R_=[[bm.verts.new((rx*math.cos(2*math.pi*i/seg),y,z+rz*math.sin(2*math.pi*i/seg))) for i in range(seg)] for y,z,rx,rz in Pp]
        for A_,B_ in zip(R_,R_[1:]):
            for i in range(seg): bm.faces.new((A_[i],A_[(i+1)%seg],B_[(i+1)%seg],B_[i]))
        bm.faces.new(R_[0][::-1]); bm.faces.new(R_[-1])
    tube([(-.30,.00,.018,.012),(-.24,.005,.055,.038),(-.12,.0,.105,.095),(.02,-.005,.132,.125),(.14,.010,.122,.116),(.23,.045,.094,.090),(.29,.075,.078,.078),(.35,.092,.076,.074),(.40,.092,.060,.060),(.435,.088,.032,.032),(.445,.087,.010,.010)])
    def feather(a,d,n_,L_,w_,cb=.06,tw=0): # a: root, d: direction, n_: up
        d=d.normalized(); s_=d.cross(n_).normalized(); n_=s_.cross(d); K=7; L1=[];L2=[];M=[]
        for i in range(K+1):
            u=i/K; ww=w_*(.35+1.0*u if u<.3 else .65+.35*math.sin(min(1,(u-.3)/.45)*math.pi/2) if u<.75 else math.sqrt(max(0,1-((u-.75)/.25)**2)))*.5; c=a+d*(L_*u)-n_*(cb*L_*u*u)+n_*.004; M.append(bm.verts.new(c)); L1.append(bm.verts.new(c+s_*ww-n_*ww*.22)); L2.append(bm.verts.new(c-s_*ww-n_*ww*.22))
        for i in range(K):
            bm.faces.new((M[i],L1[i],L1[i+1],M[i+1])); bm.faces.new((L2[i],M[i],M[i+1],L2[i+1]))
    for i in range(9): u=(i-4)/4; feather(Vector((u*.030,-.24,.008+.006*(4-abs(i-4)))),Vector((u*.42,-1,-.04)),Vector((0,0,1)),.27-.03*abs(u),.062,.05)
    for s_ in(-1,1):
        f=flap; arm=lambda u: Vector((s_*(.060+.53*u*math.cos(f*(1-.35*u))),.13+.10*math.sin(min(1,u*1.6)*math.pi)-.10*u*u,.055+.53*u*math.sin(f*(1-.28*u))))
        up=lambda u: Vector((-s_*math.sin(f*(1-.5*u)),-.12,math.cos(f*(1-.5*u))))
        for i in range(21):
            u=i/20; a=arm(u); out=(arm(min(1,u+.04))-arm(max(0,u-.04))).normalized(); q=max(0,(u-.42)/.58)**1.25; d=Vector((0,-1,0))*(1-q)+out*q*1.25+Vector((0,-.25*q,0)); feather(a,d,up(u),(.34+.20*q)*(1-.10*rn.random()),.098-.034*q,.09-.26*q)
        for lay,(L_,w_) in enumerate(((.20,.085),(.12,.072))): # the small ones over their roots
            for i in range(20): u=i/20; a=arm(u)+up(u)*(.010+.007*lay); out=(arm(min(1,u+.04))-arm(max(0,u-.04))).normalized(); q=max(0,(u-.5)/.5); feather(a,Vector((0,-1,0))*(1-q*.7)+out*(q*.9+.12),up(u),L_*(1+.3*q),w_,.10)
        A_=[arm(i/14) for i in range(15)]
        for i in range(14): # the arm itself
            r1,r2=.030*(1-.7*i/14),.030*(1-.7*(i+1)/14); V=[]
            for p_,rr in((A_[i],r1),(A_[i+1],r2)): V.append([bm.verts.new(p_+Vector((0,math.cos(t)*rr*1.3,math.sin(t)*rr))) for t in [k*math.pi/4 for k in range(8)]])
            for k in range(8): bm.faces.new((V[0][k],V[0][(k+1)%8],V[1][(k+1)%8],V[1][k]))
    BY=[(-.24,.005,.055,.038),(-.12,.0,.105,.095),(.02,-.005,.132,.125),(.14,.010,.122,.116),(.23,.045,.094,.090),(.29,.075,.078,.078),(.35,.092,.076,.074),(.39,.092,.064,.064)]
    for row in range(17):
        y=.385-row*.036; k=next(i for i in range(len(BY)-1) if BY[i][0]<=y<=BY[i+1][0]) if y>BY[0][0] else 0; u=(y-BY[k][0])/(BY[k+1][0]-BY[k][0]); zc,rx_,rz_=[BY[k][m]*(1-u)+BY[k+1][m]*u for m in(1,2,3)]; n=9 if y>.25 else 13
        for i in range(n): a=2*math.pi*(i+.5*(row%2))/n+rn.uniform(-.08,.08); nn=Vector((math.sin(a),.10,math.cos(a))); feather(Vector((rx_*math.sin(a)*.985,y,zc+rz_*math.cos(a)*.985)),Vector((math.sin(a)*.17,-1,math.cos(a)*.17)),nn,.060 if y>.25 else .088,.042 if y>.25 else .062,.16)
    for f_ in bm.faces: f_.smooth=True
    g=obj('crow',bm,[bk]); g2=bmesh.new()
    def cone(P0,P1,r0,r1,sq=1.25): 
        d=(Vector(P1)-Vector(P0)); q=bmesh.ops.create_cone(g2,cap_ends=True,segments=14,radius1=r0,radius2=r1,depth=d.length)['verts']; M_=Matrix.Translation((Vector(P0)+Vector(P1))/2)@d.to_track_quat('Z','Y').to_matrix().to_4x4()
        bmesh.ops.transform(g2,matrix=M_,verts=q)
    cone((0,.425,.094),(0,.525,.088),.036,.024); cone((0,.525,.088),(0,.585,.064),.024,.002); cone((0,.425,.070),(0,.54,.066),.024,.005); o=obj('crb',g2,[be]); o.parent=g
    for s_ in(-1,1): q=dots([(s_*.060,.388,.108,.0100)],ey,2); q.parent=g
    return g
def crow_legs(g,P0s,P1s): # from the belly to where it holds on (world points)
    be=bpy.data.materials['B2beak']
    for a,b in zip(P0s,P1s):
        a,b=Vector(a),Vector(b); wire([a,a.lerp(b,.5),b+Vector((0,0,.012))],.0068,be)
        for dx in(-.022,0,.022): wire([b+Vector((0,0,.012)),b+Vector((dx,-.030,.022)),b+Vector((dx*1.5,-.064,.004)),b+Vector((dx*1.6,-.066,-.050))],.0066,be)
        wire([b+Vector((0,0,.012)),b+Vector((0,.05,.014)),b+Vector((0,.07,-.03))],.0060,be)

def i2(): # Wildwood: the murder of crows has it, high over the Impassable Wilderness, and the green bridge stands in the fog
    skyb([(-.5,'#1d3040'),(-.10,'#6f8ea3'),(.02,'#f3c9a0'),(.09,'#dcb9a8'),(.20,'#93a9c0'),(.42,'#54789f'),(1,'#2c4c74')],.70,1.0); rn=random.Random(14)
    def fir(H_,seed,m): # a fir: drooping boughs in rings
        q=random.Random(seed); q2=random.Random(seed+900); bm=bmesh.new(); z=.04
        while z<.985:
            R_=.20*(1-z)**.85+.006; n=int(8+15*(1-z)); a0=q.uniform(0,6)
            for i in range(n):
                a1=a0+i*2*math.pi/n+q.uniform(-.25,.25); L1_=R_*q.uniform(.42,1.18)
                for da,lk in((0,1),(-.30,.74),(.30,.74)):
                    a=a1+da; L_=L1_*lk; dz=-.34*L_*q.uniform(.5,1.5); w_=L_*.105; c,s_=math.cos(a),math.sin(a); pos=lambda u,v,y_: (c*L_*u-s_*v,s_*L_*u+c*v,z+.012*(1-u)+dz*(u**1.25)+.010*u*L_/.2+y_); TT=5; M_=[bm.verts.new(pos(u_,0,.005)) for u_ in [k_/TT for k_ in range(TT+1)]]; wd_=lambda u_: L_*.24*(1-u_)**.7*(.35+.65*min(1,u_*3.5))+.0015
                    for sd_ in(-1,1):
                        for k_ in range(TT): u0,u1=k_/TT,(k_+1)/TT; tip=bm.verts.new(pos(min(1.02,u1+.10*q2.random()),sd_*wd_(u0+.04)*q2.uniform(.65,1.15),-.010*q2.uniform(.5,1.6))); bm.faces.new((M_[k_],M_[k_+1],tip) if sd_>0 else (M_[k_+1],M_[k_],tip))
            z+=.012+.020*(1-z)
        bmesh.ops.create_cone(bm,cap_ends=False,segments=6,radius1=.012,radius2=.001,depth=1,matrix=Matrix.Translation((0,0,.5))); o=obj('fir',bm,[m],False); o.scale=(H_,H_,H_); return o
    def needles(name,c,mist,k): # green in five tones, lighter at the tips, dark in the heart of the tree
        H3=lambda v,f: '#%02x%02x%02x'%tuple(int(max(0,min(255,int(c[i_:i_+2],16)*f+v[e_]))) for e_,i_ in enumerate((1,3,5))); m=mat(name,hexc(c),.85,Specular_IOR_Level=.25); t,A,L,q_,co,noise,ramp,mixc,math_,bmp=nodes_(m); oi=A('ShaderNodeObjectInfo'); n1=noise(9,7,.65,.3); col=ramp(n1,(.28,hexc(H3((0,0,0),.34))),(.42,hexc(H3((0,2,0),.70))),(.54,hexc(c)),(.68,hexc(H3((14,22,8),1.20))),(.84,hexc(H3((40,44,18),1.35)))); col=mixc(.5,col,ramp(oi.outputs['Random'],(0,g_(.50)),(1,g_(1.0))),'MULTIPLY'); col=mixc(.5,col,ramp(noise(70,3),(.36,g_(.40)),(.62,g_(1))),'MULTIPLY')
        a_=A('ShaderNodeAmbientOcclusion'); a_.inputs['Distance'].default_value=.22; a_.samples=5; ao=ramp(a_.outputs['AO'],(.10,g_(.06)),(.55,g_(.55)),(.95,g_(1))); col=mixc(1 if k<.4 else .55 if k<.6 else .25,col,ao,'MULTIPLY'); col=mixc(0 if k<.4 else .45 if k<.6 else .75,col,hexc(c)); L(col,q_.inputs['Base Color']); L(mixc(.75 if k<.2 else .55 if k<.4 else .28 if k<.6 else .10,hexc(mist),ao,'MULTIPLY'),q_.inputs['Emission Color']); q_.inputs['Emission Strength'].default_value=k; return m
    F=lambda c,mist,k: needles('B2fir'+c[1:],c,mist,k) if 1 else (lambda m: (m.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].__setattr__('default_value',hexc(mist)),m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].__setattr__('default_value',k),m)[2])(mat('B2fir'+c[1:],hexc(c),.9))
    for k,(y0,y1,n,c,mist,e,zt,Hh) in enumerate(((3.2,5.5,13,'#22392f','#34505c',.15,-1.75,2.6),(7,11,36,'#2a4a47','#48677a',.26,-1.35,3.4),(13,19,62,'#3d5f62','#7592a2',.46,-.95,4.6),(24,34,110,'#5a7480','#a2b3bd',.70,-.3,6.5))):
        V=[fir(1,k*10+j,F(c,mist,e)) for j in range(3)]
        for _ in range(n): y=rn.uniform(y0,y1); ds=y+6.2; x=.25-.04*ds+ds*rn.uniform(-.27,.27); H_=Hh*rn.uniform(.7,1.2); top=(-50 if (k==1 and y<9 and abs(x+.15)<.95 or k==0 and abs(x+.15)<.40) else .95)+ds*(-.02 if k==3 else -.06 if k==2 else -.13 if k==1 else -.25)+rn.uniform(-.5,.55)*(1+.25*k); o=rn.choice(V).copy(); C.objects.link(o); o.location=(x,y,top-H_); o.rotation_euler=(rn.uniform(-.03,.03),rn.uniform(-.03,.03),rn.uniform(0,6)); o.scale=(H_*1.15,H_*1.15,H_)
        for o in V: o.hide_render=True
    def fog(w_,hh,loc,c,a): # a bank of mist
        t,A,im,tr,ou=sheet_('s3/t/teamB-fog.png',w_,hh,loc); em=A('ShaderNodeEmission'); em.inputs[0].default_value=hexc(c); ml=A('ShaderNodeMath'); ml.operation='MULTIPLY'; ml.inputs[1].default_value=a; mx=A('ShaderNodeMixShader'); t.links.new(im.outputs[1],ml.inputs[0]); t.links.new(ml.outputs[0],mx.inputs[0]); t.links.new(tr.outputs[0],mx.inputs[1]); t.links.new(em.outputs[0],mx.inputs[2]); t.links.new(mx.outputs[0],ou.inputs[0]); last('s3/t/teamB-fog').visible_glossy=False
    for w_,hh,loc,c,a in((8,2.9,(-.5,6.3,-3.5),'#8ea6b4',.80),(8,2.2,(.2,6.2,-2.5),'#8ea6b4',.45),(11,3.4,(1,12,-2.3),'#a9bac2',.85),(17,4.2,(-2,21,-1.5),'#d3c6bb',.80),(30,6.5,(1,37,1.0),'#ead0b8',.75),(5,1.5,(.8,2.6,-2.1),'#7893a4',.55)): fog(w_,hh,loc,c,a)
    # the bridge: a gothic tower of green steel, cables, a deck
    gr=aged('B2br',('#1c4a3c','#2b6552','#3b7f68','#549a81','#86b8a3'),.9,(.35,.80),worn=.55,edge='#c8d6c9',dust=.0,grain=('z',1.0,.55,.012),pits=.35,chips=.0,deep=.03,bev=.03,ao=.55); p_=gr.node_tree.nodes['Principled BSDF']; p_.inputs['Emission Color'].default_value=hexc('#9db4b8'); p_.inputs['Emission Strength'].default_value=.15; t=gr.node_tree; A=t.nodes.new; co=A('ShaderNodeTexCoord'); mp_=A('ShaderNodeMapping'); mp_.inputs['Scale'].default_value=(3.2,3.2,.35); nz=A('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=1.1; nz.inputs['Detail'].default_value=9; rp=A('ShaderNodeValToRGB'); rp.color_ramp.elements[0].position=.60; rp.color_ramp.elements[1].position=.70; mu_=A('ShaderNodeMix'); mu_.data_type='RGBA'; mu_.inputs[7].default_value=hexc('#7a4a2c'); ml_=A('ShaderNodeMath'); ml_.operation='MULTIPLY'; ml_.inputs[1].default_value=.55; sk=p_.inputs['Base Color'].links[0].from_socket; t.links.new(co.outputs['Object'],mp_.inputs[0]); t.links.new(mp_.outputs[0],nz.inputs['Vector']); t.links.new(nz.outputs[0],rp.inputs[0]); t.links.new(rp.outputs[0],ml_.inputs[0]); t.links.new(ml_.outputs[0],mu_.inputs[0]); t.links.new(sk,mu_.inputs[6]); t.links.new(mu_.outputs[2],p_.inputs['Base Color'])
    def tower(x,y,k):
        g=bpy.data.objects.new('B2tw',None); C.objects.link(g); g.location=(x,y,-4.0); g.scale=(k,k,k); cu=bpy.data.curves.new('B2t','CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; cu.extrude=.34; cu.bevel_depth=.02
        out=[(-1.5,0),(-1.18,0),(-1.18,.1),(1.18,.1),(1.18,0),(1.5,0),(1.16,12.0),(1.16,12.35),(-1.16,12.35),(-1.16,12.0)]; w_at=lambda z: 1.5-.34*z/12-.30
        def lancet(c,wd,z0,zs,zt): n=12; return [(c-wd,z0),(c-wd,zs)]+[(c-wd+wd*(1-math.cos(i/n*math.pi/2)),zs+(zt-zs)*math.sin(i/n*math.pi/2)) for i in range(1,n+1)]+[(c+wd-wd*(1-math.cos(i/n*math.pi/2)),zs+(zt-zs)*math.sin(i/n*math.pi/2)) for i in range(n-1,-1,-1)]+[(c+wd,z0)]
        H_=[out,lancet(0,w_at(1),.5,3.2,4.6),lancet(0,w_at(6),5.5,7.4,8.5)]+[lancet(c,.155,9.15,10.9,11.5) for c in(-.60,-.20,.20,.60)]
        for Q in H_:
            s_=cu.splines.new('POLY'); s_.points.add(len(Q)-1); s_.use_cyclic_u=True
            for p_,q in zip(s_.points,Q): p_.co=(q[0],q[1],0,1)
        for dy in(0,): o=bpy.data.objects.new('B2t',cu); cu.materials.append(gr); C.objects.link(o); o.parent=g; o.location=(0,dy,0); o.rotation_euler=(math.radians(90),0,0)
        for z,w_ in((5.05,2.9),(8.85,2.7),(12.42,2.7)): box_(w_,.55,.14,(0,0,z),gr,.02,g)
        for s_ in(-1,1):
            q=lathe([(.20,0),(.20,.5),(.25,.52),(.25,.62),(.12,.9),(.055,1.6),(.03,2.3),(0,2.45)],gr,(s_*1.02,0,12.45),12); q.parent=g
            for dx in(-.13,.13): o=box_(.045,.10,11.6,(s_*(1.17+.0)+dx,-.37,6.0),gr,.01,g); o.rotation_euler=(0,-s_*.0283,0)
            for z in np.arange(.8,12,.62): box_(.40,.78,.035,(s_*(1.34-.34*z/12),0,z),gr,0,g)
        for z0,z1 in((.6,2.6),(2.6,4.9),(5.5,7.0),(7.0,8.7)):
            for s_ in(-1,1): wire([(s_*(1.34-.34*z0/12),-.37,z0),(s_*(1.34-.34*z1/12)-s_*.28,-.37,z1)],.028,gr).parent=g
        for s_ in(-.5,.5): q=lathe([(.06,0),(.05,.5),(0,.95)],gr,(s_*.62,0,12.45),8); q.parent=g
        return g
    tx,ty,tk=4.35,33,1.02; tower(tx,ty,tk); top=Vector((tx-1.0*tk,ty,-4+12.5*tk)); dz=lambda u: 1.35+.55*math.sin(u*math.pi)
    for dx in(0,.55):
        A_=[top+Vector((-u*17+dx*0,u*7+dx,0))+Vector((0,0,-10.2*(1-(1-u)**2)*.66)) for u in [i/30 for i in range(31)]]; wire(A_,.055,gr)
        for p_ in A_[2::1]: wire([p_,Vector((p_.x,p_.y,1.55))],.016,gr)
        wire([top+Vector((2.0,0,0)),top+Vector((5.5,-3,-5.0))],.055,gr)
    o=box_(26,1.2,.20,(tx-9,ty+3.5,1.45),gr,.02); o.rotation_euler=(0,0,-.39)
    for i in range(34): box_(.05,.05,.42,(tx+3-i*.74,ty-1.4+i*.285,1.72),gr,0)
    l_=sun((.82,.42,-.30),3.2,1.5,(1,.78,.56)); c_=bpy.data.collections.new('B2lit'); [c_.objects.link(o) for o in bpy.data.objects if o.parent and o.parent.name.startswith('B2tw')]; l_.light_linking.receiver_collection=c_
    # the governor's house between the trees, somebody is awake
    hs=bpy.data.objects.new('B2hs',None); C.objects.link(hs); hs.location=(-.15,7.4,-4.95); hs.scale=(.74,.74,.74); hs.rotation_euler=(0,0,.35); sw=aged('B2sw',('#4f493f','#736b5d','#948b7b','#b1a794','#cfc6b2'),3,(.75,.95),worn=.5,cracks=2.2,deep=.02,dust=.1,ao=.18); ro=aged('B2ro',('#3c1a13','#5d281d','#7c3728','#96503a','#b57a5a'),5,(.6,.95),worn=.5,edge='#c49a7c',cracks=7,chips=.3,deep=.02,dust=.15,ao=.2); wl_=shine(hexc('#ffb351'),4.5); tk_=mat('B2tk',hexc('#3c332b'),.9)
    for w_,d_,hh,x_,y_ in((1.5,1.0,1.0,0,0),(.62,.62,1.35,-.72,-.32),(.50,.50,1.15,.74,-.30)): box_(w_,d_,hh,(x_,y_,hh/2),sw,.015,hs); box_(w_*1.06,d_*1.06,.05,(x_,y_,hh),tk_,.01,hs); box_(w_*1.04,d_*1.04,.035,(x_,y_,hh*.5),tk_,.01,hs)
    for x_,y_,z_,r_,hh,sg in((-.72,-.32,1.36,.50,.85,4),(.74,-.30,1.16,.41,.70,4),(.0,0,1.02,1.02,.62,4)): q=lathe([(r_,0),(r_*.93,.02),(r_*.42,hh*.52),(.02,hh),(0,hh+.16)],ro,(0,0,0),sg,False); q.parent=hs; q.location=(x_,y_,z_); q.rotation_euler=(0,0,math.pi/4)
    for x_,y_,z_,a_w in((-.84,-.635,.95,.10),(-.60,-.635,.95,.10),(-.84,-.635,.38,.10),(-.60,-.635,.38,.10),(-.28,-.505,.72,.11),(.0,-.505,.72,.11),(.28,-.505,.72,.11),(-.28,-.505,.26,.11),(.28,-.505,.26,.11),(.74,-.555,.80,.11),(.74,-.555,.30,.11)): box_(a_w*1.35,.012,.285,(x_,y_+.004,z_),tk_,0,hs); box_(a_w,.02,.24,(x_,y_,z_),wl_,0,hs); box_(.010,.03,.24,(x_,y_,z_),tk_,0,hs); box_(a_w,.03,.010,(x_,y_,z_+.02),tk_,0,hs)
    box_(.17,.02,.36,(0,-.505,.18),shine(hexc('#ff9a3c'),3),0,hs); l_=bpy.data.lights.new('B2hl','POINT'); l_.energy=34; l_.color=(1,.62,.28); l_.shadow_soft_size=.2; o=bpy.data.objects.new('B2hl',l_); C.objects.link(o); o.location=(-.4,6.2,-4.3)
    # the crows
    a_=(0,0,h/2+.06,8,-13,-17,-1); M_=tape_at(*a_); V=[crow_(f,i) for i,f in enumerate((1.02,.55,.10,-.42))]
    def fly(k,x,y,z,s_,hd,bank=0,pit=0): o=V[k].copy(); C.objects.link(o); o.location=(x,y,z); o.scale=(s_,s_,s_); o.rotation_euler=(pit,bank,hd); [(lambda q:(C.objects.link(q),setattr(q,'parent',o)))(c.copy()) for c in V[k].children]; return o
    hold=[(-.34,-.07,h/2,1,.68,.18,.10,(-.10,.05,.36),.55),(.16,-.07,h/2,0,.66,-.25,-.05,(.04,.05,.335),.60),(.50,-.07,h/2,1,.62,-1.15,-.25,(.20,.05,.31),.50),(-.975,-.05,.875,1,.62,.45,.22,(-.13,.04,.29),.55)]
    for lx,ly,lz,k,s_,hd,bk_,off,pt in hold: # wings up, legs stretched, claws over the edge
        b=M_@Vector((lx,ly,lz)); g=fly(k,b.x+off[0],b.y+off[1],b.z+off[2],s_,hd,bk_,pt); crow_legs(g,[Vector((b.x+off[0]+d,b.y+off[1]-.02,b.z+off[2]-.085*s_)) for d in(-.03,.03)],[b+Vector((d,0,.0)) for d in(-.055,.055)])
    for k,x,y,z,s_,hd,bk_ in((2,-2.55,7.5,3.35,.95,-1.0,.45),(1,1.95,5.0,3.05,.85,.9,-.4),(3,.55,13,5.05,.95,-.8,.3),(2,-1.15,15,5.65,.95,1.2,-.4),(1,3.05,11,4.0,.95,-1.2,.3),(3,1.32,3.4,1.55,.72,1.9,.5),(0,-1.62,4.6,1.15,.75,-.6,.3),(2,2.5,10.5,2.2,.95,.5,.45),(1,-3.9,16,-90,1,.3,-.3),(1,-.90,-1.1,.16,.42,.8,.45),(2,2.0,7.0,-.25,.85,-.9,-.5),(3,-2.6,9.5,-.5,.95,.9,.4),(1,1.02,-.7,-.28,.42,-1.0,.3)): fly(k,x,y,z,s_,hd,bk_,rn.uniform(-.2,.3))
    for o in V: o.hide_render=True; [setattr(c,'hide_render',True) for c in o.children]
    def plume(x,y,z,k): # a feather that came loose
        bm=bmesh.new(); L1=[];L2=[];M=[]
        for i in range(13): u=i/12; ww=.10*(math.sin(min(1,u*3)*math.pi/2) if u>.16 else 0)*math.sqrt(max(0,1-u**3))*(1+.05*math.sin(u*40)); c=Vector((.10*math.sin(u*2.2),u,.10*math.sin(u*2.6))); M.append(bm.verts.new(c)); L1.append(bm.verts.new(c+Vector((ww+.004,.05,.02)))); L2.append(bm.verts.new(c+Vector((-ww*.7-.004,.05,.02))))
        for i in range(12): bm.faces.new((M[i],L1[i],L1[i+1],M[i+1])); bm.faces.new((L2[i],M[i],M[i+1],L2[i+1]))
        o=obj('plume',bm,[bpy.data.materials['B2crow']]); o.location=(x,y,z); o.scale=(k,k,k); o.rotation_euler=(rn.uniform(0,6),rn.uniform(0,6),rn.uniform(0,6))
    e_=put(tape('wildwood',4,.6),*a_[:3],rx=a_[3],ry=a_[4],rz=a_[5])
    spot((-3.6,3.2,1.6),(-.1,0,1.3),1500,(1,.66,.40),44,.8,.25); spot((3.2,2.6,3.6),(.3,0,1.5),240,(.55,.76,1),44,.8,.25); notfor(soft((-2.8,-3.2,1.2),(0,.2,2.2),1.2,26,(1,.80,.62)),e_); notfor(spot((1.9,3.0,4.3),(-.1,.1,2.25),900,(.55,.74,1),40,.7,.12),e_); notfor(soft((2.2,-2.6,4.2),(.1,.2,2.2),1.0,70,(.62,.80,1)),e_)
    soft((-2.2,-4.5,2.7),(0,0,1.1),1.5,106,(1,.93,.86)); soft((2.8,-3.2,1.5),(.2,0,1),1.5,40,(.60,.80,1)); notfor(sun((.75,.30,-.35),1.5,2,(1,.80,.60)),e_); onlyfor(soft((-.9,-4.9,2.1),(.05,0,1.1),1.7,120,(1,.96,.90)),e_); onlyfor(soft((2.9,-2.2,2.2),(.4,0,1.1),1.6,44,(.90,.95,1)),e_); onlyfor(spot((-2.8,2.2,2.4),(-.4,0,1.3),900,(1,.74,.48),40,.7,.12),e_); view(.95,1.0,12,4)

from mathutils import Euler
def i3(): # Coyote vs. Acme: the desert, the sunshine, and the one thing that always comes down
    skyb([(-.3,'#7a3f22'),(-.01,'#ffd9a0'),(.05,'#f6c58e'),(.14,'#9fc7cf'),(.32,'#4f9cc4'),(1,'#1f6ea6')],.85,1.0); rn=random.Random(31); nr=np.random.default_rng(5)
    cloudsheet('s3/t/clouds.png',52,24,(4,46,13)); 
    nx,ny=420,640; x=np.linspace(-5,5,nx); y=np.linspace(-5.7,14,ny); X,Y=np.meshgrid(x,y); N=lambda f,s_: smooth_noise(nx,ny,f,s_); hz=lambda a,b: 0
    Rr=np.sqrt((X+.02)**2+(Y+.05)**2); an=np.arctan2(Y+.05,X+.02); ck=np.zeros_like(X) # the ground has been hit before
    for k in range(13):
        a=k*2*math.pi/13+rn.uniform(-.2,.2); L_=rn.uniform(.9,2.1); w0=rn.uniform(.018,.032); aa=a+.16*np.sin(Rr*5+k*2)+.09*np.sin(Rr*13+k); d=Rr*np.abs(np.sin(an-aa)); ck=np.maximum(ck,np.where(np.cos(an-aa)>0,np.exp(-(d/(w0*(1.25-Rr/L_).clip(.1,1)))**2),0)*(Rr<L_)*(Rr>.25))
    Z=.16*N(6,1)+.07*N(16,2)+.035*N(44,3)+.018*N(110,4)+.008*N(200,5)+.10*np.exp(-((Rr-.95)/.22)**2)*(.7+N(20,7))-.13*ck-.05; U_,V_=X*math.cos(-.227)+Y*math.sin(-.227),-X*math.sin(-.227)+Y*math.cos(-.227); dd_=np.hypot(np.maximum(0,np.abs(U_+.12)-.98),np.maximum(0,np.abs(V_)-.16)); Z=Z*np.clip(dd_/.5,.12,1)+.075*np.exp(-np.abs(dd_-.05)/.10)*(1+.45*N(60,21))
    gz3=lambda a,b: float(Z[min(ny-1,max(0,int(round((b+5.7)/19.7*(ny-1))))),min(nx-1,max(0,int(round((a+5)/10*(nx-1)))))]); gd=grainy('B3gd','#d08a4e','#9a5228',4.5,.95); pass
    for x_,y_,a_,L_ in((-.14,-3.92,.09,.74),(-.42,-3.66,-.38,.52)): # level bed for each board, sand drifted against its edges
        c_,n_=math.cos(a_),math.sin(a_); u_=(X-x_)*c_+(Y-y_)*n_; v_=-(X-x_)*n_+(Y-y_)*c_; d_=np.hypot(np.maximum(0,np.abs(u_)-L_/2),np.maximum(0,np.abs(v_)-.082)); w_=np.exp(-(d_/.16)**2); Z[:]=Z*(1-w_)+gz3(x_,y_)*w_
    Z+=.030*np.exp(-(((X-.36)/.15)**2+((Y+3.88)/.12)**2)) # and the little heap under the seed
    field(X,Y,Z,gd); st=grainy('B3rk','#b8683a','#6e3419',3.5); O=rocks_(st,range(21,29)); P=[]
    for _ in range(300):
        a,b=rn.uniform(-3.4,3.4),-5.2+12*rn.random()**1.1; k=.016+.20*rn.random()**5
        if abs(a)<.9 and -3.2<b<.3: k=min(k,.045)
        if b<-3.0: k=min(k,.06)
        P.append((a,b,gz3(a,b)+k*.12,k))
    P+=[(-1.25,1.1,.05,.55),(1.35,1.5,.1,.62),(-1.55,2.4,.1,.8),(1.9,3.0,.2,.9),(-.72,-3.62,.0,.11),(.66,-3.7,.0,.10)]; strew(O,P,rn); strew(rocks_(st,(31,32)),[(a,b,gz3(a,b)+.003,rn.uniform(.008,.028)) for a,b in [(rn.uniform(-2,2),-5+6*rn.random()) for _ in range(900)]],rn)
    # dry grass
    Q=[]; 
    for cx_,cy_,n,hh in((-1.05,.55,70,.34),(1.12,.7,80,.36),(-1.45,-.6,60,.28),(1.35,-.5,60,.28),(-.62,-3.35,34,.10),(.80,-3.25,34,.11),(-2.1,3.2,90,.5),(2.3,4.0,90,.5),(.2,1.7,70,.4)):
        for _ in range(n): a=rn.uniform(0,6.28); L_=hh*rn.uniform(.5,1); q=rn.uniform(.1,.8); x0,y0=cx_+.05*math.cos(a),cy_+.05*math.sin(a); w_=.0042; Q.append([(x0-w_,y0,-.03),(x0+w_,y0,-.03),(x0+math.cos(a)*L_*q+.001,y0+math.sin(a)*L_*q,L_),(x0+math.cos(a)*L_*q-.001,y0+math.sin(a)*L_*q,L_)])
    quads(np.array(Q),mat('B3gr',hexc('#d9b262'),.85))
    # the buttes, in their layers
    bu=mat('B3bu',hexc('#c4622c'),.95); t=bu.node_tree; A=t.nodes.new; co=A('ShaderNodeTexCoord'); se=A('ShaderNodeSeparateXYZ'); nz=A('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=.8; nz.inputs['Detail'].default_value=8; ad=A('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; ad.inputs[1].default_value=.9; rp=A('ShaderNodeValToRGB'); mu=A('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=.105; cr_=rp.color_ramp; cr_.elements[0].position=0; cr_.elements[0].color=hexc('#a84a22'); cr_.elements[1].position=1; cr_.elements[1].color=hexc('#b9562a')
    for p_,c in((.10,'#c96a34'),(.20,'#e0935a'),(.25,'#b04e24'),(.38,'#d2743c'),(.44,'#8f3c1c'),(.50,'#cf6c36'),(.60,'#e8a56c'),(.66,'#b24f25'),(.80,'#d87a40'),(.88,'#9a4320')): e=cr_.elements.new(p_); e.color=hexc(c)
    L=t.links; L.new(co.outputs['Object'],nz.inputs['Vector']); L.new(co.outputs['Object'],se.inputs[0]); L.new(nz.outputs[0],ad.inputs[0]); L.new(se.outputs['Z'],ad.inputs[2]); L.new(ad.outputs[0],mu.inputs[0]); L.new(mu.outputs[0],rp.inputs[0]); L.new(rp.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color']); bump(bu,1.6,.35,10)
    def butte(x0,y0,R0,H_,seed,el=1.0):
        q=random.Random(seed); na,nz_=180,70; ph=[q.uniform(0,6) for _ in range(6)]; V=[];F=[]
        for j in range(nz_+1):
            u=j/nz_; z=H_*u; pr=(1.75-1.9*u if u<.32 else 1.14-.10*(u-.32)/.68) + (.05*math.sin(u*34+seed)+.03*math.sin(u*71))*(u>.3)
            for i in range(na): a=2*math.pi*i/na; fl=1+.10*math.sin(a*3+ph[0])+.07*math.sin(a*5+ph[1])+(.050*abs(math.sin(a*9+ph[2]+.6*math.sin(u*3)))+.030*abs(math.sin(a*19+ph[3])))*(1 if u>.28 else .5)+.03*NO.noise(Vector((math.cos(a)*3,math.sin(a)*3,z*.9+seed))); V.append((x0+R0*pr*fl*math.cos(a)*el,y0+R0*pr*fl*math.sin(a)*.8,z-.3))
        V.append((x0,y0,H_-.3+.05)); b=len(V)-1
        for j in range(nz_):
            for i in range(na): F.append((j*na+i,j*na+(i+1)%na,(j+1)*na+(i+1)%na,(j+1)*na+i))
        for i in range(na): F.append((nz_*na+i,nz_*na+(i+1)%na,b))
        me=bpy.data.meshes.new('bu'); me.from_pydata(V,[],F); me.materials.append(bu); o=bpy.data.objects.new('bu',me); C.objects.link(o)
    butte(-4.3,24,1.5,8.0,1); butte(-7.6,30,2.0,6.4,2,1.3); butte(4.9,27,1.9,7.0,3,1.1); butte(8.6,33,2.2,8.6,4,1.2); butte(.8,40,3.2,6.0,5,1.6); butte(3.1,20,.55,5.2,6)
    o=box_(60,60,.1,(0,42,-.16),gd,0)
    was_=set(S.objects)
    # the anvil
    def sm(a,b,k): h_=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h_)+a*h_-k*h_*(1-h_)
    bx=lambda X,Y,Z,c,hf,r_: (lambda q0,q1,q2: np.sqrt(np.maximum(q0,0)**2+np.maximum(q1,0)**2+np.maximum(q2,0)**2)+np.minimum(np.maximum(q0,np.maximum(q1,q2)),0)-r_)(np.abs(X-c[0])-hf[0]+r_,np.abs(Y-c[1])-hf[1]+r_,np.abs(Z-c[2])-hf[2]+r_)
    def fa(X,Y,Z):
        top=bx(X,Y,Z,(.03,0,.20),(.36,.145,.085),.016); hx=np.clip((X+.33)/-.42,0,1); hr=.118*(1-hx)**.75+.012; horn=np.maximum(np.sqrt(Y**2+((Z-.205-.045*hx**2)*1.15)**2)-hr,np.maximum(X+.31,-X-.76)); stp=bx(X,Y,Z,(-.33,0,.165),(.07,.125,.07),.014)
        wst=bx(X,Y,Z,(.03,0,-.02),(.145-.05*0+.9*np.clip(np.abs(Z+.02)-.05,0,1)**1.25,.095+.25*np.clip(np.abs(Z+.02)-.06,0,1),.19),.03); bs=bx(X,Y,Z,(.03,0,-.245),(.31,.185,.065),.022); ft=np.sqrt((X-.03)**2+(Z+.335)**2)-.135
        d=sm(sm(np.minimum(top,np.minimum(horn,stp)),wst,.07),bs,.05); d=np.maximum(d,-np.maximum(ft,-10)); hd=np.maximum(np.abs(X-.31)-.022,np.abs(Y)-.022); d=np.maximum(d,-np.maximum(hd,-(Z-.18))); return d
    irn=mat('B3ir',(.060,.062,.068,1),.40,.85); bump(irn,26,.010,8); bump(irn,7,.012,4); g=bpy.data.objects.new('anv',None); C.objects.link(g); a=sdfmesh('teamB-anvil',fa,irn,(-.80,-.24,-.34),(.44,.24,.32),170); a.parent=g
    tx_=text('ACME',.150,.014,mat('B3wh',hexc('#f2e6cf'),.7),.002); tx_.parent=g; tx_.location=(.045,-.146,.155); tx_.rotation_euler=(math.radians(90),0,0); # no letters on the foot: the box hides them
    g.location=(.33,-.36,1.865); g.rotation_euler=(.06,.34,.20); g.scale=(.66,.66,.66); TM_=Matrix.Translation((0,0,h/2-.13))@Euler((math.radians(-10),math.radians(16),math.radians(-13))).to_matrix().to_4x4(); p_=TM_.inverted()@Vector(g.location); g.matrix_world=TM_@Matrix.Translation((p_.x-.125,-.01,h/2+.66*.31-.004))@Matrix.Rotation(.36,4,'Z')@Matrix.Scale(.66,4) # both feet flat on the upper edge of the tape
    rp_=mat('B3rp',hexc('#c9a266'),.9); bump(rp_,60,.004,3)
    tw_=mat('B3tw',hexc('#d8c49a'),.9); ga=g
    bpy.context.view_layer.update(); top_={o for o in S.objects if o not in was_ and not o.parent}
    # a broken crate of the firm, and the seed that never worked
    for x_,y_,a_,b_,L_ in((-.14,-3.92,.09,.0,.74),(-.42,-3.66,-.38,.0,.52)):
        zz=gz3(x_,y_)+.004; g2=bpy.data.objects.new('B3pk',None); C.objects.link(g2); g2.location=(x_,y_,zz+b_); g2.rotation_euler=(.07,0,a_); pm=printed('B3pl%d'%int(L_*100),'s3/t/teamB-plank.png','X',.74,.163,rough=.85,wear=0); o=box_(L_,.030,.163,(0,0,0),pm,.004,g2); o.rotation_euler=(math.radians(-90),0,0)
        for s_ in(-1,1): q=dots([(s_*(L_/2-.03),.045,.016,.008),(s_*(L_/2-.03),-.045,.016,.008)],mat('B3nl',(.05,.05,.055,1),.4,.9),1); q.parent=g2
    SD=[mat('B3s%d'%k,hexc(c),.6) for k,c in enumerate(('#f0c04a','#d99a2e','#f7dc8a'))]
    for m in SD: dots([(a,b,gz3(a,b)+max(0,.022*(1-math.hypot(a-.36,(b+3.88)*1.2)/.14))*rn.random()+.003,rn.uniform(.0055,.0090)) for a,b in [(.36+rn.gauss(0,.10),-3.88+rn.gauss(0,.075)) for _ in range(380)]],m,1)
    # what the blow has thrown up
    strew(rocks_(st,(41,42,43)),[(x_,y_,z_,k_) for x_,y_,z_,k_ in [(rn.uniform(-1.0,1.1),rn.uniform(-1.2,.6),rn.uniform(.25,1.5),rn.uniform(.010,.040)) for _ in range(60)] if abs(x_-.02)>.66 or y_>.2],rn)
    e_=put(tape('coyote-vs-acme',4,.6),0,0,h/2-.13,rx=-10,ry=16,rz=-13); bpy.context.view_layer.update(); M0_=e_.matrix_world.copy(); put(e_,0,0,h/2-.17,rx=-5,ry=5,rz=-13); bpy.context.view_layer.update(); D_=e_.matrix_world@M0_.inverted() # pushed into the sand with its whole lower edge; the anvil and its tag go with it
    for o in S.objects:
        if o in top_: o.matrix_world=D_@o.matrix_world
    bpy.context.view_layer.update(); gm_=ga.matrix_world.copy() # the evidence tag: its string goes round the horn of the anvil and hangs straight down
    for k_ in range(3): wire([gm_@Vector((-.715+.016*k_+.004*math.sin(t),(.033+.005*k_)*math.cos(t),.241+(.033+.005*k_)*math.sin(t)/1.15)) for t in np.linspace(0,2*math.pi,24)],.0070,tw_)
    en=gm_@Vector((-.700,-.034,.196)); dots([(en.x,en.y,en.z,.017),(en.x-.010,en.y-.008,en.z-.016,.012)],tw_,2); ey=en+Vector((-.030,.0,-.48)); tg=bpy.data.objects.new('B3tg',None); C.objects.link(tg); tg.location=ey+Vector((.006,0,-.168)); tg.rotation_euler=(.03,math.radians(-2.5),math.radians(-9))
    o=ground('s3/t/teamB-tag2.png',.300,.422,(0,0,0)); o.parent=tg; o.rotation_euler=(math.radians(90),0,0); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.006
    for s_ in(-1,1): wire([en,en.lerp(ey,.25)+Vector((s_*.010,-.004,0)),en.lerp(ey,.6)+Vector((s_*.017,-.006,0)),en.lerp(ey,.9)+Vector((s_*.011,-.010,0)),ey+Vector((s_*.003,-.012,-.004)),ey+Vector((0,.012,-.010))],.0055,tw_)
    wire([en,en+Vector((.012,-.012,-.05)),en+Vector((.022,-.012,-.095))],.0050,tw_) # the end of the knot
    notfor(sun((.62,.46,-.66),4.3,.7,(1,.88,.70)),e_); spot((3.0,2.4,2.9),(.3,0,1.3),700,(1,.72,.42),42,.7,.15); spot((-2.8,2.6,3.2),(-.2,0,1.4),520,(.66,.86,1),42,.7,.15)
    soft((-2.2,-4.5,2.9),(0,0,1.0),1.5,118,(1,.95,.88)); soft((2.8,-3.2,1.5),(.2,0,1),1.5,40,(1,.70,.44)); notfor(soft((-1.4,-2.8,3.4),(.1,.1,2.4),.8,46,(1,.95,.88)),e_); onlyfor(spot((.75,-2.1,5.0),(.05,-.1,1.2),620,(1,.92,.78),40,.5,.03),e_); view(.78,1.02,14,-3)
# Obsession, option 2: the same table as e9, and into it, hundreds of times, his name
_s9=open('tools/story3d_new.py').read(); _a9=_s9.index('def e9():'); _src=_s9[_a9:_s9.index('\ndef ',_a9+5)]
def _sw(a,b):
    global _src
    assert _src.count(a)==1,(a[:60],_src.count(a)); _src=_src.replace(a,b)
_sw('def e9():','def e9_bear():'); _sw("box_(4.6,.1,6.1,(0,YT+.05,.85),tb,0)","bear_table(tb,YT)"); _sw("im=[n_ for n_ in t.nodes if n_.type=='TEX_IMAGE'][0];","im=[n_ for n_ in t.nodes if n_.type=='TEX_IMAGE'][0]; im.image=bpy.data.images.load(OS_.path.abspath('s3/t/teamB-bear-c.jpg'));"); exec(_src)
def bear_table(tb,YT):
    t=tb.node_tree; A=t.nodes.new; L=t.links; q=t.nodes['Principled BSDF']; uv=[n for n in t.nodes if n.type=='TEX_IMAGE'][0].inputs[0].links[0].from_socket
    m=A('ShaderNodeTexImage'); m.image=bpy.data.images.load(OS_.path.abspath('s3/t/teamB-bear-m.png')); m.image.colorspace_settings.name='Non-Color'; L.new(uv,m.inputs[0]) # scratched wood has lost its varnish
    c=A('ShaderNodeMapRange'); c.inputs[3].default_value=.22; c.inputs[4].default_value=0; L.new(m.outputs[0],c.inputs[0]); L.new(c.outputs[0],q.inputs['Coat Weight'])
    old=q.inputs['Roughness'].links[0].from_socket; mx=A('ShaderNodeMix'); mx.inputs[3].default_value=.92; L.new(m.outputs[0],mx.inputs[0]); L.new(old,mx.inputs[2]); L.new(mx.outputs[0],q.inputs['Roughness'])
    Hh=np.load('s3/t/teamB-bear-h.npy'); hh,ww=Hh.shape; x0,x1,z0,z1,st=-1.30,2.12,-2.20,3.45,.0029; xs=np.arange(x0,x1,st); zs=np.arange(z0,z1,st); X,Z=np.meshgrid(xs,zs); u=(X+2.3)/4.6*(ww-1); v=(3.9-Z)/6.1*(hh-1); iu,iv=u.astype(int).clip(0,ww-2),v.astype(int).clip(0,hh-2); fu,fv=u-iu,v-iv; h_=(Hh[iv,iu]*(1-fu)+Hh[iv,iu+1]*fu)*(1-fv)+(Hh[iv+1,iu]*(1-fu)+Hh[iv+1,iu+1]*fu)*fv
    ny,nx=X.shape; co=np.stack([X,-.05-h_,Z-.85],-1).reshape(-1,3).astype(np.float32); i=(np.arange(ny-1)[:,None]*nx+np.arange(nx-1)[None]).ravel(); F=np.stack([i,i+1,i+nx+1,i+nx],1).ravel().astype(np.int32); nf=len(i); me=bpy.data.meshes.new('bear'); me.vertices.add(len(co)); me.vertices.foreach_set('co',co.ravel()); me.loops.add(nf*4); me.loops.foreach_set('vertex_index',F); me.polygons.add(nf); me.polygons.foreach_set('loop_start',np.arange(nf,dtype=np.int32)*4); me.polygons.foreach_set('loop_total',np.full(nf,4,np.int32)); me.polygons.foreach_set('use_smooth',np.ones(nf,bool)); me.update(); me.materials.append(tb); o=bpy.data.objects.new('bear',me); C.objects.link(o); o.location=(0,YT+.05,.85)
    box_(9,.1,12,(0,YT+.12,.85),tb,0)
    # shavings that came off under the nails: they lie where the wood is open, never on tape or ticket
    rn=random.Random(77); sv=[mat('bsv%d'%k,hexc(c),.85) for k,c in enumerate(('#e6bd86','#c9965a','#f0d2a4'))]; bm=[bmesh.new() for _ in sv]; n=0
    while n<40:
        x,z=rn.uniform(-1.1,1.95),rn.uniform(-2.0,3.3); a_,b_=int((3.9-z)/6.1*hh),int((x+2.3)/4.6*ww)
        if Hh[a_,b_]>-.006 or (-.97<x<1.0 and -.06<z<2.0) or (-.68<x<1.32 and -1.06<z<-.06) or (.90<x<1.72 and .62<z<2.10) or (-.85<x<1.2 and 1.8<z<2.68): continue
        n+=1; L_=rn.uniform(.012,.060)*(1 if rn.random()<.8 else 1.7); w_=rn.uniform(.0025,.0060); a=rn.gauss(math.pi/2,.7); cu=rn.uniform(0,.5)*L_; x+=rn.gauss(0,.03); z+=rn.gauss(0,.03); B=rn.choice(bm); R_=[]; tl=rn.uniform(-.35,.35)
        for k in range(6): t_=k/5; ww_=w_*(.35+.65*math.sin(math.pi*min(1,t_*.9+.1))); dx,dz=math.cos(a+tl*t_)*L_*(t_-.5),math.sin(a+tl*t_)*L_*(t_-.5); y=YT-.0045-cu*(2*t_-1)**2; nx_,nz_=-math.sin(a),math.cos(a); R_.append((B.verts.new((x+dx+nx_*ww_,y-.001,z+dz+nz_*ww_)),B.verts.new((x+dx-nx_*ww_,y+.001,z+dz-nz_*ww_))))
        for k in range(5): B.faces.new((R_[k][0],R_[k][1],R_[k+1][1],R_[k+1][0]))
    for b,m_ in zip(bm,sv): o=obj('shv',b,[m_]); md=o.modifiers.new('s','SOLIDIFY'); md.thickness=.0016
def i9():
    globals()['N']='e9'; globals()['e9']=e9_bear; e9_() # same camera, same things, same light as the picture he knows
LIFT.update(i2=55,i3=85); TOPS.update(i1=.255,i2=.27,i3=.265)
E_LIST=dict(i1=('fatherland',4,-4,(42,(1,1,1)),1),i2=('wildwood',4,6,(44,(1,.95,.88)),-1),i3=('coyote-vs-acme',4,-3,(36,(1,.96,.90)),-1))
for _n_,(_s,_v,_r,_k,_d) in E_LIST.items(): globals()[_n_]=_e(globals()[_n_],_s,_v,_r,_k,sink=None if _n_=='i2' else 0,side=_d)
# --- All of a Sudden, option 2 ---
TA_SEEN=set()
def tA_done(): TA_SEEN.update(o.name for o in bpy.data.objects) # what was there before the ticket
def tA_layer(n,c0,c1,c2,rough=(.28,.62),metal=.6,sc=1.0,edge='#c9bccf',kind=None,cell=(.014,.014),scr_=.30): # metal that has been used: stains, grain, scratches, dirt in the corners, bare edges
    m=mat(n,hexc(c1),.4,metal,Specular_IOR_Level=.5); t,A,L,q,co,noise,ramp,mixc,math_,bmp=nodes_(m); ge=A('ShaderNodeNewGeometry'); P=ge.outputs['Position']
    big=noise(2.3*sc,7,.6,.4,P); fine=noise(38*sc,6,.6,0,P); col=ramp(big,(.32,hexc(c0)),(.50,hexc(c1)),(.70,hexc(c2))); col=mixc(ramp(fine,(.35,(.62,.62,.62,1)),(.65,(1.18,1.18,1.18,1))),(0,0,0,1),col) if 0 else mixc(.55,col,ramp(fine,(.35,(.45,.45,.45,1)),(.65,(1,1,1,1))),'MULTIPLY')
    mp=A('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(3*sc,90*sc,60*sc); mp.inputs['Rotation'].default_value=(0,0,.5); L(P,mp.inputs[0]); sc_=noise(1.0,3,.5,.6,mp.outputs[0]); scr=ramp(sc_,(.66,(0,0,0,1)),(.72,(1,1,1,1))); col=mixc(math_('MULTIPLY',scr,scr_),col,hexc(edge))
    bv=A('ShaderNodeBevel'); bv.samples=4; bv.inputs[0].default_value=.008; dt=A('ShaderNodeVectorMath'); dt.operation='DOT_PRODUCT'; L(bv.outputs[0],dt.inputs[0]); L(ge.outputs['True Normal'],dt.inputs[1]); wear=ramp(dt.outputs['Value'],(.90,(1,1,1,1)),(.985,(0,0,0,1))); col=mixc(math_('MULTIPLY',math_('MULTIPLY',wear,ramp(noise(21,5,.6,0,P),(.42,(0,0,0,1)),(.56,(1,1,1,1)))),.75),col,hexc(edge))
    ao=A('ShaderNodeAmbientOcclusion'); ao.samples=4; ao.inputs['Distance'].default_value=.05; col=mixc(.8,col,ramp(ao.outputs['AO'],(.25,(.16,.14,.17,1)),(.85,(1,1,1,1))),'MULTIPLY'); h_=fine; nrm=bmp(fine,.0012); nrm=bmp(sc_,.0006,nrm)
    if kind: # perforated sheet, or a row of drives
        m2=A('ShaderNodeMapping'); m2.inputs['Scale'].default_value=(1/cell[0],0,1/cell[1]); L(co.outputs['Object'],m2.inputs[0]); vo=A('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=1; vo.inputs['Randomness'].default_value=0; vo.distance='EUCLIDEAN' if kind=='perf' else 'CHEBYCHEV'; L(m2.outputs[0],vo.inputs['Vector']); d=vo.outputs['Distance']; hole=ramp(d,(.30,(1,1,1,1)),(.36,(0,0,0,1))) if kind=='perf' else ramp(d,(.42,(0,0,0,1)),(.455,(1,1,1,1))); col=mixc(hole,col,(.004,.003,.006,1)); nrm=bmp(math_('SUBTRACT',1,hole),.004,nrm)
    L(col,q.inputs['Base Color']); L(nrm,q.inputs['Normal']); mr=A('ShaderNodeMapRange'); mr.inputs[1].default_value=.35; mr.inputs[2].default_value=.65; mr.inputs[3].default_value=rough[0]; mr.inputs[4].default_value=rough[1]; L(noise(5*sc,7,.65,.8,P),mr.inputs[0]); L(mr.outputs[0],q.inputs['Roughness']); return m
def tA_rubber(n,c): # a cable: dull skin, grey dust on top, small shine where hands have been
    m=mat(n,hexc(c),.42); t,A,L,q,co,noise,ramp,mixc,math_,bmp=nodes_(m); ge=A('ShaderNodeNewGeometry'); P=ge.outputs['Position']; a=hexc(c); col=ramp(noise(6,6,.6,0,P),(.34,tuple(v*.62 for v in a[:3])+(1,)),(.52,a),(.70,tuple(min(1,v*1.18+.012) for v in a[:3])+(1,))); sp=A('ShaderNodeSeparateXYZ'); L(ge.outputs['Normal'],sp.inputs[0]); du=math_('MULTIPLY',ramp(sp.outputs['Z'],(.45,(0,0,0,1)),(1,(1,1,1,1))),ramp(noise(26,8,.7,0,P),(.44,(0,0,0,1)),(.66,(1,1,1,1)))); col=mixc(math_('MULTIPLY',du,.38),col,hexc('#9a8f9c')); ao=A('ShaderNodeAmbientOcclusion'); ao.samples=4; ao.inputs['Distance'].default_value=.06; col=mixc(.7,col,ramp(ao.outputs['AO'],(.2,(.25,.22,.27,1)),(.8,(1,1,1,1))),'MULTIPLY'); L(col,q.inputs['Base Color']); mr=A('ShaderNodeMapRange'); mr.inputs[3].default_value=.24; mr.inputs[4].default_value=.62; L(noise(11,6,.6,0,P),mr.inputs[0]); L(mr.outputs[0],q.inputs['Roughness']); L(bmp(noise(120,3,.6,0,P),.0006),q.inputs['Normal']); return m
def i2a(): # All of a Sudden: the bank of the Seine where the two sit after the play; the sun goes down behind a low stone bridge, in the colours of the ticket
    world(.022,(.62,.62,1)); rn=random.Random(8); nr=np.random.default_rng(2)
    r2=random.Random(41); lightsheet('s3/t/teamB-sd-dusk.png',22,11,(-1.0,24,4.95),1.0); cloudsheet('s3/t/teamB-sd-duskcl.png',24,9,(0,23.8,6.3)); cloudsheet('s3/t/teamB-sd-umist0.png',26,3.4,(0,21,.55)); cloudsheet('s3/t/teamB-sd-umist1.png',20,1.9,(.5,13,.16)); cloudsheet('s3/t/teamB-sd-umist0.png',13,.95,(-.8,6.5,-.08)); [setattr(o,'visible_glossy',False) for o in bpy.data.objects if o.name.startswith('s3/t/teamB-sd-umist')]
    lightsheet('s3/t/teamB-sd-duskpud.png',7.5,3.9,(.1,1.92,2.55),2.6); q=[o for o in bpy.data.objects if o.name.startswith('s3/t/teamB-sd-duskpud')][-1]; q.visible_camera=False; q.visible_diffuse=False # what the puddles on the deck see
    nx,ny=300,520; x=np.linspace(-9,9,nx); y=1.75+22.1*np.linspace(0,1,ny)**1.6; X,Y=np.meshgrid(x,y); Z=-.42+.0042*np.sin(Y*5+1.4*np.sin(X*1.1)+.5*np.sin(X*3.1))+.0026*np.sin(Y*11+2*np.sin(X*.7+Y*.3))+.0016*np.sin(X*5+Y*3); wa=mat('tA_sein',hexc('#05070f'),.07,IOR=1.33); bump(wa,4,.0045,3); field(X,Y,Z,wa)
    sd_quay(); sd_bridge()
    ir=tA_layer('tA_iron','#241a1c','#3d2c2a','#5d4138',(.45,.75),.5,2.0,'#8d6a58')
    for xr in(-1.72,1.62): # iron ring in its eye
        box_(.13,.13,.014,(xr,1.64,.137),ir,.004); wire([(xr+.05*math.cos(a),1.64,.15+.05*math.sin(a)) for a in [k_*math.pi/8 for k_ in range(9)]],.012,ir); q=wire([(xr+.085*math.cos(a),1.60+.030*math.sin(a),.155+.072*math.sin(a)-.055) for a in [k_*2*math.pi/20 for k_ in range(20)]],.0125,ir,True)
    rp=tA_rubber('tA_rope','#8a7a72'); bump(rp,70,.004,4) if 0 else None
    def rope(P,R): # three strands laid round each other
        P=np.array(P,float); u=np.linspace(0,1,len(P)); n_=420; U=np.linspace(0,1,n_); Q=np.stack([np.interp(U,u,P[:,k_]) for k_ in range(3)],1)
        for _ in range(40): Q[1:-1]=(Q[:-2]+2*Q[1:-1]+Q[2:])/4
        T_=np.gradient(Q,axis=0); ln=np.linalg.norm(T_,axis=1); T_/=ln[:,None]; s_l=np.cumsum(ln); a1=np.cross(T_,[0,0,1.]); a1/=np.linalg.norm(a1,axis=1)[:,None]+1e-9; a2=np.cross(a1,T_)
        for k_ in range(3): ph=s_l/(R*4.6)*math.pi*.9+k_*2*math.pi/3; W_=Q+R*.52*(np.cos(ph)[:,None]*a1+np.sin(ph)[:,None]*a2); wire([tuple(w_) for w_ in W_],R*.56,rp)
    rope([(1.60,1.56,.16),(1.58,1.44,.165),(1.55,1.32,.155),(1.50,1.24,.09),(1.40,1.16,.030),(1.24,1.12,.028),(1.14,.98,.028),(1.26,.84,.028),(1.46,.86,.028),(1.58,1.00,.030),(1.52,1.14,.058),(1.34,1.18,.060),(1.20,1.04,.058),(1.30,.90,.056),(1.50,.92,.056),(1.70,.78,.030),(1.95,.72,.028),(2.3,.78,.028)],.026)
    sd_programme()
    LM={}
    def lmat(c,wet_): # veins and blade from the picture, light shines through, wet ones shine
        if (c,wet_) in LM: return LM[c,wet_]
        m=bpy.data.materials.new('tA_lf%d%d'%(c,wet_)); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); A=t.nodes.new; L=t.links.new; im=A('ShaderNodeTexImage'); im.image=bpy.data.images.load(OS_.path.abspath(f's3/t/teamB-sd-leaf{c}.png')); d1=A('ShaderNodeBsdfPrincipled'); d1.inputs['Roughness'].default_value=.16 if wet_ else .52; tl=A('ShaderNodeBsdfTranslucent'); mx=A('ShaderNodeMixShader'); mx.inputs[0].default_value=.12 if wet_ else .36; tr=A('ShaderNodeBsdfTransparent'); m2=A('ShaderNodeMixShader'); ou=A('ShaderNodeOutputMaterial'); bw=A('ShaderNodeRGBToBW'); L(im.outputs[0],bw.inputs[0]); bp=A('ShaderNodeBump'); bp.inputs['Distance'].default_value=.006; L(bw.outputs[0],bp.inputs['Height']); L(bp.outputs[0],d1.inputs['Normal']); L(im.outputs[0],d1.inputs['Base Color']); L(im.outputs[0],tl.inputs['Color']); L(d1.outputs[0],mx.inputs[1]); L(tl.outputs[0],mx.inputs[2]); L(im.outputs[1],m2.inputs[0]); L(tr.outputs[0],m2.inputs[1]); L(mx.outputs[0],m2.inputs[2]); L(m2.outputs[0],ou.inputs[0]); LM[c,wet_]=m; return m
    def leaf(x,y,k,a,c,wet_=0,tx=0,ty=0,cu=1.0): # dry ones curl up at their points, wet ones lie down
        n=34; u=np.linspace(0,1,n); U,V_=np.meshgrid(u,u); rx_,ry_=U-.5,V_-.37; rr_=np.hypot(rx_,ry_); an=np.arctan2(ry_,rx_); sd=r2.uniform(0,9); cu_=.07 if wet_ else cu; D=cu_*(.95*rr_**2.1*(1+.55*np.sin(an*3+sd)+.35*np.sin(an*5+sd*2))+.035*np.sin(U*13+sd)*rr_+.02*np.sin(V_*17+sd)*rr_); o=field((U-.5)*k,(V_-.5)*k,np.maximum(D,0)*k,lmat(c,wet_)); lay=o.data.uv_layers.new(name='u'); L_=np.zeros(len(o.data.loops),int); o.data.loops.foreach_get('vertex_index',L_); lay.data.foreach_set('uv',np.stack([U.ravel()[L_],V_.ravel()[L_]],1).ravel()); o.rotation_euler=(tx,ty,a); o.location=(x,y,.0055+k*.33*(abs(math.sin(tx))+abs(math.sin(ty)))); return o
    for x_,y_,k,a,c,w_,tx,ty,cu in( # where the wind has put them: a small drift in front on the left, some in the joints and at the foot of the tape
        (-.50,-3.06,.235,.5,0,0,.10,-.06,1.0),(-.34,-3.22,.20,2.3,1,0,-.06,.16,.9),(-.57,-3.30,.17,4.0,3,0,.05,.10,1.2),(-.22,-3.00,.15,5.2,2,0,.28,.0,1.1),(-.40,-2.88,.16,1.2,4,0,.0,-.22,1.3),(-.12,-3.44,.19,3.3,0,1,0,0,1),
        (.86,-2.74,.20,2.2,0,0,.05,-.04,.6),
        (-.96,-.34,.20,.7,0,0,.35,.1,1.0),(-.78,-.48,.17,2.6,1,0,.1,-.2,1.1),(-1.12,-.62,.18,4.4,3,0,.05,.1,1),(-1.02,.30,.16,1.5,2,0,.2,0,1),(-1.25,.9,.17,3.0,0,0,.1,.1,1),(-1.06,-1.5,.19,5.4,1,0,0,.12,1),
        (1.02,-.30,.18,2.2,1,0,.3,-.1,1),(1.14,-1.05,.19,.4,0,0,.08,.1,1),(1.00,.45,.15,3.9,3,0,.1,.2,1.1),(1.22,.2,.14,1.1,2,0,.0,.1,1)): leaf(x_,y_,k,a,c,w_,tx,ty,cu)
    e_=put(tape('all-of-a-sudden',4,.6),0,0,h/2+.006,rx=0,ry=0,rz=-19)
    lightsheet('s3/t/teamB-sd-sunpath2.png',5,5,(3.3,16.6,2.35),4.0); q=bpy.data.objects['s3/t/teamB-sd-sunpath2.png']; q.visible_camera=False; q.visible_diffuse=False # its path on the water, straight below the disc
    spot((-2.7,2.3,2.6),(-.2,0,1.1),680,'#7f98ff',50,.9,.22); spot((2.7,2.2,2.8),(.3,0,1.1),900,'#ff7fb4',50,.9,.22) # rose on the side of the sun, blue on the other
    sl=sun((-4.15/30.2,-1,-math.tan(math.radians(7.4))),5.6,.7,(1,.42,.60)); sl.name='tA_sun' # the one sun in the picture: behind on the right, just over the trees; everything throws its shadow to the front left
    l_=[soft((0,-1.2,6.5),(0,-1.4,0),5.5,185,(.56,.56,1)),soft((-2.6,-4.2,3.2),(0,-2.4,0),2.6,34,(.62,.62,1))]
    for k_,o in enumerate(l_): notfor(o,e_); o.name='tA_sky%d'%k_
    soft((-1.7,-4.9,2.9),(0,0,1.0),2.2,168,(1,.96,.94)); soft((2.9,-3.0,1.7),(.2,0,1),1.5,26,(1,.74,.82)); view(1.36,.94,11,1.2); tA_done()
def sd_stone(): # worn limestone of a river bank: shells and pits, stains, dirt and moss in the joints, wet where the water stays
    m=mat('sdq',hexc('#8d878c'),.6,Specular_IOR_Level=.5); t,A,L,q,co,noise,ramp,mixc,math_,bmp=nodes_(m); ge=A('ShaderNodeNewGeometry'); P=ge.outputs['Position']; g_=lambda v:(v,v,v,1)
    def at(n): a=A('ShaderNodeAttribute'); a.attribute_name=n; return a.outputs['Fac']
    tone,joint=at('tone'),at('joint'); sh=A('ShaderNodeCombineXYZ'); [L(math_('MULTIPLY',tone,31.0),sh.inputs[k]) for k in(0,1)]; va=A('ShaderNodeVectorMath'); va.operation='ADD'; L(P,va.inputs[0]); L(sh.outputs[0],va.inputs[1]); V=va.outputs[0] # every block comes from another place in the quarry
    big=noise(1.5,9,.62,.6,V); mid=noise(6.5,8,.62,.3,V); fine=noise(60,5,.6,0,V)
    col=ramp(big,(.30,hexc('#4d4852')),(.44,hexc('#76707a')),(.56,hexc('#978f95')),(.72,hexc('#b9b0b0'))); col=mixc(.55,col,ramp(mid,(.34,g_(.46)),(.60,g_(1))),'MULTIPLY'); col=mixc(.40,col,ramp(fine,(.34,g_(.5)),(.64,g_(1))),'MULTIPLY'); col=mixc(1,col,ramp(tone,(0,g_(.62)),(1,g_(1))),'MULTIPLY')
    v=A('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=42; L(V,v.inputs['Vector']); pt=ramp(math_('ADD',v.outputs[0],math_('MULTIPLY',noise(4,4,.5,0,V),.75)),(.47,g_(0)),(.58,g_(1))); col=mixc(.55,col,pt,'MULTIPLY') # the holes of old shells
    w=A('ShaderNodeMix'); w.data_type='VECTOR'; w.inputs[0].default_value=.20; wn=A('ShaderNodeTexNoise'); wn.inputs['Scale'].default_value=3; wn.inputs['Detail'].default_value=7; L(V,wn.inputs['Vector']); L(V,w.inputs[4]); L(wn.outputs[1],w.inputs[5]); ve=A('ShaderNodeTexVoronoi'); ve.feature='DISTANCE_TO_EDGE'; ve.inputs['Scale'].default_value=1.6; L(w.outputs[1],ve.inputs['Vector']); ck=mixc(ramp(noise(1.1,3,.5,0,V),(.50,g_(1)),(.58,g_(0))),ramp(ve.outputs[0],(0,g_(.05)),(.008,g_(.6)),(.018,g_(1))),g_(1)); col=mixc(.85,col,ck,'MULTIPLY')
    dirt=ramp(math_('ADD',joint,math_('MULTIPLY',math_('SUBTRACT',mid,.5),.9)),(.30,g_(0)),(.85,g_(1))); col=mixc(math_('MULTIPLY',dirt,.82),col,hexc('#241f29')); col=mixc(math_('MULTIPLY',math_('MULTIPLY',dirt,ramp(noise(2.1,5,.6,0,P),(.50,g_(0)),(.60,g_(1)))),.8),col,hexc('#39442f')) # moss
    pu=noise(1.25,5,.52,.6,P); wt=ramp(pu,(.45,g_(0)),(.56,g_(1))); po=ramp(pu,(.575,g_(0)),(.595,g_(1))); col=mixc(math_('MULTIPLY',wt,.78),col,(.36,.34,.40,1),'MULTIPLY'); L(col,q.inputs['Base Color'])
    ro=math_('ADD',math_('MULTIPLY',mid,.35),.42); ro=math_('SUBTRACT',ro,math_('MULTIPLY',wt,.32)); ro=math_('MAXIMUM',math_('SUBTRACT',ro,math_('MULTIPLY',po,.6)),.03); L(ro,q.inputs['Roughness'])
    n=bmp(mid,.016); n=bmp(pt,.007,n); n=bmp(ck,.012,n); n=bmp(fine,.0035,n); mn=A('ShaderNodeMix'); mn.data_type='VECTOR'; L(math_('MULTIPLY',po,.96),mn.inputs[0]); L(n,mn.inputs[4]); L(ge.outputs['Normal'],mn.inputs[5]); L(mn.outputs[1],q.inputs['Normal']); return m
def sd_fb(X,Y,f,sd,n=5): # soft noise over the plane
    rg=np.random.default_rng(sd); g=np.zeros_like(X); a=1;t=0
    for k in range(n):
        T=rg.random((97,97)); x,y=(X*f*2**k)%96,(Y*f*2**k)%96; i,j=x.astype(int),y.astype(int); u,v=x-i,y-j; u,v=u*u*(3-2*u),v*v*(3-2*v); g+=a*((T[j,i]*(1-u)+T[j,i+1]*u)*(1-v)+(T[j+1,i]*(1-u)+T[j+1,i+1]*u)*v); t+=a; a*=.55
    return g/t
def sd_attr(o,**k):
    for n,v in k.items(): o.data.attributes.new(n,'FLOAT','POINT').data.foreach_set('value',np.asarray(v,float).ravel())
def sd_quay(): # large slabs laid in courses along the river, worn round at their edges; coping stones on the rim
    st=sd_stone(); rn=random.Random(12); ys=[-5.2,-4.05,-3.02,-2.18,-1.05,.66,1.36]; x=np.arange(-4.2,4.2,.0125); y=np.arange(-5.1,1.37,.0125); X,Y=np.meshgrid(x,y); D=np.full_like(X,9.); T=np.zeros_like(X); Z=np.zeros_like(X); wob=(sd_fb(X,Y,2.2,5)-.5)*.030; wob2=(sd_fb(X,Y,2.2,9)-.5)*.030; chip=sd_fb(X,Y,5.5,21); J=[]
    for r in range(len(ys)-1):
        x0=-4.9+rn.uniform(0,.8); xs=[x0]
        while xs[-1]<4.9: xs.append(xs[-1]+rn.uniform(1.25,2.05)*(1.0 if r!=3 else .85))
        if r==4: xs=[-5.6,-3.1,-1.42,1.36,2.9,4.6,6] # one great slab under the tape
        row=(Y+wob>=ys[r])&(Y+wob<ys[r+1]); dy=np.minimum(Y+wob-ys[r],ys[r+1]-Y-wob)
        for a_,b_ in zip(xs[:-1],xs[1:]):
            M=row&(X+wob2>=a_)&(X+wob2<b_); d=np.minimum(dy,np.minimum(X+wob2-a_,b_-X-wob2)); D[M]=d[M]; tn=rn.random(); T[M]=tn; J.append((a_,ys[r],ys[r+1])); flat=r==4 and a_==-1.42
            if not flat: Z[M]+=(rn.uniform(-.007,-.001)+rn.uniform(-.003,.003)*(X[M]-(a_+b_)/2))
    ed=np.clip(1-D/(.030+.060*np.clip(chip-.50,0,1)*2.4),0,1); Z-=.050*ed**2.0; Z-=.030*np.clip(1-D/.011,0,1); Z+=(sd_fb(X,Y,1.3,33)-.5)*.006*np.where((np.abs(X)<1.5)&(Y>-1.1)&(Y<.7),.25,1)
    o=field(X,Y,Z-.0015,st); sd_attr(o,tone=T,joint=np.clip(1-D/.085,0,1))
    x_=-4.6
    for L9 in(2.35,1.95,2.75,2.25): o=box_(L9-.012,.40,.20,(x_+L9/2,1.565,.032+rn.uniform(-.006,.006)),st,.034,None,5); o.rotation_euler=(rn.uniform(-.006,.006),rn.uniform(-.004,.004),rn.uniform(-.004,.004)); sd_attr(o,tone=[rn.uniform(.5,1)]*len(o.data.vertices),joint=[0]*len(o.data.vertices)); x_+=L9
    gt=mat('sdgrit',hexc('#6d6570'),.85); ms=mat('sdmoss',hexc('#46553a'),.9); G=[];Q=[]
    for _ in range(1100):
        r=rn.randint(1,len(ys)-1); a=rn.uniform(-3,3); b=ys[r]+rn.gauss(0,.05)
        if rn.random()<.4: a_,y0,y1=rn.choice(J); a=a_+rn.gauss(0,.04); b=rn.uniform(y0,y1)
        if abs(a)<1.2 and -.6<b<.5 or b>1.3: continue
        G.append((a,b,-.004,rn.uniform(.0016,.0062)))
    for _ in range(2600): # moss and small grass stand in the joints, in tufts
        r=rn.choice((1,2,3,4,5)); c_=math.sin(r*7.3+3)*1.2+rn.choice((-1.6,.2,1.9)); a=c_+rn.gauss(0,.22); b=ys[r]+rn.gauss(0,.010); h_=rn.uniform(.008,.034); w_=.0022; lx,ly=rn.gauss(0,.012),rn.gauss(0,.012); z0=-.045; Q.append([(a-w_,b,z0),(a+w_,b,z0),(a+lx+.0005,b+ly,h_-.01),(a+lx-.0005,b+ly,h_-.01)])
    dots(G,gt,1); quads(np.array(Q),ms)
SD_P,SD_Y=1.47,17.0
def sd_bridge(): # a low stone bridge of five centuries: arches, a ring of wedge stones, cornice, parapet, round cutwaters, and its lamps just lit
    g=bpy.data.objects.new('sdbr',None); C.objects.link(g); g.location=(-5.45,SD_Y,-.42); rn=random.Random(4); P_=SD_P; hw=.555; zs,cr,top=.16,.84,1.18
    def stone(n,c,e):
        m=aged(n,c,2.4,(.7,.95),worn=.25,edge='#c9a9c4',bev=0,cracks=0,pits=.35,deep=.02,dust=0,ao=.22); q=m.node_tree.nodes['Principled BSDF']; t=m.node_tree; lk=q.inputs['Base Color'].links[0].from_socket; A=t.nodes.new; L=t.links.new
        if e<.5: pass
        L(lk,q.inputs['Emission Color']); q.inputs['Emission Strength'].default_value=e; return m,lk,A,L,q
    c=('#3a3a66','#50507f','#686695','#8480ab','#a79cc0'); mw,lk,A,L,q=stone('sdw1',c,.30); mr=stone('sdw2',('#45436f','#5d5b8a','#77739f','#948db4','#b6a9c8'),.34)[0]; un=stone('sdw3',('#1b1c3c','#24264c','#30325c','#3e3f6c','#504e7c'),.22)[0]
    co=A('ShaderNodeTexCoord'); sp=A('ShaderNodeSeparateXYZ'); L(co.outputs['Object'],sp.inputs[0]); cb=A('ShaderNodeCombineXYZ'); L(sp.outputs[0],cb.inputs[0]); L(sp.outputs[2],cb.inputs[1]); br=A('ShaderNodeTexBrick'); L(cb.outputs[0],br.inputs['Vector']) # the courses of the wall
    for k,v in(('Color1',(1,1,1,1)),('Color2',(.74,.74,.78,1)),('Mortar',(.40,.40,.46,1)),('Scale',1.0),('Mortar Size',.007),('Brick Width',.20),('Row Height',.085),('Bias',0)): br.inputs[k].default_value=v
    mx=A('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; L(lk,mx.inputs[6]); L(br.outputs[0],mx.inputs[7]); L(mx.outputs[2],q.inputs['Base Color']); L(mx.outputs[2],q.inputs['Emission Color'])
    arch=lambda u: zs+(cr-zs)*math.sqrt(max(0,1-(u/hw)**2)); V=[];F=[];M=[]
    def quad(a,b,c_,d,k): i=len(V); V.extend((a,b,c_,d)); F.append((i,i+1,i+2,i+3)); M.append(k)
    US=[-P_/2,-hw-.0001]+[hw*math.sin(a) for a in np.linspace(-math.pi/2,math.pi/2,33)]+[hw+.0001,P_/2]
    for k in range(-1,9): # bays; pier k stands at k*P
        xc=(k+.5)*P_
        for u0,u1 in zip(US[:-1],US[1:]):
            f=lambda u:-.3 if abs(u)>hw else arch(u); a0,a1=(f(u0),f(u1)) if abs(u0)<=hw and abs(u1)<=hw else (-.3,-.3)
            quad((xc+u0,0,a0),(xc+u1,0,a1),(xc+u1,0,top),(xc+u0,0,top),0)
            if a0>-.3: quad((xc+u0,0,a0),(xc+u0,1.3,a0),(xc+u1,1.3,a1),(xc+u1,0,a1),1)
        for s in(-1,1): quad((xc+s*hw,0,-.3),(xc+s*hw,1.3,-.3),(xc+s*hw,1.3,zs),(xc+s*hw,0,zs),1)
        n=13
        for j in range(n): # wedge stones round the arch
            t0,t1=[math.pi*(j+e_)/n for e_ in(.03,.97)]; w_=.092 if j!=n//2 else .125; p=lambda t,r:(xc-(hw+r)*math.cos(t),zs+(cr-zs+r)*math.sin(t)); a,b,c_,d=p(t0,0),p(t1,0),p(t1,w_),p(t0,w_); y0=-.022-rn.uniform(0,.006); quad((a[0],y0,a[1]),(d[0],y0,d[1]),(c_[0],y0,c_[1]),(b[0],y0,b[1]),2); [quad((e0[0],y0,e0[1]),(e1[0],y0,e1[1]),(e1[0],.01,e1[1]),(e0[0],.01,e0[1]),2) for e0,e1 in((a,b),(b,c_),(c_,d),(d,a))]
    me=bpy.data.meshes.new('sdbr'); me.from_pydata(V,[],F); [me.materials.append(m_) for m_ in(mw,un,mr)]; me.polygons.foreach_set('material_index',M); o=bpy.data.objects.new('sdbrw',me); C.objects.link(o); o.parent=g
    W_=10*P_; mid=3.5*P_
    def b(x,y,z,loc,m): o=box_(x,y,z,loc,m,.010); o.parent=g; return o
    b(W_,1.50,.050,(mid,.65,top+.02),mr); b(W_,.10,.17,(mid,.02,top+.125),mw); b(W_,.15,.035,(mid,.02,top+.225),mr); b(W_,1.2,.03,(mid,.7,top+.03),un)
    gl=shine((1,.80,.56,1),9.0); ir=mat('sdlp',hexc('#15162c'),.5)
    for k in range(-1,10): # cutwaters, with a half cap; a small balcony above each, a lamp on it
        x=k*P_; e=lathe([(.155,-.3),(.155,.62),(.175,.63),(.175,.665),(.10,.74),(0,.79)],mr,(x,-.005,0),40); e.parent=g; e=lathe([(0,top-.16),(.07,top-.13),(.15,top-.01),(.165,top+.02),(.165,top+.21),(.18,top+.215),(.18,top+.245),(0,top+.246)],mr,(x,0,0),40); e.parent=g
        z=top+.246; e=lathe([(.050,z),(.050,z+.03),(.026,z+.05),(.020,z+.10),(.016,z+.33),(.030,z+.345),(.040,z+.365),(0,z+.366)],ir,(x,0,0),24); e.parent=g; e=lathe([(.078*math.sin(a)+1e-4,z+.435-.078*math.cos(a)) for a in np.linspace(0,math.pi,20)],gl,(x,0,0),32); e.parent=g; e=lathe([(.045,z+.505),(.030,z+.520),(.008,z+.530),(.006,z+.56),(0,z+.561)],ir,(x,0,0),20); e.parent=g
        l=bpy.data.lights.new('sdl','POINT'); l.energy=5.0; l.color=(1,.62,.34); l.shadow_soft_size=.06; lo=bpy.data.objects.new('sdl%d'%k,l); C.objects.link(lo); lo.parent=g; lo.location=(x,-.24,z+.40); lo.visible_glossy=False; lo.visible_camera=False
def sd_programme(): # the little theatre programme she was given: folded once, its cover stands open a finger, one corner lies wet and flat on the stone
    g=bpy.data.objects.new('sdpg',None); C.objects.link(g); g.location=(.33,-3.06,.004); g.rotation_euler=(0,0,math.radians(-68)); w_,h_=.58,.82; n,m9=44,60; U,V_=np.meshgrid(np.linspace(0,1,n),np.linspace(0,1,m9))
    fr=bpy.data.materials.new('sdprog'); fr.use_nodes=True; t=fr.node_tree; A=t.nodes.new; L=t.links.new; q=t.nodes['Principled BSDF']; q.inputs['Roughness'].default_value=.42; im=A('ShaderNodeTexImage'); im.image=bpy.data.images.load(OS_.path.abspath('s3/t/teamB-sd-prog.png')); ge=A('ShaderNodeNewGeometry'); mx=A('ShaderNodeMix'); mx.data_type='RGBA'; L(ge.outputs['Backfacing'],mx.inputs[0]); L(im.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=hexc('#d9d0d6'); L(mx.outputs[2],q.inputs['Base Color'])
    pg=mat('sdpage',hexc('#dcd3d8'),.75)
    wet=np.clip(1.5*U+1.6*(1-V_)-1.95,0,1) # the corner that lies in the water
    wave=.010*np.sin(V_*7+1)*U**2+.006*np.sin(V_*15+U*4)*U**2
    for k,(a,m_) in enumerate(((.0,pg),(.016,pg),(.030,pg),(.050,pg),(.150,fr))):
        Z=.003+k*.0032+(a*(U**1.35)*(.55+.75*V_)+wave*(.25+k*.25))*(1-wet*.93); X=(U-.5)*w_-(Z-.003)*.18*U; o=field(X+(.004*k if k<4 else 0),(V_-.5)*h_*(1-(.006 if k<4 else 0)),Z,m_); o.parent=g
        lay=o.data.uv_layers.new(name='u'); L_=np.zeros(len(o.data.loops),int); o.data.loops.foreach_get('vertex_index',L_); lay.data.foreach_set('uv',np.stack([U.ravel()[L_],V_.ravel()[L_]],1).ravel()); s=o.modifiers.new('s','SOLIDIFY'); s.thickness=.0016
def sd_place(f): # the picture is framed last: then the bridge goes to its place in it
    def g():
        f(); from bpy_extras.object_utils import world_to_camera_view as wv
        bpy.context.view_layer.update(); S.render.resolution_x,S.render.resolution_y=1080,1920; o=bpy.data.objects['sdbr']; X_=lambda x,y,z:(lambda p:(round(p.x*480,1),round((1-p.y)*853,1)))(wv(S,S.camera,Vector((x,y,z)))); lo,hi=-14.,14.
        for _ in range(40):
            m_=(lo+hi)/2
            if X_(m_,SD_Y,0)[0]<10: lo=m_
            else: hi=m_
        o.location.x=lo; print('pier',[X_(lo+k*SD_P,SD_Y,-.42) for k in range(7)],'parapet',X_(lo,SD_Y,1.0),'globe',X_(lo,SD_Y,1.44)); p=bpy.data.objects['sdpg']; bpy.context.view_layer.update(); print('programme',[X_(*(p.matrix_world@Vector((a,b,0)))) for a in(-.29,.29) for b in(-.41,.41)])
        for o in bpy.data.objects:
            if o.name not in TA_SEEN and o.type!='LIGHT': o.visible_glossy=False # nothing mirrors the ticket
    return g
LIFT.update(i2a=104); TOPS.update(i2a=.20)
i2a=sd_place(_e(i2a,'all-of-a-sudden',4,5,(46,(1,.95,.90)),sink=0,side=-1))
