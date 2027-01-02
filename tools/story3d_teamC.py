# team C: scenes j1, j2 ...; helpers of story3d_new.py are all there
def uvbox(s,img,faces,loc,rot,m=None): # a wooden cube, every side its own picture from a 4x3 sheet
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=s); uv=bm.loops.layers.uv.new('u')
    for k,f in enumerate(bm.faces):
        n=f.normal; i=faces[k%len(faces)]; c0,r0=i%4,i//4; ax=Vector((0,0,1)) if abs(n.z)<.5 else Vector((0,1,0)); rt=ax.cross(n)
        for l in f.loops: p=l.vert.co; l[uv].uv=((c0+.5+p.dot(rt)/s*.985)/4,1-(r0+.5-p.dot(ax)/s*.985)/3)
    o=obj('blk',bm,[m],False); o.location=loc; o.rotation_euler=[math.radians(a) for a in rot]; b=o.modifiers.new('b','BEVEL'); b.width=s*.045; b.segments=4; o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); w_=o.modifiers.new('w','WEIGHTED_NORMAL'); return o
def texmat(n,img,rough=.5,**k): # a picture on its own uv
    m=mat(n,rough=rough,**k); t=m.node_tree; im=t.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(OS_.path.abspath(img)); im.interpolation='Cubic'; t.links.new(im.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color']); return m
def crayon(x,y,z,a,c,k=1,tilt=0):
    q=hexc(c); wx=mat('wax'+c,q,.42,Subsurface_Weight=.25,Subsurface_Scale=.02,Coat_Weight=.15); bump(wx,60,.0016,5); pp=mat('wrap'+c,tuple(.35+.65*v for v in q[:3])+(1,),.78); bump(pp,90,.0012,4); dk=mat('wband',(.02,.02,.025,1),.7); g=bpy.data.objects.new('cra',None); C.objects.link(g)
    for P,m in(([(0,-.30),(.034,-.30),(.036,-.292),(.036,.236),(.031,.242),(.012,.325),(.007,.333),(0,.334)],wx),([(.0365,-.255),(.0385,-.253),(.0385,.190),(.0365,.192)],pp),([(.0388,-.232),(.0389,-.231),(.0389,-.212),(.0388,-.211)],dk),([(.0388,.150),(.0389,.151),(.0389,.170),(.0388,.171)],dk),([(.0388,-.200),(.0389,-.199),(.0389,-.192),(.0388,-.191)],dk),([(.0388,.130),(.0389,.131),(.0389,.138),(.0388,.139)],dk)): lathe(P,m,(0,0,0),48).parent=g
    g.location=(x,y,z+.0385*k); g.scale=(k,k,k); g.rotation_euler=(math.radians(90-tilt),0,a); return g
def j1(): # Toy Story 5: the bedroom floor as a toy sees it, in the last light of the day; the screen glows from the side
    world(.05,(.80,.58,.98)); rn=random.Random(8); nr=np.random.default_rng(8)
    wd=wood('#a06a5c','#6a3f3c',1.0,.34); bump(wd,40,.003,7)
    for i in range(-20,21): box_(.345,13,.05,(i*.35,1.4,-.026+rn.uniform(-.0015,.0015)),wd,.005)
    wl=mat('wal1',hexc('#8d6fa8'),.9); bump(wl,40,.002,5); wh=mat('wood1',hexc('#e9dccb'),.5); bump(wh,30,.002,5); Y=6.6
    for a in((-8,-1.55,0,9),(1.95,8,0,9),(-1.55,1.95,0,1.75),(-1.55,1.95,5.2,9)): box_(a[1]-a[0],.12,a[3]-a[2],((a[0]+a[1])/2,Y,(a[2]+a[3])/2),wl,0)
    box_(16,.05,.34,(0,Y-.07,.17),wh,.01); box_(3.9,.34,.10,(.2,Y-.14,1.75),wh,.02)
    for x,w_ in((-1.5,.16),(1.9,.16),(.2,.09)): box_(w_,.16,3.5,(x,Y-.04,3.47),wh,.015)
    for z in(3.42,5.2): box_(3.5,.14,.09,(.2,Y-.04,z),wh,.015)
    lightsheet('s3/t/teamC-eve.png',7.6,5.2,(.2,9,3.7),1.0)
    cu=mat('cur1',hexc('#9dae3c'),.85,Subsurface_Weight=.15); bump(cu,120,.0015,3)
    for x0,x1,s_ in((-2.35,-.95,1),(1.30,2.75,-1)): # the green curtains
        u=np.linspace(0,1,160); t=np.linspace(0,1,60); U,T_=np.meshgrid(u,t); inn=.34*np.exp(-((T_-.62)/.16)**2)*(U if s_>0 else 1-U); X=x0+(x1-x0)*U-s_*inn*1.0; field(X,Y-.42+.085*np.sin(U*44+1.5*np.sin(T_*3))*(.5+.5*T_)+.03*np.sin(U*17+T_*4),5.45-4.9*T_,cu)
    # shelf of books
    bk=[mat('bk%d'%k,hexc(c),.6) for k,c in enumerate(('#c8433a','#2f6fb2','#e6b23a','#3f8f6a','#8b5bb0','#e88fb0','#f0e4cf'))]
    for z in(2.15,3.35,4.55):
        box_(2.2,.55,.07,(3.55,Y-.35,z),wh,.01); x=2.55
        while x<4.5: w_=rn.uniform(.08,.19); h_=rn.uniform(.55,.95); box_(w_,.42,h_,(x+w_/2,Y-.35,z+.035+h_/2),rn.choice(bk),.008); x+=w_+.008
    # a thick rug
    N=52000; r_=2.15*np.sqrt(nr.random(N)); a=nr.uniform(0,6.2832,N); gx,gy=.05+r_*np.cos(a),-.35+r_*np.sin(a)*.93; L_=nr.uniform(.045,.085,N); dx,dy=nr.normal(0,.022,N),nr.normal(0,.022,N); w_=.0062; c_,s_=np.cos(a*7),np.sin(a*7); Q=np.stack([np.stack([gx-w_*c_,gy-w_*s_,0*L_],1),np.stack([gx+w_*c_,gy+w_*s_,0*L_],1),np.stack([gx+dx+w_*.8*c_,gy+dy+w_*.8*s_,L_],1),np.stack([gx+dx-w_*.8*c_,gy+dy-w_*.8*s_,L_],1)],1)
    rg=[mat('rug%d'%k,hexc(c),.95,Sheen_Weight=.5) for k,c in enumerate(('#3aa39a','#f0c64a','#3b7fb5'))]; rk=np.where(r_>1.78,2,np.where((r_>1.20)&(r_<1.48),1,0))
    for k in range(3): quads(Q[rk==k],rg[k])
    lathe([(0,0),(2.16,0),(2.16,.018),(0,.02)],mat('rugb',hexc('#2b6d70'),.95),(.05,-.35,.0),96).scale=(1,.93,1)
    bm_=texmat('blocks1','s3/t/teamC-blocks.png',.42,Coat_Weight=.2); bump(bm_,26,.002,6); s=.50; z=s/2+.05
    for k,(x,y,a,f) in enumerate(((.86,1.16,12,(0,3,5)),(.82,1.20,-16,(8,1,2)),(.90,1.13,22,(7,4,6)),(.83,1.18,-7,(10,2,0)),(.92,1.12,27,(5,9,1)))): uvbox(s,None,[f[0],f[1],f[2],(f[0]+5)%12,(f[1]+4)%12,(f[2]+3)%12],(x,y,z),(0,0 if k<4 else 2,a),bm_); z+=s+.002
    uvbox(s,None,[1,6,9,1,6,9],(-.98,.95,s/2+.05),(0,0,31),bm_); uvbox(s,None,[3,0,8,3,0,8],(-.86,1.0,s*1.5+.052),(0,0,-9),bm_); uvbox(s,None,[11,5,4,11,5,4],(1.02,-.30,.30),(0,0,-24),bm_)
    bm=bmesh.new(); bm.loops.layers.uv.new('u'); bmesh.ops.create_uvsphere(bm,u_segments=128,v_segments=64,radius=.43,calc_uvs=True); m=texmat('ball1','s3/t/teamC-ball.png',.28,Coat_Weight=.5,Coat_Roughness=.12); bump(m,18,.002,4); o=obj('ball',bm,[m]); o.location=(-.56,2.15,2.66); o.rotation_euler=(math.radians(38),math.radians(-24),math.radians(20)) # it is in the air
    # the tablet leans there and gives its cold light
    g=bpy.data.objects.new('tab',None); C.objects.link(g); g.location=(-1.14,.04,.46); g.rotation_euler=(math.radians(-14),0,math.radians(38)); box_(1.02,.07,.76,(0,0,0),mat('rubb',hexc('#3fae5a'),.55,Subsurface_Weight=.1),.032,g,6); box_(.90,.01,.645,(0,-.036,0),mat('glsb',(.01,.01,.012,1),.08),.01,g); box_(.86,.004,.605,(0,-.0425,0),pic('s3/t/teamC-screen0.png',.86,.605,1.5),0,g)
    for x,y,a,c,t_ in((-.27,-3.66,1.22,'#d8382c',0),(.10,-3.50,1.85,'#2f74c8',0),(.36,-3.72,.62,'#f2b92a',0)): crayon(x,y,.0,a,c,.62)
    e_=put(tape('toy-story-5',4,.6),0,0,h/2+.026,rx=0,ry=0,rz=15) # it stands flat on the rug; the camera leans instead
    spot((.6,6.2,4.6),(.0,-.4,.9),1500,(1,.62,.50),46,.8,.35); spot((2.6,3.6,3.4),(.4,0,1.2),520,(1,.66,.46),42,.8,.25); notfor(soft((-2.2,-.9,1.2),(.0,.2,1.0),.8,60,(.36,.80,1)),e_); soft((-2.5,-1.6,1.3),(-.2,0,1.0),.7,40,(.40,.82,1)); notfor(soft((.2,-4.6,3.4),(.1,-2.8,0),1.2,20,(1,.80,.72)),e_); notfor(soft((0,2.2,5.6),(0,6.4,3.0),2,90,(1,.66,.74)),e_)
    notfor(sun((-.22,-.86,-.40),3.4,1.4,(1,.52,.30)),e_); soft((1.6,-4.7,2.7),(0,0,1.0),1.5,98,(1,.93,.88)); view(.62,1.0,11,-2)
def j2(): # Tangles: the house is dark, the door stands open, and the thread has run out of somebody's head all over the floor
    world(.006,(1,1,1)); rn=random.Random(3); wd=wood('#6c6b6d','#2f2e31',1.2,.30); bump(wd,42,.003,7)
    for i in range(-9,10): box_(.225,11,.05,(i*.23,.9,-.026+rn.uniform(-.002,.002)),wd,.005)
    wl=mat('wal2',hexc('#4b4a4f'),.92); bump(wl,50,.003,6); tr_=mat('trim2',hexc('#c9c8c8'),.5); bump(tr_,30,.002,5); Y=4.7; dx0,dx1,dz=-.98,.86,2.86
    for x,s_ in((-1.72,1),(1.72,-1)): box_(.1,12,5,(x-s_*.05,.9,2.5),wl,0); box_(.03,12,.24,(x+s_*.015,.9,.12),tr_,.008); box_(.045,12,.05,(x+s_*.022,.9,1.05),tr_,.01)
    for a in((-1.8,dx0,0,5),(dx1,1.8,0,5),(dx0,dx1,dz,5)): box_(a[1]-a[0],.14,a[3]-a[2],((a[0]+a[1])/2,Y,(a[2]+a[3])/2),wl,0)
    for x in(dx0-.06,dx1+.06): box_(.14,.22,dz+.1,(x,Y-.04,dz/2),tr_,.012)
    box_(dx1-dx0+.34,.22,.16,((dx0+dx1)/2,Y-.04,dz+.07),tr_,.012)
    # outside everything is only light; a fence in it
    o=box_(9,.02,6,(0,Y+7,2.4),shine((.93,.93,.95,1),1.25),0); gf=flat('#8f8f95',1.0)
    for i in range(-12,13): box_(.19,.03,1.5,(i*.22,Y+4.6,.55),gf,.02)
    box_(6,.03,.09,(0,Y+4.65,.9),gf,0); box_(5,5,.02,(0,Y+2.6,-.05),flat('#d6d6d8',1.0),0)
    d=box_(1.34,.06,dz-.04,(0,0,dz/2),mat('dor2',hexc('#8b8a8e'),.5),.01); g=bpy.data.objects.new('dor',None); C.objects.link(g); g.location=(dx1-.02,Y-.10,0); g.rotation_euler=(0,0,math.radians(96)); d.parent=g; d.location=(-.67,0,dz/2)
    for z_,hh in((.62,.80),(1.62,.95)): q=box_(.94,.02,hh,(-.67,-.035,z_),mat('dor2b',hexc('#6e6d71'),.5),.015,g); q=box_(.94,.02,hh,(-.67,.035,z_),bpy.data.materials['dor2b'],.015,g)
    dots([(-1.24,-.07,1.02,.035)],mat('kn2',(.6,.6,.62,1),.2,1),3).parent=g
    ink=mat('ink2',(.012,.011,.014,1),.55); bump(ink,200,.001,3)
    def knot(x,y,z,R_,n,r,seed): # the knot: one single thread
        q=random.Random(seed); a,b,c=q.uniform(0,6),q.uniform(0,6),q.uniform(0,6); P=[]
        for k in range(n): t=k*.34; th=t*1.0+1.7*math.sin(t*.113+a); ph=t*.37+1.4*math.sin(t*.071+b); rr=R_*(.74+.26*math.sin(t*.53+c)); P.append((x+rr*math.cos(th)*math.cos(ph),y+rr*math.cos(th)*math.sin(ph),z+rr*math.sin(th)*.92))
        wire(P,r,ink); return P
    P=knot(.50,-2.72,.20,.20,560,.0062,2)
    def run(pts,r=.0062,amp=.05,seed=1): # the thread over the floor
        q=random.Random(seed); wire([(x+q.gauss(0,amp),y+q.gauss(0,amp),max(.008,z+q.uniform(0,.006))) for x,y,z in pts],r,ink)
    run([(.40,-2.72,.04),(.16,-2.86,.01),(-.10,-2.72,.01),(-.30,-2.98,.01),(-.52,-2.74,.01),(-.46,-2.42,.01),(-.70,-2.0,.01),(-.96,-1.2,.01),(-.80,-.5,.01),(-1.05,.4,.01),(-.7,1.3,.01),(-.95,2.2,.01),(-.4,3.2,.01),(-.2,4.3,.01),(-.1,5.6,.01)],.0062,.05,4)
    for s_ in range(7): # more of it, everywhere
        q=random.Random(s_+20); x=q.uniform(-1.3,1.3); y=q.uniform(-2.4,3.6); Q=[]; a=q.uniform(0,6.28)
        for k in range(34): a+=q.gauss(0,.95); x=max(-1.6,min(1.6,x+.16*math.cos(a))); y=max(-3.0,min(4.4,y+.16*math.sin(a))); Q.append((x,y,.009+.002*s_))
        wire(Q,.0050,ink)
    def cloudy(n,cx,cy,cz,ax,ay,az,r,seed): # what goes on in her head, drawn into the air of the doorway
        q=random.Random(seed); a,b,c=[q.uniform(0,6.28) for _ in range(3)]; P=[]
        for k in range(n): t=k*.21; rr=.62+.38*math.sin(t*.317+a); th=t+2.1*math.sin(t*.083+b); P.append((cx+ax*rr*math.cos(th)+.10*math.sin(t*2.3+c),cy+ay*math.sin(t*.19+a),cz+az*rr*math.sin(th*1.03+.4*math.sin(t*.13))+.06*math.cos(t*2.9+b)))
        wire(P,r,ink); return P
    K1=cloudy(520,-.02,2.3,2.42,.78,.45,.50,.0085,5); K2=cloudy(230,.10,1.9,2.36,1.12,.5,.66,.0060,9)
    for P0,x1,y1 in((K1[-1],-1.15,1.2),(K1[0],1.18,1.5),(K2[-1],-.95,-.4),(K2[0],1.05,-.3)): q=random.Random(int(x1*100)); wire([(P0[0]+(x1-P0[0])*u+q.gauss(0,.05),P0[1]+(y1-P0[1])*u,P0[2]*(1-u)**.8+.01+q.gauss(0,.03)*(1-u)) for u in [k/9 for k in range(10)]]+[(x1+(.10*k if x1<0 else -.10*k)+.05*math.sin(k*1.3+x1*9),y1-.17*k-.02*k*math.sin(k+x1),.0075) for k in range(1,9)],.0062,ink) # down to the floor, and on over it
    tr2=mat('tree2',hexc('#9a9aa0'),.9); deadtree(-.9,Y+5.4,4.2,flat('#9b9ba2',1.0),random.Random(4))
    # the torch on the floor, the only colour
    bl=mat('tor',(.03,.028,.034,1),.34,.6); rg=mat('tor2',(.20,.19,.22,1),.25,1); tx,ty,ta=-.36,-3.10,math.radians(34); g=bpy.data.objects.new('tch',None); C.objects.link(g); g.location=(tx,ty,.062); g.rotation_euler=(math.radians(-90),0,-ta); g.scale=(.95,)*3
    for P_,m in(([(0,-.34),(.040,-.34),(.046,-.33),(.046,-.30),(.041,-.295),(.041,.02),(.046,.04),(.062,.10),(.064,.17),(.058,.175),(.052,.165),(0,.15)],bl),([(.0465,-.325),(.0475,-.322),(.0475,-.308),(.0465,-.305)],rg),([(.0635,.145),(.0665,.148),(.0665,.170),(.0605,.177)],rg)): lathe(P_,m,(0,0,0),64).parent=g
    for k in range(9): lathe([(.0412,-.005),(.0436,-.003),(.0436,.003),(.0412,.005)],bl,(0,0,-.26+k*.024),48).parent=g
    lathe([(0,0),(.052,0),(.052,.002),(0,.002)],shine((.86,.52,1,1),14),(0,0,.168),48).parent=g; box_(.018,.012,.05,(0,-.043,-.04),rg,.004,g)
    V_='#a24be8'; d_=Vector((math.sin(ta),math.cos(ta),0)); a=Vector((tx,ty,.075))+d_*.18; TL=[spot(a,a+d_*3+Vector((0,0,.55)),2600,V_,52,.5,.02)]
    e_=put(tape('tangles',3.5,.6),0,0,h/2+.004,rx=0,ry=0,rz=-24) # flat on the boards; the camera leans instead
    notfor(TL[0],e_); haze(3.3,8.5,4.6,(0,1.2,2.2),.022,(1,1,1),.45,.4); lightsheet('s3/t/glowm.png',6.5,6.5,(-.05,Y+.3,1.9),.16); bpy.data.objects['s3/t/glowm.png'].visible_glossy=False
    s_=sun((-.13,-.95,-.36),11,1.2,(1,1,1)); l=area((-.08,Y+.5,1.3),(0,-2,.1),1.3,150,(1,1,1),2.2); l.visible_camera=False; l.visible_glossy=True
    spot((-2.0,2.6,3.4),(-.1,0,1.3),240,(1,1,1),40,.8,.2); notfor(soft((1.2,-3.4,2.8),(.3,-2.4,0),.8,14,(1,1,1)),e_)
    HL=notfor(soft((.3,-1.9,4.3),(0,2.6,.9),2.6,300,(1,1,1)),e_); HL.visible_camera=False; soft((1.9,-4.6,2.9),(0,0,1.0),1.3,185,(1,1,1)); view(1.42,.90,12,1)
def j3(): # Iron Boy: the boy who cannot stand straight, in the wheat under a sky of water colour
    skyb([(-.3,'#8a7a4a'),(0,'#dfe9ee'),(.1,'#a9cfe8'),(.4,'#4a94d4'),(1,'#1f6cb8')],.75,1.0); rn=random.Random(5); nr=np.random.default_rng(5)
    cloudsheet('s3/t/teamC-sky.png',34,29.4,(-1.5,42,13.6)); gz=lambda x,y: .05*np.sin(x*.9+.4)+.05*np.sin(y*.5+x*.3)-.05
    x=np.linspace(-16,16,220); y=np.linspace(-5,41,300); X,Y=np.meshgrid(x,y); field(X,Y,gz(X,Y),bump(mat('soil3',hexc('#8a6a30'),.95),14,.03,8))
    
    def tones(n,base,mid,hi,var,thin,rough=.62): # one plant's colour: greener and darker below, its own tone for each stalk, dirt between, light that shines through
        m=mat(n,rough=rough,Specular_IOR_Level=.32); t=m.node_tree; A=t.nodes.new; L=t.links; q=t.nodes['Principled BSDF']; co=A('ShaderNodeTexCoord'); se=A('ShaderNodeSeparateXYZ'); L.new(co.outputs['Object'],se.inputs[0]); mr=A('ShaderNodeMapRange'); mr.inputs[1].default_value=.05; mr.inputs[2].default_value=.66; L.new(se.outputs['Z'],mr.inputs[0]); rp=A('ShaderNodeValToRGB'); E_=rp.color_ramp.elements; E_[0].position=0; E_[0].color=hexc(base); E_[1].position=1; E_[1].color=hexc(hi); k=E_.new(.52); k.color=hexc(mid); L.new(mr.outputs[0],rp.inputs[0])
        oi=A('ShaderNodeObjectInfo'); rv=A('ShaderNodeValToRGB'); rv.color_ramp.interpolation='LINEAR'; R_=rv.color_ramp.elements; R_[0].position=0; R_[0].color=hexc(var[0]); R_[1].position=1; R_[1].color=hexc(var[-1])
        for u,c in enumerate(var[1:-1]): e=R_.new((u+1)/(len(var)-1)); e.color=hexc(c)
        L.new(oi.outputs['Random'],rv.inputs[0]); mx=A('ShaderNodeMix'); mx.data_type='RGBA'; mx.blend_type='MULTIPLY'; mx.inputs[0].default_value=1; L.new(rp.outputs[0],mx.inputs[6]); L.new(rv.outputs[0],mx.inputs[7]); nz=A('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=70; nz.inputs['Detail'].default_value=3; L.new(co.outputs['Object'],nz.inputs['Vector']); m2=A('ShaderNodeMix'); m2.data_type='RGBA'; m2.blend_type='MULTIPLY'; m2.inputs[0].default_value=.22; L.new(mx.outputs[2],m2.inputs[6]); L.new(nz.outputs[0],m2.inputs[7]); L.new(m2.outputs[2],q.inputs['Base Color']); tl=A('ShaderNodeBsdfTranslucent'); L.new(m2.outputs[2],tl.inputs[0]); ms=A('ShaderNodeMixShader'); ms.inputs[0].default_value=thin; ou=[z for z in t.nodes if z.type=='OUTPUT_MATERIAL'][0]; L.new(q.outputs[0],ms.inputs[1]); L.new(tl.outputs[0],ms.inputs[2]); L.new(ms.outputs[0],ou.inputs[0]); return m
    VR=('#e6bd80','#fae2b0','#fff6da','#f2d199','#ffffff','#ecd8b0'); st=tones('straw','#8a8238','#edbd55','#ffdb7e',VR,.25); s2=tones('straw2','#cf9a3e','#f6c65c','#ffe28f',VR,.30,.5); s3=tones('straw3','#8c843a','#d6a748','#efc66c',VR,.45,.7); s4=tones('straw4','#edc066','#ffe09a','#fff6d2',VR,.60,.4); me=[]
    def patch(n,c0,c1,c2): # the far field: broad stripes and patches, paler with the distance
        m=mat(n,rough=.8,Specular_IOR_Level=.1); t=m.node_tree; A=t.nodes.new; L=t.links; q=t.nodes['Principled BSDF']; co=A('ShaderNodeTexCoord'); mp=A('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.42,.16,0); nz=A('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=1; nz.inputs['Detail'].default_value=7; nz.inputs['Roughness'].default_value=.6; rp=A('ShaderNodeValToRGB'); E_=rp.color_ramp.elements; E_[0].position=.33; E_[0].color=hexc(c0); E_[1].position=.68; E_[1].color=hexc(c2); k=E_.new(.5); k.color=hexc(c1); L.new(co.outputs['Object'],mp.inputs[0]); L.new(mp.outputs[0],nz.inputs['Vector']); L.new(nz.outputs[0],rp.inputs[0]); se=A('ShaderNodeSeparateXYZ'); L.new(co.outputs['Object'],se.inputs[0]); mr=A('ShaderNodeMapRange'); mr.inputs[1].default_value=8; mr.inputs[2].default_value=42; mr.inputs[3].default_value=.05; mr.inputs[4].default_value=.62; L.new(se.outputs['Y'],mr.inputs[0]); mx=A('ShaderNodeMix'); mx.data_type='RGBA'; L.new(mr.outputs[0],mx.inputs[0]); L.new(rp.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=hexc('#f3e3b8'); L.new(mx.outputs[2],q.inputs['Base Color']); return m
    F1,F2,F3=patch('fld1','#cb963e','#efbf5c','#ffdd8a'),patch('fld2','#dca64a','#f9d27a','#ffeaa8'),patch('fld3','#a98038','#d3a24a','#ecc46c')
    def ear(k): # one stalk of wheat: stem, a leaf, grains in rows, and the beard
        q=random.Random(k); H_=q.uniform(.52,.68); bx,by=q.gauss(.05,.05),q.gauss(0,.05); V,F,M_=[],[],[]; c=lambda u: (bx*u*u,by*u*u,H_*u)
        def add(vs,fs,mi): b=len(V); V.extend(vs); F.extend([tuple(b+i for i in f) for f in fs]); M_.extend([mi]*len(fs))
        vs=[]; n=6
        for j in range(n+1): p=c(j/n); [vs.append((p[0]+.0034*math.cos(a),p[1]+.0034*math.sin(a),p[2])) for a in(0,2.1,4.2)]
        add(vs,[(j*3+i,j*3+(i+1)%3,(j+1)*3+(i+1)%3,(j+1)*3+i) for j in range(n) for i in range(3)],0)
        for l in range(2): a=q.uniform(0,6.28); u0=q.uniform(.25,.65); p=c(u0); L_=q.uniform(.14,.24); ca,sa=math.cos(a),math.sin(a); add([(p[0],p[1],p[2]),(p[0]+ca*L_*.4-sa*.007,p[1]+sa*L_*.4+ca*.007,p[2]+.07),(p[0]+ca*L_,p[1]+sa*L_,p[2]+.01),(p[0]+ca*L_*.4+sa*.007,p[1]+sa*L_*.4-ca*.007,p[2]+.07)],[(0,1,2,3)],2)
        T_=Vector(c(1)); D=(Vector(c(1))-Vector(c(.8))).normalized(); D=(D+Vector((q.gauss(.25,.2),q.gauss(0,.15),0))).normalized(); A_=D.orthogonal().normalized(); B_=D.cross(A_); EL=q.uniform(.125,.165); nr_=10
        for j in range(nr_):
            for i in range(4):
                a=i*math.pi/2+(j%2)*.78; o_=(A_*math.cos(a)+B_*math.sin(a)); w=.0118*math.sin(math.pi*(j+1.2)/(nr_+1.6))**.5; p=T_+D*EL*j/nr_+o_*w*.62; d=(D*1.0+o_*.42).normalized(); s_=d.cross(o_).normalized(); t_=s_.cross(d); g=.0250; r=.0062
                vs=[tuple(p)]+[tuple(p+d*g*.45+s_*r*math.cos(b)+t_*r*math.sin(b)) for b in(0,1.57,3.14,4.71)]+[tuple(p+d*g)]; add(vs,[(0,1,2),(0,2,3),(0,3,4),(0,4,1),(5,2,1),(5,3,2),(5,4,3),(5,1,4)],1)
                e=p+d*g; f=e+(d*.9+D*1.0).normalized()*q.uniform(.045,.095)
                if (i+j)%2==0: add([tuple(e-s_*.0009),tuple(e+s_*.0009),tuple(f)],[(0,1,2)],3)
        m=bpy.data.meshes.new('ear'); m.from_pydata(V,[],F); [m.materials.append(z) for z in(st,s2,s3,s4)]; m.polygons.foreach_set('material_index',M_); return m
    me=[ear(k) for k in range(10)]; fr=lambda x,y: abs(x-(.02+.02*y))<.62+.02*y and -.75<y<.20
    def plant(n,y0,y1,pw,k0,k1,wx):
        for _ in range(n):
            y=y0+(y1-y0)*rn.random()**pw; x=.05+rn.uniform(-1,1)*(wx+.245*(y+6.2)); k=rn.uniform(k0,k1)
            if fr(x,y): k*=.33
            if y<-2.15: k*=(.40 if y<-3.25 else .50) if y<-2.75 else .62
            if -.14<y<.20 and abs(x)<.66: continue
            o=bpy.data.objects.new('wh',rn.choice(me)); C.objects.link(o); o.location=(x,y,float(gz(x,y))-.02); o.scale=(k,k,k); o.rotation_euler=(rn.gauss(.02,.10),rn.gauss(.10,.11),rn.uniform(-.5,.5))
    plant(2500,-3.95,-2.75,1.0,.55,.95,.05); plant(1300,-2.75,-1.2,1.0,.62,.92,.05); plant(2200,-1.2,1.2,1.0,.85,1.2,.2); plant(4000,1.2,9,1.3,1.0,1.3,.4)
    N=150000; gx=nr.uniform(-1,1,N); gy=7.5+33*nr.random(N)**1.5; gx=gx*(gy+6.2)*.30; hh=nr.uniform(.45,.85,N); g0=gz(gx,gy); w_=.0035+.00042*gy; lx=nr.normal(.05,.05,N)
    for k,m in enumerate((F1,F2,F3)): q=np.arange(N)%3==k; quads(np.stack([np.stack([gx-w_,gy,g0],1),np.stack([gx+w_,gy,g0],1),np.stack([gx+lx+w_*1.3,gy,g0+hh],1),np.stack([gx+lx-w_*1.3,gy,g0+hh],1)],1)[q],m)
    def pz(r_): # never in front of the boy on the cover
        while 1:
            y=r_.uniform(-2.1,5.5); x=.15+r_.uniform(-1,1)*(.05+.20*(y+6.2))
            if not(abs(x)<.66 and -2.3<y<.3): return x,y,(.72 if y<-2.2 else 1.25)*r_.uniform(.95,1.3)
    poppies(rn,lambda x,y: float(gz(x,y))+.06,70,pz)
    for o in [o for o in C.objects if o.name.startswith('poppy')]: # whole flowers on their stems, only in the field behind; none near the ticket
        if o.location.y<.6: bpy.data.objects.remove(o)
        else: o.location.z+=.15
    for n_,c in(('pop',('#3d0508','#b81410','#e8331c','#ff6a3a')),('pop2',('#2e0407','#8f0f0e','#c8241a','#ee5230'))):
        m=bpy.data.materials[n_]; t=m.node_tree; A=t.nodes.new; L=t.links; q=t.nodes['Principled BSDF']; co=A('ShaderNodeTexCoord'); se=A('ShaderNodeSeparateXYZ'); L.new(co.outputs['Object'],se.inputs[0]); cb=A('ShaderNodeCombineXYZ'); L.new(se.outputs['X'],cb.inputs['X']); L.new(se.outputs['Y'],cb.inputs['Y']); ln=A('ShaderNodeVectorMath'); ln.operation='LENGTH'; L.new(cb.outputs[0],ln.inputs[0]); gr=A('ShaderNodeTexGradient'); gr.gradient_type='RADIAL'; L.new(co.outputs['Object'],gr.inputs['Vector']); nz=A('ShaderNodeTexNoise'); nz.noise_dimensions='2D'; nz.inputs['Scale'].default_value=1; nz.inputs['Detail'].default_value=4; c2=A('ShaderNodeCombineXYZ'); mu=A('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=120; L.new(gr.outputs['Fac'],mu.inputs[0]); mu2=A('ShaderNodeMath'); mu2.operation='MULTIPLY'; mu2.inputs[1].default_value=14; L.new(ln.outputs['Value'],mu2.inputs[0]); L.new(mu.outputs[0],c2.inputs['X']); L.new(mu2.outputs[0],c2.inputs['Y']); L.new(c2.outputs[0],nz.inputs['Vector'])
        ad=A('ShaderNodeMath'); ad.operation='MULTIPLY_ADD'; ad.inputs[1].default_value=.045; L.new(nz.outputs[0],ad.inputs[0]); sb=A('ShaderNodeMath'); sb.operation='SUBTRACT'; sb.inputs[1].default_value=.022; L.new(ln.outputs['Value'],sb.inputs[0]); L.new(sb.outputs[0],ad.inputs[2]); mr=A('ShaderNodeMapRange'); mr.inputs[2].default_value=.100; L.new(ad.outputs[0],mr.inputs[0]); rp=A('ShaderNodeValToRGB'); E_=rp.color_ramp.elements; E_[0].position=.16; E_[0].color=hexc(c[0]); E_[1].position=1; E_[1].color=hexc(c[3]); k=E_.new(.34); k.color=hexc(c[1]); k=E_.new(.74); k.color=hexc(c[2]); L.new(mr.outputs[0],rp.inputs[0]); L.new(rp.outputs[0],q.inputs['Base Color']); bp=A('ShaderNodeBump'); bp.inputs['Distance'].default_value=.004; L.new(nz.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],q.inputs['Normal']); tl=A('ShaderNodeBsdfTranslucent'); L.new(rp.outputs[0],tl.inputs[0]); ms=A('ShaderNodeMixShader'); ms.inputs[0].default_value=.55; ou=[z for z in t.nodes if z.type=='OUTPUT_MATERIAL'][0]; L.new(q.outputs[0],ms.inputs[1]); L.new(tl.outputs[0],ms.inputs[2]); L.new(ms.outputs[0],ou.inputs[0])
    cf=mat('corn3',hexc('#2c55c8'),.6); Q=[]
    for _ in range(46): # cornflowers
        y=rn.uniform(-2.1,2.2); x=.15+rn.uniform(-1,1)*(.05+.20*(y+6.2)); z=rn.uniform(.36,.56)*(.55 if y<-2.2 else 1); wire([(x,y,0),(x+.01,y,z*.6),(x,y,z)],.0035,mat('cst',hexc('#5d7040'),.8) if 'cst' not in bpy.data.materials else bpy.data.materials['cst'])
        for a in range(11): A=a*.571+rn.random(); R1=rn.uniform(.026,.036); u,v=math.cos(A),math.sin(A); Q.append([(x,y,z),(x+u*R1-v*.008,y+v*R1+u*.008,z+.018),(x+u*R1*1.25,y+v*R1*1.25,z+.014),(x+u*R1+v*.008,y+v*R1-u*.008,z+.018)])
    quads(np.array(Q),cf)
    N=9000; ux=nr.uniform(-1.3,1.3,N); uy=nr.uniform(-4.2,-2.2,N); uh=nr.uniform(.08,.26,N); u0=gz(ux,uy); ua=nr.normal(0,.09,N); ub=nr.normal(0,.05,N)
    for k,m in enumerate((st,s3,mat('gr3',hexc('#7d7a34'),.8))): q=np.arange(N)%3==k; quads(np.stack([np.stack([ux-.006,uy,u0],1),np.stack([ux+.006,uy,u0],1),np.stack([ux+ua+.0015,uy+ub,u0+uh],1),np.stack([ux+ua-.0015,uy+ub,u0+uh],1)],1)[q],m)
    # the mast of the power line, as in the trailer
    sl=mat('mast3',hexc('#39424c'),.62,.35); px,py=3.1,15.5; t=sl.node_tree; A=t.nodes.new; L=t.links; q=t.nodes['Principled BSDF']; co=A('ShaderNodeNewGeometry'); mp=A('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(2.6,2.6,.9); nz=A('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=1.3; nz.inputs['Detail'].default_value=8; rp=A('ShaderNodeValToRGB'); E_=rp.color_ramp.elements; E_[0].position=.36; E_[0].color=hexc('#4c5a66'); E_[1].position=.66; E_[1].color=hexc('#8a4a26'); k=E_.new(.5); k.color=hexc('#6d6f6c'); L.new(co.outputs['Position'],mp.inputs[0]); L.new(mp.outputs[0],nz.inputs['Vector']); L.new(nz.outputs[0],rp.inputs[0]); L.new(rp.outputs[0],q.inputs['Base Color']); q.inputs['Emission Color'].default_value=hexc('#9cc3e0'); q.inputs['Emission Strength'].default_value=.13
    def mast(px,py,k,m):
        L=[]; W_=lambda z: (1.75*(1-z/9.6)+.28) if z<9.6 else .28
        for z0,z1 in zip([0,2.2,4.0,5.5,6.8,7.9,8.8,9.6,10.5,11.4],[2.2,4.0,5.5,6.8,7.9,8.8,9.6,10.5,11.4,12.6]):
            a,b=W_(z0),W_(z1) if z1<12.5 else .03
            for s in(-1,1):
                for t in(-1,1): L.append(((s*a,t*a,z0),(s*b,t*b,z1),.05))
                L+= [((-a,s*a,z0),(b,s*b,z1),.026),((a,s*a,z0),(-b,s*b,z1),.026),((s*a,-a,z0),(s*b,b,z1),.026),((-b,s*b,z1),(b,s*b,z1),.026)]
        for z,w in((9.6,2.5),(11.1,1.9)):
            for s in(-1,1): L+=[((0,-.2,z),(s*w,0,z+.10),.04),((0,.2,z),(s*w,0,z+.10),.04),((0,0,z+.85),(s*w,0,z+.10),.03),((s*w*.5,0,z+.05),(s*w*.5,0,z+.48),.02),((s*w*.93,0,z+.08),(s*w*.93,0,z-.45),.045)]
        for a,b,r in L: wire([tuple(Vector((px,py,-.2))+Vector(v)*k) for v in(a,b)],r*k,m)
        return [(px+s*w*.93*k,py,-.2+(z-.45)*k) for z,w in((9.6,2.5),(11.1,1.9)) for s in(-1,1)]
    A_=mast(-1.15,13.5,.405,sl); B_=mast(6.9,39,.47,flat('#8fa9bd',.9))
    for (x0,y0,z0),(x1,y1,z1) in zip(A_,B_): wire([(x0+(x1-x0)*u,y0+(y1-y0)*u,z0+(z1-z0)*u-2.2*u*(1-u)) for u in [k/12 for k in range(13)]],.0135,sl); wire([(x0+(x0-x1)*.9*u,y0+(y0-y1)*u*1.1,z0+1.6*u-1.5*u*(1-u)) for u in [k/12 for k in range(13)]],.0130,sl)
    # his father's tractor, far off, and its dust
    e_=put(tape('iron-boy',4,.6),.0,0,h/2-.02,rx=-3,ry=-2.5,rz=16)
    sun((.60,-.62,-.50),7.6,1.0,(1,.90,.70)); notfor(sun((.55,.50,-.66),3.3,2.5,(1,.96,.90)),e_); spot((-3.0,2.2,3.4),(-.2,0,1.2),420,(1,.90,.66),42,.8,.15); spot((2.8,2.4,2.6),(.3,0,1.2),260,(.66,.84,1),42,.8,.15)
    soft((-2.2,-4.6,3.0),(0,0,1.0),1.8,112,(1,.97,.92)); soft((2.8,-3.4,1.6),(.2,0,1),1.6,34,(.70,.86,1)); view(1.28,1.0,7,2)
LIFT.update(j1=270,j2=780,j3=128); TOPS.update(j3=.245)
E_LIST=dict(j1=('toy-story-5',4,-5,(46,(1,.92,.90)),1),j2=('tangles',3.5,5,(44,(1,1,1)),-1),j3=('iron-boy',4,4,(36,(1,.96,.90)),1))
for _n_,(_s,_v,_r,_k,_d) in E_LIST.items(): globals()[_n_]=_e(globals()[_n_],_s,_v,_r,_k,sink=0,side=_d)
# ---- j9: Obsession, option 3: the wish breaks the table. Everything of e9 stays; only its table and its light are other ones
def broken9(tb,YT):
    from shapely.geometry import box as sbox,Point,MultiPolygon
    from shapely.ops import unary_union
    from shapely.prepared import prep
    rn=random.Random(77); nr=np.random.default_rng(77); CX,CZ=0,.85; W9,H9=4.6,6.1
    def n1(f,sd,lo=-2.5,hi=2.5): # soft noise along one line
        g=np.random.default_rng(sd).uniform(-1,1,int((hi-lo)*f)+4); return lambda v: float(np.interp((v-lo)*f,np.arange(len(g)),g))
    # the tear: points with half its width; it starts where the twig broke
    # in the picture (480 wide): x = (px-165)/167, z = (765-py)/167-1.26
    # in the picture (480 wide): x = (px-165)/167, z = (765-py)/167-1.26. One tear, from the twig up to the right
    TEAR=[[(.42,-1.29,.010),(.435,-1.15,.036),(.48,-1.00,.066),(.58,-.84,.10),(.92,-.62,.14),(1.26,-.42,.17),(1.49,-.14,.21),(1.47,.16,.24),(1.33,.44,.22),(1.13,.70,.15),(.99,1.0,.07),(1.02,1.5,.07),(1.13,2.05,.10),(1.30,2.42,.18),(1.41,2.80,.20),(1.27,3.3,.21),(1.36,4.2,.23)]]
    parts=[]
    for k,P in enumerate(TEAR):
        P=np.array(P); s=np.r_[0,np.cumsum(np.hypot(np.diff(P[:,0]),np.diff(P[:,1])))]; u=np.arange(0,s[-1],.022); x,z,h_=[np.interp(u,s,P[:,c]) for c in range(3)]; a,b=n1(7,100+k,-1,9),n1(19,200+k,-1,9); x=x+np.array([.050*a(v)+.020*b(v) for v in u])*np.clip(u*4,0,1)*(1 if k!=1 else .5); parts+=[LineString([(x[i],z[i]),(x[i+1],z[i+1])]).buffer(max(.006,h_[i]*(.72+.5*abs(b(u[i]+.3))))) for i in range(len(u)-1)]
    base=unary_union(parts); cols=[]; x=-2.3; c1,c2,c3,c4=n1(9,1),n1(9,2),n1(34,3),n1(34,4)
    while x<2.3: # wood breaks fibre by fibre: every fibre ends somewhere else
        w_=rn.choice((.006,.008,.011,.016,.024)); xm=x+w_/2; q=base.intersection(LineString([(xm,-3),(xm,5)]))
        for g in(getattr(q,'geoms',None) or [q]):
            if g.is_empty or g.geom_type!='LineString': continue
            z0,z1=g.coords[0][1],g.coords[-1][1]; z0,z1=min(z0,z1),max(z0,z1); L_=min(1,(z1-z0)/.10); up=(.060*c1(xm)+.040*c3(xm)+rn.expovariate(1/(.018 if rn.random()<.86 else .085))*(1 if rn.random()<.66 else -.7))*L_; dn=(.060*c2(xm)+.040*c4(xm)+rn.expovariate(1/(.018 if rn.random()<.86 else .085))*(1 if rn.random()<.66 else -.7))*L_; z1+=up; z0-=dn
            if z1-z0<.004: continue
            t=min(.05,(z1-z0)*.3); s1,s2=rn.uniform(-t,t),rn.uniform(-t,t); cols.append(Polygon([(x-2e-4,z0),(x+w_+2e-4,z0+s1),(x+w_+2e-4,z1+s2),(x-2e-4,z1)]))
        x+=w_
    hair=[] # fine splits that run along the grain
    for _ in range(22):
        P=TEAR[0]; q=rn.choice(P); x=q[0]+rn.gauss(0,.17); z=q[1]+rn.gauss(0,.22); L_=rn.uniform(.3,1.1); n=14; X_=[x+.012*math.sin(i*.9+x*40)+.004*i*rn.choice((-1,1))*.3 for i in range(n)]; Z_=[z+L_*(i/(n-1)-.5) for i in range(n)]; r_=rn.uniform(.0016,.0042); hair.append(unary_union([LineString([(X_[i],Z_[i]),(X_[i+1],Z_[i+1])]).buffer(r_*math.sin(math.pi*(i+.7)/n)+.0004,2) for i in range(n-1)]))
    tear=unary_union([c.buffer(0) for c in cols if c.area>0]).buffer(0); hole=unary_union([tear]+hair).buffer(0); near=prep(hole)
    things=unary_union([sbox(-.89,.03,1.00,2.00),sbox(-.57,-.88,1.26,.04),sbox(.92,.68,1.80,2.24),sbox(-.82,1.88,1.05,2.76)]); TW=LineString([(-.28,-1.53),(.42,-1.27),(1.42,-.92)]).buffer(.11); keep=unary_union([things,TW]); ln=tear.boundary.simplify(.004); w1=n1(5,31,-4,6); w2=n1(6,32,-4,6)
    LC={}
    def lift(x,z): # the broken edges stand up, but never where something lies
        k=(round(x,4),round(z,4))
        if k not in LC:
            p=Point(x,z); d=ln.distance(p); LC[k]=0 if d>.8 else .29*math.exp(-(d/.27)**1.3)*(.62+.50*w1(z)+.18*w2(x*2)+(.20 if x>1.35 else -.10))*(lambda f: f*f*(3-2*f))(min(1,max(0,keep.distance(p)/.22)))
        return LC[k]
    def sheet(hole_,ya,yb,mats,cell,lf): # the boards: front, back edge and the broken walls
        pr=prep(hole_); V,F,M_=[],[],[]; idx={}
        def v(x,z,y):
            k=(round(x,5),round(z,5),round(y,4))
            if k not in idx: idx[k]=len(V); V.append((x-CX,y+lf(x,z)*-1,z-CZ))
            return idx[k]
        x0,z0=-W9/2,CZ-H9/2; nx,nz_=int(W9/cell),int(H9/cell); dx,dz=W9/nx,H9/nz_
        for i in range(nx):
            for j in range(nz_):
                c=sbox(x0+i*dx,z0+j*dz,x0+(i+1)*dx,z0+(j+1)*dz)
                if not pr.intersects(c): gs=[c]
                else: g=c.difference(hole_); gs=[q for q in(getattr(g,'geoms',None) or [g]) if q.geom_type=='Polygon' and q.area>1e-7]
                for g in gs:
                    tri=[g] if not g.interiors and len(g.exterior.coords)<6 else [t for t in triangulate(g) if g.covers(t.representative_point()) and g.buffer(1e-6).covers(t)]
                    if len(tri)!=1 or tri[0] is not g:
                        a=sum(t.area for t in tri)
                        if a<g.area*.985: # exact: constrained triangles
                            import shapely; cd=shapely.constrained_delaunay_triangles(g); tri=list(cd.geoms)
                    for t in tri:
                        R_=list(t.exterior.coords)[:-1]; R_=R_ if t.exterior.is_ccw else R_[::-1]; f=[v(a,b,ya) for a,b in R_]
                        if len(set(f))>2: F.append(f); M_.append(0)
        for g in(getattr(hole_,'geoms',None) or [hole_]):
            for r in [g.exterior]+list(g.interiors):
                P=list(r.coords)
                for a,b in zip(P,P[1:]):
                    if math.hypot(a[0]-b[0],a[1]-b[1])<1e-6: continue
                    F.append([v(*a,ya),v(*b,ya),v(*b,yb),v(*a,yb)]); M_.append(1)
        me=bpy.data.meshes.new('brk'); me.from_pydata(V,[],F); [me.materials.append(m) for m in mats]; me.polygons.foreach_set('material_index',M_); me.validate(); o=bpy.data.objects.new('brk',me); C.objects.link(o); o.location=(CX,YT+.05,CZ); return o
    def raw(n,lo,mi,hi): # the inside of the wood: pale fibres, darker with depth
        m=mat(n,hexc(mi),.88,Specular_IOR_Level=.22); t=m.node_tree; A=t.nodes.new; co=A('ShaderNodeTexCoord'); mp=A('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(95,60,3.2); nz=A('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=1; nz.inputs['Detail'].default_value=7; nz.inputs['Roughness'].default_value=.62; rp=A('ShaderNodeValToRGB'); E_=rp.color_ramp.elements; E_[0].position=.30; E_[0].color=hexc(lo); E_[1].position=.70; E_[1].color=hexc(hi); e3=rp.color_ramp.elements.new(.50); e3.color=hexc(mi); bp=A('ShaderNodeBump'); bp.inputs['Distance'].default_value=.014; q=t.nodes['Principled BSDF']; L=t.links; L.new(co.outputs['Object'],mp.inputs[0]); L.new(mp.outputs[0],nz.inputs['Vector']); L.new(nz.outputs[0],rp.inputs[0]); L.new(rp.outputs[0],q.inputs['Base Color']); L.new(nz.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],q.inputs['Normal']); return m
    r1=raw('raw9','#4a2512','#a8693a','#dfae74'); r2=raw('raw9b','#1a0906','#4b2415','#7c4526'); sheet(hole,-.05,.20,[tb,r1],.085,lift)
    # a second layer of boards under the first, broken otherwise
    sh=[]; 
    for g in(getattr(tear,'geoms',None) or [tear]):
        q=g.buffer(-.022)
        if not q.is_empty: sh.append(q)
    inn=unary_union(sh); c2_=[]; x=-2.3
    while x<2.3:
        w_=rn.choice((.010,.016,.026,.040)); q=inn.intersection(LineString([(x+w_/2,-3),(x+w_/2,5)]))
        for g in(getattr(q,'geoms',None) or [q]):
            if g.is_empty or g.geom_type!='LineString': continue
            a,b=sorted((g.coords[0][1],g.coords[-1][1])); a+=rn.uniform(-.03,.05); b-=rn.uniform(-.03,.05)
            if b-a>.01: c2_.append(Polygon([(x-2e-4,a),(x+w_+2e-4,a+rn.uniform(-.02,.02)),(x+w_+2e-4,b+rn.uniform(-.02,.02)),(x-2e-4,b)]).buffer(0))
        x+=w_
    sheet(unary_union(c2_).buffer(0),.27,.50,[r2,r2],.25,lambda x,z: 0); box_(9,.05,9,(0,YT+1.75,.85),mat('pit9',hexc('#0c0203'),.95),0)
    # splinters that stand up along the tear, and chips that lie around it
    fr_=unary_union([things.buffer(.05),TW.buffer(.02)]); B_=[g for g in(getattr(tear.boundary,'geoms',None) or [tear.boundary])]; Ls=[g.length for g in B_]
    def sliver(p,d,L_,a,b,m):
        d=Vector(d).normalized(); s_=d.cross(Vector((0,1,0))).normalized(); t_=s_.cross(d); bm=bmesh.new(); k_=rn.uniform(-.12,.12); ring=[]
        for u,f in((0,1),(.35,.80),(.72,.45)): c=Vector(p)+d*L_*u+t_*L_*k_*u*u; ring.append([bm.verts.new(c+s_*a*f*i+t_*b*f*j) for i,j in((-1,-1),(1,-1),(1,1),(-1,1))])
        e=bm.verts.new(Vector(p)+d*L_+t_*L_*k_)
        for r_,q in zip(ring,ring[1:]): [bm.faces.new((r_[i],r_[(i+1)%4],q[(i+1)%4],q[i])) for i in range(4)]
        [bm.faces.new((ring[2][i],ring[2][(i+1)%4],e)) for i in range(4)]; bm.faces.new(ring[0][::-1]); return obj('slv',bm,[m],False)
    dk=mat('vrn9',hexc('#57260f'),.42,Coat_Weight=.15); bump(dk,60,.004,5); n=0
    for _ in range(5200):
        if n>=430: break
        g=rn.choices(B_,Ls)[0]; q=g.interpolate(rn.uniform(0,g.length)); x,z=q.x,q.y
        if fr_.contains(q) or not(-1.1<x<2.0 and -1.95<z<3.45): continue
        s_=1 if tear.contains(Point(x,z+.02)) else -1 if tear.contains(Point(x,z-.02)) else rn.choice((-1,1)); L_=min(.34,rn.expovariate(1/.075)+.035); tl=rn.uniform(-.05,.62); sliver((x,YT-lift(x,z)+rn.uniform(.0,.05),z-s_*.02),(rn.gauss(0,.10),-tl,s_),L_,rn.uniform(.0025,.011),rn.uniform(.0018,.005),r1 if rn.random()<.74 else dk); n+=1
    n=0; fb=unary_union([things.buffer(.07),TW.buffer(.05),hole.buffer(.012)])
    for _ in range(4000):
        if n>=70: break
        g=rn.choices(B_,Ls)[0]; q=g.interpolate(rn.uniform(0,g.length)); r_=abs(rn.gauss(0,.17))+.03; a=rn.uniform(0,6.28); x,z=q.x+r_*math.cos(a),q.y+r_*math.sin(a); p=Point(x,z); L_=rn.uniform(.025,.15)
        if not(-1.0<x<1.9 and -1.8<z<3.3) or fb.distance(p)<L_*.55: continue
        d=rn.gauss(math.pi/2,.7); y=YT-lift(x,z)-.006; sliver((x-math.cos(d)*L_/2,y,z-math.sin(d)*L_/2),(math.cos(d),rn.uniform(-.06,.01),math.sin(d)),L_,rn.uniform(.003,.012),.004,r1 if rn.random()<.7 else dk); n+=1
    # what comes up: red light, out of the depth
    jm=raw('jst9','#120504','#3a1a0e','#6b3a20') # the joists of the table, far below, one of them broken
    q9=random.Random(21); dm_=raw('dbr9','#0d0403','#31150b','#5c3019')
    for z,a,x in((-.50,7,1.42),(.34,-5,1.36),(2.62,8,1.35),(3.20,-6,1.34)): # broken joists that end in the air
        for s_ in(-1,1):
            L_=q9.uniform(.55,.95); o=box_(L_,.17,.13,(x+s_*(L_/2+q9.uniform(.02,.14)),YT+q9.uniform(.62,.78),z+q9.uniform(-.05,.05)),dm_,.004); o.rotation_euler=(q9.uniform(-.1,.1),math.radians(a+q9.uniform(-4,4)),s_*q9.uniform(0,.20))
            for _ in range(16): sliver((x+s_*q9.uniform(.0,.16),YT+.70+q9.uniform(-.07,.07),z+q9.uniform(-.06,.06)),(-s_,q9.uniform(-.25,.25),q9.uniform(-.2,.2)),q9.uniform(.04,.20),q9.uniform(.005,.014),.007,r1 if q9.random()<.5 else dm_)
    for _ in range(26): # pieces of board that have fallen down and stuck
        z=q9.choice((q9.uniform(-.85,.75),q9.uniform(2.25,3.3))); x=np.interp(z,[-.85,-.45,0,.7,2.2,3.3],[.58,1.22,1.48,1.15,1.2,1.3])+q9.gauss(0,.17); o=box_(q9.uniform(.05,.16),q9.uniform(.03,.06),q9.uniform(.20,.62),(x,YT+q9.uniform(.60,1.35),z),dm_ if q9.random()<.7 else dk,.003); o.rotation_euler=(q9.uniform(-.9,.9),q9.uniform(-.7,.7),q9.uniform(-.5,.5))
    for x,z,e,s_ in((1.50,-.02,110,.20),(1.32,.50,56,.16),(.56,-.92,32,.10),(1.38,2.80,100,.20)): # from deep below, at a slant: it grazes what is broken, the rest stays black
        for dx,dz,f in((.50,-.70,1),(-.46,.30,.55)): l=area((x+dx,YT+1.62,z+dz),(x-dx*.30,YT,z-dz*.30),s_,e*f*3.2,(1,.055,.026)); l.visible_camera=False; l.visible_glossy=False
    for x0,z0,x1,z1,e in((1.66,-.30,1.25,-.05,15),(1.30,.10,1.62,.25,17),(1.05,.66,1.40,.40,11),(.74,-.96,.50,-.84,5),(.95,-.60,1.25,-.42,8),(1.20,2.75,1.58,2.95,15),(1.60,2.40,1.24,2.62,12),(1.10,3.3,1.45,3.1,9)): # just under the boards: the raw edge across from it burns red
        l=area((x0,YT+.56,z0),(x1,YT+.06,z1),.10,e,(1,.085,.035)); l.visible_camera=False; l.visible_glossy=False
    haze(2.2,1.0,5.6,(1.1,YT+.95,1.0),.022,(1,.30,.22),.2,1.3)
_src=open('tools/story3d_new.py').read(); _a=_src.index('def e9(): # Obsession'); _b=_src.index('\ndef on_table(',_a); _e9s=_src[_a:_b]
for _x,_y in (("box_(4.6,.1,6.1,(0,YT+.05,.85),tb,0)","broken9(tb,YT)"),("2500,(1,.30,.17),62,.6,.06","1500,(1,.62,.40),62,.6,.05"),("700,(1,.14,.09),60","130,(1,.20,.13),60"),("def e9()","def e9x()")):
    assert _e9s.count(_x)==1,_x
    _e9s=_e9s.replace(_x,_y)
exec(_e9s)
def j9(): # framed exactly as e9
    global SIDE,STORY,FBOT,N
    N='e9'
    SIDE=-1; STORY=True; FBOT=.637; globals().__setitem__('TFRAC',.60); world_of(e9x,45,0,lambda: (setattr(S.camera.data,'shift_x',S.camera.data.shift_x+.082),on_table('obsession',3.5,-5,.20)))
