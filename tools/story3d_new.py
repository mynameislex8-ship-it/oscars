# the movies after the first eight (e..). One sentence each; read STORY-PICTURE-MANUAL.md first
def _e(fn,slug,v,roll=4,key=None,glow=.06,sink=0,lean=12,side=-1):
    def g():
        global SIDE,STORY
        SIDE=side; STORY=True; world_of(fn,45,0,lambda: ticket3d(slug,3,.5,.69,.86,roll,lean,.03,-roll,sink=sink,glow=glow,v=v,pic='-own',key=key))
    return g
def view(z=.95,t=1.0,f=14,roll=0): cam((.25,-6.2,z),(0,0,t),50,f,(0,-.2,1),roll)
def moai(x,y,H_,rz,m,seed,hat=None):
    rn=np.random.default_rng(seed); nt,na=230,200; t=np.linspace(0,1,nt+1)[:,None]; a=np.linspace(0,2*np.pi,na+1)[None,:]
    I=lambda P: np.interp(t[:,0],[p[0] for p in P],[p[1] for p in P])[:,None]; sm=lambda q: np.stack([np.convolve(np.pad(q[:,0],5,'edge'),np.ones(11)/11,'valid')],1)
    Wd=sm(I([(0,.56),(.22,.55),(.30,.40),(.34,.33),(.385,.37),(.43,.40),(.55,.37),(.66,.35),(.76,.385),(.80,.37),(.93,.33),(1,.27)])); Fr=sm(I([(0,.34),(.22,.32),(.30,.20),(.345,.20),(.385,.40),(.42,.42),(.50,.36),(.60,.32),(.70,.28),(.765,.39),(.80,.36),(.93,.28),(1,.20)])); Bk=sm(I([(0,.34),(.25,.33),(.35,.30),(.6,.34),(.85,.34),(1,.24)]))
    c,s=np.cos(a),np.sin(a); n=.62; X=Wd*np.sign(c)*np.abs(c)**n; Y=np.where(s<0,Fr,Bk)*np.sign(s)*np.abs(s)**n; f=np.clip(-s*1.4,0,1); G=lambda q,w: np.exp(-(q/w)**2)
    nose=np.clip((t-.535)/.02,0,1)*np.clip((.775-t)/.05,0,1)*(.17-.34*(t-.54)); Y-=f*G(X,.055+.05*np.clip((.60-t)*12,0,1))*nose
    eye=G(t-.70,.038)*(G(X-.19,.10)+G(X+.19,.10)); Y+=f*eye*.13; Y-=f*(G(t-.462,.011)+G(t-.494,.011))*G(X,.17)*.045; Y+=f*G(t-.478,.007)*G(X,.18)*.05
    ear=np.clip((t-.50)/.02,0,1)*np.clip((.77-t)/.03,0,1)*np.exp(-((np.abs(c)-1)/.06)**2); X+=np.sign(c)*ear*.055
    Z=t*np.ones_like(a); P=np.stack([X,Y,Z],-1); k=H_/1.0; sc=k*.55
    V=[]
    for j in range(nt+1):
        for i in range(na+1):
            px,py,pz=X[j,i]*sc,Y[j,i]*sc,Z[j,i]*H_; q=Vector((px*3+seed*7,py*3,pz*3)); d=.018*NO.noise(q)+.011*NO.noise(q*3)+.006*NO.noise(q*8); r_=math.hypot(px,py)+1e-6; V.append((px+px/r_*d*2.2,py+py/r_*d*2.2,pz+d))
    b=len(V); V.append((0,0,H_)); L=na+1; F=[(j*L+i,j*L+i+1,(j+1)*L+i+1,(j+1)*L+i) for j in range(nt) for i in range(na)]+[(nt*L+i,nt*L+i+1,b) for i in range(na)]
    me=bpy.data.meshes.new('moai'); me.from_pydata(V,[],F); me.materials.append(m); me.polygons.foreach_set('use_smooth',[True]*len(F)); o=bpy.data.objects.new('moai',me); C.objects.link(o); o.location=(x,y,-.12); o.rotation_euler=(0,0,math.radians(rz))
    if hat: e=lathe([(0,0),(.30*sc*1.1,0),(.335*sc*1.1,.05),(.335*sc*1.1,.26*sc),(.28*sc*1.1,.34*sc),(.13*sc,.36*sc),(.13*sc,.44*sc),(0,.45*sc)],hat,(x,y,H_-.15),64); e.rotation_euler=(.03,-.03,0)
    return o
def e1(): # Wild Horse Nine: the tape stands among the stone heads as if it were one of them
    skyb([(-.3,'#55632a'),(-.01,'#cfe0e2'),(.06,'#9cc6dc'),(.20,'#5c9fcb'),(.45,'#3a7cb4'),(1,'#235a92')],.80,1.0); rn=random.Random(2); nr=np.random.default_rng(6)
    x=np.linspace(-14,14,260); y=np.linspace(-5,30,300); X,Y=np.meshgrid(x,y); gz=lambda X,Y: .07*np.sin(X*.9+.4)+.06*np.sin(Y*.6+X*.3)+.025*np.sin(X*2.3-Y*1.7)-.06+.012*np.maximum(0,Y-4)*np.abs(np.sin(X*.18+.9)); field(X,Y,gz(X,Y),bump(mat('soil',hexc('#5a5a2c'),.95),16,.03,8))
    for m_,c_,N,h0,h1 in(('ga','#9aa234',46000,.05,.17),('gb','#cdbb55',20000,.06,.20),('gc','#5f7a26',34000,.04,.13)):
        gx=nr.uniform(-4.5,4.5,N)*(1+nr.random(N)*.9); gy=-4.4+13*nr.random(N)**1.15; hh=nr.uniform(h0,h1,N); g0=gz(gx,gy)-.01; lx,ly=nr.normal(.03,.05,N),nr.normal(0,.04,N); w_=.0052; quads(np.stack([np.stack([gx-w_,gy,g0],1),np.stack([gx+w_,gy,g0],1),np.stack([gx+lx+.0012,gy+ly,g0+hh],1),np.stack([gx+lx-.0012,gy+ly,g0+hh],1)],1),mat(m_,hexc(c_),.8))
    cloudsheet('s3/t/clouds.png',46,23,(0,40,11.5))
    st=mat('stone',hexc('#4d443a'),.95); bump(st,26,.012,10); pk=mat('puk',hexc('#8f3d24'),.95); bump(pk,30,.014,9)
    for q in((-1.62,4.3,1.95,16,3,None),(1.66,4.9,2.05,-18,5,pk),(-2.9,8.6,2.3,10,8,pk),(3.0,9.4,2.3,-10,11,None),(-.35,7.4,3.35,4,14,None),(-4.3,13.5,2.6,6,17,None),(4.5,14,2.6,-7,21,None),(1.35,13,2.9,0,24,None)): moai(*q[:3],q[3],st,q[4],q[5])
    e_=put(tape('wild-horse-nine',4,.6),0,0,h/2-.04,rx=-2,rz=-18)
    notfor(sun((.70,.50,-.56),4.6,.8,(1,.94,.82)),e_); spot((-3.2,1.6,2.8),(-.2,0,1.1),300,(1,.94,.80),40,.8,.15); soft((-2.3,-4.6,2.8),(0,0,1.0),1.8,125,(1,.94,.84)); soft((2.9,-3.6,1.8),(.2,0,1),1.8,40,(.72,.88,1)); soft((-3.8,0,2.6),(-1,2.3,1.5),2,60,(1,.95,.86)); view(.80,1.0,11)
def rocky(x,y,z,s,seed=3,aim=0): # the friend: a body like a cut stone, five legs, no face
    rn=random.Random(seed); st=mat('rkstone',hexc('#6b5646'),.72,Specular_IOR_Level=.35); bump(st,34,.010,9); g=bpy.data.objects.new('rocky',None); C.objects.link(g); g.location=(x,y,z); g.scale=(s,s,s); g.rotation_euler=(0,0,aim)
    def stone(P,Rr,sub=2,sq=(1,1,1),j=.16):
        bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=1)
        for v in bm.verts: q=1+j*NO.noise(Vector(v.co)*1.7+Vector((seed*3+P[0]*9,P[1]*9,P[2]*9)))*1.6; v.co=Vector((v.co.x*Rr*sq[0]*q,v.co.y*Rr*sq[1]*q,v.co.z*Rr*sq[2]*q))
        o=obj('rk',bm,[st],False); o.parent=g; o.location=P; return o
    def bone(a,b,r0,r1):
        a,b=Vector(a),Vector(b); d=b-a; L=d.length; bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=7,radius1=r0,radius2=r1,depth=L)
        for v in bm.verts: v.co.x*=rn.uniform(.86,1.14); v.co.y*=rn.uniform(.86,1.14)
        o=obj('rb',bm,[st],False); o.parent=g; o.location=(a+b)/2; o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); return o
    b=stone((0,0,.34),.34,2,(1.06,1.0,.66),.22); stone((0,0,.50),.20,2,(1.05,1,.55),.2)
    for k in range(5):
        v=Vector((.46*k,1,0)); A=(-math.pi/2+.35)+k*2*math.pi/5; c_,s_=math.cos(A),math.sin(A); hip=(.26*c_,.26*s_,.34); knee=(.56*c_,.56*s_,.62+rn.uniform(-.06,.08)); foot=FEET[k] if FEET and FEET[k] else (.80*c_,.80*s_,.03)
        bone(hip,knee,.085,.075); stone(knee,.088,1,j=.1); ank=tuple(Vector(foot)+Vector((0,0,.10)) if not(FEET and FEET[k]) else Vector(foot)*.86+Vector(knee)*.14); bone(knee,ank,.075,.052); stone(ank,.062,1,j=.1)
        d=(Vector(foot)-Vector(knee)).normalized(); u=d.cross(Vector((0,0,1))); u=u.normalized() if u.length>.1 else Vector((1,0,0)); w=d.cross(u)
        for t in(0,2.094,4.189): q=(u*math.cos(t)+w*math.sin(t)); e=Vector(ank)+d*.07+q*.055; bone(ank,tuple(e),.030,.026); bone(tuple(e),tuple(e+d*.085-q*.018),.026,.010)
    return g
FEET=None
def e2(): # Project Hail Mary: inside the line everything is red; the friend holds on to the tape
    world(.10,(1,.035,.02)); rn=random.Random(4); lightsheet('s3/t/redline.png',17,30.2,(-.55,15,1.9),1.0)
    A_,B_,C_=[],[],[]
    for _ in range(5200): # the living dust streams past, from far away to behind the camera
        y=-4.6+18*rn.random()**1.25; q=rn.uniform(.75,1.0)*(1.15+.30*max(0,y))*(1+rn.random()**2*.9); a=rn.uniform(0,6.283); x=q*math.cos(a)*.92; z=1.0+q*math.sin(a)*1.35
        if y<.5 and abs(x)<.78 and -.55<z<2.0: continue
        if y<-1.2 and abs(x)<.66*(y+6.2)/3.0 and abs(z-.55)<.55*(y+6.2)/3.0: continue
        rr=(.0035+.011*rn.random()**4)*(1 if y>-2 else .55); rn.choice((A_,A_,B_,C_)).append((x,y,z,rr))
    dots(A_,shine(hexc('#ff2a10'),2.2),0); dots(B_,shine(hexc('#ff6a2a'),2.4),0); dots(C_,shine(hexc('#ffb38a'),2.2),0)
    e_=put(tape('project-hail-mary',4.5,.6),0,0,h/2+.02,rx=5,ry=5,rz=-20)
    global FEET; FEET=[(-.30,-.52,-.34),(.56,-.40,-.26),(.62,.20,-.10),(-.10,.42,-.05),(-.74,.06,.0)]; rocky(.17,.02,h+.045,.50,aim=.10); FEET=None
    spot((-2.4,2.6,2.0),(-.2,0,1.2),1500,'#ff2a14',50,.8,.3); spot((2.3,2.6,2.2),(.4,0,1.3),1700,'#ff3a18',50,.8,.3); spot((0,2.2,4.2),(0,0,1.9),900,'#ff7a3a',44,.8,.3)
    soft((-2.2,-4.4,2.9),(0,0,1.15),1.5,112,(1,.86,.80)); soft((2.6,-3.2,.9),(.2,0,.9),1.5,70,(1,.16,.10)); soft((-2.8,-2.6,.4),(-.2,0,.8),1.5,34,(1,.14,.08)); view(.95,1.0,6)
def e3(): # The Debut: a house of painted cardboard, and one real spotlight
    world(.004,(.6,.7,1)); rn=random.Random(3); wd=wood('#8a6244','#5a3a26',1.1,.36); bump(wd,46,.002,6)
    for i in range(-18,19): box_(.245,9.6,.05,(i*.25,-.4,-.026),wd,.004)
    y0=1.75; W_=[(-2.42,.55),(-1.24,.55),(-.06,.55),(1.12,.55),(2.30,.55),(-2.42,2.15),(-1.24,2.15),(-.06,2.15),(1.12,2.15),(2.30,2.15)]; ww,wh=.66,1.06
    cu=bpy.data.curves.new('house','CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; cu.extrude=.022; cu.bevel_depth=0
    top=3.72; out=[(-3.3,0),(3.3,0),(3.3,top)]; x=3.3
    while x>-3.3: out+=[(x,top+.16),(x-.19,top+.16),(x-.19,top),(x-.36,top)]; x-=.36
    for P in [out]+[[(x,z),(x+ww,z),(x+ww,z+wh),(x,z+wh)] for x,z in [(a-ww/2,b) for a,b in W_]]:
        s_=cu.splines.new('POLY'); s_.points.add(len(P)-1); s_.use_cyclic_u=True
        for p_,q in zip(s_.points,P): p_.co=(q[0],q[1],0,1)
    m=mat('house',rough=.86,Specular_IOR_Level=.2); t=m.node_tree; A=t.nodes.new; co=A('ShaderNodeTexCoord'); se=A('ShaderNodeSeparateXYZ'); cb=A('ShaderNodeCombineXYZ'); im=A('ShaderNodeTexImage'); im.image=bpy.data.images.load(OS_.path.abspath('s3/t/house.png')); t.links.new(co.outputs['Object'],se.inputs[0])
    for o_,j_,a_,b_ in(('X','X',1/6.8,.5),('Y','Y',1/4.0,0)): u=A('ShaderNodeMath'); u.operation='MULTIPLY_ADD'; u.inputs[1].default_value=a_; u.inputs[2].default_value=b_; t.links.new(se.outputs[o_],u.inputs[0]); t.links.new(u.outputs[0],cb.inputs[j_])
    t.links.new(cb.outputs[0],im.inputs[0]); ge=A('ShaderNodeNewGeometry'); dt=A('ShaderNodeVectorMath'); dt.operation='DOT_PRODUCT'; dt.inputs[1].default_value=(0,-1,0); t.links.new(ge.outputs['Normal'],dt.inputs[0]); mx=A('ShaderNodeMix'); mx.data_type='RGBA'; gt=A('ShaderNodeMath'); gt.operation='GREATER_THAN'; gt.inputs[1].default_value=.7; t.links.new(dt.outputs['Value'],gt.inputs[0]); t.links.new(gt.outputs[0],mx.inputs[0]); mx.inputs[6].default_value=hexc('#b88d5c'); t.links.new(im.outputs[0],mx.inputs[7]); t.links.new(mx.outputs[2],t.nodes['Principled BSDF'].inputs['Base Color']); bump(m,60,.0016,8)
    HS=bpy.data.objects.new('hs',None); C.objects.link(HS); HS.scale=(.66,.66,.66); HS.location=(0,1.0,0)
    o=bpy.data.objects.new('house',cu); cu.materials.append(m); C.objects.link(o); o.location=(0,y0,0); o.rotation_euler=(math.radians(90),0,0); o.parent=HS
    cr=mat('crd',hexc('#a8241c'),.85); bump(cr,80,.002,4); lit=[0,2,3,6,8,9]
    for k,(a,b) in enumerate(W_): # behind each hole: a sheet of paper with a lamp, and cut-out curtains
        on=k in lit; box_(ww+.22,.01,wh+.22,(a,y0+.34,b+wh/2),shine(hexc('#f7a82e'),.55) if on else mat('dk',hexc('#1d4a52'),.9),0,HS)
        for s_ in(-1,1):
            P=[(s_*ww*.56,wh+.02),(s_*ww*.06,wh+.02)]+[(s_*(ww*(.06+.36*u**1.5)+.012*math.sin(u*26)),wh*(1-u)) for u in [i/14 for i in range(1,15)]]+[(s_*ww*.56,0)]; bm=bmesh.new(); V=[bm.verts.new((a+p[0],y0+.10,b+p[1])) for p in P]; f=bm.faces.new(V); obj('cu',bm,[cr],False).parent=HS
        if on: l_=area((a*.66,1.0+(y0+.25)*.66,(b+wh*.6)*.66),(a*.6,-3,.2),.33,5,(1,.66,.26)); l_.visible_glossy=False; l_.data.use_shadow=True
    box_(16,.1,10,(0,6.4,4),mat('nightc',hexc('#15303c'),.95),0); soft((0,3.2,.3),(0,6.4,3.4),3,150,(.5,.8,1))
    for x_,z_,r_ in((-1.35,3.05,.13),(-.50,3.28,.09),(.62,3.16,.14),(1.38,2.92,.09)):
        bm=bmesh.new(); V=[bm.verts.new((x_+(r_ if i%2==0 else r_*.42)*math.sin(i*math.pi/5),2.5,z_+(r_ if i%2==0 else r_*.42)*math.cos(i*math.pi/5))) for i in range(10)]; bm.faces.new(V); o=obj('st',bm,[mat('stp',hexc('#f3e2b4'),.8)],False); s_=o.modifiers.new('s','SOLIDIFY'); s_.thickness=.015; box_(.006,.006,4,(x_,2.5,z_+r_+2),mat('str',(.5,.45,.4,1),.8),0)
    haze(9,7.5,7,(0,-1.2,3.4),.020,(1,.97,.92),.5,.5); spot((-2.9,-2.2,5.6),(.05,.0,.95),4300,(1,.90,.74),24,.35,.04); hl=soft((-2.6,-1.4,3.4),(0,2.2,1.2),1.6,150,(1,.86,.70)); notfor(hl,e_) if 0 else None
    e_=put(tape('debut',4,.6),0,0,h/2,rz=-18); notfor(hl,e_); soft((-1.7,-4.6,2.4),(0,0,1.0),1.4,46,(1,.92,.82)); soft((2.8,-3.0,1.7),(.2,0,1),1.4,34,(.55,.85,.95)); view(.95,1.0,12)
def cloudsheet(pic,w,hh,loc):
    t,A,im,tr,ou=sheet_(pic,w,hh,loc); em=A('ShaderNodeEmission'); em.inputs[1].default_value=.95; mx=A('ShaderNodeMixShader'); t.links.new(im.outputs[0],em.inputs[0]); t.links.new(im.outputs[1],mx.inputs[0]); t.links.new(tr.outputs[0],mx.inputs[1]); t.links.new(em.outputs[0],mx.inputs[2]); t.links.new(mx.outputs[0],ou.inputs[0])
def e4(): # Possible Love: the moon over the sea, and the camera that films it
    skyb([(-.3,'#03090c'),(0,'#3a6d7c'),(.05,'#2c5c70'),(.20,'#173f56'),(1,'#081f30')],.50,1.0); rn=random.Random(5)
    x=np.linspace(-9,9,420); y=np.linspace(-5,7,420); X,Y=np.meshgrid(x,y); Z=-.055*np.maximum(0,Y-.9)**1.15+.020*np.sin(X*2.1+Y*3.3)+.017*np.sin(Y*11+np.sin(X*1.6)*2.2+.6*np.sin(X*4.1))+.007*np.sin(X*9+Y*4); sd=mat('sand',hexc('#6d6a5c'),.85,Specular_IOR_Level=.35); bump(sd,120,.006,10); field(X,Y,Z,sd)
    bpy.ops.mesh.primitive_plane_add(size=1); o=bpy.context.object; m=o.modifiers.new('o','OCEAN'); m.geometry_mode='GENERATE'; m.repeat_x=7; m.repeat_y=5; m.spatial_size=8; m.resolution=m.viewport_resolution=15; m.wave_scale=.16; m.wave_scale_min=.01; m.choppiness=1.1; m.wind_velocity=4.0; m.time=4; m.random_seed=8; m.use_normals=False; o.location=(-28,1.4,-.10); o.data.materials.append(mat('wat',hexc('#041318'),.05,IOR=1.33)); SEA=o
    mo=one('moon',lambda: mat('moon',(0,0,0,1),1)); t=mo.node_tree; A=t.nodes.new; p_=t.nodes['Principled BSDF']; co=A('ShaderNodeTexCoord'); n_=A('ShaderNodeTexNoise'); n_.inputs['Scale'].default_value=1.1; n_.inputs['Detail'].default_value=7; rp=A('ShaderNodeValToRGB'); E_=rp.color_ramp.elements; E_[0].position=.38; E_[0].color=hexc('#aeb29a'); E_[1].position=.60; E_[1].color=hexc('#fbf6dc'); t.links.new(co.outputs['Object'],n_.inputs['Vector']); t.links.new(n_.outputs[0],rp.inputs[0]); t.links.new(rp.outputs[0],p_.inputs['Emission Color']); p_.inputs['Emission Strength'].default_value=1.15
    bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=96,v_segments=64,radius=1.75); o=obj('moon',bm,[mo]); o.location=(-2.45,26,6.55); lightsheet('s3/t/glowm.png',11,11,(-2.45,26.2,6.55),.45)
    # the camera stands on the tape and films the moon; its little screen is turned to us
    def handycam(x,y,z,k,rz):
        blk=mat('cmb',(.022,.022,.025,1),.40,Coat_Weight=.2); gry=mat('cmg',(.13,.13,.14,1),.35,.5); g=bpy.data.objects.new('cam_',None); C.objects.link(g); g.location=(x,y,z); g.scale=(k,k,k); g.rotation_euler=(0,0,math.radians(rz)); zt=.02
        box_(.17,.40,.19,(0,.02,zt+.115),blk,.026,g); q=lathe([(0,0),(.066,0),(.076,.02),(.076,.14),(.062,.155),(.054,.10),(0,.095)],blk,(0,.22,zt+.125),48); q.parent=g; q.rotation_euler=(math.radians(-90),0,0); box_(.11,.05,.09,(0,-.20,zt+.17),gry,.018,g)
        box_(.036,.24,.034,(.0,.02,zt+.245),blk,.014,g); box_(.10,.06,.05,(0,-.02,.0),gry,.012,g); sc=bpy.data.objects.new('scr',None); C.objects.link(sc); sc.parent=g; sc.location=(-.092,-.16,zt+.12); sc.rotation_euler=(0,0,math.radians(-rz*.7)); box_(.31,.018,.19,(-.165,0,0),blk,.010,sc); box_(.276,.003,.156,(-.165,-.0115,0),pic('s3/t/camscreen.png',.276,.156,.95),0,sc)
        dots([(x+.05*k,y-.20*k,z+(zt+.225)*k,.006)],shine((1,.05,.03,1),10),1); return g
    handycam(.30,.02,h-.065,.86,-20)
    put(tape('possible-love',4,.6),0,0,h/2-.07,rx=-2,ry=0,rz=-18)
    notfor(spot((-2.8,4.4,4.6),(0,0,1.3),760,(.78,.92,1),36,.8,.2),SEA); notfor(spot((-5,9,7),(0,-2.6,0),2300,(.66,.84,1),44,.9,.6),SEA); soft((-2.3,-4.5,2.7),(0,0,1.0),1.7,104,(.90,.96,1)); soft((2.6,-3.4,1.6),(.6,0,.9),1.6,42,(.74,.88,1)); view(.98,1.0,10)
def cutc(pic,w,hh,loc,c):
    t,A,im,tr,ou=sheet_(pic,w,hh,loc); df=A('ShaderNodeEmission'); df.inputs[0].default_value=hexc(c); df.inputs[1].default_value=.55; mx=A('ShaderNodeMixShader'); t.links.new(im.outputs[1],mx.inputs[0]); t.links.new(tr.outputs[0],mx.inputs[1]); t.links.new(df.outputs[0],mx.inputs[2]); t.links.new(mx.outputs[0],ou.inputs[0])
E_LIST=dict(e1=('wild-horse-nine',4,4,(44,(1,.93,.84))),e2=('project-hail-mary',4.5,-4,(52,(1,.88,.84))),e3=('debut',4,4,(44,(1,.93,.84))),e4=('possible-love',4,-4,(44,(.97,.98,1))))
for _n_,(_s,_v,_r,_k) in E_LIST.items(): globals()[_n_]=_e(globals()[_n_],_s,_v,_r,_k,sink=None if _n_=='e2' else 0)
