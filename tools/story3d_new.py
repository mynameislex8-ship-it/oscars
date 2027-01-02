# the movies after the first eight (e..). One sentence each; read STORY-PICTURE-MANUAL.md first
def _e(fn,slug,v,roll=4,key=None,glow=.06,sink=0,lean=12,side=-1):
    def g():
        global SIDE,STORY
        SIDE=side; STORY=True; world_of(fn,45,0,lambda: ticket3d(slug,3,.5,.69,.86,roll,lean,.03,-roll,sink=sink,glow=glow,v=v,pic='-own',key=key))
    return g
def view(z=.95,t=1.0,f=14,roll=0): cam((.25,-6.2,z),(0,0,t),50,f,(0,-.2,1),roll)
def moai(x,y,H_,rz,m,seed,hat=None,z0=-.12):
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
    me=bpy.data.meshes.new('moai'); me.from_pydata(V,[],F); me.materials.append(m); me.polygons.foreach_set('use_smooth',[True]*len(F)); o=bpy.data.objects.new('moai',me); C.objects.link(o); o.location=(x,y,z0); o.rotation_euler=(0,0,math.radians(rz))
    if hat: e=lathe([(0,0),(.30*sc*1.1,0),(.335*sc*1.1,.05),(.335*sc*1.1,.26*sc),(.28*sc*1.1,.34*sc),(.13*sc,.36*sc),(.13*sc,.44*sc),(0,.45*sc)],hat,(x,y,H_+z0-.03),64); e.rotation_euler=(.03,-.03,0)
    return o
def e1(): # Wild Horse Nine: the tape stands among the stone heads as if it were one of them
    skyb([(-.3,'#55632a'),(-.01,'#cfe0e2'),(.06,'#9cc6dc'),(.20,'#5c9fcb'),(.45,'#3a7cb4'),(1,'#235a92')],.80,1.0); rn=random.Random(2); nr=np.random.default_rng(6)
    x=np.linspace(-14,14,260); y=np.linspace(-5,30,300); X,Y=np.meshgrid(x,y); gz=lambda X,Y: .07*np.sin(X*.9+.4)+.06*np.sin(Y*.6+X*.3)+.025*np.sin(X*2.3-Y*1.7)-.06+3.0*np.clip((Y-3.6)/8.2,0,1)**2*(3-2*np.clip((Y-3.6)/8.2,0,1)); field(X,Y,gz(X,Y),bump(mat('soil',hexc('#5a5a2c'),.95),16,.03,8))
    for m_,c_,N,h0,h1 in(('ga','#9aa234',46000,.05,.17),('gb','#cdbb55',20000,.06,.20),('gc','#5f7a26',34000,.04,.13)):
        gx=nr.uniform(-4.5,4.5,N)*(1+nr.random(N)*.9); gy=-4.4+17.5*nr.random(N)**1.25; hh=nr.uniform(h0,h1,N); g0=gz(gx,gy)-.01; lx,ly=nr.normal(.03,.05,N),nr.normal(0,.04,N); w_=.0052; quads(np.stack([np.stack([gx-w_,gy,g0],1),np.stack([gx+w_,gy,g0],1),np.stack([gx+lx+.0012,gy+ly,g0+hh],1),np.stack([gx+lx-.0012,gy+ly,g0+hh],1)],1),mat(m_,hexc(c_),.8))
    cloudsheet('s3/t/clouds.png',46,23,(0,40,11.5))
    st=mat('stone',hexc('#4d443a'),.95); bump(st,26,.012,10); pk=mat('puk',hexc('#8f3d24'),.95); bump(pk,30,.014,9)
    for q in((-2.75,12.2,3.5,10,3,None),(-.10,12.6,3.8,2,14,None),(2.55,12.2,3.45,-9,5,None),(-5.3,12.8,3.4,14,8,None),(5.1,12.8,3.4,-14,11,None)): moai(*q[:3],q[3],st,q[4],q[5],2.86)
    e_=put(tape('wild-horse-nine',4,.6),0,0,h/2-.15,rx=-7,ry=-9,rz=17)
    notfor(sun((.70,.50,-.56),4.6,.8,(1,.94,.82)),e_); spot((-3.2,1.6,2.8),(-.2,0,1.1),300,(1,.94,.80),40,.8,.15); soft((-2.3,-4.6,2.8),(0,0,1.0),1.8,125,(1,.94,.84)); soft((2.9,-3.6,1.8),(.2,0,1),1.8,40,(.72,.88,1)); soft((-5,5,6.5),(0,12,4.6),2.5,420,(1,.94,.82)); view(.34,1.02,13,6)
def rocky(x,y,z,s,seed=3,aim=0): # the friend: a body like a cut stone, five legs, no face
    rn=random.Random(seed); st=mat('rkstone',hexc('#8a6650'),.70,Specular_IOR_Level=.35); bump(st,34,.010,9); g=bpy.data.objects.new('rocky',None); C.objects.link(g); g.location=(x,y,z); g.scale=(s,s,s); g.rotation_euler=(0,0,aim)
    def stone(P,Rr,sub=2,sq=(1,1,1),j=.16):
        bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=1)
        for v in bm.verts: q=1+j*NO.noise(Vector(v.co)*1.7+Vector((seed*3+P[0]*9,P[1]*9,P[2]*9)))*1.6; v.co=Vector((v.co.x*Rr*sq[0]*q,v.co.y*Rr*sq[1]*q,v.co.z*Rr*sq[2]*q))
        o=obj('rk',bm,[st],False); o.parent=g; o.location=P; return o
    def bone(a,b,r0,r1):
        a,b=Vector(a),Vector(b); d=b-a; L=d.length; bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=7,radius1=r0,radius2=r1,depth=L)
        for v in bm.verts: v.co.x*=rn.uniform(.86,1.14); v.co.y*=rn.uniform(.86,1.14)
        o=obj('rb',bm,[st],False); o.parent=g; o.location=(a+b)/2; o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); return o
    b=stone((0,0,.40),.37,2,(1.08,1.0,.60),.22); stone((0,0,.60),.22,2,(1.05,1,.50),.2)
    for k in range(5):
        v=Vector((.46*k,1,0)); A=(-math.pi/2+.35)+k*2*math.pi/5; c_,s_=math.cos(A),math.sin(A); hip=(.26*c_,.26*s_,.34); knee=(.56*c_,.56*s_,.62+rn.uniform(-.06,.08)); foot=FEET[k] if FEET and FEET[k] else (.80*c_,.80*s_,.03)
        bone(hip,knee,.100,.088); stone(knee,.102,1,j=.1); ank=tuple(Vector(foot)+Vector((0,0,.10)) if not(FEET and FEET[k]) else Vector(foot)*.86+Vector(knee)*.14); bone(knee,ank,.088,.062); stone(ank,.072,1,j=.1)
        d=(Vector(foot)-Vector(knee)).normalized(); u=d.cross(Vector((0,0,1))); u=u.normalized() if u.length>.1 else Vector((1,0,0)); w=d.cross(u)
        for t in(0,2.094,4.189): q=(u*math.cos(t)+w*math.sin(t)); e=Vector(ank)+d*.07+q*.055; bone(ank,tuple(e),.030,.026); bone(tuple(e),tuple(e+d*.085-q*.018),.026,.010)
    return g
FEET=None
def e2(): # Project Hail Mary: inside the line everything is red; the friend holds on to the tape
    world(.006,(1,.035,.02)); rn=random.Random(4); lightsheet('s3/t/redline2.png',17,30.2,(-.1,17,2.6),.26); lightsheet('s3/t/tear.png',13.5,24,(-.6,15,2.9),1.5)
    A_,B_,C_=[],[],[]
    for _ in range(5200): # the living dust streams past, from far away to behind the camera
        y=-4.6+18*rn.random()**1.25; q=rn.uniform(.75,1.0)*(1.15+.30*max(0,y))*(1+rn.random()**2*.9); a=rn.uniform(0,6.283); x=q*math.cos(a)*.92; z=1.0+q*math.sin(a)*1.35
        if y<.5 and abs(x)<.78 and -.55<z<2.0: continue
        if y<-1.2 and abs(x)<.66*(y+6.2)/3.0 and abs(z-.55)<.55*(y+6.2)/3.0: continue
        rr=(.0035+.011*rn.random()**4)*(1 if y>-2 else .55); rn.choice((A_,A_,B_,C_)).append((x,y,z,rr))
    dots(A_,shine(hexc('#ff2a10'),2.2),0); dots(B_,shine(hexc('#ff6a2a'),2.4),0); dots(C_,shine(hexc('#ffb38a'),2.2),0)
    e_=put(tape('project-hail-mary',4.5,.6),0,0,h/2+.02,rx=-8,ry=15,rz=-15)
    global FEET; o_=Vector((.08,.85,1.90)); k_=.98; FEET=[tuple((Vector(f)-o_)/k_) for f in((.14,-.34,1.72),(.70,-.55,1.02),(1.5,1.9,1.1),(-1.5,1.9,1.2),(-.62,-.55,1.10))]; rk=rocky(*o_,k_); FEET=None
    for a,c,e,w_ in(((-2.6,3.4,3.9),'#ff2208',2600,60),((2.9,3.2,3.6),'#ff3a10',3000,60),((.3,3.6,4.6),'#ff7a30',1500,50)): notfor(spot(a,(.1,.8,2.1),e,c,w_,.8,.25),e_)
    notfor(soft((-1.9,-2.4,3.9),(.1,.6,2.5),.5,30,(1,.86,.80)),e_); notfor(soft((2.4,-2.6,1.2),(.8,-1,1.2),.7,16,(1,.12,.06)),e_); spot((-1.5,2.4,2.7),(-.2,0,1.2),420,'#ff2a14',46,.8,.2); spot((1.7,2.2,2.4),(.4,0,1.2),520,'#ff3a18',46,.8,.2)
    soft((-2.1,-4.5,2.6),(0,0,1.15),1.2,118,(1,.90,.84)); soft((2.6,-3.4,.9),(.2,0,.9),1.2,40,(1,.14,.08)); view(.80,1.0,9,-5)
def many(o,P): # the same thing many times: (x,y,z,turn,size)
    for x,y,z,a,k in P: q=o.copy(); C.objects.link(q); q.location=(x,y,z); q.rotation_euler=(o.rotation_euler.x,o.rotation_euler.y,a); q.scale=(k,k,k)
    o.hide_render=True
def e3(): # The Debut: first night, seen from the stage: the light in your eyes and every seat still empty
    world(.002,(.9,.7,.6)); rn=random.Random(3); wd=wood('#8a6244','#4f3221',1.1,.30); bump(wd,46,.002,6)
    for i in range(-18,19): box_(.245,7.4,.05,(i*.25,-1.9,-.026),wd,.004)
    box_(12,.10,.30,(0,1.84,-.15),mat('edg',hexc('#3a1410'),.6),.01); vel=mat('vel',hexc('#a3141a'),.82,Sheen_Weight=.8); gold=mat('gd',hexc('#c08a3a'),.34,.85); dk=mat('dkw',hexc('#3c0f12'),.9)
    bm=boxm(.52,.11,.74,.05,4); bk=obj('seat',bm,[vel]); P=[]
    for r_ in range(11):
        y=3.0+r_*.92; z=-.34+r_*.235; n=int(5+r_*.9)
        for i in range(-n,n+1):
            a=i*.60/(y+7.5); R_=y+7.5
            if abs(i)==3+r_//3: continue
            P.append((R_*math.sin(a),R_*math.cos(a)-7.5,z,-a,1))
        box_(18,.9,.5,(0,y+.1,z-.62),dk,0)
    many(bk,P)
    for z,y,k in((3.35,13.4,1),(5.35,14.2,1),(7.3,15.0,1)): # two balconies with a gilded edge
        for i in range(-14,15):
            a=i*.055; R_=y+7.5; x_,y_=R_*math.sin(a),R_*math.cos(a)-7.5; o=box_(1.19,.16,.80,(x_,y_,z),mat('bal',hexc('#7d1a1c'),.7) if i==-14 else bpy.data.materials['bal'],.02); o.rotation_euler.z=-a
            for dz in(.42,-.42): q=box_(1.19,.24,.10,(x_,y_-.02,z+dz),gold,.02); q.rotation_euler.z=-a
            q=lathe([(0,0),(.17,0),(.20,.03),(.13,.05),(0,.06)],gold,(x_,y_-.09,z),24); q.rotation_euler=(math.radians(90),0,-a)
    box_(40,.2,20,(0,16.5,6),mat('bw',hexc('#2b0d10'),.95),0)
    haze(8,14,8,(0,6.6,3.6),.042,(1,.90,.78),.72,0)
    for x,z,e,c in((-1.55,4.50,15000,(1,.84,.60)),(1.35,4.50,13000,(1,.86,.64)),(.05,6.35,9000,(1,.80,.56))): spot((x,13.0,z),(.16*x,0,1.0),e*.25,c,7.5,.30,.05); dots([(x,12.96,z,.05)],shine((1,.9,.70,1),9),3)
    hs=soft((0,4.5,7.5),(0,10,1.6),3,300,(1,.55,.40)); notfor(soft((-4.5,7,2.6),(0,10,1.2),1.5,160,(.25,.75,.80)),e_) if 0 else None
    for x,z,a,k,w_,e,y in((-.95,3.55,-15,3.9,1.9,1.15,.9),(1.05,3.55,16,3.9,1.9,1.0,1.0),(.05,3.65,0,3.9,2.1,.75,1.15),(-.95,3.55,-15,3.9,1.6,.16,-.75),(1.05,3.55,16,3.9,1.6,.14,-.72)):
        lightsheet('s3/t/beam.png',w_,k,(0,0,0),e); o=[q for q in bpy.data.objects if q.name.startswith('s3/t/beam')][-1]; A_=math.radians(a); o.rotation_euler=(0,A_,0); o.location=(x-k/2*math.sin(A_),y,z-k/2*math.cos(A_)); o.visible_glossy=False
    e_=put(tape('debut',4,.6),0,0,h/2,rx=-5,rz=-6); notfor(hs,e_); spot((-1.5,-.2,6.4),(0,-.1,.6),2600,(1,.88,.68),22,.25,.05); spot((1.7,.1,6.4),(.05,-.1,.6),2300,(1,.90,.72),22,.25,.05); spot((.1,1.6,6.6),(.05,0,.9),1800,(1,.84,.62),22,.25,.05); soft((-2.1,-4.5,2.2),(0,0,1.0),1.5,86,(1,.94,.86)); soft((2.9,-2.6,1.5),(.2,0,1),1.3,46,(.35,.80,.86)); view(.26,1.05,12)
def cloudsheet(pic,w,hh,loc):
    t,A,im,tr,ou=sheet_(pic,w,hh,loc); em=A('ShaderNodeEmission'); em.inputs[1].default_value=.95; mx=A('ShaderNodeMixShader'); t.links.new(im.outputs[0],em.inputs[0]); t.links.new(im.outputs[1],mx.inputs[0]); t.links.new(tr.outputs[0],mx.inputs[1]); t.links.new(em.outputs[0],mx.inputs[2]); t.links.new(mx.outputs[0],ou.inputs[0])
def ground(pic_,w_,hh,loc,rz=0): # a picture that lies flat, with holes
    bm=bmesh.new(); V=[bm.verts.new(v) for v in((-w_/2,-hh/2,0),(w_/2,-hh/2,0),(w_/2,hh/2,0),(-w_/2,hh/2,0))]; f=bm.faces.new(V); uv=bm.loops.layers.uv.new('u')
    for l_,c_ in zip(f.loops,((0,0),(1,0),(1,1),(0,1))): l_[uv].uv=c_
    m=bpy.data.materials.new('g'+pic_); m.use_nodes=True; t=m.node_tree; A=t.nodes.new; im=A('ShaderNodeTexImage'); im.image=bpy.data.images.load(OS_.path.abspath(pic_)); p_=t.nodes['Principled BSDF']; t.links.new(im.outputs[0],p_.inputs['Base Color']); t.links.new(im.outputs[1],p_.inputs['Alpha']); p_.inputs['Roughness'].default_value=.6; o=obj('gr',bm,[m],False); o.location=loc; o.rotation_euler=(0,0,rz); return o
def smooth_noise(nx,ny,f,seed):
    g=np.random.default_rng(seed).random((f+3,f+3)); yi,xi=np.linspace(0,f,ny),np.linspace(0,f,nx); y0,x0=yi.astype(int),xi.astype(int); fy,fx=(yi-y0)[:,None],(xi-x0)[None]; fy,fx=fy*fy*(3-2*fy),fx*fx*(3-2*fx); a=g[y0][:,x0]; b=g[y0][:,x0+1]; c=g[y0+1][:,x0]; d=g[y0+1][:,x0+1]; return (a*(1-fx)+b*fx)*(1-fy)+(c*(1-fx)+d*fx)*fy-.5
def e4(): # Possible Love: the full moon over the sea, and the camera that films it
    skyb([(-.3,'#03090c'),(0,'#3d6f80'),(.05,'#28566c'),(.20,'#123649'),(1,'#061823')],.50,1.0); rn=random.Random(5)
    nx,ny=620,1000; x=np.linspace(-2.6,2.6,nx); y=np.linspace(-4.6,2.6,ny); X,Y=np.meshgrid(x,y); N=lambda f,s_: smooth_noise(nx,ny,f,s_); Z=.085*N(5,1)+.045*N(13,2)+.020*N(34,3)+.010*N(80,4)+.006*N(170,5)+.008*np.sin(Y*34+5*N(7,6)+X*3)*np.clip(N(6,7)+.35,0,1)-.060*np.clip((Y-.75)/1.1,0,1)**1.3-.03+.20*np.exp(-((X+.05)/.85)**4-((Y+.30)/.24)**2)+.16*np.exp(-((X-.75)/.30)**2-((Y-.05)/.35)**2)
    for fx,fy,a,s_ in((-.34,-3.18,.10,1),(-.17,-2.84,.16,-1),(.24,-3.30,-.12,1),(.44,-2.98,-.06,-1),(-.72,-.75,.1,1),(-.90,-1.35,.1,-1),(.92,-.6,-.1,1)): # people have walked here
        c_,n_=math.cos(a),math.sin(a); u=(X-fx)*c_+(Y-fy)*n_; v=-(X-fx)*n_+(Y-fy)*c_; d=np.minimum(np.hypot(u/.050,(v+.075)/.055),np.minimum(np.hypot((u-.006*s_)/.060,(v-.045)/.075),np.hypot((u-.012*s_)/.040,v/.09))); Z+=-.034*np.clip(1.15-d,0,1)**.6+.011*np.exp(-((d-1.25)/.22)**2)
        for k in range(5): d=np.hypot(u-(.050-.024*k)*s_,(v-.145+.008*k*k*.7))/(.017-.0014*k); Z-=.022*np.clip(1.2-d,0,1)
    sd=mat('sand',hexc('#8f8271'),.9,Specular_IOR_Level=.3); bump(sd,260,.0035,6); t=sd.node_tree; A=t.nodes.new; co=A('ShaderNodeTexCoord'); se=A('ShaderNodeSeparateXYZ'); nz=A('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=320; nz.inputs['Detail'].default_value=2; n2=A('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=3; n2.inputs['Detail'].default_value=6; ad=A('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; ad.inputs[1].default_value=.9; rp=A('ShaderNodeValToRGB'); rp.color_ramp.elements[0].position=.55; rp.color_ramp.elements[0].color=(1,1,1,1); rp.color_ramp.elements[1].position=.85; rp.color_ramp.elements[1].color=(.26,.27,.30,1); gr=A('ShaderNodeValToRGB'); gr.color_ramp.elements[0].position=.36; gr.color_ramp.elements[0].color=hexc('#5d5348'); gr.color_ramp.elements[1].position=.62; gr.color_ramp.elements[1].color=hexc('#b0a28c'); mu=A('ShaderNodeMix'); mu.data_type='RGBA'; mu.blend_type='MULTIPLY'; mu.inputs[0].default_value=1; mr=A('ShaderNodeMapRange'); mr.inputs[1].default_value=.55; mr.inputs[2].default_value=.85; mr.inputs[3].default_value=.9; mr.inputs[4].default_value=.16; L=t.links
    L.new(co.outputs['Object'],se.inputs[0]); L.new(co.outputs['Object'],nz.inputs['Vector']); L.new(co.outputs['Object'],n2.inputs['Vector']); L.new(n2.outputs[0],ad.inputs[0]); L.new(se.outputs['Y'],ad.inputs[2]); L.new(ad.outputs[0],rp.inputs[0]); L.new(ad.outputs[0],mr.inputs[0]); L.new(nz.outputs[0],gr.inputs[0]); L.new(gr.outputs[0],mu.inputs[6]); L.new(rp.outputs[0],mu.inputs[7]); q=t.nodes['Principled BSDF']; L.new(mu.outputs[2],q.inputs['Base Color']); L.new(mr.outputs[0],q.inputs['Roughness']); field(X,Y,Z,sd)
    sh=[mat('sh%d'%k,hexc(c),.5) for k,c in enumerate(('#d9cdbb','#8a7a6c','#4c4a4a'))]
    for m in sh: dots([(rn.uniform(-1.4,1.4),rn.uniform(-3.7,.8),-.030+rn.uniform(-.004,.010),rn.uniform(.003,.011)) for _ in range(150)],m,2)
    bpy.ops.mesh.primitive_plane_add(size=1); SEA=bpy.context.object; m=SEA.modifiers.new('o','OCEAN'); m.geometry_mode='GENERATE'; m.repeat_x=3; m.repeat_y=3; m.spatial_size=24; m.size=1; m.resolution=m.viewport_resolution=17; m.wave_scale=.20; m.wave_scale_min=.02; m.choppiness=1.25; m.wind_velocity=5.5; m.wave_alignment=.4; m.wave_direction=math.radians(80); m.time=3; m.random_seed=8; SEA.location=(-36,1.72,-.085); wa=mat('wat',hexc('#05202b'),.06,IOR=1.33); bump(wa,26,.006,4); SEA.data.materials.append(wa)
    ground('s3/t/foam.png',5.2,1.75,(.1,1.62,-.045),math.pi); ground('s3/t/foam.png',7.5,1.3,(-.9,2.75,.01),math.pi+.02)
    lightsheet('s3/t/moonreal.png',3.9,3.9,(-2.45,26,6.55),1.05); lightsheet('s3/t/glowm.png',12,12,(-2.45,26.2,6.55),.40); cloudsheet('s3/t/nightclouds.png',30,11,(-1,25,3.4))
    for n_ in('s3/t/glowm.png','s3/t/moonreal.png','s3/t/nightclouds.png'): bpy.data.objects[n_].visible_glossy=False
    gl=area((-2.9,24,5.2),(.2,2,-.1),1.5,2400,(1,.94,.78))
    def handycam(x,y,z,k,rz): # a camera from a family's cupboard
        blk=mat('cmb',(.020,.020,.022,1),.46,Coat_Weight=.15); bump(blk,300,.0006,2); gry=mat('cmg',(.16,.16,.17,1),.32,.6); rub=mat('cmr',(.010,.010,.011,1),.75); wh_=mat('cmw',(.72,.72,.70,1),.5); g=bpy.data.objects.new('cam_',None); C.objects.link(g); g.location=(x,y,z); g.scale=(k,k,k); g.rotation_euler=(0,0,math.radians(rz)); zt=.02
        box_(.150,.36,.175,(0,.0,zt+.105),blk,.030,g,6); box_(.156,.20,.120,(0,-.05,zt+.100),gry,.022,g,5); box_(.160,.006,.150,(0,.055,zt+.105),rub,.002,g); box_(.120,.16,.050,(0,.05,zt+.205),blk,.020,g,5)
        for a,b,c in((.085,.10,.17),(.074,.20,.05),(.092,.245,.06)): q=lathe([(0,0),(a*.94,0),(a,.008),(a,c-.01),(a*.92,c),(0,c)] if c>.055 and b<.2 else [(a*.80,0),(a,0),(a,c),(a*.90,c),(a*.80,.01)],blk if b<.24 else rub,(0,b,zt+.118),64); q.parent=g; q.rotation_euler=(math.radians(-90),0,0)
        gs=lathe([(0,.03),(.03,.027),(.055,.016),(.066,0)],mat('lens',(.02,.01,.06,1),.02,Coat_Weight=1,IOR=1.9),(0,.262,zt+.118),48); gs.parent=g; gs.rotation_euler=(math.radians(-90),0,0)
        q=lathe([(0,0),(.030,0),(.034,.01),(.034,.10),(.042,.115),(.042,.14),(.030,.145),(0,.13)],blk,(0,-.10,zt+.235),40); q.parent=g; q.rotation_euler=(math.radians(80),0,0)
        for u in range(5): box_(.010,.016,.008,(-.030+u*.015,-.176,zt+.190),wh_ if u==2 else gry,.002,g)
        sp_=[(.080,-.13,zt+.05),(.118,-.10,zt+.03),(.140,0,zt+.045),(.118,.10,zt+.07),(.080,.13,zt+.09)]
        for dz in(0,.012,.024,.036): q=wire([(a,b,c+dz) for a,b,c in sp_],.008,rub); q.parent=g
        q=lathe([(0,0),(.016,0),(.018,.004),(.018,.012),(0,.014)],mat('red_',hexc('#b3161a'),.35),(.030,-.184,zt+.150),24); q.parent=g; q.rotation_euler=(math.radians(90),0,0)
        sc=bpy.data.objects.new('scr',None); C.objects.link(sc); sc.parent=g; sc.location=(-.084,-.12,zt+.115); sc.rotation_euler=(0,0,math.radians(-rz*.7)); box_(.030,.030,.12,(0,.012,0),gry,.008,sc); box_(.305,.020,.185,(-.170,0,0),blk,.014,sc,5); box_(.276,.006,.156,(-.172,-.009,0),rub,.004,sc); box_(.262,.003,.146,(-.172,-.0125,0),pic('s3/t/camscreen.png',.262,.146,1.15),0,sc)
        d=dots([(.052,.155,zt+.214,.006)],shine((1,.05,.03,1),14),2); d.parent=g; return g
    e_=put(tape('possible-love',4,.6),0,0,h/2-.36,rx=-9,ry=-14,rz=17)
    hc=handycam(.10,.0,h/2-.018,.92,-30); hc.parent=e_; notfor(gl,e_); notfor(spot((-2.8,4.4,4.6),(0,0,1.3),760,(.82,.92,1),36,.8,.2),SEA); notfor(spot((-3.2,7.5,5.2),(.1,-2.6,0),2600,(.74,.87,1),40,.9,.35),SEA); soft((-2.3,-4.5,2.7),(0,0,1.0),1.5,98,(.93,.97,1)); soft((2.6,-3.4,1.6),(.6,0,.9),1.6,34,(1,.80,.62)); view(.72,.95,12,-4)
def cutc(pic,w,hh,loc,c):
    t,A,im,tr,ou=sheet_(pic,w,hh,loc); df=A('ShaderNodeEmission'); df.inputs[0].default_value=hexc(c); df.inputs[1].default_value=.55; mx=A('ShaderNodeMixShader'); t.links.new(im.outputs[1],mx.inputs[0]); t.links.new(tr.outputs[0],mx.inputs[1]); t.links.new(df.outputs[0],mx.inputs[2]); t.links.new(mx.outputs[0],ou.inputs[0])
def sdfmesh(name,f,m,lo,hi,n=120): # a body from a formula, kept on disk
    P=f's3/t/{name}.npz'
    if not OS_.path.exists(P):
        from skimage.measure import marching_cubes
        g=[np.linspace(lo[k],hi[k],n) for k in range(3)]; X,Y,Z=np.meshgrid(*g,indexing='ij'); V,F,_,_=marching_cubes(f(X,Y,Z),0); V=np.array(lo)+V*(np.array(hi)-np.array(lo))/(n-1); np.savez(P,V=V,F=F[:,::-1])
    q=np.load(P); me=bpy.data.meshes.new(name); me.from_pydata(q['V'].tolist(),[],q['F'].tolist()); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.materials.append(m); o=bpy.data.objects.new(name,me); C.objects.link(o); return o
def flat(c,e=1): # a far thing in the mist: only its colour
    m=mat('flat'+c,(0,0,0,1),1,Specular_IOR_Level=0); p=m.node_tree.nodes['Principled BSDF']; p.inputs['Emission Color'].default_value=hexc(c); p.inputs['Emission Strength'].default_value=e; return m
def e5(): # I Play Rocky: a grey morning at the top of the steps, the city below, and the pigeons fly up
    skyb([(-.3,'#5c6670'),(-.01,'#e9d3bd'),(.05,'#d3ccc6'),(.16,'#a9b6c3'),(.45,'#7f92a6'),(1,'#5f748b')],1.0,1.0); rn=random.Random(7)
    st=mat('slab',hexc('#8d8c88'),.42,Specular_IOR_Level=.6); bump(st,22,.004,9); t=st.node_tree; nz=t.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=1.3; nz.inputs['Detail'].default_value=6; mr=t.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value=.42; mr.inputs[2].default_value=.60; mr.inputs[3].default_value=.06; mr.inputs[4].default_value=.62; co=t.nodes.new('ShaderNodeTexCoord'); t.links.new(co.outputs['Object'],nz.inputs['Vector']); t.links.new(nz.outputs[0],mr.inputs[0]); t.links.new(mr.outputs[0],t.nodes['Principled BSDF'].inputs['Roughness'])
    for j in range(7):
        for i in range(-5,6): box_(.985,.985,.12,(i+.5*(j%2),-4.4+j,-.06+rn.uniform(-.002,.002)),st,.008)
    for k in range(5): box_(12,.42,.14,(0,2.7+k*.42,-.19-.14*k),st,.008)
    _b=set(bpy.data.objects)
    for k,(y,c,c2) in enumerate(((62,'#a3b1be','#b4bfca'),(50,'#8799aa','#9aaab8'),(39,'#6b7f92','#8394a4'))):
        x=-15
        while x<15:
            w_=rn.uniform(1.2,2.8); hh=rn.uniform(3.4,8.2)*(y/50) if k<2 else rn.uniform(2.2,5.4)
            if k==2 and -5.8<x+w_/2<-2.3: x+=w_; continue
            box_(w_,1,hh+5,(x+w_/2,y,(hh-5)/2),flat(c,.92),0)
            if rn.random()<.3: box_(.07,.07,rn.uniform(.8,1.9),(x+w_/2,y,hh+.5),flat(c,.92),0)
            for _ in range(int(w_*hh*.55)): box_(.10,.04,.16,(x+rn.uniform(.15,w_-.15),y-.52,rn.uniform(.5,hh-.3)),flat(rn.choice((c2,c2,c2,'#ffd9a0')),1.0),0)
            x+=w_+rn.uniform(0,.5)
    T_=flat('#5d7183',.92); tx,ty=-3.95,38 # City Hall: tower, clock, dome, and the little man on top
    for w_,z0,z1 in((2.5,-4,5.3),(2.1,5.3,7.4),(1.7,7.4,8.6)): box_(w_,w_,z1-z0,(tx,ty,(z0+z1)/2),T_,0)
    for w_,z in((2.75,5.3),(2.35,7.4),(1.9,8.6)): box_(w_,w_,.16,(tx,ty,z),flat('#4f6274',.92),0)
    o=lathe([(0,0),(.46,0),(.46,.05),(0,.05)],flat('#ffe9bd',1.05),(tx,ty-1.06,6.45),40); o.rotation_euler=(math.radians(90),0,0); lathe([(.80,0),(.74,.42),(.52,.84),(.26,1.08),(.24,1.42),(.10,1.5),(.07,1.95),(0,2.0)],T_,(tx,ty,8.65),32); cty=bpy.data.objects.new('cty',None); C.objects.link(cty)
    for o in set(bpy.data.objects)-_b-{cty}: o.parent=cty
    cty.scale=(1.0,1,1.52)
    for _ in range(150): lathe([(0,-.5),(.5,-.3),(.62,0),(.42,.36),(0,.5)],one('bush%d'%rn.randrange(3),lambda: mat('bu%d'%rn.randrange(99),hexc(rn.choice(('#5b4a3c','#6d5a44','#4c4a44'))),.95)),(rn.uniform(-9,9),rn.uniform(13,24),rn.uniform(-2.7,-1.5)),8).scale=(1.2,1,1.1)
    pg=[mat('pg%d'%k,hexc(c),.7) for k,c in enumerate(('#8d959e','#e4e6e8','#565e67'))]
    def bird(x,y,z,k,a,f,m):
        g=bpy.data.objects.new('bird',None); C.objects.link(g); g.location=(x,y,z); g.scale=(k,k,k); g.rotation_euler=(rn.uniform(-.3,.3),rn.uniform(-.5,.5),a)
        bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=20,v_segments=12,radius=1)
        for v in bm.verts: q=v.co; r_=.20*(1-.35*max(0,q.y)) ; v.co=Vector((q.x*r_,q.y*.52,q.z*r_))
        obj('bb',bm,[m]).parent=g; bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=16,v_segments=10,radius=.125); o=obj('bh',bm,[m]); o.parent=g; o.location=(0,.53,.10)
        bm=bmesh.new(); V=[bm.verts.new(v) for v in((-.07,-.42,0),(.07,-.42,0),(.20,-.90,.02),(-.20,-.90,.02))]; bm.faces.new(V); obj('bt',bm,[m],False).parent=g
        for s_ in(-1,1):
            bm=bmesh.new(); A_=[(0,.28),(.34,.40),(.72,.30),(1.20,-.10)]; B_=[(0,-.26),(.34,-.32),(.70,-.34),(1.20,-.14)]; up=lambda u: f*u*(1-.25*u); L1=[bm.verts.new((s_*a,b,up(a))) for a,b in A_]; L2=[bm.verts.new((s_*a,b,up(a)-.03)) for a,b in B_]
            for i in range(3): bm.faces.new((L1[i],L1[i+1],L2[i+1],L2[i]))
            o=obj('bw',bm,[m],True); o.parent=g; q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.02
    for x,y,z,k,a,f in((.02,2.6,2.50,.24,.5,.9),(.34,1.6,2.20,.20,-.7,1.0),(.62,2.2,2.42,.22,-.5,-.35),(.95,3.2,2.62,.24,-.9,.8),(.86,1.5,1.66,.19,-1.0,.5),(-.80,1.2,1.42,.17,1.2,1.0),(1.35,5.6,3.05,.24,-.3,.3),(.45,6.0,3.20,.24,.4,-.3),(1.02,1.7,1.12,.18,-.8,-.3)): bird(x,y,z+.095*(y+6.2)-.25,k,a,f,rn.choice(pg))
    e_=put(tape('i-play-rocky',3.5,.6),0,0,h/2+.02,rx=-9,ry=5,rz=-21)
    notfor(sun((-.62,-.30,-.35),2.2,2.5,(1,.78,.56)),e_); spot((3.0,2.2,2.2),(.2,0,1.1),240,(1,.74,.50),44,.8,.3); soft((-2.3,-4.5,2.9),(0,0,1.0),2.0,105,(.92,.96,1)); view(.12,1.06,14,7)
def leaf_(pic_,w_,hh,curl,seed): # a sheet of paper in the wind
    u=np.linspace(0,1,24); v=np.linspace(0,1,32); U,V_=np.meshgrid(u,v); D=curl*(.16*np.sin(U*3.0+seed)+.10*np.sin(V_*3.6+seed*2)+.06*np.sin(U*5+V_*4+seed))*hh; o=field((U-.5)*w_,D,(.5-V_)*hh,one('m'+pic_,lambda: bpy.data.materials.new(pic_))); m=o.data.materials[0]; lay=o.data.uv_layers.new(name='u'); L_=np.zeros(len(o.data.loops),int); o.data.loops.foreach_get('vertex_index',L_); lay.data.foreach_set('uv',np.stack([U.ravel()[L_],1-V_.ravel()[L_]],1).ravel())
    if not m.get('ok'):
        m['ok']=1; m.use_nodes=True; t=m.node_tree; t.nodes.clear(); A=t.nodes.new; im=A('ShaderNodeTexImage'); im.image=bpy.data.images.load(OS_.path.abspath(pic_)); d1=A('ShaderNodeBsdfDiffuse'); tl=A('ShaderNodeBsdfTranslucent'); mx=A('ShaderNodeMixShader'); mx.inputs[0].default_value=.35; ou=A('ShaderNodeOutputMaterial')
        for n_ in(d1,tl): t.links.new(im.outputs[0],n_.inputs['Color'])
        t.links.new(d1.outputs[0],mx.inputs[1]); t.links.new(tl.outputs[0],mx.inputs[2]); t.links.new(mx.outputs[0],ou.inputs[0])
    return o
def e6(): # Elsinore: the theatre of raw concrete is the castle; the pages of Hamlet fly off its walls
    skyb([(-.3,'#0e0a18'),(-.01,'#c97a4a'),(.05,'#8d4a7c'),(.16,'#4a2a78'),(.40,'#22154a'),(1,'#0d0a22')],.42,1.0); rn=random.Random(5)
    def conc(n,c,ro): # boards have left their marks in it
        m=mat(n,hexc(c),ro,Specular_IOR_Level=.4); t=m.node_tree; A=t.nodes.new; bump(m,5,.03,9); co=A('ShaderNodeTexCoord'); w_=A('ShaderNodeTexWave'); w_.bands_direction='Z'; w_.inputs['Scale'].default_value=1.9; w_.inputs['Distortion'].default_value=.35; w_.inputs['Detail'].default_value=3; w_.wave_profile='SAW'; b=A('ShaderNodeBump'); b.inputs['Distance'].default_value=.05; p_=t.nodes['Principled BSDF']; old=p_.inputs['Normal'].links[0].from_socket; t.links.new(co.outputs['Object'],w_.inputs['Vector']); t.links.new(w_.outputs[1],b.inputs['Height']); t.links.new(old,b.inputs['Normal']); t.links.new(b.outputs[0],p_.inputs['Normal'])
        nz=A('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=1.3; nz.inputs['Detail'].default_value=8; rp=A('ShaderNodeValToRGB'); rp.color_ramp.elements[0].position=.34; rp.color_ramp.elements[0].color=tuple(v*.42 for v in hexc(c)[:3])+(1,); rp.color_ramp.elements[1].position=.62; rp.color_ramp.elements[1].color=hexc(c); t.links.new(co.outputs['Object'],nz.inputs['Vector']); t.links.new(nz.outputs[0],rp.inputs[0]); t.links.new(rp.outputs[0],p_.inputs['Base Color']); return m
    cc=conc('conc','#a79c90',.85); gl_=shine(hexc('#ffb04a'),3.2); wet=conc('wet','#6f6862',.20)
    for i in range(-6,7):
        for j in range(8): box_(1.18,1.18,.2,(i*1.2,-4.2+j*1.2,-.1+rn.uniform(-.003,.003)),wet,.008)
    def merlons(x,y,w_,d,z,k): # the battlements
        n=max(3,int(w_/(k*1.75))); st=w_/n
        for i in range(n): box_(st*.56,d,k*1.15,(x-w_/2+st*(i+.5),y-.02,z+k*.55),cc,.015)
    def tower(x,y,w_,top,k,slits):
        box_(w_,w_*.9,top+1,(x,y,top/2-.5),cc,.02); box_(w_*1.10,w_*1.0,.26,(x,y,top-.10),cc,.02); merlons(x,y-w_*.47,w_*1.10,.22,top+.02,k)
        for dx,z,hh in slits: box_(.10,.05,hh,(x+dx,y-w_*.455,z),gl_,0)
    tower(-.35,17,4.0,5.55,.42,((-1.2,4.75,.62),(-.4,4.75,.62),(.4,4.75,.62),(1.2,4.75,.62))); tower(-3.15,11,2.1,5.0,.30,((-.5,4.2,.5),(.1,4.2,.5),(.6,4.2,.5),(.1,3.1,.5),(.6,3.1,.5),(.6,1.9,.5))); tower(3.05,12,2.3,4.75,.30,((-.6,3.95,.5),(-.05,3.95,.5),(.5,3.95,.5),(-.6,2.8,.5),(-.05,2.8,.5),(-.6,1.6,.5)))
    for k,(z,y) in enumerate(((.95,6.4),(1.75,7.3),(2.55,8.2),(3.30,9.1))): # the long terraces, light under each
        box_(16,2.2,.20,(0,y,z),cc,.02); box_(16,.14,.34,(0,y-1.06,z+.20),cc,.015); box_(16,.05,.05,(0,y-.55,z-.13),shine(hexc('#ffa23e'),4.5),0); box_(16,.2,.9,(0,y+.9,z-.5),cc,0)
        for x in(-3.6,-2.2,2.0,3.5): box_(.34,.34,.8,(x+.3*k,y-.5,z-.5),cc,.02)
    haze(18,22,9,(0,10.5,4),.020,(.86,.72,1),.3,.35)
    for a,b,e,c,w_ in(((-4.6,8.2,.6),(-3.0,11,4.6),6500,'#8a3cff',50),((4.9,8.6,.6),(3.0,12,4.4),6500,'#a03cff',50),((-1.6,11.5,2.6),(-.5,16,5.4),9000,'#8440ff',60),((1.6,11.5,2.6),(.3,16,5.4),7000,'#ff7a3a',50)): spot(a,b,e,c,w_,.7,.3)
    V=[leaf_('s3/t/page.png',.30,.424,1.0+.5*k,k*1.7) for k in range(6)]; P=[]
    for k in range(34):
        u=rn.random(); y=rn.uniform(-.6,8); ds=y+6.2; side=rn.choice((-1,1)); x=.25-.04*ds+ds*side*rn.uniform(.075,.185); z=.95+ds*(rn.uniform(.165,.245) if abs(x-.02)<.118*ds else rn.uniform(-.06,.245)); P.append((x,y,z))
    P=[q for q in P if not(q[1]<1.6 and abs(q[0]-(.25-.04*(q[1]+6.2)))<.135*(q[1]+6.2))]+[(-.74,-.8,1.62),(1.02,-.3,2.02),(-.88,.3,.80),(.62,.9,2.42)]
    for x,y,z in P: o=V[rn.randrange(6)].copy(); C.objects.link(o); o.location=(x,y,z); o.rotation_euler=(rn.uniform(-1.1,1.1),rn.uniform(-2.5,2.5),rn.uniform(-1,1)); k=rn.uniform(.75,1.15); o.scale=(k,k,k)
    for o in V: o.hide_render=True
    for x,y,a in((-.34,-3.0,.5),(.30,-3.12,-.35),(.02,-2.86,1.3)): o=leaf_('s3/t/page.png',.30,.424,.30,a*3); o.location=(x,y,.035); o.rotation_euler=(-math.pi/2+.02,0,a)
    e_=put(tape('elsinore',4,.6),0,0,h/2+.10,rx=7,ry=-12,rz=19); spot((-2.5,3.0,3.3),(-.1,0,1.2),620,'#9a5cff',44,.7,.2); spot((2.6,2.8,2.6),(.3,0,1.2),700,'#ff9a48',44,.7,.2); notfor(soft((-1.5,-3.6,4.4),(0,1.4,1.8),1.2,60,(1,.86,.72)),e_)
    soft((-2.1,-4.5,2.7),(0,0,1.0),1.4,96,(1,.92,.84)); soft((2.7,-3.2,1.5),(.2,0,1),1.4,30,(.70,.50,1)); view(.80,1.0,14,4)
def e7(): # Obsession: she has taped the front door shut from the inside
    world(.004,(1,.5,.45)); rn=random.Random(12); wl=mat('wall7',hexc('#4a1d1f'),.9); bump(wl,30,.004,8); box_(9,.1,6,(0,1.62,3),wl,0)
    for i in range(-22,23): box_(.05,.012,6,(i*.2,1.565,3),mat('st7',hexc('#5f2627'),.85) if i==-22 else bpy.data.materials['st7'],0)
    fl=wood('#4a2c20','#22120e',1.1,.30); [box_(.30,7,.05,(i*.305,-1.9,-.026),fl,.004) for i in range(-14,15)]
    dw=wood('#54261f','#2b100e',.9,.38); fr=mat('fr7',hexc('#8a6a58'),.5); bump(fr,40,.003,6); X0,X1,Zt=-1.02,.98,2.86
    for x in(X0-.10,X1+.10): box_(.20,.16,3.1,(x,1.52,1.55),fr,.02)
    box_(2.5,.16,.22,(-.02,1.52,Zt+.13),fr,.02)
    glow_=shine(hexc('#ff2414'),9); box_(2.02,.01,2.92,(-.02,1.555,1.45),glow_,0) # the light outside, only in the cracks
    gx0,gx1,gz0,gz1=-.72,.68,1.98,2.60; y_=1.50 # the door, with a window in its top
    for a in((X0+.012,gx0,.012,Zt-.014),(gx1,X1-.012,.012,Zt-.014),(gx0,gx1,.012,gz0),(gx0,gx1,gz1,Zt-.014)): box_(a[1]-a[0],.07,a[3]-a[2],((a[0]+a[1])/2,y_,(a[2]+a[3])/2),dw,.006)
    for x in(-.255,.215): box_(.045,.08,gz1-gz0,(x,y_,(gz0+gz1)/2),dw,.008)
    for x,z,w_,hh in((-.50,1.1,.62,1.2),(.46,1.1,.62,1.2)): box_(w_,.02,hh,(x,y_-.042,z),dw,.012); box_(w_-.14,.03,hh-.14,(x,y_-.052,z),dw,.014)
    gm=mat('gls',hexc('#ff5a3a'),.35); p_=gm.node_tree.nodes['Principled BSDF']; p_.inputs['Emission Color'].default_value=hexc('#ff2a16'); p_.inputs['Emission Strength'].default_value=1.9; bump(gm,40,.02,4); box_(gx1-gx0,.02,gz1-gz0,((gx0+gx1)/2,y_+.02,(gz0+gz1)/2),gm,0)
    br=mat('brs',hexc('#b98a3e'),.25,1); dots([(.86,1.40,1.06,.055)],br,3); lathe([(0,0),(.05,0),(.05,.02),(0,.02)],br,(.86,1.46,1.06),32).rotation_euler=(math.radians(90),0,0); dots([(.86,1.44,1.30,.03)],br,3)
    tm=mat('duct',hexc('#8b9094'),.30,.40,Specular_IOR_Level=.7); t=tm.node_tree; A=t.nodes.new; bump(tm,90,.0012,3); co=A('ShaderNodeTexCoord'); wv=A('ShaderNodeTexWave'); wv.bands_direction='X'; wv.inputs['Scale'].default_value=60; b=A('ShaderNodeBump'); b.inputs['Distance'].default_value=.0014; q=t.nodes['Principled BSDF']; old=q.inputs['Normal'].links[0].from_socket; t.links.new(co.outputs['UV'],wv.inputs['Vector']); t.links.new(wv.outputs[1],b.inputs['Height']); t.links.new(old,b.inputs['Normal']); t.links.new(b.outputs[0],q.inputs['Normal'])
    def strip(x,z,L,a,y,w_=.115,sag=0,m=tm): # one pull of tape: torn ends, creases, an edge that lifts
        n1,n2=90,9; U=np.linspace(-.5,.5,n1); V_=np.linspace(-.5,.5,n2); uu,vv=np.meshgrid(U,V_); sd=rn.uniform(0,99); e1,e2=.5*.035*np.sin(vv*19+sd)+.012*np.sin(vv*47+sd*2),.5*.035*np.sin(vv*17+sd*3)+.012*np.sin(vv*53+sd); px=uu*L+np.where(uu<-.48,e1,0)+np.where(uu>.48,e2,0); pz=vv*w_*(1+.05*np.sin(uu*L*9+sd)); cr=.010*np.abs(np.sin(uu*L*rn.uniform(5,9)+vv*rn.uniform(-4,4)+sd))**8+.004*np.sin(uu*L*23+vv*6+sd); D=-(cr+.006+sag*(1-4*uu*uu)); c_,s_=math.cos(a),math.sin(a); o=field(x+px*c_-pz*s_,y+D,z+px*s_+pz*c_,m); o.data.flip_normals() if 0 else None; md=o.modifiers.new('s','SOLIDIFY'); md.thickness=.002
        lay=o.data.uv_layers.new(name='u'); L_=np.zeros(len(o.data.loops),int); o.data.loops.foreach_get('vertex_index',L_); lay.data.foreach_set('uv',np.stack([(uu*L).ravel()[L_],(vv*w_).ravel()[L_]],1).ravel()); return o
    k=0 # first along the cracks, then crosswise, then in panic
    for z in(.35,.72,1.16,1.52,1.88,2.20,2.52,2.74): strip(X0+rn.uniform(-.02,.06),z,rn.uniform(.55,.9),rn.uniform(-.30,.30),1.435-.004*k); strip(X1+rn.uniform(-.06,.02),z+rn.uniform(-.08,.08),rn.uniform(.55,.9),rn.uniform(-.30,.30),1.430-.004*k); k+=1
    for x in(-.72,-.30,.12,.55): strip(x,Zt+rn.uniform(-.03,.03),rn.uniform(.5,.8),math.pi/2+rn.uniform(-.35,.35),1.40-.004*k); k+=1
    for x,z,L,a in((-.02,1.5,3.5,.88),(-.02,1.5,3.5,-.90),(0,2.30,2.7,.13),(-.1,2.06,2.6,-.17),(.05,2.50,2.5,-.10),(-.5,2.3,1.3,1.1),(.55,2.28,1.3,-1.15),(0,1.3,2.5,.06),(.1,.9,2.5,-.12),(-.45,2.62,1.2,.5),(.48,2.60,1.2,-.42)): strip(x,z,L,a,1.385-.005*k); k+=1
    e_=put(tape('obsession',3.5,.6),0,0,h/2,rz=-18)
    strip(-.86,1.66,1.05,.50,-.02,.11,.05); strip(-.84,.66,1.0,-.34,-.03,.11,.05); strip(.72,1.74,.62,-.52,.02,.11,.03) # and the tape itself is caught
    haze(5,3.6,4,(0,-.1,1.8),.030,(1,.6,.55),.3,.5); 
    for x,z in((-1.02,1.6),(.98,1.6)): l_=area((x,1.44,z),(x*.4,-2.2,z*.7),.05,26,(1,.12,.06),2.6); l_.visible_camera=False
    l_=area((-.02,1.46,.02),(0,-2.5,.05),1.9,30,(1,.12,.06),.05); l_.visible_camera=False; l_=area((-.02,1.40,2.3),(0,-2,.8),1.3,90,(1,.14,.07),.5); l_.visible_camera=False
    notfor(soft((-2.6,-2.6,3.6),(0,1.4,1.9),.5,330,(.84,.92,1)),e_); soft((-2.1,-4.5,2.7),(0,0,1.0),1.3,92,(1,.90,.84)); soft((2.7,-3.0,1.5),(.2,0,1),1.3,36,(1,.20,.14)); spot((.9,-4.4,3.0),(.05,-3.0,0),40,(1,.7,.6),30,.8,.1); view(.95,1.0,14)
def e8(): # Rose: the war is over and the muskets stand together; on one of them hangs the cap of the woman the soldier was
    skyb([(-.3,'#3a3a3a'),(-.01,'#b9b9b7'),(.08,'#a5a5a3'),(.28,'#6d6d6c'),(1,'#3a3a3a')],.46,1.0); rn=random.Random(8); nr=np.random.default_rng(3)
    x=np.linspace(-14,14,300); y=np.linspace(-5,26,340); X,Y=np.meshgrid(x,y); gzf=lambda X,Y: .06*np.sin(X*.9+.4)+.05*np.sin(Y*.7+X*.4)+.02*np.sin(X*3.1-Y*2.3)-.07; field(X,Y,gzf(X,Y),bump(mat('so8',hexc('#3b3b3a'),.95),18,.035,9))
    for m_,c_,N,h0,h1 in(('g1_','#8f8f8c',26000,.05,.20),('g2_','#5c5c5a',20000,.05,.16),('g3_','#c6c6c2',7000,.10,.30)):
        gx=nr.uniform(-4.2,4.2,N)*(1+nr.random(N)*.9); gy=-4.4+14*nr.random(N)**1.2; hh=nr.uniform(h0,h1,N); g0=gzf(gx,gy)-.01; lx,ly=nr.normal(.05,.07,N),nr.normal(0,.05,N); w_=.0045; quads(np.stack([np.stack([gx-w_,gy,g0],1),np.stack([gx+w_,gy,g0],1),np.stack([gx+lx+.001,gy+ly,g0+hh],1),np.stack([gx+lx-.001,gy+ly,g0+hh],1)],1),mat(m_,hexc(c_),.85))
    bk=mat('brk8',hexc('#4a4a49'),.95); bump(bk,9,.05,9)
    for _ in range(46):
        y=rn.uniform(4.6,19); x=rn.uniform(-.22,.22)*(y+6.2)+.2; y+=3.4*(abs(x)<2.0 and y<8); r_=rn.uniform(.07,.19); o=lathe([(r_*1.5,-.3),(r_*1.05,.35),(r_,2),(r_*.8,7)],bk,(x,y,0),18); o.rotation_euler=(rn.uniform(-.03,.03),rn.uniform(-.06,.06),0)
        for _ in range(3): z=rn.uniform(1.6,5); s_=rn.choice((-1,1)); l_=rn.uniform(.5,1.4); wire([(x,y,z),(x+s_*l_*.5,y,z+l_*.35),(x+s_*l_,y-.1,z+l_*.5)],.022,bk)
    haze(14,20,9,(0,18,4),.10,(.95,.95,.95),.1,.35)
    def hung(pic_,w_,hh,x,y,z,a,seed): # cloth on the line: a flat shape with real folds
        n1,n2=90,150; u=np.linspace(0,1,n1); v=np.linspace(0,1,n2); U,V_=np.meshgrid(u,v); q=seed*2.1; Y=(.055*np.sin(U*15+q+1.2*np.sin(V_*3+q))*V_**.7+.030*np.sin(U*31+q*2+V_*4)*V_+.05*np.sin(V_*4+q)*V_+.012*np.sin(U*60+V_*9))*1.1; o=field((U-.5)*w_*(1-.06*V_),Y,-V_*hh,bpy.data.materials.new(pic_)); m=o.data.materials[0]; m.use_nodes=True; t=m.node_tree; t.nodes.clear(); A=t.nodes.new; lay=o.data.uv_layers.new(name='u'); L_=np.zeros(len(o.data.loops),int); o.data.loops.foreach_get('vertex_index',L_); lay.data.foreach_set('uv',np.stack([U.ravel()[L_],1-V_.ravel()[L_]],1).ravel())
        im=A('ShaderNodeTexImage'); im.image=bpy.data.images.load(OS_.path.abspath(pic_)); im.extension='CLIP'; d1=A('ShaderNodeBsdfDiffuse'); tl=A('ShaderNodeBsdfTranslucent'); mx=A('ShaderNodeMixShader'); mx.inputs[0].default_value=.30; tr=A('ShaderNodeBsdfTransparent'); m2=A('ShaderNodeMixShader'); ou=A('ShaderNodeOutputMaterial'); L=t.links
        for n_ in(d1,tl): L.new(im.outputs[0],n_.inputs['Color'])
        L.new(d1.outputs[0],mx.inputs[1]); L.new(tl.outputs[0],mx.inputs[2]); L.new(im.outputs[1],m2.inputs[0]); L.new(tr.outputs[0],m2.inputs[1]); L.new(mx.outputs[0],m2.inputs[2]); L.new(m2.outputs[0],ou.inputs[0]); o.location=(x,y,z); o.rotation_euler=(0,0,a)
    hung('s3/t/dress.png',.80,1.30,-1.02,7.02,3.90,.10,1); hung('s3/t/coat.png',.80,1.24,.62,6.98,3.88,-.12,3)
    wire([(-4.2,7.2,4.28),(-2.4,7.08,3.93),(-1.0,7.02,3.85),(-.2,7.0,3.825),(.62,6.98,3.84),(2.2,6.9,3.99),(4.2,6.8,4.33)],.011,mat('rp',hexc('#a9a9a4'),.9)); pgm=wood('#8b8b87','#5b5b58',2,.6)
    for x,y in((-1.17,7.02),(-.87,7.02),(.49,6.98),(.76,6.98)):
        for dx in(-.011,.011): box_(.017,.022,.10,(x+dx,y-.015,3.84),pgm,.003)
    e_=put(tape('rose',3.5,.6),0,0,h/2-.12,rx=-6,ry=6,rz=19); notfor(sun((.5,.42,-.5),2.0,2,(1,1,1)),e_); soft((-2.2,-4.5,2.8),(0,0,1.0),1.8,105,(1,1,1)); soft((2.7,-3.2,1.7),(.2,0,1),1.6,34,(1,1,1)); notfor(spot((-3.4,1.5,5.6),(-.95,7,3.4),1500,(1,1,1),22,.7,.2),e_); notfor(spot((3.2,1.5,5.2),(.62,7,3.5),900,(1,1,1),20,.7,.2),e_); spot((2.4,24,10.5),(.1,0,.8),60000,(1,1,1),20,.5,.8); lightsheet('s3/t/glowm.png',13,13,(1.1,19,5.6),.42); [setattr(bpy.data.objects[q],'visible_glossy',False) for q in('s3/t/glowm.png',)]; spot((-2.2,3.0,3.4),(-.1,0,1.3),420,(1,1,1),40,.7,.15); spot((2.6,2.6,2.8),(.3,0,1.2),520,(1,1,1),40,.7,.15); view(1.20,.95,12,-3)
def e9(): # Obsession: the toy from the crystal shop. The box is open and the twig is broken: the wish is made
    world(.010,(1,.45,.40)); rn=random.Random(4); nx,ny=420,620; x=np.linspace(-2.2,2.2,nx); z=np.linspace(-1.9,3.8,ny); X,Zz=np.meshgrid(x,z); N=lambda f,s_: smooth_noise(nx,ny,f,s_); D=.34+.16*N(4,1)+.085*np.sin(6*N(5,2)*2.2+X*2.4+Zz*1.3)+.03*N(14,3)+.05*np.abs(np.sin(5*N(4,5)+Zz*2.2))
    cl=mat('velv',hexc('#5c0a12'),.72,Sheen_Weight=1.0,Sheen_Roughness=.35,Sheen_Tint=hexc('#ff5a4a')); field(X,D,Zz,cl)
    def at(o,x,z,y,a): o.location=(x,y,z); o.rotation_euler=(0,math.radians(a),0); return o
    bx=at(bpy.data.objects.new('box',None),-.20,2.13,.06,-5); C.objects.link(bx); cb=mat('cbd',hexc('#d8c8a4'),.8); box_(1.56,.20,.645,(0,0,0),cb,.008,bx); o=box_(1.54,.004,.632,(0,-.104,0),printed('wbx','s3/t/willowbox.png','X',1.54,.632,rough=.42),0,bx)
    fl=box_(.20,.008,.62,(.84,-.06,0),cb,.002,bx); fl.rotation_euler=(0,0,-.75) # the flap stands open
    bt=mat('bt7',hexc('#6b4329'),.78); bump(bt,34,.010,7); wh_=mat('spl',hexc('#e8c48c'),.8)
    def twig(P,r0,r1,br_end):
        cu=bpy.data.curves.new('tw','CURVE'); cu.dimensions='3D'; cu.bevel_depth=1; cu.bevel_resolution=6; cu.use_fill_caps=True; sp=cu.splines.new('NURBS'); sp.points.add(len(P)-1); sp.order_u=3; sp.use_endpoint_u=True; sp.resolution_u=10
        for k,(p_,q) in enumerate(zip(sp.points,P)): p_.co=(*q,1); p_.radius=(r0+(r1-r0)*k/(len(P)-1))*(1+.12*math.sin(k*2.3))
        o=bpy.data.objects.new('tw',cu); C.objects.link(o); cu.materials.append(bt); a=Vector(P[-1]); d=(a-Vector(P[-2])).normalized()
        if br_end: # the white wood where it broke
            for _ in range(13): q=Vector((rn.uniform(-1,1),rn.uniform(-1,1),rn.uniform(-1,1))).cross(d)*r1*.75; L_=rn.uniform(.03,.11); bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=5,radius1=r1*.28,radius2=.001,depth=L_); o=obj('sp',bm,[wh_],False); o.location=a+q+d*(L_/2-.01); o.rotation_euler=(d+q*3).to_track_quat('Z','Y').to_euler()
    y_=-.02; zb=-.36
    twig([(-1.02,y_+.03,zb-.14),(-.80,y_-.01,zb-.05),(-.55,y_,zb-.06),(-.30,y_-.02,zb+.03),(-.09,y_-.03,zb+.02)],.030,.040,1); twig([(1.02,y_+.02,zb-.06),(.80,y_,zb-.16),(.52,y_-.02,zb-.10),(.30,y_-.02,zb-.17),(.12,y_-.04,zb-.10)],.022,.038,1)
    for P in([(-.80,y_,zb-.05),(-.74,y_-.04,zb+.08),(-.62,y_-.04,zb+.17)],[(-.42,y_-.01,zb-.01),(-.40,y_-.04,zb-.14),(-.30,y_-.05,zb-.24)],[(.66,y_-.01,zb-.13),(.70,y_-.04,zb+.02),(.82,y_-.05,zb+.10)],[(.42,y_-.02,zb-.14),(.36,y_-.05,zb-.27),(.24,y_-.05,zb-.35)]): twig(P,.014,.007,0)
    lf=mat('lfz',hexc('#5d6b2c'),.6); Q=[]
    for cx_,cz in((-.62,zb+.17),(-.30,zb-.24),(.82,zb+.10),(.24,zb-.35),(-.95,zb-.13),(.95,zb-.07),(-.9,1.75),(.95,1.95),(.9,1.1),(0,zb-.3),(-.2,zb+.18),(.4,zb+.12)):
        for _ in range(3): a=rn.uniform(0,6.28); L_=rn.uniform(.10,.19); c_,s_=math.cos(a),math.sin(a); w_=.016; yy=y_-.03+rn.uniform(0,.05); xx,zz=cx_+rn.uniform(-.07,.07),cz+rn.uniform(-.07,.07); Q.append([(xx,yy,zz),(xx+c_*L_/2-s_*w_,yy-.03,zz+s_*L_/2+c_*w_),(xx+c_*L_,yy-.01,zz+s_*L_),(xx+c_*L_/2+s_*w_,yy-.03,zz+s_*L_/2-c_*w_)])
    quads(np.array(Q),lf)
    cr=mat('cry',(1,.86,.88,1),.03,IOR=1.55,Transmission_Weight=.92); sv=mat('sv',(.8,.8,.82,1),.2,1) # crystals of the shop, and the necklace he did not buy
    for x,z,k,a in((.93,2.44,.15,20),(.80,2.56,.10,-30),(1.0,2.27,.09,70),(-1.03,1.55,.10,15),(1.03,.55,.11,-20),(-1.02,.20,.08,40)):
        bm=bmesh.new(); V=[]; n=6
        for zz,rr in((-.5,0),(-.42,.20),(.25,.24),(.5,0)): V.append([bm.verts.new((rr*math.cos(t*math.pi/3),rr*math.sin(t*math.pi/3),zz)) for t in range(n)] if rr else [bm.verts.new((0,0,zz))])
        for t in range(n): u=(t+1)%n; bm.faces.new((V[0][0],V[1][u],V[1][t])); bm.faces.new((V[1][t],V[1][u],V[2][u],V[2][t])); bm.faces.new((V[2][t],V[2][u],V[3][0]))
        o=obj('cry',bm,[cr],False); o.scale=(k*1.5,k*1.5,k*2.2); o.location=(x,.02,z); o.rotation_euler=(rn.uniform(-.2,.2),math.radians(a),rn.uniform(0,1))
    wire([(.93+.20*math.cos(t),.05,2.52+.13*math.sin(t)+.03*math.sin(3*t)) for t in [k*.33 for k in range(17)]],.0055,sv)
    e_=put(tape('obsession',3.5,.6),0,-.08,h/2-.02,rx=0,ry=8,rz=-9)
    spot((-3.2,-2.0,4.6),(-.1,.1,1.3),900,'#ff3320',52,.8,.12); spot((3.0,-1.4,-1.2),(.0,.1,.4),420,'#ff2a1c',60,.8,.12); notfor(spot((1.3,-3.4,4.2),(-.15,.0,2.1),330,(1,.86,.70),26,.6,.05),e_); notfor(spot((.3,-3.6,.9),(.0,0,-.45),120,(1,.82,.66),28,.7,.05),e_)
    soft((-2.1,-4.5,2.7),(0,0,1.0),1.3,96,(1,.90,.84)); cam((.0,-6.2,1.0),(0,0,1.0),50,14,(0,-.2,1),-4)
E_LIST=dict(e1=('wild-horse-nine',4,-5,(33,(1,.95,.88)),1),e2=('project-hail-mary',4.5,6,(42,(1,.90,.86)),-1),e3=('debut',4,2,(44,(1,.93,.84)),-1),e4=('possible-love',4,-6,(44,(.97,.98,1)),1),e5=('i-play-rocky',3.5,5,(40,(1,.97,.94)),-1),e6=('elsinore',4,-3,(46,(1,.94,.86)),1),e7=('obsession',3.5,4,(50,(1,.90,.86)),-1),e8=('rose',3.5,-4,(42,(1,1,1)),1),e9=('obsession',3.5,-5,(50,(1,.90,.86)),-1))
for _n_,(_s,_v,_r,_k,_d) in E_LIST.items(): globals()[_n_]=_e(globals()[_n_],_s,_v,_r,_k,sink=None if _n_ in('e2','e9') else 0,side=_d)
