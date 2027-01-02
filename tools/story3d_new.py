# the movies after the first eight (e..). One sentence each; read STORY-PICTURE-MANUAL.md first
# more light for the tape alone, in watts, by scene: the cover may not be darker than the real poster (tools/cover_light.py)
LIFT=dict(e1=150,ob5=420,e2=110,ob4=56,e3=30,e4=115,e6=82,e8=56,e5=16,e9=230)
# upper edge of the tape, as part of the height: Instagram covers the first .14, so what stands above the tape needs room below that line
ROOM=('e2','ob5','e4','e5','e8','f3','f4','i1','i2','i3','j2','j3','r1','r3','r4')
TOPS=dict(e1=.245,ob5=.245,e2=.255,ob4=.255,e4=.165,e5=.235,e8=.25,e9=.262)
def lift_():
    w_=LIFT.get(N)
    if w_: l=area((-1.9,-4.9,2.5),(0,0,1.0),1.5,w_,(1,.96,.92)); l.visible_glossy=False; l.visible_camera=False; onlyfor(l,TAPE)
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
    for q in((-1.86,12.2,2.35,10,3,None),(-.06,12.5,2.55,2,14,None),(1.74,12.2,2.35,-9,5,None),(-3.7,12.8,2.3,14,8,None),(3.6,12.8,2.3,-14,11,None)): moai(*q[:3],q[3],st,q[4],q[5],2.86)
    e_=put(tape('wild-horse-nine',4,.6),0,0,h/2-.06,rx=-4,ry=-5,rz=17)
    notfor(sun((.70,.50,-.56),4.6,.8,(1,.94,.82)),e_); spot((-3.2,1.6,2.8),(-.2,0,1.1),300,(1,.94,.80),40,.8,.15); soft((-2.3,-4.6,2.8),(0,0,1.0),1.8,125,(1,.94,.84)); soft((2.9,-3.6,1.8),(.2,0,1),1.8,40,(.72,.88,1)); soft((-5,5,6.5),(0,12,4.6),2.5,420,(1,.94,.82)); view(.80,1.0,13)
def nodes_(m):
    t=m.node_tree; A=t.nodes.new; L=t.links.new; q=t.nodes['Principled BSDF']; co=A('ShaderNodeTexCoord')
    def noise(sc,det=8,rough=.55,dist=0,v=None): n=A('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=sc; n.inputs['Detail'].default_value=det; n.inputs['Roughness'].default_value=rough; n.inputs['Distortion'].default_value=dist; L(v or co.outputs['Object'],n.inputs['Vector']); return n.outputs[0]
    def ramp(f,*st):
        r=A('ShaderNodeValToRGB'); E_=r.color_ramp.elements; E_[0].position,E_[0].color=st[0][0],st[0][1]; E_[1].position,E_[1].color=st[-1][0],st[-1][1]
        for p_,c_ in st[1:-1]: z=E_.new(p_); z.color=c_
        L(f,r.inputs[0]); return r.outputs[0]
    def mixc(f,a,b,mode='MIX'):
        x=A('ShaderNodeMix'); x.data_type='RGBA'; x.blend_type=mode
        for k,v in((0,f),(6,a),(7,b)):
            if hasattr(v,'links') or hasattr(v,'is_output'): L(v,x.inputs[k])
            else: x.inputs[k].default_value=v
        return x.outputs[2]
    def math_(op,a,b): x=A('ShaderNodeMath'); x.operation=op; [L(v,x.inputs[k]) if hasattr(v,'is_output') else setattr(x.inputs[k],'default_value',v) for k,v in enumerate((a,b))]; return x.outputs[0]
    def bmp(h_,d,prev=None,st=1): b=A('ShaderNodeBump'); b.inputs['Distance'].default_value=d; b.inputs['Strength'].default_value=st; L(h_,b.inputs['Height']); L(prev,b.inputs['Normal']) if prev else None; return b.outputs[0]
    return t,A,L,q,co,noise,ramp,mixc,math_,bmp
g_=lambda v: (v,v,v,1)
def rockstone(): # golden brown stone in layers: cracks, pores, worn edges, dust in the hollows, grains that glitter
    m=mat('rks2',hexc('#9a6a38'),.86,Specular_IOR_Level=.35); t,A,L,q,co,noise,ramp,mixc,math_,bmp=nodes_(m)
    wp=A('ShaderNodeTexNoise'); wp.inputs['Scale'].default_value=2.6; wp.inputs['Detail'].default_value=6; L(co.outputs['Object'],wp.inputs['Vector']); vm=A('ShaderNodeMix'); vm.data_type='VECTOR'; vm.inputs[0].default_value=.16; L(co.outputs['Object'],vm.inputs[4]); L(wp.outputs[1],vm.inputs[5]); V_=vm.outputs[1]
    def vor(sc,feat='DISTANCE_TO_EDGE',r_=1): v=A('ShaderNodeTexVoronoi'); v.feature=feat; v.inputs['Scale'].default_value=sc; v.inputs['Randomness'].default_value=r_; L(V_,v.inputs['Vector']); return v
    big=ramp(vor(4.6).outputs[0],(0,g_(.10)),(.010,g_(.50)),(.034,g_(1))); mid=ramp(vor(12).outputs[0],(0,g_(.25)),(.030,g_(1))); cr=mixc(1,big,mid,'MULTIPLY')
    po=vor(30,'F1'); pn_=noise(3.2,3); pores=ramp(math_('ADD',po.outputs[0],math_('MULTIPLY',pn_,.9)),(.50,g_(0)),(.62,g_(1)))
    wv=A('ShaderNodeTexWave'); wv.bands_direction='Z'; wv.inputs['Scale'].default_value=2.1; wv.inputs['Distortion'].default_value=7; wv.inputs['Detail'].default_value=6; wv.inputs['Detail Scale'].default_value=1.6; L(co.outputs['Object'],wv.inputs['Vector']); strata=ramp(wv.outputs[1],(.15,g_(.35)),(.55,g_(1)),(.90,g_(.62)))
    col=ramp(noise(3.4,11,.62,.6),(.24,hexc('#38200f')),(.42,hexc('#7a4c20')),(.56,hexc('#b07a3a')),(.70,hexc('#d6a862')),(.86,hexc('#efd6a0'))); col=mixc(.40,col,strata,'MULTIPLY'); col=mixc(.30,col,ramp(noise(46,4),(.35,g_(.45)),(.65,g_(1.0))),'MULTIPLY'); col=mixc(.88,col,cr,'MULTIPLY'); col=mixc(.75,col,pores,'MULTIPLY')
    ge=A('ShaderNodeNewGeometry'); edge=ramp(ge.outputs['Pointiness'],(.49,g_(0)),(.545,g_(1))); hol=ramp(ge.outputs['Pointiness'],(.43,g_(.25)),(.495,g_(1))); col=mixc(1,col,hol,'MULTIPLY'); e2=math_('MULTIPLY',edge,math_('MULTIPLY',noise(18,6),.95)); col=mixc(e2,col,hexc('#f3dcae'))
    ao=A('ShaderNodeAmbientOcclusion'); ao.inputs['Distance'].default_value=.16; ao.samples=8; col=mixc(1,col,ramp(ao.outputs['AO'],(.25,g_(.05)),(.62,g_(.42)),(.97,g_(1))),'MULTIPLY')
    ly=noise(5.5,5); lich=ramp(ly,(.70,g_(0)),(.74,g_(1))); col=mixc(math_('MULTIPLY',lich,.75),col,hexc('#3fae9d')); L(col,q.inputs['Base Color'])
    gl=A('ShaderNodeTexVoronoi'); gl.inputs['Scale'].default_value=150; L(co.outputs['Object'],gl.inputs['Vector']); se=A('ShaderNodeSeparateColor'); L(gl.outputs['Color'],se.inputs[0]); mica=ramp(se.outputs[0],(.93,g_(0)),(.95,g_(1))); L(ramp(mica,(0,g_(.88)),(1,g_(.16))),q.inputs['Roughness']); L(math_('MULTIPLY',mica,.7),q.inputs['Metallic'])
    n=bmp(big,.060); n=bmp(mid,.022,n); n=bmp(pores,.030,n); n=bmp(strata,.014,n); n=bmp(noise(9,12,.62),.034,n); n=bmp(noise(70,6),.005,n); L(n,q.inputs['Normal']); return m
def crystal2(): # the turquoise that grows in the joints
    m=mat('tq2',hexc('#1f9a8c'),.22,Coat_Weight=.5,Subsurface_Weight=.3); t,A,L,q,co,noise,ramp,mixc,math_,bmp=nodes_(m); v=A('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=14; L(co.outputs['Object'],v.inputs['Vector']); se=A('ShaderNodeSeparateColor'); L(v.outputs['Color'],se.inputs[0]); c=ramp(se.outputs[0],(.0,hexc('#0c4f4c')),(.5,hexc('#23b3a2')),(1,hexc('#a6ffe9'))); L(c,q.inputs['Base Color']); L(c,q.inputs['Emission Color']); q.inputs['Emission Strength'].default_value=.22; n=bmp(v.outputs[0],.05); L(bmp(noise(30,5),.01,n),q.inputs['Normal']); return m
def hullmetal(name,c,rough,metal,wear): # plates that flew for years: scratches, dirt in the joints, bare edges, heat marks
    m=mat(name,hexc(c),rough,metal); t,A,L,q,co,noise,ramp,mixc,math_,bmp=nodes_(m); oi=A('ShaderNodeObjectInfo'); base=mixc(.35,hexc(c),ramp(oi.outputs['Random'],(0,g_(.50)),(1,g_(1.0))),'MULTIPLY')
    mp=A('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(90,3,90); mp.inputs['Rotation'].default_value=(0,0,.35); L(co.outputs['Object'],mp.inputs[0]); s1=ramp(noise(1,3,.5,0,mp.outputs[0]),(.62,g_(0)),(.68,g_(1))); mp2=A('ShaderNodeMapping'); mp2.inputs['Scale'].default_value=(4,110,110); mp2.inputs['Rotation'].default_value=(0,0,-.5); L(co.outputs['Object'],mp2.inputs[0]); s2=ramp(noise(1,3,.5,0,mp2.outputs[0]),(.66,g_(0)),(.70,g_(1)))
    dirt=ramp(noise(4.5,10,.66,.8),(.34,g_(.30)),(.62,g_(1))); ao=A('ShaderNodeAmbientOcclusion'); ao.inputs['Distance'].default_value=.10; ao.samples=6; aod=ramp(ao.outputs['AO'],(.35,g_(.05)),(.70,g_(.45)),(.97,g_(1))); col=mixc(.80,base,dirt,'MULTIPLY'); col=mixc(1,col,aod,'MULTIPLY')
    bv=A('ShaderNodeBevel'); bv.samples=5; bv.inputs[0].default_value=.014; ge=A('ShaderNodeNewGeometry'); dp=A('ShaderNodeVectorMath'); dp.operation='DOT_PRODUCT'; L(bv.outputs[0],dp.inputs[0]); L(ge.outputs['Normal'],dp.inputs[1]); ed=ramp(dp.outputs['Value'],(.90,g_(1)),(.985,g_(0))); w_=math_('MULTIPLY',ed,ramp(noise(24,6),(.42,g_(0)),(.56,g_(1)))); col=mixc(math_('MULTIPLY',w_,wear),col,hexc('#d8d2c8')); col=mixc(math_('MULTIPLY',math_('MAXIMUM',s1,s2),.35),col,hexc('#efe8dc')); L(col,q.inputs['Base Color'])
    L(ramp(math_('ADD',math_('MULTIPLY',dirt,-.35),math_('ADD',math_('MULTIPLY',noise(11,7),.5),rough+.12)),(.0,g_(.10)),(1,g_(.85))),q.inputs['Roughness']); n=bmp(noise(3.2,4),.010,bv.outputs[0]); n=bmp(s1,-.0022,n); n=bmp(s2,-.0022,n); L(bmp(noise(120,3),.0009,n),q.inputs['Normal']); return m
def foil2(name): # gold blanket, crumpled
    m=mat(name,hexc('#d39a35'),.16,1); t,A,L,q,co,noise,ramp,mixc,math_,bmp=nodes_(m); wp=noise(3,4); v=A('ShaderNodeTexVoronoi'); v.feature='SMOOTH_F1'; v.inputs['Scale'].default_value=11; v.inputs['Smoothness'].default_value=.12; L(co.outputs['Object'],v.inputs['Vector']); v2=A('ShaderNodeTexVoronoi'); v2.inputs['Scale'].default_value=27; L(co.outputs['Object'],v2.inputs['Vector']); n=bmp(v.outputs[0],.075); n=bmp(v2.outputs[0],.020,n); L(bmp(wp,.03,n),q.inputs['Normal']); L(ramp(noise(7,6),(.35,hexc('#8f5a14')),(.65,hexc('#f0bd55'))),q.inputs['Base Color']); return m
def chisel(bm,k,f,sd,amp=1): # plates of stone: every cell stands at its own height, with a real crack round it
    bm.normal_update(); S_=Vector((sd*3.1,sd*1.7,sd*.9)); N_=[v.normal.copy() for v in bm.verts]
    for v,n in zip(bm.verts,N_):
        p=v.co/k; w_=Vector((NO.noise(p*3+S_),NO.noise(p*3+S_*2),NO.noise(p*3+S_*3)))*.10; D,P=NO.voronoi((p+w_)*f+S_); h_=NO.noise(P[0]*3.7+S_); gap=D[1]-D[0]; t_=min(1,gap/.09); t_=t_*t_*(3-2*t_)
        v.co+=n*k*amp*((-.034+.034*t_)+.075*h_+.010*NO.noise(p*17+S_)+.006*NO.noise(p*41+S_))
def rocky2(c,k,legs,seed=3): # c: middle of the body; legs: hip, knee, hand in the world
    st=one('rks2',rockstone); tq=one('tq2',crystal2); G=[]
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=6,radius=1)
    for v in bm.verts:
        q=v.co.copy(); sg=lambda a,n: math.copysign(abs(a)**n,a); x,y,z=sg(q.x,.72),sg(q.y,.80),sg(q.z,.72); t_=(z+1)/2; w_=.44+.56*t_**.8; n_=1+.10*NO.noise(Vector((x*1.6+seed,y*1.6,z*1.6)))+.035*NO.noise(Vector((x*5,y*5+seed,z*5))); pl=Vector((x*w_*.60*n_,y*(.55+.35*t_)*.46*n_,(z*.52+.06*math.cos(x*2.2))*n_)); v.co=pl*k
    chisel(bm,k,2.3,seed,1.35); o=obj('bd2',bm,[st]); o.location=c; G.append(o)
    def slab(a,b,w0,w1,sd): # a long block of stone, edges knocked off
        a,b=Vector(a),Vector(b); d=b-a; L=d.length; bm=bmesh.new(); bmesh.ops.create_cube(bm,size=2); bmesh.ops.subdivide_edges(bm,edges=bm.edges[:],cuts=34 if w0>.05*k else 9,use_grid_fill=True)
        for v in bm.verts:
            q=v.co; u=(q.z+1)/2; w_=(w0+(w1-w0)*u)*(1-.30*max(0,abs(q.z)-.62)/.38)*(1+.16*math.sin(u*math.pi)); rr=math.hypot(q.x,q.y)+1e-6; m_=max(abs(q.x),abs(q.y)); f=(m_/rr)**.28; n_=1+.17*NO.noise(Vector((q.x*1.3+sd,q.y*1.3,q.z*1.7)))+.05*NO.noise(Vector((q.x*4+sd,q.y*4,q.z*5))); v.co=Vector((q.x*f*w_*n_,q.y*f*w_*.80*n_,(u-.5)*L*1.10))
        chisel(bm,k,2.7 if w0>.05*k else 6,sd,.70 if w0>.05*k else .18); o=obj('sl2',bm,[st]); o.location=(a+b)/2; o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); G.append(o); return o
    def ball(p,r_,m,sq=(1,1,1)):
        bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=4,radius=1)
        for v in bm.verts: v.co=Vector((v.co.x*sq[0],v.co.y*sq[1],v.co.z*sq[2]))*r_*(1+.16*NO.noise(v.co*1.8+Vector((p[0]*9,p[1]*7,p[2]*5))))
        o=obj('bl2',bm,[m]); o.location=p; G.append(o); return o
    for n,(hip,kn,hd) in enumerate(legs):
        hip,kn,hd=Vector(hip),Vector(kn),Vector(hd); ball(hip,.120*k,tq); slab(hip,kn,.115*k,.135*k,n*7.3); ball(kn,.118*k,tq if n%2 else st); wr=kn+(hd-kn)*.80; slab(kn,wr,.140*k,.088*k,n*5.1+2); d=(hd-kn).normalized(); u=d.cross(Vector((0,-1,.2))).normalized(); w_=d.cross(u)
        for t in(-.9,.0,.9): e=wr+(u*math.sin(t)+w_*.25*math.cos(t))*.07*k; slab(wr+d*.0,e+d*.10*k+u*math.sin(t)*.05*k,.046*k,.040*k,n+t); slab(e+d*.09*k+u*math.sin(t)*.05*k,e+d*.20*k+u*math.sin(t)*.01*k-w_*.03*k,.038*k,.020*k,n+t+3)
    return G
def e2(): # Project Hail Mary: inside the line everything is red; the friend holds on to the tape
    world(.006,(1,.035,.02)); rn=random.Random(4); lightsheet('s3/t/reddust.png',17,30.2,(-.1,17,2.6),2.1)
    A_,B_,C_=[],[],[]
    for _ in range(5200): # the living dust streams past, from far away to behind the camera
        y=-4.6+18*rn.random()**1.25; q=rn.uniform(.75,1.0)*(1.15+.30*max(0,y))*(1+rn.random()**2*.9); a=rn.uniform(0,6.283); x=q*math.cos(a)*.92; z=1.0+q*math.sin(a)*1.35
        if y<-1.0: continue # nothing flies in front of the ticket
        if y<.5 and abs(x)<.78 and -.55<z<2.0: continue
        if y<-1.2 and abs(x)<.66*(y+6.2)/3.0 and abs(z-.55)<.55*(y+6.2)/3.0: continue
        rr=(.0035+.011*rn.random()**4)*(1 if y>-2 else .55); rn.choice((A_,A_,B_,C_)).append((x,y,z,rr))
    dots(A_,shine(hexc('#ff2a10'),2.2),0); dots(B_,shine(hexc('#ff6a2a'),2.4),0); dots(C_,shine(hexc('#ffb38a'),2.2),0)
    e_=put(tape('project-hail-mary',4.5,.6),0,0,h/2+.02,rx=-4,ry=7,rz=-16)
    hw=hullmetal('hul1','#a8a29a',.42,.35,.8); hg=hullmetal('hul2','#3c3e44',.38,.8,.9); hgf=foil2('hul3'); rq=random.Random(21)
    for m_ in(hw,hg,hgf): # the near part of the hull sinks into the dark: it is large, but it is not the subject
        t,A,L,q,co,noise,ramp,mixc,math_,bmp=nodes_(m_); ge=A('ShaderNodeNewGeometry'); se=A('ShaderNodeSeparateXYZ'); L(ge.outputs['Position'],se.inputs[0]); mr=A('ShaderNodeMapRange'); mr.interpolation_type='SMOOTHSTEP'; L(se.outputs[1],mr.inputs[0]); [setattr(mr.inputs[k_],'default_value',v_) for k_,v_ in((1,-4.0),(2,-1.9),(3,.07),(4,1))]; f=q.inputs['Base Color'].links[0].from_socket; L(mixc(1,f,mr.outputs[0],'MULTIPLY'),q.inputs['Base Color']); L(math_('MULTIPLY',mr.outputs[0],.5),q.inputs['Specular IOR Level'])
    HU=bpy.data.objects.new('hull_',None); C.objects.link(HU); Rr=5.2
    for a in range(-9,10):
        for k in range(-7,9):
            if k==-6 and abs(a)<2: # one wide hatch under the ticket: room for the words of the one who shares it
                if a==0:
                    o=box_(1.80,.60,.05,(0,k*.64+.25,-.045),hw,.012,HU)
                    for x_ in np.linspace(-.84,.84,9):
                        for y_ in(-.265,.265): q=lathe([(0,0),(.016,0),(.016,.010),(0,.012)],hg,(x_,k*.64+.25+y_,-.021),10); q.parent=HU
                [rq.random() for _ in range(3)]; continue
            an=a*.115+rq.uniform(-.002,.002); w_,l_=.56,.60; m_=rq.choice((hw,hw,hw,hw,hw,hgf,hg)); o=box_(w_,l_,.05+rq.choice((0,0,.02,.04)),(Rr*math.sin(an),k*.64+.25,Rr*math.cos(an)-Rr-.03),m_,.010,HU); o.rotation_euler=(0,an,0)
            if rq.random()<.30: q=box_(rq.uniform(.05,.16),rq.uniform(.08,.26),rq.uniform(.02,.05),((Rr+.05)*math.sin(an+rq.uniform(-.03,.03)),k*.64+.25+rq.uniform(-.15,.15),(Rr+.05)*math.cos(an)-Rr),rq.choice((hw,hg,hgf)),.008,HU); q.rotation_euler=(0,an,0)
            for c_ in((-.25,-.27),(.25,-.27),(-.25,.27),(.25,.27)):
                if k<0: q=lathe([(0,0),(.016,0),(.016,.010),(0,.012)],hg,((Rr)*math.sin(an)+c_[0]*math.cos(an),k*.64+.25+c_[1],Rr*math.cos(an)-Rr-c_[0]*math.sin(an)+.02),10); q.parent=HU
    from mathutils import Euler
    HU.matrix_world=Matrix.Translation((0,0,h/2+.02))@Euler((math.radians(-4),math.radians(7),math.radians(-16))).to_matrix().to_4x4()@Matrix.Translation((0,0,-h/2+.030))@Matrix.Rotation(math.radians(16),4,'Z') # the hull lies exactly under the lower edge of the tape
    for x in(-.66,.72): # hand rails of the astronaut
        wire([(x,-3.9,.02),(x,-3.8,.13),(x,-2.9,.14),(x,-2.8,.02)],.016,hgf).parent=HU; wire([(x+.1,-1.9,.0),(x+.1,-1.8,.12),(x+.1,-.9,.12),(x+.1,-.8,.0)],.016,hgf).parent=HU
    haze(9,12,7,(0,4.6,2.6),.0075,(1,.40,.30),.55,.8) # the dust has depth and the light cuts through it
    st_=[] # dust drawn out by speed, towards the vanishing point of the line
    for _ in range(420): y=rq.uniform(.6,11); x,z=rq.uniform(-.24,.24)*(y+6.2),.95+rq.uniform(-.10,.36)*(y+6.2); d=Vector((x+.7,y-15,z-3.4)).normalized()*rq.uniform(.05,.34); w_=rq.uniform(.0015,.0055); st_.append([(x-w_,y,z),(x+w_,y,z),(x+w_*.2-d.x,y-d.y,z-d.z),(x-w_*.2-d.x,y-d.y,z-d.z)])
    quads(np.array(st_),shine(hexc('#ff7a44'),3.4)); pass
    notfor(spot((-3.9,-1.2,1.15),(.2,-2.6,0),2900,(1,.84,.68),62,.5,.03),e_); notfor(spot((3.6,-.6,1.0),(0,-2.4,0),300,'#ff2a12',60,.6,.05),e_) # the sun of that place stands low on the left: every plate, rivet and rail throws a long hard shadow
    rocky2((0.056,0.837,2.280),.49,[((0.000,0.606,2.210),(-0.042,0.032,2.350),(-0.028,-0.360,1.720)),((-0.238,0.732,2.350),(-.420,.30,2.36),(-.300,-.06,1.80)),((0.322,0.767,2.378),(0.644,0.627,2.280),(0.686,0.522,2.686)),((0.280,1.012,2.161),(0.686,1.082,2.126),(0.784,0.662,1.531)),((-0.168,1.082,2.266),(-.52,1.05,2.52),(-.50,.62,1.72))])
    notfor(spot((-3.3,-1.7,4.5),(.05,.8,2.2),2500,(1,.88,.72),40,.4,.03),e_) # the same sun on the friend: one hard side, one deep side
    notfor(spot((2.5,2.9,3.1),(.1,.8,2.2),620,'#ff2c10',50,.6,.08),e_); notfor(spot((-1.9,3.3,1.9),(.1,.8,2.2),300,'#ff3a18',50,.6,.08),e_)
    spot((-1.5,2.4,2.7),(-.2,0,1.2),300,'#ff2a14',46,.8,.2); spot((1.7,2.2,2.4),(.4,0,1.2),380,'#ff3a18',46,.8,.2)
    onlyfor(soft((-2.1,-4.3,3.2),(0,0,1.15),.45,500,(1,.90,.84)),e_); onlyfor(soft((2.6,-3.4,.9),(.2,0,.9),1.2,95,(1,.30,.20)),e_); notfor(soft((-.6,-5.6,3.6),(0,-2.2,0),1.6,330,(1,.80,.68)),e_); view(1.05,1.0,9,-3); S.view_settings.exposure=S.view_settings.exposure+.42
def ships(): # Project Hail Mary: two ships, one of steel and one of stone rods, and between them the tunnel
    world(.006,(1,.035,.02)); rn=random.Random(4); nr=np.random.default_rng(3); lightsheet('s3/t/redline2.png',17,30.2,(-.1,17,2.6),.16); lightsheet('s3/t/tear.png',13.5,24,(-.6,15,2.9),1.35)
    dots([(rn.uniform(-3.4,3.4)*(1+y*.15),y,1+rn.uniform(-2.6,2.9)*(1+y*.12),(.0035+.009*rn.random()**4)) for y in [rn.uniform(-4.4,13) for _ in range(2200)] ],shine(hexc('#ff5a30'),2.2),0)
    wh_=mat('hm1',(.80,.80,.78,1),.42); gr_=mat('hm2',(.20,.21,.23,1),.38,.6); gf=mat('hm3',hexc('#d79a32'),.26,1); bump(gf,60,.006,5); dk_=mat('hm4',(.03,.03,.035,1),.5); pn=mat('hm5',hexc('#101c3a'),.18,.4,Coat_Weight=.5); wl_=shine(hexc('#ffd28a'),5)
    bump(wh_,16,.0025,3)
    HM=bpy.data.objects.new('HM',None); C.objects.link(HM)
    def cyl(r,x0,x1,m,y=0,z=0,r2=None,n=48): o=lathe([(0,0),(r,0),(r2 or r,x1-x0),(0,x1-x0)],m,(x0,y,z),n); o.rotation_euler=(0,math.radians(90),0); o.parent=HM; return o
    for x0,x1,r_ in((-.10,.34,.135),(.40,.78,.135),(.84,1.10,.110)): cyl(r_,x0,x1,wh_); [cyl(r_+.006,x0+(x1-x0)*f,x0+(x1-x0)*f+.014,gr_) for f in(.02,.30,.62,.95)]
    for x0,x1 in((.34,.40),(.78,.84)): cyl(.10,x0,x1,dk_)
    cyl(.110,1.10,1.26,gr_,r2=.055); cyl(.055,1.26,1.36,wh_); cyl(.070,1.35,1.38,gr_)
    for x in(.02,.12,.22,.48,.58,.68):
        for a in(-.5,.1,.7): o=box_(.040,.012,.022,(x,-.134*math.cos(a),.134*math.sin(a)),wl_ if rn.random()<.6 else dk_,0,HM); o.rotation_euler=(-a,0,0)
    for _ in range(60): x=rn.uniform(-.08,1.05); a=rn.uniform(-1.3,1.3); b=rn.uniform(.018,.055); o=box_(b*1.6,.016,b,(x,-.136*math.cos(a),.136*math.sin(a)),rn.choice((wh_,gr_,gr_,gf)),.003,HM); o.rotation_euler=(-a,0,0)
    T0,T1=-1.15,-.10 # the lattice mast
    for a in range(4):
        y,z=.07*math.cos(a*math.pi/2+.78),.07*math.sin(a*math.pi/2+.78); wire([(T0,y,z),((T0+T1)/2,y,z),(T1,y,z)],.0075,gr_).parent=HM; y2,z2=.07*math.cos((a+1)*math.pi/2+.78),.07*math.sin((a+1)*math.pi/2+.78)
        for k in range(10): x=T0+(T1-T0)*k/10; wire([(x,y,z),(x+.05,(y+y2)/2,(z+z2)/2),(x+.105,y2,z2)],.0045,gr_).parent=HM
    for a in range(3): # three tanks and their engines
        y,z=.17*math.cos(a*2.094+.5),.17*math.sin(a*2.094+.5); cyl(.115,-1.95,-1.12,wh_,y,z); [cyl(.121,-1.95+.83*f,-1.95+.83*f+.018,gf if f==.5 else gr_,y,z) for f in(.05,.5,.93)]; cyl(.09,-2.10,-1.95,gr_,y,z); cyl(.055,-2.22,-2.10,dk_,y,z,.10); o=cyl(.085,-2.225,-2.215,shine(hexc('#ff4a20'),14),y,z)
    for s_ in(-1,1): # panels
        for k in range(5): o=box_(.30,.010,.17,(-.62,-.02,s_*(.20+k*.18)),pn,.002,HM); [box_(.004,.012,.17,(-.62+d,-.022,s_*(.20+k*.18)),gr_,0,HM) for d in(-.15,-.05,.05,.15)]
        wire([(-.62,0,0),(-.62,0,s_*.5),(-.62,0,s_*1.02)],.008,gr_).parent=HM
    d=lathe([(0,0),(.03,.004),(.08,.03),(.11,.065),(.105,.066),(.075,.036),(0,.012)],wh_,(.28,-.02,.24),40); d.parent=HM; d.rotation_euler=(.9,.3,0); wire([(.28,0,.12),(.28,-.01,.18),(.28,-.02,.25)],.008,gr_).parent=HM
    HM.location=(-.62,1.55,2.60); HM.rotation_euler=(.25,math.radians(-15),math.radians(12)); HM.scale=(.82,.82,.82)
    # his ship: bundles of stone rods, tied by plates, nothing round and nothing straight
    BL=bpy.data.objects.new('BL',None); C.objects.link(BL); br=mat('bl1',hexc('#8a5a2c'),.48,.55); bump(br,24,.008,6); br2=mat('bl2_',hexc('#c08a48'),.40,.6); bump(br2,30,.006,6)
    def rod(a,b,r0,r1,m):
        a,b=Vector(a),Vector(b); d=b-a; bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=rn.choice((5,6,6)),radius1=r0,radius2=r1,depth=d.length); o=obj('rd',bm,[m],False); o.location=(a+b)/2; o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); o.parent=BL
    for zc in(.48,-.48):
        for _ in range(46): a=rn.uniform(0,6.28); q=rn.random()**.6*.20; y,z=q*math.cos(a),zc+q*math.sin(a); x0,x1=-rn.uniform(.9,2.7),rn.uniform(.9,2.9); sp_=1+rn.uniform(.1,.9); rod((x0,y*sp_,zc+(z-zc)*sp_),(rn.uniform(-.1,.1),y,z),rn.uniform(.006,.016),rn.uniform(.016,.032),rn.choice((br,br,br2))); rod((rn.uniform(-.1,.1),y,z),(x1,y*sp_,zc+(z-zc)*sp_),rn.uniform(.016,.032),rn.uniform(.006,.016),rn.choice((br,br,br2)))
        for x in(-.75,-.28,.28,.75): [rod((x+rn.uniform(-.03,.03),.24*math.cos(k*1.047),zc+.24*math.sin(k*1.047)),(x+rn.uniform(-.03,.03),.24*math.cos(k*1.047+1.047),zc+.24*math.sin(k*1.047+1.047)),.022,.022,br2) for k in range(6)]
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=2,radius=1)
    for v in bm.verts: q=1+.22*NO.noise(v.co*1.5); v.co=Vector((v.co.x*.34*q,v.co.y*.22*q,v.co.z*.62*q))
    o=obj('hull',bm,[br],False); o.parent=BL
    for _ in range(26): a=rn.uniform(0,6.28); rod((rn.uniform(-.3,.3),.2*math.cos(a),-.45),(rn.uniform(-.3,.3),.2*math.cos(a+.6),.45),.014,.014,rn.choice((br,br2)))
    BL.location=(.95,3.6,3.15); BL.rotation_euler=(.2,math.radians(24),math.radians(-20)); BL.scale=(1.05,1.05,1.05); bpy.context.view_layer.update()
    a=HM.matrix_world@Vector((1.37,0,0)); b=BL.matrix_world@Vector((-.12,-.20,-.05)); xn=mat('xen',hexc('#e0b070'),.12,Transmission_Weight=.55,IOR=1.4); d=(b-a); n=9 # the tunnel, built by him, piece by piece
    for k in range(n): p0,p1=a+d*(k/n),a+d*((k+.90)/n); bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=False,segments=8,radius1=.085+.006*(k%2),radius2=.085+.006*((k+1)%2),depth=(p1-p0).length); o=obj('tun',bm,[xn],False); o.location=(p0+p1)/2; o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); o.modifiers.new('s','SOLIDIFY').thickness=.012; dots([tuple(p1)+(.0,)],gr_,1) if 0 else None; q=lathe([(.088,-.010),(.104,-.006),(.104,.006),(.088,.010)],br2,tuple(p1),8,False); q.rotation_euler=d.to_track_quat('Z','Y').to_euler()
    pl_=mat('adr',hexc('#2f8a5b'),.8,Specular_IOR_Level=.1); t=pl_.node_tree; A=t.nodes.new; co=A('ShaderNodeTexCoord'); mp=A('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.55,2.6,2.6); mp.inputs['Rotation'].default_value=(.2,.35,.1); nz=A('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=.42; nz.inputs['Detail'].default_value=11; nz.inputs['Distortion'].default_value=1.9; rp=A('ShaderNodeValToRGB'); E_=rp.color_ramp.elements; E_[0].position=.30; E_[0].color=hexc('#0f3d2a'); E_[1].position=.74; E_[1].color=hexc('#d9f0c0'); z=E_.new(.48); z.color=hexc('#2c8a58'); z=E_.new(.60); z.color=hexc('#74c07a'); t.links.new(co.outputs['Object'],mp.inputs[0]); t.links.new(mp.outputs[0],nz.inputs['Vector']); t.links.new(nz.outputs[0],rp.inputs[0]); t.links.new(rp.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color'])
    bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=200,v_segments=120,radius=6.5); o=obj('adr',bm,[pl_]); o.location=(.6,1.2,-7.15)
    em_=bpy.data.materials.new('atm'); em_.use_nodes=True; t=em_.node_tree; t.nodes.clear(); A=t.nodes.new; lw=A('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.22; em=A('ShaderNodeEmission'); em.inputs[0].default_value=hexc('#7dffb8'); ml=A('ShaderNodeMath'); ml.operation='MULTIPLY'; ml.inputs[1].default_value=.55; tr=A('ShaderNodeBsdfTransparent'); ad=A('ShaderNodeAddShader'); ou=A('ShaderNodeOutputMaterial'); t.links.new(lw.outputs['Facing'],ml.inputs[0]); t.links.new(ml.outputs[0],em.inputs[1]); t.links.new(em.outputs[0],ad.inputs[0]); t.links.new(tr.outputs[0],ad.inputs[1]); t.links.new(ad.outputs[0],ou.inputs[0])
    bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=160,v_segments=100,radius=6.58); o=obj('atm',bm,[em_]); o.location=(.6,1.2,-7.15); o.visible_shadow=False; o.visible_diffuse=False; PLS=spot((-7,-5,5),(.3,-1,-1),2300,(1,.95,.86),60,.8,.4)
    l=bpy.data.lights.new('tl','POINT'); l.energy=14; l.color=(1,.74,.40); l.shadow_soft_size=.05; o=bpy.data.objects.new('tl',l); C.objects.link(o); o.location=a+d*.5
    e_=put(tape('project-hail-mary',4.5,.6),0,0,h/2+.02,rx=-6,ry=-8,rz=-16)
    notfor(PLS,e_); notfor(sun((.55,.62,-.42),3.4,.6,(1,.93,.84)),e_); notfor(spot((2.8,7.5,2.0),(.2,2.4,2.8),2600,'#ff2a10',46,.8,.3),e_); notfor(spot((-3.4,5.0,4.6),(-.4,1.6,2.6),1500,'#ff4a1c',46,.8,.3),e_)
    spot((-1.5,2.4,2.7),(-.2,0,1.2),420,'#ff2a14',46,.8,.2); spot((1.7,2.2,2.4),(.4,0,1.2),520,'#ff3a18',46,.8,.2); soft((-2.1,-4.5,2.6),(0,0,1.15),1.2,118,(1,.90,.84)); soft((2.6,-3.4,.9),(.2,0,.9),1.2,40,(1,.14,.08)); view(.95,1.0,10,4)
ob4=ships
def many(o,P): # the same thing many times: (x,y,z,turn,size)
    for x,y,z,a,k in P: q=o.copy(); C.objects.link(q); q.location=(x,y,z); q.rotation_euler=(o.rotation_euler.x,o.rotation_euler.y,a); q.scale=(k,k,k)
    o.hide_render=True
def lantern(x,y,z,aim,k=1): # a theatre lantern: barrel, yoke, clamp, four flaps, and the light is the lens
    bk=one('ltn',lambda: mat('ltn',(.13,.12,.115,1),.38,.5)); d=(Vector(aim)-Vector((x,y,z))).normalized(); M=Matrix.Translation((x,y,z))@d.to_track_quat('-Y','Z').to_matrix().to_4x4()@Matrix.Scale(k,4); G=bpy.data.objects.new('ltn',None); C.objects.link(G); G.matrix_world=M
    q=lathe([(0,-.20),(.07,-.20),(.095,-.16),(.10,0),(.125,.02),(.13,.20),(.118,.20),(.115,.06),(0,.06)],bk,(0,0,0),40); q.parent=G; q.rotation_euler=(math.radians(90),0,0)
    q=lathe([(0,.0),(.108,.0),(.108,.012),(0,.030)],shine((1,.9,.70,1),11),(0,-.15,0),40); q.parent=G; q.rotation_euler=(math.radians(90),0,0)
    for a in range(4): o=box_(.20,.13,.006,(0,0,0),bk,0,G); o.matrix_local=Matrix.Rotation(a*math.pi/2,4,'Y')@Matrix.Translation((0,-.245,.150))@Matrix.Rotation(math.radians(-24),4,'X')
    for s_ in(-1,1): wire([(x+s_*.17,y,z),(x+s_*.17,y+.02,z+.26),(x,y+.05,z+.30)],.011,bk)
    wire([(x,y+.05,z+.30),(x,y+.10,z+.42)],.022,bk)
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
    for x,z,e,c in((-1.55,4.50,15000,(1,.84,.60)),(1.35,4.50,13000,(1,.86,.64)),(.05,6.35,9000,(1,.80,.56))): spot((x,13.0,z),(.16*x,0,1.0),e*.25,c,7.5,.30,.05); lantern(x,13.0,z,(.16*x,0,1.0),1.25)
    for x_,z_ in((-1.55,4.5),(1.35,4.5),(.05,6.35)): soft((x_+.5,11.9,z_+.9),(x_,13.1,z_+.15),.3,16,(1,.80,.58)) # a little light on the lanterns themselves
    bar=mat('bar3',(.16,.145,.13,1),.40,.5) # the pipes the lanterns hang from, held by the balcony above
    for z_,w_ in((4.90,2.5),(6.78,1.2)):
        wire([(-w_,13.12,z_),(w_,13.12,z_)],.030,bar)
        for x_ in(-w_*.82,w_*.82): wire([(x_,13.12,z_),(x_,13.5,z_+.36)],.018,bar)
    hs=soft((0,4.5,7.5),(0,10,1.6),3,300,(1,.55,.40)); notfor(soft((-4.5,7,2.6),(0,10,1.2),1.5,160,(.25,.75,.80)),e_) if 0 else None
    for x,z,a,k,w_,e,y in((-.95,3.55,-15,3.9,1.9,1.15,.9),(1.05,3.55,16,3.9,1.9,1.0,1.0),(.05,3.65,0,3.9,2.1,.75,1.15),(-.95,3.55,-15,3.9,1.6,.16,-.75),(1.05,3.55,16,3.9,1.6,.14,-.72)):
        lightsheet('s3/t/beam.png',w_,k,(0,0,0),e); o=[q for q in bpy.data.objects if q.name.startswith('s3/t/beam')][-1]; A_=math.radians(a); o.rotation_euler=(0,A_,0); o.location=(x-k/2*math.sin(A_),y,z-k/2*math.cos(A_)); o.visible_glossy=False
    e_=put(tape('debut',4,.6),0,0,h/2,rz=-18); notfor(hs,e_); spot((-1.5,-.2,6.4),(0,-.1,.6),2600,(1,.88,.68),22,.25,.05); spot((1.7,.1,6.4),(.05,-.1,.6),2300,(1,.90,.72),22,.25,.05); spot((.1,1.6,6.6),(.05,0,.9),1800,(1,.84,.62),22,.25,.05); soft((-2.1,-4.5,2.2),(0,0,1.0),1.5,86,(1,.94,.86)); soft((2.9,-2.6,1.5),(.2,0,1),1.3,46,(.35,.80,.86)); view(.95,1.0,12)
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
    nx,ny=640,1150; x=np.linspace(-2.8,2.8,nx); y=np.linspace(-5.7,2.6,ny); X,Y=np.meshgrid(x,y); N=lambda f,s_: smooth_noise(nx,ny,f,s_); Z=(.085*N(5,1)+.045*N(13,2))*np.clip(1-(Y+.1)/1.0,.12,1)+.020*N(34,3)+.010*N(80,4)+.006*N(170,5)+.008*np.sin(Y*34+5*N(7,6)+X*3)*np.clip(N(6,7)+.35,0,1)-.120*np.clip((Y-.10)/1.3,0,1)**1.2+.025+.060*np.exp(-np.abs(np.hypot(np.maximum(0,np.abs(X*.997+Y*.08)-.84),np.maximum(0,np.abs(-X*.08+Y*.997)-.13))-.03)/.075)*(1+.5*N(40,21))
    for fx,fy,a,s_ in(): # no footprints: beside a tape they would be as long as a finger
        c_,n_=math.cos(a),math.sin(a); u=(X-fx)*c_+(Y-fy)*n_; v=-(X-fx)*n_+(Y-fy)*c_; d=np.minimum(np.hypot(u/.050,(v+.075)/.055),np.minimum(np.hypot((u-.006*s_)/.060,(v-.045)/.075),np.hypot((u-.012*s_)/.040,v/.09))); Z+=-.034*np.clip(1.15-d,0,1)**.6+.011*np.exp(-((d-1.25)/.22)**2)
        for k in range(5): d=np.hypot(u-(.050-.024*k)*s_,(v-.145+.008*k*k*.7))/(.017-.0014*k); Z-=.022*np.clip(1.2-d,0,1)
    sd=mat('sand',hexc('#8f8271'),.9,Specular_IOR_Level=.3); bump(sd,260,.0035,6); t=sd.node_tree; A=t.nodes.new; co=A('ShaderNodeTexCoord'); se=A('ShaderNodeSeparateXYZ'); nz=A('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=320; nz.inputs['Detail'].default_value=2; n2=A('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=3; n2.inputs['Detail'].default_value=6; ad=A('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; ad.inputs[1].default_value=.9; rp=A('ShaderNodeValToRGB'); rp.color_ramp.elements[0].position=.55; rp.color_ramp.elements[0].color=(1,1,1,1); rp.color_ramp.elements[1].position=.85; rp.color_ramp.elements[1].color=(.26,.27,.30,1); gr=A('ShaderNodeValToRGB'); gr.color_ramp.elements[0].position=.36; gr.color_ramp.elements[0].color=hexc('#5d5348'); gr.color_ramp.elements[1].position=.62; gr.color_ramp.elements[1].color=hexc('#b0a28c'); mu=A('ShaderNodeMix'); mu.data_type='RGBA'; mu.blend_type='MULTIPLY'; mu.inputs[0].default_value=1; mr=A('ShaderNodeMapRange'); mr.inputs[1].default_value=.55; mr.inputs[2].default_value=.85; mr.inputs[3].default_value=.9; mr.inputs[4].default_value=.55; L=t.links
    L.new(co.outputs['Object'],se.inputs[0]); L.new(co.outputs['Object'],nz.inputs['Vector']); L.new(co.outputs['Object'],n2.inputs['Vector']); L.new(n2.outputs[0],ad.inputs[0]); L.new(se.outputs['Y'],ad.inputs[2]); L.new(ad.outputs[0],rp.inputs[0]); L.new(ad.outputs[0],mr.inputs[0]); L.new(nz.outputs[0],gr.inputs[0]); L.new(gr.outputs[0],mu.inputs[6]); L.new(rp.outputs[0],mu.inputs[7]); q=t.nodes['Principled BSDF']; L.new(mu.outputs[2],q.inputs['Base Color']); L.new(mr.outputs[0],q.inputs['Roughness']); field(X,Y,Z,sd)
    sh=[mat('sh%d'%k,hexc(c),.5) for k,c in enumerate(('#d9cdbb','#8a7a6c','#4c4a4a'))]
    for m in sh: dots([(rn.uniform(-1.4,1.4),rn.uniform(-3.7,.8),-.030+rn.uniform(-.004,.010),rn.uniform(.003,.011)) for _ in range(150)],m,2)
    bpy.ops.mesh.primitive_plane_add(size=1); SEA=bpy.context.object; m=SEA.modifiers.new('o','OCEAN'); m.geometry_mode='GENERATE'; m.repeat_x=3; m.repeat_y=3; m.spatial_size=24; m.size=1; m.resolution=m.viewport_resolution=17; m.wave_scale=.20; m.wave_scale_min=.02; m.choppiness=1.25; m.wind_velocity=5.5; m.wave_alignment=.4; m.wave_direction=math.radians(80); m.time=3; m.random_seed=8; SEA.location=(-36,1.72,-.085); wa=mat('wat',hexc('#04141c'),.9,Specular_IOR_Level=0); t,A,L,q,co,noise,ramp,mixc,math_,bmp=nodes_(wa); nr=bmp(noise(7,5),.030); nr=bmp(noise(38,4),.007,nr) # the water mirrors the real sky and the real moon, not the studio that makes the gold stars shine
    ge=A('ShaderNodeNewGeometry'); vm=lambda op,a,b=None: (lambda n_: ([L(v,n_.inputs[k]) if hasattr(v,'is_output') else setattr(n_.inputs[k],'default_value',v) for k,v in enumerate((a,b)) if v is not None],n_)[1])(A('ShaderNodeVectorMath')) if 0 else None
    def V2(op,a,b=None):
        n_=A('ShaderNodeVectorMath'); n_.operation=op
        for k,v in enumerate((a,b)):
            if v is None: continue
            if hasattr(v,'is_output'): L(v,n_.inputs[k])
            else: n_.inputs[k].default_value=v
        return n_
    inc=V2('SCALE',ge.outputs['Incoming']); inc.inputs['Scale'].default_value=-1; rf=V2('REFLECT',inc.outputs[0],nr); md=V2('NORMALIZE',V2('SUBTRACT',(-2.25,26,5.35),ge.outputs['Position']).outputs[0]); dt=V2('DOT_PRODUCT',rf.outputs[0],md.outputs[0]).outputs['Value']; gltr=math_('POWER',math_('MAXIMUM',dt,0.),260.); wide=math_('POWER',math_('MAXIMUM',dt,0.),22.)
    lw=A('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.30; L(nr,lw.inputs['Normal']); sky_=mixc(lw.outputs['Facing'],hexc('#0a2f40'),hexc('#3a7c90')); em1=A('ShaderNodeEmission'); L(sky_,em1.inputs[0]); em1.inputs[1].default_value=.42; em2=A('ShaderNodeEmission'); em2.inputs[0].default_value=(1,.93,.76,1); L(math_('ADD',math_('MULTIPLY',gltr,5.5),math_('MULTIPLY',wide,.16)),em2.inputs[1]); a1=A('ShaderNodeAddShader'); L(em1.outputs[0],a1.inputs[0]); L(em2.outputs[0],a1.inputs[1]); a2=A('ShaderNodeAddShader'); L(a1.outputs[0],a2.inputs[0]); L(q.outputs[0],a2.inputs[1]); L(a2.outputs[0],[n_ for n_ in t.nodes if n_.type=='OUTPUT_MATERIAL'][0].inputs[0]); SEA.data.materials.append(wa)
    ground('s3/t/foam.png',5.2,1.75,(.1,1.62,-.045),math.pi); ground('s3/t/foam.png',7.5,1.3,(-.9,2.75,.01),math.pi+.02)
    lightsheet('s3/t/moonreal.png',3.9,3.9,(-2.25,26,5.35),1.55); lightsheet('s3/t/glowm.png',12,12,(-2.25,26.2,5.35),.40); cloudsheet('s3/t/nightclouds.png',30,11,(-1,25,3.4))
    for n_ in('s3/t/glowm.png','s3/t/moonreal.png','s3/t/nightclouds.png'): bpy.data.objects[n_].visible_glossy=False
    gl=area((-2.9,24,5.2),(.2,2,-.1),1.5,300,(1,.94,.78)); gl.visible_glossy=False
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
    e_=put(tape('possible-love',4,.6),0,0,h/2-.20,rx=-5,ry=-6,rz=3)
    hc=handycam(0,0,0,.86,0); bpy.context.view_layer.update(); tp=e_.matrix_world@Vector((-.02,0,h/2)); up_=(e_.matrix_world.to_3x3()@Vector((0,0,1))).normalized(); hd_=tp+Vector((0,0,.125)); mo_=Vector((-2.25,26,5.35)); hc.matrix_world=Matrix.Translation(hd_)@(mo_-hd_).to_track_quat('Y','Z').to_matrix().to_4x4()@Matrix.Scale(.86,4) # the lens looks exactly at the moon, and the little screen shows it
    tr_=mat('trp',(.03,.03,.032,1),.35,.6); wire([hd_+Vector((0,0,.02)),hd_-Vector((0,0,.035))],.016,tr_); dots([(hd_.x,hd_.y,hd_.z-.03,.022)],tr_,2) # on a small table tripod, three feet on the edge of the box
    for an_,rx_,ry_ in((200,.13,.085),(340,.13,.085),(90,.0,.095)): ft=e_.matrix_world@Vector((-.02+rx_*math.cos(math.radians(an_)),ry_*math.sin(math.radians(an_)),h/2+.004)); wire([hd_-Vector((0,0,.03)),ft],.0075,tr_); dots([(*ft,.011)],tr_,2)
    notfor(gl,e_); notfor(spot((-2.8,4.4,4.6),(0,0,1.3),760,(.82,.92,1),36,.8,.2),SEA); notfor(spot((-3.2,7.5,5.2),(.1,-2.6,0),2600,(.74,.87,1),40,.9,.35),SEA); soft((-2.3,-4.5,2.7),(0,0,1.0),1.5,98,(.93,.97,1)); soft((2.6,-3.4,1.6),(.6,0,.9),1.6,34,(1,.80,.62)); view(1.22,.93,12,-4)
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
def slabstone(name): # old granite: grains, stains, dirt in the joints, bright worn edges, wet patches that mirror
    m=mat(name,hexc('#8d8c88'),.5,Specular_IOR_Level=.6); t,A,L,q,co,noise,ramp,mixc,math_,bmp=nodes_(m); oi=A('ShaderNodeObjectInfo'); ge=A('ShaderNodeNewGeometry'); P_=ge.outputs['Position']
    col=ramp(noise(1.1,9,.62,.5,P_),(.26,hexc('#5d5b57')),(.46,hexc('#85837d')),(.62,hexc('#a29e95')),(.80,hexc('#bdb6a8'))); col=mixc(.55,col,ramp(oi.outputs['Random'],(0,g_(.58)),(1,g_(1.0))),'MULTIPLY'); col=mixc(.55,col,ramp(noise(95,3,.6,0,P_),(.34,g_(.35)),(.50,g_(.95)),(.68,g_(1.0))),'MULTIPLY'); col=mixc(.60,col,ramp(noise(3.3,11,.70,1.4,P_),(.36,g_(.34)),(.56,g_(1))),'MULTIPLY')
    ao=A('ShaderNodeAmbientOcclusion'); ao.inputs['Distance'].default_value=.11; ao.samples=6; col=mixc(1,col,ramp(ao.outputs['AO'],(.30,g_(.16)),(.80,g_(.72)),(.98,g_(1))),'MULTIPLY')
    bv=A('ShaderNodeBevel'); bv.samples=5; bv.inputs[0].default_value=.013; dp=A('ShaderNodeVectorMath'); dp.operation='DOT_PRODUCT'; L(bv.outputs[0],dp.inputs[0]); L(ge.outputs['Normal'],dp.inputs[1]); ed=math_('MULTIPLY',ramp(dp.outputs['Value'],(.90,g_(1)),(.985,g_(0))),ramp(noise(21,7,.6,0,P_),(.44,g_(0)),(.58,g_(1)))); col=mixc(math_('MULTIPLY',ed,.55),col,hexc('#d4cdbf'))
    wet=ramp(noise(.85,6,.6,.7,P_),(.53,g_(0)),(.60,g_(1))); col=mixc(math_('MULTIPLY',wet,.50),col,mixc(1,col,(.40,.42,.46,1),'MULTIPLY')); L(col,q.inputs['Base Color']); L(ramp(wet,(0,g_(.66)),(1,g_(.045))),q.inputs['Roughness'])
    dry=math_('SUBTRACT',1,wet); n=bmp(math_('MULTIPLY',noise(95,4,.6,0,P_),dry),.0022,bv.outputs[0]); n=bmp(math_('MULTIPLY',noise(14,9,.65,0,P_),dry),.008,n); L(n,q.inputs['Normal']); return m
def facade(c,c2,k): # a far house: rows of windows, hardly lighter or darker than the wall, more mist towards the ground
    def mk():
        m=bpy.data.materials.new('fac'+c+c2); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); A=t.nodes.new; L=t.links.new; ge=A('ShaderNodeNewGeometry'); se=A('ShaderNodeSeparateXYZ'); L(ge.outputs['Position'],se.inputs[0]); cb=A('ShaderNodeCombineXYZ'); L(se.outputs[0],cb.inputs[0]); L(se.outputs[2],cb.inputs[1]); br=A('ShaderNodeTexBrick'); br.offset=0; br.inputs['Scale'].default_value=1; br.inputs['Brick Width'].default_value=.30; br.inputs['Row Height'].default_value=.36; br.inputs['Mortar Size'].default_value=.085; br.inputs['Mortar Smooth'].default_value=.05; h_=hexc(c); br.inputs['Color1'].default_value=tuple(v*.80 for v in h_[:3])+(1,); br.inputs['Color2'].default_value=tuple(v*.92 for v in h_[:3])+(1,); br.inputs['Mortar'].default_value=h_; L(cb.outputs[0],br.inputs['Vector'])
        mr=A('ShaderNodeMapRange'); L(se.outputs[2],mr.inputs[0]); mr.inputs[1].default_value=-2; mr.inputs[2].default_value=6; mr.inputs[3].default_value=.42; mr.inputs[4].default_value=.0; mx=A('ShaderNodeMix'); mx.data_type='RGBA'; L(mr.outputs[0],mx.inputs[0]); L(br.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=hexc('#d9cdc2'); em=A('ShaderNodeEmission'); em.inputs[1].default_value=.95; L(mx.outputs[2],em.inputs[0]); ou=A('ShaderNodeOutputMaterial'); L(em.outputs[0],ou.inputs[0]); return m
    return one('fac'+c+c2,mk)
def e5(): # I Play Rocky: a grey morning at the top of the steps, the city below, and the pigeons fly up
    skyb([(-.3,'#5c6670'),(-.01,'#e9d3bd'),(.05,'#d3ccc6'),(.16,'#a9b6c3'),(.45,'#7f92a6'),(1,'#5f748b')],1.0,1.0); rn=random.Random(7)
    st=slabstone('slab')
    for j in range(7):
        for i in range(-5,6): box_(.988,.988,.12,(i+.5*(j%2),-4.4+j,-.06+rn.uniform(-.004,.004)),st,.010).rotation_euler=(rn.uniform(-.003,.003),rn.uniform(-.004,.004),0)
    for k in range(5): box_(12,.42,.14,(0,2.7+k*.42,-.19-.14*k),st,.008)
    _b=set(bpy.data.objects)
    for k,(y,c,c2) in enumerate(((62,'#a3b1be','#b4bfca'),(50,'#8799aa','#9aaab8'),(39,'#6b7f92','#8394a4'))):
        x=-15
        while x<15:
            w_=rn.uniform(1.2,2.8); hh=rn.uniform(3.4,8.2)*(y/50) if k<2 else rn.uniform(2.2,5.4)
            if k==2 and -5.8<x+w_/2<-2.3: x+=w_; continue
            box_(w_,1,hh+5,(x+w_/2,y,(hh-5)/2),facade(c,c2,k),0)
            if rn.random()<.3: box_(.07,.07,rn.uniform(.8,1.9),(x+w_/2,y,hh+.5),flat(c,.92),0)
            for _ in range(int(w_*hh*.55)): box_(.10,.04,.16,(x+rn.uniform(.15,w_-.15),y-.52,rn.uniform(.5,hh-.3)),flat(rn.choice((c2,c2,c2,'#ffd9a0')),1.0),0)
            x+=w_+rn.uniform(0,.5)
    T_=flat('#5d7183',.92); tx,ty=-3.95,38 # City Hall: tower, clock, dome, and the little man on top
    for w_,z0,z1 in((2.5,-4,5.3),(2.1,5.3,7.4),(1.7,7.4,8.6)): box_(w_,w_,z1-z0,(tx,ty,(z0+z1)/2),T_,0)
    for w_,z in((2.75,5.3),(2.35,7.4),(1.9,8.6)): box_(w_,w_,.16,(tx,ty,z),flat('#4f6274',.92),0)
    o=lathe([(0,0),(.46,0),(.46,.05),(0,.05)],flat('#ffe9bd',1.05),(tx,ty-1.06,6.45),40); o.rotation_euler=(math.radians(90),0,0); lathe([(.80,0),(.74,.42),(.52,.84),(.26,1.08),(.24,1.42),(.10,1.5),(.07,1.95),(0,2.0)],T_,(tx,ty,8.65),32); cty=bpy.data.objects.new('cty',None); C.objects.link(cty)
    for o in set(bpy.data.objects)-_b-{cty}: o.parent=cty
    cty.scale=(1,1,1)
    for _ in range(150): one('bush%d'%rn.randrange(3),lambda: mat('bu%d'%rn.randrange(99),hexc(rn.choice(('#5b4a3c','#6d5a44','#4c4a44'))),.95)); rn.uniform(-9,9),rn.uniform(13,24),rn.uniform(-2.7,-1.5)
    nb=np.random.default_rng(5); LF=[mat('lvs%d'%k,hexc(c),.9) for k,c in enumerate(('#6b5238','#8a6a42','#4a3d30'))]; tw=mat('twg',hexc('#3a3029'),.95) # bare autumn bushes: twigs and thousands of small leaves, no balls
    for b in range(34):
        x0,y0,z0=-9+18*(b+nb.random())/34,nb.uniform(13,20),nb.uniform(-2.5,-1.9); R_=nb.uniform(.75,1.15); n=1100; d=nb.normal(size=(n,3)); d/=np.linalg.norm(d,axis=1)[:,None]; lump=1+.30*np.sin(d[:,0]*5+b)*np.cos(d[:,2]*4+b*2); P=np.array([x0,y0,z0])+d*(R_*lump*nb.random(n)**.28)[:,None]*np.array([1.25,1,1.0]); u=nb.normal(size=(n,3)); u/=np.linalg.norm(u,axis=1)[:,None]; v=np.cross(u,nb.normal(size=(n,3))); v/=np.linalg.norm(v,axis=1)[:,None]; r_=nb.uniform(.035,.075,n)[:,None]; Q=np.stack([P-u*r_,P+v*r_*.55,P+u*r_,P-v*r_*.55],1)
        for k in range(3): quads(Q[k::3],LF[k])
        for _ in range(16): a=nb.uniform(0,6.28); e=nb.uniform(.5,1.15)*R_; wire([(x0+.1*math.cos(a),y0+.1*math.sin(a),z0-.9),(x0+.45*e*math.cos(a),y0+.45*e*math.sin(a),z0),(x0+e*math.cos(a),y0+e*math.sin(a),z0+nb.uniform(.4,1.15)*R_)],.012,tw)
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
    for x,y,z,k,a,f in((.02,2.6,2.50,.24,.5,.9),(.34,1.6,2.20,.20,-.7,1.0),(.62,2.2,2.42,.22,-.5,-.35),(.95,3.2,2.62,.24,-.9,.8),(.86,1.5,1.66,.19,-1.0,.5),(-1.42,2.2,1.72,.19,1.2,1.0),(1.35,5.6,3.05,.24,-.3,.3),(.45,6.0,3.20,.24,.4,-.3),(1.62,2.4,1.66,.19,-.8,-.3)): bird(x,y,z,k,a,f,rn.choice(pg))
    jt=mat('jnt',hexc('#1d1c1b'),.95); box_(13,8.4,.05,(0,-1.0,-.055),jt,0); nb=np.random.default_rng(9); gr=mat('grt',hexc('#6e6a62'),.95) # dark joints with sand in them, grit swept together
    dots([(nb.uniform(-2.6,2.6),y_,.004,nb.uniform(.0025,.0075)) for y_ in nb.uniform(-4.9,1.8,700)]+[((round((x_-.5*(j_%2)))+.5*(j_%2)+.5)+nb.normal(0,.012),-4.4+j_+nb.uniform(-.5,.5),.002,nb.uniform(.003,.008)) for j_ in range(6) for x_ in nb.uniform(-2.6,2.6,90)],gr,1)
    haze(60,20,7,(0,30,1.0),.0032,(.93,.88,.82),.2,.15); haze(40,9,3.2,(0,16,-.4),.007,(.95,.90,.84),.2,.2)
    e_=put(tape('i-play-rocky',3.5,.6),0,0,h/2,rz=-18)
    notfor(sun((-.62,-.30,-.35),3.6,1.1,(1,.74,.50)),e_); spot((3.0,2.2,2.2),(.2,0,1.1),420,(1,.70,.44),44,.8,.15); spot((-2.8,2.4,2.4),(-.2,0,1.2),260,(.66,.80,1),44,.8,.2); soft((-2.3,-4.5,2.9),(0,0,1.0),2.0,105,(.92,.96,1)); view(.95,1.0,14)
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
        for j in range(8): box_(1.193,1.193,.2,(i*1.2,-4.2+j*1.2,-.1+rn.uniform(-.003,.003)),wet,.004)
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
    e_=put(tape('elsinore',4,.6),0,0,h/2,rz=-18); spot((-2.5,3.0,3.3),(-.1,0,1.2),620,'#9a5cff',44,.7,.2); spot((2.6,2.8,2.6),(.3,0,1.2),700,'#ff9a48',44,.7,.2); notfor(soft((-1.5,-3.6,4.4),(0,1.4,1.8),1.2,60,(1,.86,.72)),e_)
    soft((-2.1,-4.5,2.7),(0,0,1.0),1.4,96,(1,.92,.84)); soft((2.7,-3.2,1.5),(.2,0,1),1.4,30,(.70,.50,1)); view(.95,1.0,14)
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
def e8(): # Rose: a line between the spruces after the war; on it the dress of the woman and the coat of the soldier she was
    skyb([(-.3,'#3a3a3a'),(-.01,'#b9b9b7'),(.08,'#a5a5a3'),(.28,'#6d6d6c'),(1,'#3a3a3a')],.40,1.0); rn=random.Random(8); nr=np.random.default_rng(3); r8=random.Random(88); n8=np.random.default_rng(88); G8=lambda v: (v,v,v,1)
    x=np.linspace(-14,14,420); y=np.linspace(-5.4,26,620); X,Y=np.meshgrid(x,y); gzf=lambda X,Y: .06*np.sin(X*.9+.4)+.05*np.sin(Y*.7+X*.4)+.02*np.sin(X*3.1-Y*2.3)-.07+.22*np.exp(-((X-.20)/1.15)**4-((Y-.16)/.52)**2)+.20*np.exp(-((X+.74)/.44)**2-((Y+.16)/.38)**2)
    # earth: crumbs, damp hollows, needles that fell for years
    so=mat('so8',G8(.05),.95,Specular_IOR_Level=.25); t,A,L,q,co,noise,ramp,mixc,math_,bmp=nodes_(so); a1=noise(7,11,.66,.5); a2=noise(46,7,.62); k=A('ShaderNodeTexVoronoi'); k.inputs['Scale'].default_value=30; L(co.outputs['Object'],k.inputs['Vector']); cl=ramp(k.outputs[0],(.08,G8(1)),(.50,G8(.18))); c8=mixc(.8,ramp(a1,(.30,G8(.010)),(.46,G8(.028)),(.60,G8(.060)),(.78,G8(.125))),ramp(a2,(.34,G8(.30)),(.64,G8(1))),'MULTIPLY'); L(mixc(.6,c8,cl,'MULTIPLY'),q.inputs['Base Color']); L(ramp(a1,(.34,G8(.55)),(.56,G8(.96))),q.inputs['Roughness']); n=bmp(a1,.060); n=bmp(cl,.022,n); L(bmp(a2,.014,n),q.inputs['Normal']); field(X,Y,gzf(X,Y),so)
    def blades(P,c_,nm,r0=.16): # dark at the root, its own tone for every stalk
        o=quads(P,mat(nm,hexc(c_),.85)); N_=len(P); me=o.data; h_=me.attributes.new('h8','FLOAT','POINT'); h_.data.foreach_set('value',np.tile(np.array((0,0,1,1),np.float32),N_)); v_=me.attributes.new('v8','FLOAT','POINT'); v_.data.foreach_set('value',np.repeat(n8.random(N_).astype(np.float32),4)); t,A,L,q,co,noise,ramp,mixc,math_,bmp=nodes_(me.materials[0]); at=A('ShaderNodeAttribute'); at.attribute_name='h8'; av=A('ShaderNodeAttribute'); av.attribute_name='v8'; col=mixc(1,hexc(c_),ramp(av.outputs['Fac'],(0,G8(.42)),(.55,G8(.85)),(1,G8(1.25))),'MULTIPLY'); col=mixc(1,col,ramp(at.outputs['Fac'],(0,G8(.16)),(.28,G8(.55)),(.62,G8(1))),'MULTIPLY'); L(col,q.inputs['Base Color']); q.inputs['Roughness'].default_value=.62; q.inputs['Subsurface Weight'].default_value=.0; return o
    def bare(a,b): return (np.sin(a*2.3+1.1)*np.sin(b*2.9+a*.7)+.55*np.sin(a*5.1-b*3.7)+.30*np.sin(a*11+b*9))>1.12 # where the earth shows
    for m_,c_,N,h0,h1 in(('g1_','#8f8f8c',26000,.05,.20),('g2_','#5c5c5a',20000,.05,.16),('g3_','#c6c6c2',7000,.10,.30)):
        gx=nr.uniform(-4.2,4.2,N)*(1+nr.random(N)*.9); gy=-4.4+14*nr.random(N)**1.2; hh=nr.uniform(h0,h1,N); g0=gzf(gx,gy)-.01; lx,ly=nr.normal(.05,.07,N),nr.normal(0,.05,N); w_=.0045; hh=np.where((gx>-1.05)&(gx<.80)&(gy>-.95)&(gy<-.02),hh*.50,hh); kp=~(bare(gx,gy)&(gy<3)); gx,gy,hh,g0,lx,ly=[v[kp] for v in(gx,gy,hh,g0,lx,ly)]
        blades(np.stack([np.stack([gx-w_,gy,g0],1),np.stack([gx+w_,gy,g0],1),np.stack([gx+lx+.001,gy+ly,g0+hh],1),np.stack([gx+lx-.001,gy+ly,g0+hh],1)],1),c_,m_)
    N=2300; gx,gy=n8.uniform(-3.4,3.4,N),-4.9+9*n8.random(N)**1.1; g0=gzf(gx,gy)-.01; h1_=n8.uniform(.06,.17,N); a=n8.uniform(0,6.28,N); ex,ey=gx+.05*np.cos(a),gy+.05*np.sin(a); a2_=a+n8.normal(0,.9,N); L2=n8.uniform(.06,.17,N); fx,fy=ex+L2*np.cos(a2_),ey+L2*np.sin(a2_); h1_=np.where((gx>-1.05)&(gx<.80)&(gy>-.95)&(gy<-.02),h1_*.45,h1_); fz=g0+h1_-L2*n8.uniform(.1,.75,N); w_=.0044 # snapped: up, a kink, and down again
    for c_,sl in(('#a3a39f',slice(0,1300)),('#d2d2cc',slice(1300,None))):
        P1=np.stack([np.stack([gx-w_,gy,g0],1),np.stack([gx+w_,gy,g0],1),np.stack([ex+w_*.8,ey,g0+h1_],1),np.stack([ex-w_*.8,ey,g0+h1_],1)],1)[sl]; blades(P1,c_,'g4_'); P2=np.stack([np.stack([ex-w_*.8,ey,g0+h1_],1),np.stack([ex+w_*.8,ey,g0+h1_],1),np.stack([fx+.0012,fy,fz],1),np.stack([fx-.0012,fy,fz],1)],1)[sl]; quads(P2,mat('g5_',hexc(c_),.7))
    for c_,N in(('#8a8a86',9000),('#4c4c49',9000)): # needles on the ground
        gx,gy=n8.uniform(-3.0,3.0,N),-5.1+8*n8.random(N); a=n8.uniform(0,3.14,N); L_=n8.uniform(.012,.030,N); cx_,sy_=np.cos(a)*L_,np.sin(a)*L_; nx_,ny_=-np.sin(a)*.0017,np.cos(a)*.0017; z1,z2=gzf(gx-cx_,gy-sy_)+n8.uniform(.002,.012,N),gzf(gx+cx_,gy+sy_)+n8.uniform(.002,.012,N); quads(np.stack([np.stack([gx-cx_-nx_,gy-sy_-ny_,z1],1),np.stack([gx-cx_+nx_,gy-sy_+ny_,z1],1),np.stack([gx+cx_+nx_*.4,gy+sy_+ny_*.4,z2],1),np.stack([gx+cx_-nx_*.4,gy+sy_-ny_*.4,z2],1)],1),mat('nd8',hexc(c_),.7))
    # spruce: scales of bark with dark seams, runs of resin, moss at the foot; paler the further away
    bk=mat('brk8',G8(.08),.92,Specular_IOR_Level=.25); t,A,L,q,co,noise,ramp,mixc,math_,bmp=nodes_(bk); oi=A('ShaderNodeObjectInfo'); cb=A('ShaderNodeCombineXYZ'); L(math_('MULTIPLY',oi.outputs['Random'],31.0),cb.inputs[2]); va=A('ShaderNodeVectorMath'); va.operation='ADD'; L(co.outputs['Object'],va.inputs[0]); L(cb.outputs[0],va.inputs[1]); V=va.outputs[0]
    def mp(x,y,z): k=A('ShaderNodeMapping'); k.inputs['Scale'].default_value=(x,y,z); L(V,k.inputs[0]); return k.outputs[0]
    wv=A('ShaderNodeTexNoise'); wv.inputs['Scale'].default_value=1.6; wv.inputs['Detail'].default_value=5; L(mp(1,1,3),wv.inputs['Vector']); vm=A('ShaderNodeMix'); vm.data_type='VECTOR'; vm.inputs[0].default_value=.20; L(mp(2.3,2.3,6.2),vm.inputs[4]); L(wv.outputs[1],vm.inputs[5])
    vo=A('ShaderNodeTexVoronoi'); vo.feature='DISTANCE_TO_EDGE'; L(vm.outputs[1],vo.inputs['Vector']); vo.inputs['Scale'].default_value=1.25; seam=ramp(vo.outputs[0],(0,G8(.03)),(.045,G8(.38)),(.13,G8(1))); vc=A('ShaderNodeTexVoronoi'); vc.inputs['Scale'].default_value=1.25; L(vm.outputs[1],vc.inputs['Vector']); sp_=A('ShaderNodeSeparateColor'); L(vc.outputs['Color'],sp_.inputs[0]); fl_=noise(1.0,9,.66,.4,mp(7,7,11)); fi=noise(1.0,6,.6,.0,mp(26,26,60))
    col=ramp(math_('ADD',math_('MULTIPLY',sp_.outputs[0],.45),math_('MULTIPLY',fl_,.62)),(.20,G8(.022)),(.40,G8(.060)),(.56,G8(.120)),(.72,G8(.215)),(.90,G8(.34))); col=mixc(.55,col,ramp(fi,(.34,G8(.35)),(.66,G8(1))),'MULTIPLY'); col=mixc(.94,col,seam,'MULTIPLY')
    rs=ramp(noise(1.0,4,.5,.1,mp(9,9,.45)),(.665,G8(0)),(.690,G8(1))); col=mixc(math_('MULTIPLY',rs,.55),col,G8(.46)); li=ramp(noise(1.0,8,.7,.5,mp(2.1,2.1,3.0)),(.60,G8(0)),(.66,G8(1))); col=mixc(math_('MULTIPLY',li,.50),col,G8(.30))
    sz=A('ShaderNodeSeparateXYZ'); L(co.outputs['Object'],sz.inputs[0]); ms=ramp(math_('ADD',sz.outputs[2],math_('MULTIPLY',noise(1.0,7,.65,.3,mp(1.6,1.6,2.0)),-1.15)),(.0,G8(1)),(.16,G8(0))); col=mixc(math_('MULTIPLY',ms,.85),col,ramp(fi,(.35,G8(.035)),(.65,G8(.155)))); ao=A('ShaderNodeAmbientOcclusion'); ao.inputs['Distance'].default_value=.16; ao.samples=5; col=mixc(.9,col,ramp(ao.outputs['AO'],(.2,G8(.08)),(.9,G8(1))),'MULTIPLY')
    L(ramp(rs,(0,G8(.93)),(1,G8(.34))),q.inputs['Roughness']); n=bmp(seam,.050); n=bmp(sp_.outputs[0],.022,n); n=bmp(fl_,.030,n); n=bmp(rs,.010,n); L(bmp(fi,.010,n),q.inputs['Normal'])
    cd=A('ShaderNodeCameraData'); mr=A('ShaderNodeMapRange'); mr.inputs[1].default_value=12.5; mr.inputs[2].default_value=27; mr.inputs[3].default_value=0; mr.inputs[4].default_value=.80; L(cd.outputs['View Distance'],mr.inputs[0]); L(mixc(mr.outputs[0],col,G8(.0)),q.inputs['Base Color']); q.inputs['Emission Color'].default_value=G8(.235); L(mr.outputs[0],q.inputs['Emission Strength'])
    def trunk(sd): # one unit thick, seven high: roots, bends, lumps where a branch broke
        nz_,na=230,64; S_=Vector((sd*7.3,sd*3.1,sd*5.7)); V_=[]; kn=[(r8.uniform(.6,6.4),r8.uniform(0,6.28),r8.uniform(.05,.13)) for _ in range(9)]; ph=[r8.uniform(0,6.28) for _ in range(5)]
        for j in range(nz_+1):
            u=j/nz_; z=-.3+7.6*u**1.15; tp=1.02-.075*z; root=.95*math.exp(-max(0,z+.05)/.26); bx,by=.30*math.sin(z*.9+ph[0])+.12*math.sin(z*2.3+ph[1]),.30*math.sin(z*.8+ph[2])+.12*math.sin(z*2.6+ph[3])
            for i in range(na):
                a=2*math.pi*i/na; c_,s_=math.cos(a),math.sin(a); p=Vector((c_*1.3,s_*1.3,z*2.0))+S_; D_,_p=NO.voronoi(Vector((c_*2.3+.25*NO.noise(p),s_*2.3+.25*NO.noise(p*1.3),z*5.6))+S_); e=min(1,(D_[1]-D_[0])/.28); h_=NO.noise(_p[0]*4.1+S_); r_=tp+root*(.55+.45*max(0,math.cos(a*4+ph[4]+.5*math.sin(a))))+.055*NO.noise(p*.8)+.06*(e-1)+.045*h_+.018*NO.noise(p*5)
                for zk,ak,hk in kn: r_+=hk*math.exp(-((z-zk)/.07)**2-((math.remainder(a-ak,2*math.pi))/.42)**2)
                V_.append((bx+r_*c_,by+r_*s_,z))
        i_=np.arange(nz_)[:,None]*na; k_=np.arange(na)[None]; F=np.stack([(i_+k_).ravel(),(i_+(k_+1)%na).ravel(),(i_+na+(k_+1)%na).ravel(),(i_+na+k_).ravel()],1); me=bpy.data.meshes.new('spruce'); me.from_pydata(V_,[],F.tolist()); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); me.materials.append(bk); return me,ph
    TR=[trunk(k) for k in range(5)]; br8=mat('br8',G8(.045),.9); t,A,L,q,co,noise,ramp,mixc,math_,bmp=nodes_(br8); L(ramp(noise(24,7,.65,.4),(.30,G8(.012)),(.52,G8(.045)),(.75,G8(.15))),q.inputs['Base Color']); L(bmp(noise(60,5),.006),q.inputs['Normal']); cd=A('ShaderNodeCameraData'); mr=A('ShaderNodeMapRange'); mr.inputs[1].default_value=12.5; mr.inputs[2].default_value=27; mr.inputs[3].default_value=0; mr.inputs[4].default_value=.80; L(cd.outputs['View Distance'],mr.inputs[0]); q.inputs['Emission Color'].default_value=G8(.235); L(mr.outputs[0],q.inputs['Emission Strength'])
    for kt in range(46):
        y=rn.uniform(4.6,19); x=rn.uniform(-.22,.22)*(y+6.2)+.2; y+=3.4*(abs(x)<2.0 and y<8); r_=rn.uniform(.07,.19); rx_,ry_=rn.uniform(-.03,.03),rn.uniform(-.06,.06); [(rn.uniform(1.6,5),rn.choice((-1,1)),rn.uniform(.5,1.4)) for _ in range(3)]
        me,ph=TR[kt%5]; o=bpy.data.objects.new('spruce',me); C.objects.link(o); tw=r8.uniform(0,6.28); o.location=(x,y,float(gzf(x,y))+.05); o.rotation_euler=(rx_,ry_,tw); o.scale=(r_,r_,1); M_=Matrix.Translation(o.location)@__import__('mathutils').Euler((rx_,ry_,tw)).to_matrix().to_4x4()@Matrix.Diagonal((r_,r_,1,1))
        cu=bpy.data.curves.new('dead','CURVE'); cu.dimensions='3D'; cu.bevel_depth=1; cu.bevel_resolution=2; cu.use_fill_caps=True
        def limb(P,ra,rb):
            s_=cu.splines.new('POLY'); s_.points.add(len(P)-1)
            for k_,(p_,v_) in enumerate(zip(s_.points,P)): u=k_/(len(P)-1); p_.co=(*v_,1); p_.radius=(ra+(rb-ra)*u**.8)*(1+.16*math.sin(k_*2.1+ra*900))
        for _ in range(r8.randint(13,20)): # dead lower branches: they start inside the wood and end broken
            z=.55+5.6*r8.random()**.85; a=r8.uniform(0,6.28); bx,by=.30*math.sin(z*.9+ph[0])+.12*math.sin(z*2.3+ph[1]),.30*math.sin(z*.8+ph[2])+.12*math.sin(z*2.6+ph[3]); P0=M_@Vector((bx+.55*math.cos(a),by+.55*math.sin(a),z)); P1=M_@Vector((bx+1.0*math.cos(a),by+1.0*math.sin(a),z)); d=(P1-P0).normalized(); ln=r8.uniform(.10,.30) if r8.random()<.45 else r8.uniform(.30,.85); ra=min(r_*.17,.010+.016*ln+r8.uniform(0,.005)); dr=r8.uniform(.10,.55); P=[P0,P1]
            for k_ in range(1,8): u=k_/7; P.append(P1+d*ln*u+Vector((r8.gauss(0,.010)*(1+ln),r8.gauss(0,.010)*(1+ln),-dr*ln*(u-.55*u*u)+r8.gauss(0,.007))))
            limb(P,ra*1.25,ra*.42)
            for _ in range(r8.randint(0,3) if ln>.3 else 0): k_=r8.randint(3,7); q0=P[k_]; e_d=(d+Vector((r8.gauss(0,.7),r8.gauss(0,.7),r8.uniform(-.5,.3)))).normalized(); l2=ln*r8.uniform(.15,.40); limb([q0,q0+e_d*l2*.5+Vector((0,0,-.01)),q0+e_d*l2+Vector((0,0,-.03*l2))],ra*.42,ra*.16)
        o=bpy.data.objects.new('dead',cu); cu.materials.append(br8); C.objects.link(o)
    haze(14,20,9,(0,18,4),.10,(.95,.95,.95),.1,.35)
    def hung(pic_,w_,hh,x,y,z,a,seed,pg): # cloth on the line: held by two pegs, the folds fall from them
        n1,n2=170,260; u=np.linspace(0,1,n1); v=np.linspace(0,1,n2); U,V_=np.meshgrid(u,v); q=seed*2.1; D0=(.055*np.sin(U*15+q+1.2*np.sin(V_*3+q))*V_**.7+.030*np.sin(U*31+q*2+V_*4)*V_+.05*np.sin(V_*4+q)*V_+.012*np.sin(U*60+V_*9)); p1,p2=pg; f1=np.arctan2(U-p1,V_*1.5+.10); f2=np.arctan2(U-p2,V_*1.5+.10); near=np.exp(-((V_-.10)/.26)**2); Yd=.80*D0+.016*np.sin(f1*13+q)*near+.016*np.sin(f2*13+q*1.7)*near+.010*np.sin(U*88+2.4*np.sin(V_*7+q))*V_**.5+.006*np.sin(V_*46+5*np.sin(U*9+q))*(1-V_*.4); sag=.022*(np.exp(-((U-p1)/.10)**2)+np.exp(-((U-p2)/.10)**2)-1)*np.exp(-V_*7); o=field((U-.5)*w_*(1-.06*V_)*(1-.05*np.abs(np.sin(V_*3+q))*V_),Yd,-V_*hh+sag,bpy.data.materials.new(pic_)); m=o.data.materials[0]; m.use_nodes=True; t=m.node_tree; t.nodes.clear(); A=t.nodes.new; lay=o.data.uv_layers.new(name='u'); L_=np.zeros(len(o.data.loops),int); o.data.loops.foreach_get('vertex_index',L_); lay.data.foreach_set('uv',np.stack([U.ravel()[L_],1-V_.ravel()[L_]],1).ravel())
        im=A('ShaderNodeTexImage'); im.image=bpy.data.images.load(OS_.path.abspath(pic_)); im.extension='CLIP'; d1=A('ShaderNodeBsdfDiffuse'); tl=A('ShaderNodeBsdfTranslucent'); mx=A('ShaderNodeMixShader'); mx.inputs[0].default_value=.26; tr=A('ShaderNodeBsdfTransparent'); m2=A('ShaderNodeMixShader'); ou=A('ShaderNodeOutputMaterial'); L=t.links
        co=A('ShaderNodeTexCoord'); wl=A('ShaderNodeTexNoise'); wl.inputs['Scale'].default_value=5; wl.inputs['Detail'].default_value=9; L.new(co.outputs['Object'],wl.inputs['Vector']); rp=A('ShaderNodeValToRGB'); rp.color_ramp.elements[0].position=.34; rp.color_ramp.elements[0].color=G8(.72); rp.color_ramp.elements[1].position=.60; rp.color_ramp.elements[1].color=G8(1); L.new(wl.outputs[0],rp.inputs[0]); a_=A('ShaderNodeAmbientOcclusion'); a_.inputs['Distance'].default_value=.14; a_.samples=8; ra=A('ShaderNodeValToRGB'); ra.color_ramp.elements[0].position=.20; ra.color_ramp.elements[0].color=G8(.45); ra.color_ramp.elements[1].position=.92; L.new(a_.outputs['AO'],ra.inputs[0]); M1=[]
        for s_ in(rp,ra): k=A('ShaderNodeMix'); k.data_type='RGBA'; k.blend_type='MULTIPLY'; k.inputs[0].default_value=1; L.new(M1[-1].outputs[2] if M1 else im.outputs[0],k.inputs[6]); L.new(s_.outputs[0],k.inputs[7]); M1.append(k)
        cn=A('ShaderNodeTexNoise'); cn.inputs['Scale'].default_value=130; cn.inputs['Detail'].default_value=3; L.new(co.outputs['Object'],cn.inputs['Vector']); b1=A('ShaderNodeBump'); b1.inputs['Distance'].default_value=.004; L.new(cn.outputs[0],b1.inputs['Height']); b2=A('ShaderNodeBump'); b2.inputs['Distance'].default_value=.030; L.new(wl.outputs[0],b2.inputs['Height']); L.new(b1.outputs[0],b2.inputs['Normal'])
        for n_ in(d1,tl): L.new(M1[-1].outputs[2],n_.inputs['Color']); L.new(b2.outputs[0],n_.inputs['Normal'])
        L.new(d1.outputs[0],mx.inputs[1]); L.new(tl.outputs[0],mx.inputs[2]); L.new(im.outputs[1],m2.inputs[0]); L.new(tr.outputs[0],m2.inputs[1]); L.new(mx.outputs[0],m2.inputs[2]); L.new(m2.outputs[0],ou.inputs[0]); o.location=(x,y,z); o.rotation_euler=(0,0,a)
    hung('s3/t/rose-shift.png',.84,1.34,-1.02,7.02,4.07,.10,1,(.37,.63)); hung('s3/t/rose-doublet.png',.92,1.56,.62,6.98,4.05,-.12,3,(.40,.60))
    rp8=mat('rp',hexc('#a9a9a4'),.9); LN_=[(-4.2,7.2,4.45),(-2.4,7.08,4.10),(-1.0,7.02,4.02),(-.2,7.0,3.995),(.62,6.98,4.01),(2.2,6.9,4.16),(4.2,6.8,4.5)]
    Q_=np.array(LN_); uu=np.linspace(0,1,700); s_=np.linspace(0,1,len(Q_)); cx_=[np.polyfit(s_,Q_[:,k],5) for k in range(3)]; pts=np.stack([np.polyval(c,uu) for c in cx_],1)
    for k in range(3): wire([(p[0],p[1]+.0055*math.cos(i*1.15+k*2.09),p[2]+.0055*math.sin(i*1.15+k*2.09)) for i,p in enumerate(pts)],.0062,rp8) # three strands, twisted
    lz=lambda x_: float(np.interp(x_,pts[:,0],pts[:,2])); pgm=wood('#a3a39f','#5b5b58',2,.6); sp8=mat('spr8',G8(.35),.3,1)
    for x,y in((-1.17,7.02),(-.87,7.02),(.49,6.98),(.76,6.98)): # pegs: two slats, a groove, the spring
        g=bpy.data.objects.new('peg8',None); C.objects.link(g); g.location=(x,y-.016,lz(x)-.018); g.rotation_euler=(0,r8.uniform(-.14,.14),r8.uniform(-.5,.5))
        for s_ in(-1,1): o=box_(.026,.013,.150,(0,s_*.0115,0),pgm,.004,g); o.rotation_euler=(s_*.075,0,0)
        q=lathe([(.010,-.017),(.0135,-.017),(.0135,.017),(.010,.017)],sp8,(0,0,.006),16); q.parent=g; q.rotation_euler=(0,math.radians(90),0)
    e_=put(tape('rose',3.5,.6),0,0,h/2-.06,rx=-3,ry=4,rz=18); notfor(sun((.5,.42,-.5),1.5,2,(1,1,1)),e_); onlyfor(soft((-2.2,-4.5,2.8),(0,0,1.0),1.8,290,(1,1,1)),e_); notfor(soft((-2.4,-4.4,2.8),(0,0,.6),1.6,98,(1,1,1)),e_); soft((2.7,-3.2,1.7),(.2,0,1),1.6,34,(1,1,1)); notfor(spot((-4.6,3.6,5.4),(-.95,7,3.4),1700,(1,1,1),22,.7,.12),e_); notfor(spot((4.4,3.6,5.2),(.62,7,3.5),1250,(1,1,1),20,.7,.12),e_)
    spot((2.4,24,10.5),(.1,0,.8),60000,(1,1,1),20,.5,.8); lightsheet('s3/t/glowm.png',13,13,(1.1,19,5.6),.46); [setattr(bpy.data.objects[q],'visible_glossy',False) for q in('s3/t/glowm.png',)]
    for a,z,rt,w_,k,e,yy in((1.15,5.6,23,1.5,6.6,.15,9.6),(.35,5.7,14,1.0,6.8,.12,10.6),(2.1,5.5,31,1.1,6.4,.11,8.4)): # the light comes through between the trunks
        lightsheet('s3/t/teamB-beam.png',w_,k,(0,0,0),e); o=[v for v in bpy.data.objects if v.name.startswith('s3/t/teamB-beam')][-1]; q=math.radians(rt); o.rotation_euler=(0,q,0); o.location=(a-k/2*math.sin(q),yy,z-k/2*math.cos(q)); o.visible_glossy=False
    notfor(spot((2.6,5.0,4.2),(.0,-2.2,0),1100,(1,1,1),50,.8,.25),e_); spot((-2.2,3.0,3.4),(-.1,0,1.3),420,(1,1,1),40,.7,.15); spot((2.6,2.6,2.8),(.3,0,1.2),520,(1,1,1),40,.7,.15); view(.95,1.0,12)
def e9(): # Obsession: his table. The box is open, the twig is broken, and the phone keeps calling
    world(.004,(1,.45,.40)); rn=random.Random(4); YT=.20
    tb=printed('tbl','s3/t/table9.jpg','X',4.6,6.1,rough=.30,wear=0); t=tb.node_tree; A=t.nodes.new; q=t.nodes['Principled BSDF']; q.inputs['Coat Weight'].default_value=.22; q.inputs['Coat Roughness'].default_value=.20; im=[n_ for n_ in t.nodes if n_.type=='TEX_IMAGE'][0]; h9=A('ShaderNodeTexImage'); h9.image=bpy.data.images.load(OS_.path.abspath('s3/t/table9h.png')); h9.image.colorspace_settings.name='Non-Color'; t.links.new(im.inputs[0].links[0].from_socket,h9.inputs[0]); bp=A('ShaderNodeBump'); bp.inputs['Distance'].default_value=.030; t.links.new(h9.outputs[0],bp.inputs['Height']); t.links.new(bp.outputs[0],q.inputs['Normal']); mr=A('ShaderNodeMapRange'); mr.inputs[3].default_value=.62; mr.inputs[4].default_value=.26; t.links.new(h9.outputs[0],mr.inputs[0]); t.links.new(mr.outputs[0],q.inputs['Roughness']); box_(4.6,.1,6.1,(0,YT+.05,.85),tb,0)
    ph=bpy.data.objects.new('phone',None); C.objects.link(ph); ph.location=(1.31,YT-.036,1.36); ph.rotation_euler=(0,math.radians(6),0); ph.scale=(1.46,1.15,1.46); bl9=mat('ph9',(.012,.012,.014,1),.14,Coat_Weight=.6); box_(.47,.055,.96,(0,0,0),bl9,.026,ph,6); box_(.478,.040,.968,(0,0,0),mat('ph8',(.25,.25,.27,1),.25,1),.020,ph,5); box_(.438,.004,.90,(0,-.0275,0),pic('s3/t/phone9.png',.438,.90,.85),0,ph); l9=area((1.31,YT-.12,1.36),(1.31,-3,1.3),.5,1.4,(.66,.74,1)); l9.visible_camera=False
    bx=bpy.data.objects.new('box',None); C.objects.link(bx); k9=1.0; bx.location=(.02,YT-.132*k9,2.23); bx.rotation_euler=(0,math.radians(-3),0); bx.scale=(k9,k9,k9); cb=bump(mat('cbd',hexc('#b9a47c'),.85),60,.002,6)
    for a in((1.56,.012,.645,0,-.126,0),(1.56,.012,.645,0,.126,0),(1.56,.252,.012,0,0,.317),(1.56,.252,.012,0,0,-.317),(.012,.252,.645,-.774,0,0)): box_(a[0],a[1],a[2],a[3:],cb,.003,bx)
    box_(1.548,.004,.634,(0,-.1335,0),printed('wbx','s3/t/willowbox.png','X',1.548,.634,rough=.42),0,bx); f=box_(.26,.010,.60,(.78+.13*math.cos(.55),.125-.13*math.sin(.55)+.0,0),cb,.002,bx); f.rotation_euler=(0,0,-.55)
    bt=mat('bt7',hexc('#5a3520'),.9,Specular_IOR_Level=.2); t=bt.node_tree; A=t.nodes.new; co=A('ShaderNodeTexCoord'); mp=A('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(7,42,42); nz=A('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=1; nz.inputs['Detail'].default_value=8; nz.inputs['Distortion'].default_value=.6; rp=A('ShaderNodeValToRGB'); E_=rp.color_ramp.elements; E_[0].position=.34; E_[0].color=hexc('#1d100a'); E_[1].position=.66; E_[1].color=hexc('#8a6244'); q=t.nodes['Principled BSDF']; bp=A('ShaderNodeBump'); bp.inputs['Distance'].default_value=.016; t.links.new(co.outputs['Object'],mp.inputs[0]); t.links.new(mp.outputs[0],nz.inputs['Vector']); t.links.new(nz.outputs[0],rp.inputs[0]); t.links.new(rp.outputs[0],q.inputs['Base Color']); t.links.new(nz.outputs[0],bp.inputs['Height']); t.links.new(bp.outputs[0],q.inputs['Normal']); wh_=mat('spl',hexc('#dcb27a'),.85)
    def twig(P,r0,r1,br_end,kn=()):
        K=90; V=np.array(P,float); tt=np.linspace(0,1,len(P)); uu=np.linspace(0,1,K); pts=np.stack([np.interp(uu,tt,V[:,c]) for c in range(3)],1)
        for _ in range(7): pts[1:-1]=(pts[:-2]+2*pts[1:-1]+pts[2:])/4
        pts[:,0]+=.006*np.sin(uu*31+r0*900); pts[:,2]+=.008*np.sin(uu*23+r0*500)+.004*np.sin(uu*61); cu=bpy.data.curves.new('tw','CURVE'); cu.dimensions='3D'; cu.bevel_depth=1; cu.bevel_resolution=7; cu.use_fill_caps=True; sp=cu.splines.new('POLY'); sp.points.add(K-1)
        for k,(p_,q) in enumerate(zip(sp.points,pts)):
            u=uu[k]; n_=1+.07*NO.noise(Vector((u*16,r0*99,0)))+.05*NO.noise(Vector((u*44,r0*99,3)))+sum(.38*math.exp(-((u-c)/.018)**2) for c in kn); p_.co=(*q,1); p_.radius=(r0+(r1-r0)*u)*n_
        sp.use_smooth=True; o=bpy.data.objects.new('tw',cu); C.objects.link(o); cu.materials.append(bt); a=Vector(pts[-1]); d=(a-Vector(pts[-6])).normalized()
        if br_end: # long white splinters where it broke
            for _ in range(46): q=Vector((rn.uniform(-1,1),rn.uniform(-1,1),rn.uniform(-1,1))).cross(d)*r1*.82; L_=rn.uniform(.03,.13)*(1 if rn.random()<.5 else .5); bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=5,radius1=r1*rn.uniform(.10,.24),radius2=.0006,depth=L_); o=obj('sp',bm,[wh_ if rn.random()<.72 else bt],False); o.location=a+q+d*(L_/2-.02); o.rotation_euler=(d+q*rn.uniform(0,3)).to_track_quat('Z','Y').to_euler()
        return pts
    lf=[mat('lf_%d'%k,hexc(c),.5,Specular_IOR_Level=.4) for k,c in enumerate(('#5f7030','#76853a','#4b5c2a','#8a8a3c'))]
    def leaf(p,a,L_,m): # a willow leaf: long, thin, folded along the middle, a little turned
        bm=bmesh.new(); R_=[]; bend=rn.uniform(-.9,.9); c0=rn.uniform(.10,.35)
        for k in range(9): u=k/8; w_=L_*.085*math.sin(math.pi*min(1,u*.93+.05))**.8; aa=a+bend*u*.5; x=p[0]+L_*u*math.cos(aa); z=p[2]+L_*u*math.sin(aa); y_=min(YT-.006,p[1]-L_*c0*math.sin(u*math.pi)); nx,nz_=-math.sin(aa),math.cos(aa); R_.append([bm.verts.new((x+nx*w_,y_-w_*.55,z+nz_*w_)),bm.verts.new((x,y_,z)),bm.verts.new((x-nx*w_,y_-w_*.55,z-nz_*w_))])
        for k in range(8):
            for s_ in(0,1): bm.faces.new((R_[k][s_],R_[k][s_+1],R_[k+1][s_+1],R_[k+1][s_]))
        obj('lf',bm,[m])
    y_=YT-.055; zb=globals().get('ZB',-1.24) # the twig: as long as its box, lying at a slant under the ticket, snapped in the middle
    def tl_(L,cx_,a): c_,n_=math.cos(a),math.sin(a); return [(cx_+u*c_-v*n_,y_+w_,zb+u*n_+v*c_) for u,w_,v in L]
    a_=twig(tl_([(-.82,.01,-.02),(-.62,0,.03),(-.42,-.01,-.01),(-.24,-.02,.03),(-.06,-.035,.01)],.42,.30),.030,.044,1,(.34,.70)); b_=twig(tl_([(.80,.01,.06),(.62,0,.00),(.44,-.01,.03),(.25,-.02,-.02),(.07,-.04,-.05)],.44,.22),.024,.042,1,(.40,.66))
    for P,r_,n in(([tuple(a_[28]),(-.16,y_-.03,zb-.02),(-.06,y_-.02,zb+.03)],.012,3),([tuple(a_[52]),(.16,y_-.04,zb-.22),(.28,y_-.02,zb-.31)],.013,5),([tuple(b_[40]),(.86,y_-.04,zb-.02),(.94,y_-.02,zb-.13)],.012,5)):
        q=twig(P,r_,r_*.35,0); an=math.atan2(q[-1][2]-q[0][2],q[-1][0]-q[0][0])
        for k in range(n): u=(k+1.2)/(n+.4); s_=(-1)**k; leaf(tuple(q[int(u*89)]),an+s_*rn.uniform(.45,.85),rn.uniform(.11,.17),rn.choice(lf))
        leaf(tuple(q[-1]),an,.15,lf[0])
    e_=tape('obsession',3.5,.6); put(e_,0,YT-e_['d']/2-.002,h/2-.02,rx=0,ry=6,rz=0)
    notfor(spot((-3.9,-3.0,4.4),(.0,.2,.8),2500,(1,.30,.17),62,.6,.06),e_); notfor(spot((4.2,-2.2,-2.0),(0,.2,.4),700,(1,.14,.09),60,.8,.10),e_); soft((1.4,-4.6,4.8),(.0,.2,1.2),.5,150,(1,.80,.60))
    spot((-3.4,-1.2,3.6),(-.2,0,1.1),260,(1,.30,.18),50,.7,.08); soft((-2.1,-4.9,2.5),(0,0,1.0),1.0,66,(1,.92,.86)); cam((.62,-6.1,-.45),(0,.1,1.0),50,14,(0,0,1),-2)
def on_table(sl,v,roll,yt): # the ticket lies there too
    c=S.camera; M=c.matrix_world; k=c.data; u=k.sensor_height/2/k.lens; d=(M.to_3x3()@Vector(((TSX-.5)*2*u*9/16+k.shift_x*2*u,(.5-TSY)*2*u+k.shift_y*2*u,-1))); q=M.translation+d*((yt-.010-M.translation.y)/d.y); D=-(M.inverted()@q).z; o=ticket3d(sl,D,.5,.69,.86,0,0,.010,0,glow=.24,v=v,pic='-own'); K=TKT; o.matrix_world=Matrix.Translation(q)@Matrix.Rotation(math.radians(90),4,'X')@Matrix.Rotation(math.radians(roll),4,'Z'); K['e'].matrix_world=o.matrix_world@Matrix.Rotation(math.radians(-90),4,'X'); bpy.context.view_layer.update()
TSX,TSY=.455,.7265 # real sizes: tape 19 cm, phone 15, ticket 15, box 16, twig 15: one unit is 10.3 cm
def e9_():
    global SIDE,STORY,FBOT
    SIDE=-1; STORY=True; FBOT=.637; globals().__setitem__('TFRAC',.60); world_of(e9,45,0,lambda: (setattr(S.camera.data,'shift_x',S.camera.data.shift_x+.082),on_table('obsession',3.5,-5,.20)))
def onlyfor(l,e): # a lamp that lights the tape alone
    c=bpy.data.collections.new('onlyfor'); [c.objects.link(o) for o in [e]+list(e.children_recursive)]
    for o in c.collection_objects: o.light_linking.link_state='INCLUDE'
    l.light_linking.receiver_collection=c; return l
def locks(L_,r,m): # many strands of hair in one thing; each strand: points
    cu=bpy.data.curves.new('hair','CURVE'); cu.dimensions='3D'; cu.bevel_depth=r; cu.bevel_resolution=1; cu.resolution_u=4
    for P in L_:
        sp=cu.splines.new('NURBS'); sp.points.add(len(P)-1); sp.order_u=4; sp.use_endpoint_u=True
        for k,(p_,q) in enumerate(zip(sp.points,P)): p_.co=(*q,1); p_.radius=1-.75*(k/(len(P)-1))**2
    o=bpy.data.objects.new('hair',cu); C.objects.link(o); cu.materials.append(m); return o
def ob1(): # Obsession: she looks over the tape at you
    world(.003,(1,.4,.3)); rn=random.Random(3); nx,ny=300,260
    wl=mat('wal1',hexc('#2a0d0f'),.9); bump(wl,20,.006,8)
    for a in((-3.4,1.5,2.35),(3.4,1.5,2.35)): box_(4.2,.1,7,(a[0],3.7,2.4),wl,0)
    box_(4,.1,1.6,(0,3.7,-.3),wl,0); lightsheet('s3/t/win1.png',3.0,4.0,(0,4.1,2.45),.55)
    x=np.linspace(-1.9,1.9,nx); z=np.linspace(.35,4.4,ny); X,Zz=np.meshgrid(x,z); cu_=mat('cur1',hexc('#8f1a10'),.9,Transmission_Weight=.0); t=cu_.node_tree; A=t.nodes.new; tl=A('ShaderNodeBsdfTranslucent'); tl.inputs[0].default_value=hexc('#d42a12'); mx=A('ShaderNodeMixShader'); mx.inputs[0].default_value=.75; ou=[n for n in t.nodes if n.type=='OUTPUT_MATERIAL'][0]; t.links.new(t.nodes['Principled BSDF'].outputs[0],mx.inputs[1]); t.links.new(tl.outputs[0],mx.inputs[2]); t.links.new(mx.outputs[0],ou.inputs[0])
    for s_ in(-1,1): U=(X+1.9)/3.8; XX=s_*(.55+1.5*U+.05*np.sin(Zz*1.3)); field(XX,3.3+.10*np.sin(U*46+.5*np.sin(Zz*1.1))+.03*np.sin(U*97),Zz,cu_)
    area((0,4.0,2.6),(0,0,1.9),1.3,210,(1,.16,.07),2.6).visible_camera=False
    x=np.linspace(-2.4,2.4,420); y=np.linspace(-4.6,1.6,460); X,Y=np.meshgrid(x,y); Nn=lambda f,s_: smooth_noise(420,460,f,s_); Z=.15*Nn(4,1)+.085*np.sin(6*Nn(5,2)*2.2+X*2.4+Y*1.3)+.03*Nn(14,3)+.05*np.abs(np.sin(5*Nn(4,5)+Y*2.2)); field(X,Y,Z-.06,mat('bed1',hexc('#220609'),.50,Sheen_Weight=.6,Sheen_Tint=hexc('#ff4a3a'),Coat_Weight=.12))
    e_=put(tape('obsession',3.5,.6),0,0,h/2-.04,rx=-3,ry=3,rz=-14)
    cx,cy,cz=.07,.52,2.03; ax,ay,az=.335,.37,.43; blk=mat('sk1',hexc('#1a0908'),.75); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=48,v_segments=32,radius=1)
    for v in bm.verts: q=v.co; n_=1-.20*max(0,-q.z); v.co=Vector((q.x*ax*n_,q.y*ay,q.z*az))
    hd=obj('hd',bm,[blk]); hd.location=(cx,cy,cz)
    for s_ in(-1,1):
        ex,ey,ez=cx+s_*.118,cy-ay*.915,cz+.055; w_=mat('ew1',hexc('#fff0e2'),.12,Coat_Weight=1); p_=w_.node_tree.nodes['Principled BSDF']; p_.inputs['Emission Color'].default_value=hexc('#ffd9c4'); p_.inputs['Emission Strength'].default_value=.34
        o=dots([(0,0,0,.052)],w_,3); o.location=(ex,ey,ez); o.scale=(1.0,.45,.40); o.rotation_euler=(0,s_*.10,0); dots([(ex-s_*.002,ey-.0145,ez+.003,.0165)],mat('ir1',(.006,.003,.003,1),.05),3); dots([(ex+.007,ey-.031,ez+.008,.0032)],shine((1,.9,.85,1),5),2)
    H1,H2=[],[]
    for k in range(2600): # from the parting down both sides; some of it falls over the tape
        s_=rn.choice((-1,1)); a=rn.uniform(-.12,1.0)*math.pi*.62; py=cy-ay*.55*math.cos(a)*rn.uniform(.5,1); j=lambda q=.012: rn.gauss(0,q); front=py<cy-.03 and rn.random()<.55
        P=[(cx+s_*.006+j(.004),py+.02,cz+az*1.03+j(.006)),(cx+s_*(ax*.55)+j(),py-.01,cz+az*.94+j()),(cx+s_*(ax*1.04)+j(.014),py-(.02 if front else 0),cz+az*.35+j()),(cx+s_*(ax*1.16+abs(j(.02))),py-(.05 if front else 0),cz-az*.45)]
        if front: xx=rn.uniform(.40,.72) if s_<0 else rn.uniform(.46,.66); P+=[(cx+s_*(xx*.86),cy-.50+j(.02),2.03+j(.02)),(cx+s_*xx+j(.02),-.285+j(.022)-.02,1.88+j(.02)),(cx+s_*(xx+j(.03)),-.315+j(.02),1.55+j(.05)),(cx+s_*(xx+j(.06)),-.325+j(.02),rn.uniform(.55,1.50))]; H1.append(P)
        else: P+=[(cx+s_*rn.uniform(.36,.70),py+.04,cz-az*1.1),(cx+s_*rn.uniform(.50,.95),py+.05,cz-.9),(cx+s_*rn.uniform(.55,1.05),py+.05,cz-1.6)]; H2.append(P)
    hm=mat('hr1',(.010,.005,.005,1),.34,Specular_IOR_Level=.7,Anisotropic=.6) if 0 else mat('hr1',(.010,.005,.005,1),.34,Specular_IOR_Level=.7); locks(H1,.0052,hm); locks(H2,.0062,hm)
    haze(6,4.5,5,(0,1.6,2.2),.045,(1,.5,.42),.5,.4); notfor(soft((-2.0,1.9,3.3),(0,.5,2.1),.6,120,(1,.25,.14)),e_); notfor(soft((2.1,1.9,3.2),(0,.5,2.1),.6,120,(1,.25,.14)),e_); notfor(soft((-.9,-3.2,3.4),(0,.4,2.1),.5,34,(.8,.88,1)),e_)
    soft((-2.1,-4.5,2.7),(0,0,1.0),1.3,92,(1,.92,.88)); soft((2.7,-3.0,1.5),(.2,0,1),1.3,40,(1,.22,.14)); view(.95,1.0,13,2)
def ob2(): # Obsession: he is in bed; the light of the window falls on him, and somebody stands in it
    world(.012,(.45,.5,1)); rn=random.Random(5); nx,ny=520,820; x=np.linspace(-2.1,2.1,nx); z=np.linspace(-1.8,3.9,ny); X,Zz=np.meshgrid(x,z); Nn=lambda f,s_: smooth_noise(nx,ny,f,s_); cot=mat('cot2',hexc('#d9cfc8'),.88,Sheen_Weight=.3); bump(cot,150,.0016,4)
    field(X,.42+.10*Nn(4,1)+.040*np.sin(7*Nn(5,2)*2.4+X*3+Zz*1.1)+.018*Nn(18,3)+.02*np.abs(np.sin(7*Nn(5,5)+Zz*3)),Zz,cot)
    def pillow(x,z,w_,hh,a,sd):
        n1,n2=120,80; U,V_=np.meshgrid(np.linspace(-1,1,n1),np.linspace(-1,1,n2)); N2=lambda f,s_: smooth_noise(n1,n2,f,s_); pf=np.clip(1-np.abs(U)**3.2,0,1)**.55*np.clip(1-np.abs(V_)**3.0,0,1)**.55; D=-.30*pf+.035*N2(6,sd)*pf-.03*np.abs(np.sin(8*N2(4,sd+3)+U*4))*pf; e=.06*(U*V_)**2; PX,PZ=U*w_/2*(1-.06*V_**2),V_*hh/2*(1-.07*U**2); o=field(PX,D,PZ,cot); o.location=(x,.34,z); o.rotation_euler=(0,math.radians(a),0)
    pillow(-.34,2.16,1.55,.95,-7,2); pillow(1.02,2.26,1.3,.9,9,7)
    e_=put(tape('obsession',3.5,.6),0,-.05,h/2+.02,rx=0,ry=-7,rz=-8)
    n1,n2=420,260; U,V_=np.meshgrid(np.linspace(-2.1,2.1,n1),np.linspace(0,1,n2)); N3=lambda f,s_: smooth_noise(n1,n2,f,s_); ed=.36+.05*np.sin(U*2.2+1)+.05*N3(7,1); ZZ=ed-V_*2.3; bulge=np.exp(-(U/.80)**4)*np.clip(1-V_*.55,0,1); D=.30-.47*bulge-.07*np.exp(-((V_-.035)/.05)**2)+.06*N3(5,4)+.045*np.sin(5*N3(4,6)*2.4+U*2.6+V_*3)+.02*N3(20,8); bl=mat('dv2',hexc('#b8a6a0'),.85,Sheen_Weight=.5); bump(bl,120,.002,4); q=field(U,D,ZZ,bl); q.modifiers.new('s','SOLIDIFY').thickness=.03 # the blanket is pulled up over him
    L_=Vector((-1.35,-9.5,4.4)); T_=Vector((.10,.3,.60)); g_=.30; l=bpy.data.lights.new('w2','SPOT'); l.energy=7600; l.color=(1,.30,.15); l.spot_size=math.radians(46); l.spot_blend=.2; l.shadow_soft_size=.012; lo=bpy.data.objects.new('w2',l); C.objects.link(lo); lo.location=L_; lo.rotation_euler=(T_-L_).to_track_quat('-Z','Y').to_euler()
    t,A,im,tr,ou=sheet_('s3/t/gobo2.png',1.02,1.445,tuple(L_+(T_-L_)*g_)); df=A('ShaderNodeBsdfDiffuse'); df.inputs[0].default_value=(0,0,0,1); mx=A('ShaderNodeMixShader'); t.links.new(im.outputs[1],mx.inputs[0]); t.links.new(tr.outputs[0],mx.inputs[1]); t.links.new(df.outputs[0],mx.inputs[2]); t.links.new(mx.outputs[0],ou.inputs[0]); go=bpy.data.objects['s3/t/gobo2.png']; go.visible_shadow=True; go.visible_camera=False; go.visible_glossy=False
    soft((3.2,-4.0,3.6),(0,0,1.2),2.2,34,(.40,.50,1)); onlyfor(soft((-2.1,-4.5,2.7),(0,0,1.0),1.3,84,(1,.90,.84)),e_); onlyfor(soft((2.7,-3.0,1.5),(.2,0,1),1.3,30,(1,.30,.2)),e_); cam((.0,-6.2,1.0),(0,0,1.0),50,14,(0,-.2,1),3)
def ob3(): # Obsession: she comes through the window of the car
    skyb([(-.3,'#020203'),(0,'#0a0d14'),(.1,'#06080e'),(1,'#020204')],.6,1.0); rn=random.Random(8); nr=np.random.default_rng(2)
    for _ in range(46): # the street behind, out of focus
        y=rn.uniform(9,16); c=rn.choice(('#ff2a14','#ff2a14','#ffb35a','#ffd9a0','#6f8cff','#ff5a2a')); r_=rn.uniform(.10,.34); x=rn.uniform(-.19,.19)*(y+6.2); z=1+rn.uniform(-.20,.26)*(y+6.2); bm=bmesh.new(); V=[bm.verts.new((x+r_*math.cos(a*math.pi/12),y,z+r_*math.sin(a*math.pi/12))) for a in range(24)]; bm.faces.new(V); t=bpy.data.materials.new('bk'); t.use_nodes=True; n_=t.node_tree; n_.nodes.clear(); A=n_.nodes.new; em=A('ShaderNodeEmission'); em.inputs[0].default_value=hexc(c); em.inputs[1].default_value=rn.uniform(.25,1.1); ad=A('ShaderNodeAddShader'); tr=A('ShaderNodeBsdfTransparent'); ou=A('ShaderNodeOutputMaterial'); n_.links.new(em.outputs[0],ad.inputs[0]); n_.links.new(tr.outputs[0],ad.inputs[1]); n_.links.new(ad.outputs[0],ou.inputs[0]); obj('bk',bm,[t],False)
    gl=mat('gls3',(.86,.97,.94,1),.02,IOR=1.5,Transmission_Weight=.94); edg_=mat('eg3',(.55,.85,.78,1),.10,IOR=1.5,Transmission_Weight=.45)
    def shard(P,th=.028): # one piece of window
        bm=bmesh.new(); V=[bm.verts.new((a,0,b)) for a,b in P]; f=bm.faces.new(V); q=bmesh.ops.extrude_face_region(bm,geom=[f]); bmesh.ops.translate(bm,vec=(0,th,0),verts=[z for z in q['geom'] if isinstance(z,bmesh.types.BMVert)]); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); o=obj('sd',bm,[gl,edg_],False)
        for p_ in o.data.polygons: p_.material_index=1 if abs(p_.normal.y)<.5 else 0
        return o
    rad=[0,.34,.60,.86,1.10,1.36,1.70,2.15,2.8]; na=26; G_=[]
    for i,r_ in enumerate(rad): G_.append([((r_*(1+rn.uniform(-.10,.10)) if i else 0)*math.cos(2*math.pi*(k+rn.uniform(-.28,.28)*(i>0))/na),(r_*(1+rn.uniform(-.10,.10)) if i else 0)*1.15*math.sin(2*math.pi*(k+rn.uniform(-.28,.28)*(i>0))/na)) for k in range(na)])
    for i in range(1,len(rad)-1):
        for k in range(na):
            P=[G_[i][k],G_[i][(k+1)%na],G_[i+1][(k+1)%na],G_[i+1][k]]; cx_,cz_=sum(p[0] for p in P)/4,sum(p[1] for p in P)/4; r_=math.hypot(cx_,cz_); Q=[((a-cx_)*.985,(b-cz_)*.985) for a,b in P]; parts=[Q] if rn.random()<.5 else [[Q[0],Q[1],Q[2]],[Q[0],Q[2],Q[3]]]
            for q in parts:
                f=max(0,1-(r_-.35)/1.15); yy=.50-(.0 if r_>1.45 else rn.uniform(.1,1.0)*f*2.4); xx,zz=.02+cx_*(1+.10*f),1.0+cz_*(1+.10*f)
                if yy<-.3 and abs(xx)<.80 and abs(zz-1.0)<1.02: yy=rn.uniform(.1,.4); xx*=1.25; zz=1+(zz-1)*1.25
                o=shard(q); o.location=(xx,yy,zz); b=(1.2*f+.05); o.rotation_euler=(rn.uniform(-b,b),rn.uniform(-b,b)*.5,rn.uniform(-b,b))
    for _ in range(190): # splinters fly to us
        y=rn.uniform(-3.4,.3); ds=y+6.2; x=ds*rn.uniform(-.185,.185); z=1+ds*rn.uniform(-.28,.28); r_=rn.uniform(.012,.055)*(1 if y>-2 else .6)
        if abs(x)<.145*ds and -.215*ds<z-1.0<.17*ds: continue
        n=rn.choice((3,3,4)); a0=rn.uniform(0,6); o=shard([(r_*rn.uniform(.6,1.3)*math.cos(a0+2*math.pi*k/n),r_*rn.uniform(.6,1.3)*math.sin(a0+2*math.pi*k/n)) for k in range(n)],.012); o.location=(x,y,z); o.rotation_euler=(rn.uniform(-3,3),rn.uniform(-3,3),rn.uniform(-3,3))
    blk=mat('dor3',(.012,.012,.014,1),.32,Coat_Weight=.4); wire([(-1.75,.62,-1.2),(-1.60,.62,1.4),(-1.30,.62,2.55),(-.2,.62,2.82),(1.4,.62,2.72),(2.4,.62,2.2)],.13,blk)
    dots([(rn.uniform(-2,2),.48,rn.uniform(-1.2,3.2),rn.uniform(.006,.020)) for _ in range(420)],mat('rn3',(.9,.95,1,1),.03,IOR=1.33,Transmission_Weight=.9),2)
    e_=put(tape('obsession',3.5,.6),0,-.55,h/2+.08,rx=-9,ry=17,rz=-13)
    spot((-2.8,3.4,2.6),(0,0,1.1),1500,'#ff2a14',50,.8,.15); spot((2.9,3.2,1.4),(.1,0,1.1),1500,'#ff3a18',50,.8,.15); spot((.3,4.2,4.0),(0,-.5,1.4),1100,(.75,.86,1),44,.7,.1); soft((-2.1,-4.5,2.9),(0,0,1.0),1.1,92,(.94,.97,1)); soft((2.7,-3.0,.9),(.2,0,1),1.1,36,(1,.24,.14)); cam((.10,-6.2,.95),(0,0,1.0),50,14,(0,-.5,1),-5)
E_LIST=dict(e1=('wild-horse-nine',4,4,(33,(1,.95,.88)),1),e2=('project-hail-mary-b',4.5,-4,(62,(1,.90,.86)),-1),e3=('debut',4,2,(44,(1,.93,.84)),-1),e4=('possible-love',4,-1.5,(44,(.97,.98,1)),1),e5=('i-play-rocky',3.5,5,(40,(1,.97,.94)),-1),e6=('elsinore',4,-4,(46,(1,.94,.86)),-1),e7=('obsession',3.5,4,(50,(1,.90,.86)),-1),e8=('rose',3.5,-4,(42,(1,1,1)),1),ob1=('obsession',3.5,-4,(50,(1,.90,.86)),-1),ob2=('obsession',3.5,5,(50,(1,.90,.86)),-1),ob3=('obsession',3.5,-7,(50,(1,.90,.86)),-1),ob4=('project-hail-mary-b',4.5,-4,(42,(1,.90,.86)),-1))
_w9=e1; ob5=_e(_w9,'wild-horse-nine-b',4,4,(33,(1,.95,.88)),sink=0,side=1)
for _n_,(_s,_v,_r,_k,_d) in E_LIST.items(): globals()[_n_]=_e(globals()[_n_],_s,_v,_r,_k,sink=None if _n_ in('e2','e9','ob2','ob3','ob4') else 0,side=_d)
_e9=e9; e9=lambda: (globals().__setitem__('e9',_e9),e9_())
