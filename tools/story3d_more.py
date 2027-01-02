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
def haze(x,y,z,loc,dens,col=(1,1,1),an=.35,noise=0): # air you can see
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.scale(bm,vec=(x,y,z),verts=bm.verts); m=bpy.data.materials.new('hz'); m.use_nodes=True; t=m.node_tree; A=t.nodes.new; out=[n for n in t.nodes if n.type=='OUTPUT_MATERIAL'][0]; [t.nodes.remove(n) for n in list(t.nodes) if n.type=='BSDF_PRINCIPLED']; v=A('ShaderNodeVolumeScatter'); v.inputs['Color'].default_value=(*col,1); v.inputs['Density'].default_value=dens; v.inputs['Anisotropy'].default_value=an
    if noise: nz=A('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=noise; nz.inputs['Detail'].default_value=5; co=A('ShaderNodeTexCoord'); t.links.new(co.outputs['Object'],nz.inputs['Vector']); mr=A('ShaderNodeMapRange'); mr.inputs[1].default_value=.38; mr.inputs[2].default_value=.68; mr.inputs[3].default_value=dens*.15; mr.inputs[4].default_value=dens*2.2; t.links.new(nz.outputs[0],mr.inputs[0]); t.links.new(mr.outputs[0],v.inputs['Density'])
    t.links.new(v.outputs[0],out.inputs['Volume']); o=obj('haze',bm,[m],False); o.location=loc; S.cycles.volume_step_rate=2; S.cycles.volume_max_steps=128; S.cycles.volume_bounces=1; return o
def spot(a,b,e,col,ang=16,bl=.25,r=.05):
    l=bpy.data.lights.new('sp','SPOT'); l.energy=e; l.color=col if not isinstance(col,str) else hexc(col)[:3]; l.spot_size=math.radians(ang); l.spot_blend=bl; l.shadow_soft_size=r; o=bpy.data.objects.new('sp',l); C.objects.link(o); o.location=a; o.rotation_euler=(Vector(b)-Vector(a)).to_track_quat('-Z','Y').to_euler(); return o
def g1(): # Club Kid: the floor at four in the morning; the light of the poster comes through the smoke behind the tape
    world(.012,(.5,.4,.8)); rn=random.Random(6); fl=mat('fl',(.010,.008,.014,1),.13,Coat_Weight=.6,Coat_Roughness=.05); t=fl.node_tree; nz=t.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=1.7; nz.inputs['Detail'].default_value=7; mr=t.nodes.new('ShaderNodeMapRange'); mr.inputs[3].default_value=.05; mr.inputs[4].default_value=.34; co=t.nodes.new('ShaderNodeTexCoord'); t.links.new(co.outputs['Object'],nz.inputs['Vector']); t.links.new(nz.outputs[0],mr.inputs[0]); t.links.new(mr.outputs[0],t.nodes['Principled BSDF'].inputs['Roughness'])
    box_(30,30,.1,(0,6,-.05),fl,0); wl=mat('wl',(.02,.016,.026,1),.7); box_(30,.2,12,(0,12,5),wl,0)
    haze(13,13.5,7.5,(0,4.9,3.7),.085,an=.5,noise=.55)
    RAY=['#ffd21f','#ff8a2a','#ff4f4a','#ff3fa4','#b04bff','#4a5cff','#19c9a4','#ffd21f','#ff6a3d']
    for k,c in enumerate(RAY): # a fan that opens behind the tape
        a=math.radians(-74+k*18.5); spot((.10+.32*math.sin(a),4.4,1.15+.25*math.cos(a)),(6.5*math.sin(a)*.72,-1.4,1.15+5.6*math.cos(a)),13000,c,17,.45,.03)
    tr=mat('tr',(.02,.02,.022,1),.4,.6)
    for z in(4.15,4.45): box_(12,.05,.05,(0,3.2,z),tr,0)
    for k in range(24): o=box_(.03,.03,.44,(-6+k*.52,3.2,4.3),tr,0); o.rotation_euler=(0,.8 if k%2 else -.8,0)
    facets(.40,60,32,mat('mir',(.95,.95,.97,1),.04,1),(.50,1.1,2.62)); box_(.012,.012,1.2,(.50,1.1,3.6),tr,0); spot((-2.4,-1.0,4.6),(.50,1.1,2.62),2600,'#fff2d8',14,.2,.02); spot((3.0,-.6,4.2),(.50,1.1,2.62),1500,'#ff5fb0',14,.2,.02)
    for _ in range(170): # the specks the ball throws around
        x,y=rn.uniform(-3.6,3.6),rn.uniform(-1.6,7); 
        if abs(x)<.95 and y<.5: continue
        bm=bmesh.new(); bmesh.ops.create_circle(bm,cap_ends=True,segments=20,radius=rn.uniform(.018,.040)); bmesh.ops.scale(bm,vec=(1,rn.uniform(1.0,1.9),1),verts=bm.verts); o=obj('sk',bm,[one('spk%d'%(_%4),lambda: shine(hexc(('#fff1c9','#ffc6e4','#ffe08a','#cfd6ff')[_%4]),1.6))]); o.location=(x,y,.004); o.rotation_euler=(0,0,rn.uniform(0,3))
    Q={c:[] for c in('#ffd21f','#ff3fa4','#e9e6f2','#b04bff','#ff8a2a')}
    for i in range(420): # what is left of the party on the floor
        x,y=rn.uniform(-3,3),rn.uniform(-2.6,4.5); a=rn.uniform(0,3.14); u,w_=rn.uniform(.014,.030),rn.uniform(.007,.013); ca,sa=math.cos(a),math.sin(a); z=.006+.010*rn.random(); Q[rn.choice(list(Q))].append([(x-u*ca+w_*sa,y-u*sa-w_*ca,z),(x+u*ca+w_*sa,y+u*sa-w_*ca,z+.008),(x+u*ca-w_*sa,y+u*sa+w_*ca,z+.008),(x-u*ca-w_*sa,y-u*sa+w_*ca,z)])
    for c,q in Q.items(): quads(q,mat('cf'+c,hexc(c),.35,.3))
    put(tape('club-kid',4,.6),0,0,h/2,rz=-19); soft((-2.4,-4.4,3.0),(0,0,1),1.8,185,(1,.95,.92)); soft((2.8,-2.8,1.4),(0,0,.9),1.2,30,hexc('#ff5fb0')[:3]); cam((.25,-6.2,.95),(0,0,1.0),50,roll=-3)
def cloth(P0,P1,z0,z1,pinch,m,n=180,k=60): # a curtain tied to the side
    V=[]
    for j in range(k+1):
        t=j/k; z=z1+(z0-z1)*t; pu=math.exp(-((t-.60)/.16)**2); row=[]
        for i in range(n+1):
            u=i/n; w_=1-pinch*pu-.10*pinch*t; x=P0[0]+(P1[0]-P0[0])*u*w_; row.append((x,P0[1]+.085*math.sin(u*math.pi*17+.5*math.sin(t*4))*(1-.25*pu)+.03*math.sin(u*9+t*3),z))
        V.append(row)
    a=np.array(V); return field(a[...,0],a[...,1],a[...,2],m)
def g2(): # Coward: a dugout in the trench, where the soldiers hung a curtain
    skyb([(-.2,'#20261f'),(0,'#b9b59c'),(.10,'#8fa09b'),(.35,'#5d7678'),(1,'#33474b')],1.15,1.2); rn=random.Random(8); nr=np.random.default_rng(2); x=np.linspace(-4.2,4.2,620); y=np.linspace(-4.6,5,700); X,Y=np.meshgrid(x,y); Z=.030*np.sin(X*1.7+Y)+.035*np.sin(Y*2.3-X*.8)+.020*np.sin(X*6+2*np.sin(Y*3))+.014*np.sin(Y*11+X*4+2*np.sin(X*5))+.007*nr.standard_normal(X.shape)-.06; mu=bump(mat('mud',hexc('#3d3123'),.72,Specular_IOR_Level=.4),13,.03,10); field(X,Y,Z,mu); box_(9,10,.02,(0,.2,-.085),mat('pud',hexc('#15130e'),.03,IOR=1.33),0)
    wd=wood('#77593a','#3a2917',1.4,.85); bump(wd,40,.006,6)
    for i in range(-17,18): o=box_(.155,1.35,.035,(i*.178+rn.uniform(-.008,.008),-.10+rn.uniform(-.03,.03),.012+rn.uniform(-.006,.006)),wd,.006); o.rotation_euler=(rn.uniform(-.02,.02),0,rn.uniform(-.03,.03))
    for y_ in(-.55,.35): box_(6.4,.06,.05,(0,y_,-.02),wd,.006)
    B=[]
    for q,c in enumerate(('#8a7a59','#786a4b','#98886a','#6c6148')):
        m=mat('bag%d'%q,hexc(c),.97,Specular_IOR_Level=.05,Sheen_Weight=.15); t=m.node_tree; A=t.nodes.new; co=A('ShaderNodeTexCoord'); w1=A('ShaderNodeTexWave'); w1.inputs['Scale'].default_value=42; w1.bands_direction='X'; w2=A('ShaderNodeTexWave'); w2.inputs['Scale'].default_value=42; w2.bands_direction='Y'; ad=A('ShaderNodeMath'); nz=A('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=7; nz.inputs['Detail'].default_value=8; a2=A('ShaderNodeMath'); a2.operation='MULTIPLY_ADD'; a2.inputs[1].default_value=3.2
        for u in(w1,w2,nz): t.links.new(co.outputs['Object'],u.inputs[0])
        t.links.new(w1.outputs[0],ad.inputs[0]); t.links.new(w2.outputs[0],ad.inputs[1]); t.links.new(nz.outputs[0],a2.inputs[0]); t.links.new(ad.outputs[0],a2.inputs[2]); bp=A('ShaderNodeBump'); bp.inputs['Distance'].default_value=.004; t.links.new(a2.outputs[0],bp.inputs['Height']); t.links.new(bp.outputs[0],t.nodes['Principled BSDF'].inputs['Normal']); rp=A('ShaderNodeValToRGB'); rp.color_ramp.elements[0].position=.38; rp.color_ramp.elements[0].color=tuple(v*.42 for v in hexc(c)[:3])+(1,); rp.color_ramp.elements[1].position=.62; rp.color_ramp.elements[1].color=hexc(c); t.links.new(nz.outputs[0],rp.inputs[0]); t.links.new(rp.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color']); B.append(m)
    me=[]
    for q in range(10): # a filled sack: flat where it lies, pulled in at the corners, tied at one end
        bm=bmesh.new(); bmesh.ops.create_cube(bm,size=2); bmesh.ops.subdivide_edges(bm,edges=bm.edges[:],cuts=15,use_grid_fill=True)
        for v in bm.verts:
            x_,y_,z_=v.co; ux,uy=abs(x_),abs(y_); puf=(1-ux**3.2)*(1-uy**3.0); side=1-.10*(1-ux**2)*0; hx=x_*.215*(1-.07*uy**4*(1-ux**6)); hy=y_*.118*(1-.10*ux**5*(1-uy**2)); top=.016+.060*max(0,puf)**.42; nn=NO.noise(Vector((x_*1.6+q*5,y_*1.6,z_))); wr=NO.noise(Vector((x_*7+q,y_*3.5,z_*2)))
            v.co=(hx*(1+.04*nn),hy*(1+.07*nn),(z_*top if abs(z_)>.99 else z_*top)*(1+.20*nn)+.0045*wr*max(0,puf)**.3-.012*math.cos(x_*1.5)*.5)
        o=obj('bag',bm,[B[q%4]]); me.append(o.data); C.objects.unlink(o)
    def bag(x,y,z,rz): o=bpy.data.objects.new('bag',rn.choice(me)); C.objects.link(o); o.location=(x,y,z); o.rotation_euler=(rn.gauss(0,.035),rn.gauss(0,.035),rz+rn.gauss(0,.05)); q=rn.uniform(.94,1.06); o.scale=(q,q,q)
    RH=.083
    for r_ in range(43):
        lean=.006*r_
        for s_ in(-1,1):
            for k in range(6): bag(s_*(1.14+k*.405+(.20 if r_%2 else 0)+rn.gauss(0,.01)),.98+lean+rn.gauss(0,.012),.04+r_*RH,0)
            if r_<30: 
                for k in range(9): bag(s_*(1.66+lean),.72-k*.40-(.2 if r_%2 else 0),.04+r_*RH,1.571) if r_<26-k*1.5 else None
    for r_ in range(5):
        for k in range(-3,4): bag(k*.405+(.2 if r_%2 else 0),1.0+rn.gauss(0,.01),3.12+r_*RH,0)
    for s_ in(-1,1): box_(3.2,.08,3.9,(s_*2.6,1.16,1.9),wd,0); box_(.13,.14,3.05,(s_*.93,.93,1.5),wd,.014)
    box_(2.35,.17,.15,(0,.93,3.0),wd,.014); rd=mat('cur',hexc('#8f1a17'),.92,Sheen_Weight=.5,Sheen_Roughness=.5,Sheen_Tint=(1,.5,.45,1)); bump(rd,150,.0015,3); cloth((-.86,1.0),(-.06,1.0),.02,2.9,.50,rd,n=320,k=90); cloth((.86,1.0),(.06,1.0),.02,2.9,.50,rd,n=320,k=90)
    box_(2.2,.1,3.4,(0,2.3,1.5),mat('bk',hexc('#1a211c'),.95),0); st=mat('wi',(.03,.028,.026,1),.6,.7)
    for z_,y_ in((3.95,1.05),(4.18,1.25)):
        P=[]; [P.append((-4+8*k/420,y_+.085*math.cos(k*.8),z_-.12*math.sin(k/420*3.1*3)+.085*math.sin(k*.8))) for k in range(421)]; wire(P,.0045,st); quads([[(x_-.035,y_,z2-.03),(x_-.033,y_,z2-.034),(x_+.035,y_,z2+.03),(x_+.033,y_,z2+.034)] for k in range(0,420,13) for x_,z2 in [(P[k][0],P[k][2])]],st)
    for n_,(x0,x1,yy,zz) in enumerate(((-1.1,1.1,.80,2.72),)):
        F={c:[] for c in('#d8cfb2','#8f1a17','#2f5a55')}; L_=[(x0+(x1-x0)*t/24,yy,zz-.26*math.sin(t/24*math.pi)) for t in range(25)]; wire(L_,.0045,wd)
        for k in range(19): t=(k+.9)/20.5; x_=x0+(x1-x0)*t; z_=zz-.26*math.sin(t*math.pi); c=list(F)[k%3]; F[c].append([(x_-.044,yy-.004,z_),(x_+.044,yy-.004,z_),(x_+.004,yy-.012-.012*(k%2),z_-.125),(x_-.004,yy-.012-.012*(k%2),z_-.125)])
        for c,q in F.items(): quads(q,mat('fl'+c,hexc(c),.95))
    gl_=mat('gl',(1,1,1,1),0,IOR=1.2,Transmission_Weight=1); br=mat('lm',hexc('#3a4034'),.5,.7); lx,ly,q=1.00,.06,.62
    box_(.46,.36,.44,(lx,ly,.24),wd,.010); box_(.48,.38,.03,(lx,ly,.47),wd,.008); L0=(lx,ly,.485); sc_=lambda P: [(a*q,b*q) for a,b in P]
    lathe(sc_([(0,0),(.14,0),(.15,.03),(.13,.10),(.07,.12),(.07,.15)]),br,L0); lathe(sc_([(.075,.15),(.11,.22),(.11,.34),(.07,.43)]),gl_,L0); lathe(sc_([(.07,.43),(.10,.44),(.05,.52),(0,.53)]),br,L0); lathe(sc_([(0,.18),(.016,.20),(.022,.24),(.010,.30),(0,.34)]),shine((1,.50,.14,1),55),L0,24); wire([(lx-.13*q,ly,.485+.36*q),(lx-.12*q,ly,.485+.6*q),(lx,ly,.485+.68*q),(lx+.12*q,ly,.485+.6*q),(lx+.13*q,ly,.485+.36*q)],.005,br); l=bpy.data.lights.new('p','POINT'); l.energy=70; l.color=(1,.56,.22); l.shadow_soft_size=.035; o=bpy.data.objects.new('p',l); C.objects.link(o); o.location=(lx,ly-.02,.485+.25*q)
    haze(9,9,5.2,(0,.2,2.45),.030,(.95,.97,1),.4,.7)
    S.view_settings.exposure=.62
    put(tape('coward',3.5,.6),0,0,h/2+.03,rz=-18); spot((-2.2,2.9,6.2),(.2,.2,1.0),4200,(1,.90,.72),30,.6,.25); soft((-2.5,-4.4,2.8),(0,0,1),2.0,215,(1,.95,.88)); soft((.1,.5,2.9),(0,1.0,1.2),.5,16,(1,.66,.34)); cam((.3,-6.2,1.15),(0,0,1.1),50,roll=2)
def g3(): # La Bola Negra: the night on the river; gold rains into the water and the black ball drifts beside the tape
    skyb([(-.2,'#060504'),(0,'#2a2013'),(.08,'#1b1a13'),(.3,'#0e1110'),(1,'#050606')],.35); rn=random.Random(5)
    bpy.ops.mesh.primitive_plane_add(size=1); o=bpy.context.object; m=o.modifiers.new('o','OCEAN'); m.geometry_mode='GENERATE'; m.repeat_x=4; m.repeat_y=4; m.spatial_size=7; m.resolution=m.viewport_resolution=15; m.wave_scale=.10; m.wave_scale_min=.01; m.choppiness=1.0; m.wind_velocity=3.2; m.time=2; m.random_seed=3; m.use_normals=False; o.location=(-14,-8.2,0); w_=mat('wat',hexc('#0c0a07'),.035,IOR=1.33); o.data.materials.append(w_)
    rk=mat('rk',hexc('#5b4a33'),.95); bump(rk,7,.06,12); nx,ny=520,150; x=np.linspace(-9,9,nx); y=np.linspace(4.6,11,ny); X,Y=np.meshgrid(x,y); Z=np.zeros_like(X)
    for j in range(ny):
        for i in range(nx): a,b=X[j,i],Y[j,i]; f=sum(abs(NO.noise(Vector((a*.45*2**k+k*9,b*.45*2**k,k*3))))*.95**0/2.1**k for k in range(5)); u=min(1,max(0,(b-4.7)/2.2)); Z[j,i]=(.05+1.9*f+.55*u)*u**.7*(1.0+.5*abs(a)/9*2.2)-.05
    field(X,Y,Z,rk)
    G=[]; g_=[]; E_=shine((1,.58,.15,1),30)
    for s_ in range(62): # the golden rain: thin threads that break into sparks
        x0,y0=rn.uniform(-3.6,3.6),rn.uniform(1.6,4.4); z0=rn.uniform(4.6,6.6); ln=rn.uniform(2.0,z0-.1); dx=rn.gauss(0,.10); n=int(ln*62)
        for k in range(n): t=(k+rn.random())/n; sp=.006+.055*t*t; G.append((x0+dx*t*ln+rn.gauss(0,sp),y0+rn.gauss(0,sp),z0-ln*t,(.0035+.0075*rn.random()**3)*(1.15-.6*t)))
    for s_ in range(420): a=rn.uniform(0,6.28); q=rn.uniform(.7,4.0); g_.append((q*math.cos(a),q*math.sin(a)*.8+1.2,.02+rn.random()**3*.55,.003+.006*rn.random()**2))
    dots([p for p in G if p[2]>.02],E_,0); dots(g_,shine((1,.55,.14,1),20),0)
    haze(12,9,5.4,(0,3.2,2.68),.010,(1,.96,.90),.45,.8)
    for x_ in(-2.2,0,2.2): soft((x_,3.0,4.6),(x_*.6,2.6,0),1.6,62,(1,.58,.22),sy=.5)
    bb=mat('bola',(.002,.002,.002,1),.16,Specular_IOR_Level=.35,Coat_Weight=.35,Coat_Roughness=.06); bb_=bump(bb,22,.0012,4); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=160,v_segments=80,radius=.44); o=obj('ball',bm,[bb]); o.location=(1.16,.95,.24); wt=mat('wt',(1,1,1,1),.0,IOR=1.33,Transmission_Weight=1); D=[]
    for _ in range(150): a,b=rn.uniform(0,6.28),math.acos(rn.uniform(.0,1)); q=.441; D.append((1.16+q*math.sin(b)*math.cos(a),.95+q*math.sin(b)*math.sin(a),.24+q*math.cos(b),.003+.006*rn.random()**2))
    dots(D,wt,2)
    put(tape('la-bola-negra',5,.6),.08,0,h/2-.13,rx=-5,ry=6,rz=-18); soft((-2.5,-4.4,2.7),(0,0,.9),1.9,215,(1,.94,.88)); soft((.6,1.7,3.4),(0,0,.9),1.2,120,(1,.58,.22)); soft((2.8,-2.4,1.2),(0,0,.8),1.2,34,(1,.72,.66)); soft((3.0,-.6,2.4),(1.16,.95,.3),.5,85,(1,.86,.70)).visible_glossy=True; cam((.3,-6.0,.80),(0,0,.95),50,roll=-3)
def p1(): world_of(g1,45,0,lambda: ticket3d('club-kid',3,.5,.69,.86,4,12,.03,-4,sink=.0,glow=.34,v=4,pic='-own'))
def p2(): world_of(g2,45,0,lambda: ticket3d('coward',3,.5,.69,.86,-4,14,.03,4,sink=.0,glow=.28,v=3.5,pic='-own'))
def p3(): world_of(g3,45,0,lambda: ticket3d('la-bola-negra',3,.5,.69,.86,4,10,.03,-4,sink=.010,glow=.34,v=5,pic='-own'))
def _p(f):
    def g():
        global SIDE,STORY
        SIDE=-1; STORY=True; f()
    return g
p1,p2,p3=_p(p1),_p(p2),_p(p3)
