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
    bm=bmesh.new(); bm.loops.layers.uv.new('u'); bmesh.ops.create_uvsphere(bm,u_segments=128,v_segments=64,radius=.43,calc_uvs=True); m=texmat('ball1','s3/t/teamC-ball.png',.28,Coat_Weight=.5,Coat_Roughness=.12); bump(m,18,.002,4); o=obj('ball',bm,[m]); o.location=(-.80,2.15,2.66); o.rotation_euler=(math.radians(38),math.radians(-24),math.radians(20)) # it is in the air
    # the tablet leans there and gives its cold light
    g=bpy.data.objects.new('tab',None); C.objects.link(g); g.location=(-1.02,-.18,.46); g.rotation_euler=(math.radians(-14),0,math.radians(38)); box_(1.02,.07,.76,(0,0,0),mat('rubb',hexc('#3fae5a'),.55,Subsurface_Weight=.1),.032,g,6); box_(.90,.01,.645,(0,-.036,0),mat('glsb',(.01,.01,.012,1),.08),.01,g); box_(.86,.004,.605,(0,-.0425,0),pic('s3/t/teamC-screen0.png',.86,.605,1.5),0,g)
    for x,y,a,c,t_ in((-.27,-3.66,1.22,'#d8382c',0),(.10,-3.50,1.85,'#2f74c8',0),(.36,-3.72,.62,'#f2b92a',0)): crayon(x,y,.0,a,c,.62)
    e_=put(tape('toy-story-5',4,.6),0,0,h/2+.045,rx=-9,ry=-6,rz=15)
    spot((.6,6.2,4.6),(.0,-.4,.9),1500,(1,.62,.50),46,.8,.35); spot((2.6,3.6,3.4),(.4,0,1.2),520,(1,.66,.46),42,.8,.25); notfor(soft((-2.2,-.9,1.2),(.0,.2,1.0),.8,60,(.36,.80,1)),e_); soft((-2.5,-1.6,1.3),(-.2,0,1.0),.7,40,(.40,.82,1)); notfor(soft((.2,-4.6,3.4),(.1,-2.8,0),1.2,20,(1,.80,.72)),e_); notfor(soft((0,2.2,5.6),(0,6.4,3.0),2,90,(1,.66,.74)),e_)
    notfor(sun((-.22,-.86,-.40),3.4,1.4,(1,.52,.30)),e_); soft((1.6,-4.7,2.7),(0,0,1.0),1.5,98,(1,.93,.88)); view(.62,1.0,11,4)
def j2(): # Tangles: the open front door, all the light is outside; one thread runs from the floor round the tape and out into the garden
    world(.010,(1,1,1)); rn=random.Random(3); nr=np.random.default_rng(3); wd=wood('#77757a','#37353b',2.0,.38); bump(wd,60,.003,8)
    for i in range(-13,14):
        y=-6.5-rn.random()*2
        while y<.78: L_=min(rn.uniform(1.6,3.2),.80-y); box_(.172,max(.02,L_-.006),.05,(i*.176,y+L_/2,-.026+rn.uniform(-.002,.002)),wd,.004,None,2); y+=max(L_,.03)
    wl=mat('wal2',hexc('#55535a'),.93); bump(wl,46,.003,6); tr_=mat('trim2',hexc('#d6d4d8'),.45); bump(tr_,26,.003,6); Y=.86; x0,x1,dz=-1.10,1.14,2.47
    for a in((-4,x0,0,5),(x1,4,0,5),(x0,x1,dz,5)): box_(a[1]-a[0],.14,a[3]-a[2],((a[0]+a[1])/2,Y,(a[2]+a[3])/2),wl,0)
    for x,s_ in((x0,-1),(x1,1)): box_(.17,.26,dz+.16,(x+s_*.085,Y-.03,(dz+.16)/2),tr_,.014); box_(.05,.30,dz+.10,(x+s_*.20,Y-.03,(dz+.1)/2),tr_,.012)
    box_(x1-x0+.52,.28,.17,((x0+x1)/2,Y-.03,dz+.085),tr_,.014); box_(x1-x0+.1,.30,.05,((x0+x1)/2,Y,.02),tr_,.012)
    # the door itself, opened towards us, with its panes of glass
    dm=mat('dor2',hexc('#a5a3aa'),.45); bump(dm,30,.003,6); g=bpy.data.objects.new('dor',None); C.objects.link(g); g.location=(x1-.01,Y-.12,0); g.rotation_euler=(0,0,math.radians(62)); DW=1.0
    for a in((0,.14,0,dz-.03),(DW-.14,DW,0,dz-.03),(.14,DW-.14,0,.30),(.14,DW-.14,1.02,1.20),(.14,DW-.14,dz-.20,dz-.03)): box_(a[1]-a[0],.06,a[3]-a[2],(-(a[0]+a[1])/2,0,(a[2]+a[3])/2),dm,.010,g)
    box_(.02,.05,1.1,(-.5,0,1.72),dm,.006,g); box_(.72,.05,.02,(-.5,0,1.72),dm,.006,g); box_(.72,.03,.72,(-.5,0,.66),dm,.02,g); br=mat('kn2',(.62,.62,.64,1),.18,1)
    for s_ in(-1,1): dots([(-.93,s_*.085,1.06,.036)],br,3).parent=g
    # the garden: pale morning, the picket fence and the trees of the poster
    o=box_(40,.02,22,(0,30,8),flat('#e9e9ec',1.0),0); gr=flat('#a8a7ad',1.0); q=box_(30,26,.02,(0,14.3,-.10),flat('#c3c2c7',1.0),0)
    pk=flat('#f7f7f9',1.0); ps=flat('#8d8c93',1.0)
    for i in range(-26,27):
        bm=bmesh.new(); hh=1.62+.02*(i%3); V=[bm.verts.new(v) for v in((-.10,0,-.1),(.10,0,-.1),(.10,0,hh-.13),(0,0,hh),(-.10,0,hh-.13))]; bm.faces.new(V); o=obj('pkt',bm,[pk],False); o.location=(i*.265,7.0,0); o=obj('pks',bmesh.new(),[ps]) if 0 else None
    box_(16,.03,.11,(0,7.06,1.15),ps,0); box_(16,.03,.11,(0,7.06,.35),ps,0); box_(16,.02,1.9,(0,7.9,.7),gr,0)
    for x,y,c,k in((-2.5,12,'#8b8a91',5.2),(1.9,15,'#a3a2a9',6.2),(3.8,11.5,'#918f97',5.0)): deadtree(x,y,k,flat(c,1.0),random.Random(int(k*10)))
    for _ in range(260): x=rn.uniform(-7,7); lathe([(0,-.5),(.5,-.3),(.62,0),(.42,.36),(0,.5)],flat(rn.choice(('#77757d','#87858d','#98969e')),1.0),(x,rn.uniform(8.2,10),1.5+.55*math.sin(x*1.1)+rn.uniform(-.5,.3)),7).scale=(rn.uniform(.5,1),1,rn.uniform(.5,.9))
    # the doormat
    N=26000; gx,gy=nr.uniform(-.62,.66,N),nr.uniform(-1.0,-.42,N); L_=nr.uniform(.02,.04,N); dx,dy=nr.normal(0,.010,N),nr.normal(0,.010,N); w_=.004; quads(np.stack([np.stack([gx-w_,gy,0*L_],1),np.stack([gx+w_,gy,0*L_],1),np.stack([gx+dx+w_,gy+dy,L_],1),np.stack([gx+dx-w_,gy+dy,L_],1)],1),mat('mtt',hexc('#3c3a40'),.95))
    ink=mat('ink2',(.030,.027,.036,1),.55,Sheen_Weight=.5); bump(ink,220,.001,3); R_=.0135; q=random.Random(2); P=[]
    for k in range(430): t=k*.34; th=t+1.7*math.sin(t*.113+.8); ph=t*.37+1.4*math.sin(t*.071+2.1); rr=.165*(.80+.20*math.sin(t*.53+1)); P.append((-.36+rr*math.cos(th)*math.cos(ph),-3.02+rr*math.cos(th)*math.sin(ph),.165+rr*math.sin(th)*.95)) # the ball
    wire(P,R_*.55,ink); wire([P[-1],(-.10,-2.92,.06),(.06,-3.18,.014),(.28,-3.26,.014),(.44,-3.06,.014),(.34,-2.86,.014),(.18,-3.0,.016),(.30,-3.22,.030),(.56,-3.20,.014),(.80,-2.7,.014),(.98,-1.9,.014),(.80,-1.0,.03),(.62,-.45,.16)],R_,ink)
    # the torch on the floor points at her picture
    V_='#a24be8'; bl=mat('tor',(.03,.028,.034,1),.34,.6); rg=mat('tor2',(.20,.19,.22,1),.25,1); tx,ty,ta=.30,-3.52,math.radians(-14); g=bpy.data.objects.new('tch',None); C.objects.link(g); g.location=(tx,ty,.058); g.rotation_euler=(math.radians(-90),0,-ta); g.scale=(.82,)*3
    for P_,m in(([(0,-.34),(.040,-.34),(.046,-.33),(.046,-.30),(.041,-.295),(.041,.02),(.046,.04),(.062,.10),(.064,.17),(.058,.175),(.052,.165),(0,.15)],bl),([(.0465,-.325),(.0475,-.322),(.0475,-.308),(.0465,-.305)],rg),([(.0635,.145),(.0665,.148),(.0665,.170),(.0605,.177)],rg)): lathe(P_,m,(0,0,0),64).parent=g
    for k in range(9): lathe([(.0412,-.005),(.0436,-.003),(.0436,.003),(.0412,.005)],bl,(0,0,-.26+k*.024),48).parent=g
    lathe([(0,0),(.052,0),(.052,.002),(0,.002)],shine((.86,.52,1,1),14),(0,0,.168),48).parent=g; d_=Vector((math.sin(ta),math.cos(ta),0)); a=Vector((tx,ty,.075))+d_*.16
    e_=put(tape('tangles',3.5,.6),0,0,h/2,rx=-3,ry=2,rz=-22)
    TL=spot(a,a+d_*3+Vector((0,0,.50)),1500,V_,44,.6,.02); notfor(TL,e_); onlyfor(spot((.9,-3.3,.25),(.35,0,1.0),60,V_,50,.8,.1),e_)
    # the thread goes round the tape twice and leaves through the door
    Q=[(.20,-.5,-.95)]
    for k in range(0,37): t=-.9+k*math.pi*4/36; Q.append((-.275+.92*math.cos(t),-.0+.235*math.sin(t)*(1+.15*abs(math.cos(t))),-.80+.0040*k+.014*math.sin(t*1.7)))
    Q+=[(.70,.30,.10),(.62,.55,.72),(.20,1.1,1.16),(-.5,2.2,1.02),(-1.0,4.2,.30),(-.9,6.4,.1)]; o=wire(Q,R_,ink); o.parent=e_
    haze(4.5,4.6,3.6,(0,-1.5,1.7),.022,(1,1,1),.5,.5)
    notfor(sun((-.16,-.90,-.50),9,1.4,(1,1,1)),e_); l=area((0,Y+.35,1.25),(0,-2.6,.1),2.0,110,(1,1,1),2.3); l.visible_camera=False; l.visible_glossy=True; spot((-1.0,1.9,2.9),(-.1,0,1.2),170,(1,1,1),44,.8,.2); spot((1.2,1.9,2.7),(.3,0,1.2),170,(1,1,1),44,.8,.2)
    onlyfor(soft((1.9,-4.6,2.9),(0,0,1.0),1.5,300,(1,1,1)),e_); onlyfor(soft((-2.6,-3.6,1.6),(-.3,0,.9),1.2,70,(1,1,1)),e_); notfor(soft((-1.7,-3.6,2.7),(.0,-1.5,.2),1.0,34,(1,1,1)),e_); view(1.46,.90,7,-2)
def j3(): # Iron Boy: the boy who cannot stand straight, in the wheat under a sky of water colour
    skyb([(-.3,'#8a7a4a'),(0,'#dfe9ee'),(.1,'#a9cfe8'),(.4,'#4a94d4'),(1,'#1f6cb8')],.75,1.0); rn=random.Random(5); nr=np.random.default_rng(5)
    cloudsheet('s3/t/teamC-sky.png',34,29.4,(-1.5,42,13.6)); gz=lambda x,y: .05*np.sin(x*.9+.4)+.05*np.sin(y*.5+x*.3)-.05
    x=np.linspace(-16,16,220); y=np.linspace(-5,41,300); X,Y=np.meshgrid(x,y); field(X,Y,gz(X,Y),bump(mat('soil3',hexc('#8a6a30'),.95),14,.03,8))
    st=mat('straw',hexc('#d99f38'),.62,Subsurface_Weight=.12); s2=mat('straw2',hexc('#f0c260'),.60,Subsurface_Weight=.15); s3=mat('straw3',hexc('#a8742a'),.7); me=[]
    def ear(k): # one stalk of wheat: stem, a leaf, grains in rows, and the beard
        q=random.Random(k); H_=q.uniform(.52,.68); bx,by=q.gauss(.05,.05),q.gauss(0,.05); V,F,M_=[],[],[]; c=lambda u: (bx*u*u,by*u*u,H_*u)
        def add(vs,fs,mi): b=len(V); V.extend(vs); F.extend([tuple(b+i for i in f) for f in fs]); M_.extend([mi]*len(fs))
        vs=[]; n=6
        for j in range(n+1): p=c(j/n); [vs.append((p[0]+.0034*math.cos(a),p[1]+.0034*math.sin(a),p[2])) for a in(0,2.1,4.2)]
        add(vs,[(j*3+i,j*3+(i+1)%3,(j+1)*3+(i+1)%3,(j+1)*3+i) for j in range(n) for i in range(3)],0)
        for l in range(2): a=q.uniform(0,6.28); u0=q.uniform(.25,.65); p=c(u0); L_=q.uniform(.14,.24); ca,sa=math.cos(a),math.sin(a); add([(p[0],p[1],p[2]),(p[0]+ca*L_*.4-sa*.007,p[1]+sa*L_*.4+ca*.007,p[2]+.07),(p[0]+ca*L_,p[1]+sa*L_,p[2]+.01),(p[0]+ca*L_*.4+sa*.007,p[1]+sa*L_*.4-ca*.007,p[2]+.07)],[(0,1,2,3)],2)
        T_=Vector(c(1)); D=(Vector(c(1))-Vector(c(.8))).normalized(); D=(D+Vector((q.gauss(.25,.2),q.gauss(0,.15),0))).normalized(); A_=D.orthogonal().normalized(); B_=D.cross(A_); EL=q.uniform(.135,.175); nr_=10
        for j in range(nr_):
            for i in range(4):
                a=i*math.pi/2+(j%2)*.78; o_=(A_*math.cos(a)+B_*math.sin(a)); w=.0092*math.sin(math.pi*(j+1.2)/(nr_+1.6))**.5; p=T_+D*EL*j/nr_+o_*w*.62; d=(D*1.0+o_*.42).normalized(); s_=d.cross(o_).normalized(); t_=s_.cross(d); g=.0235; r=.0046
                vs=[tuple(p)]+[tuple(p+d*g*.45+s_*r*math.cos(b)+t_*r*math.sin(b)) for b in(0,1.57,3.14,4.71)]+[tuple(p+d*g)]; add(vs,[(0,1,2),(0,2,3),(0,3,4),(0,4,1),(5,2,1),(5,3,2),(5,4,3),(5,1,4)],1)
                e=p+d*g; f=e+(d*.8+D*1.2).normalized()*q.uniform(.08,.15); add([tuple(e-s_*.0010),tuple(e+s_*.0010),tuple(f)],[(0,1,2)],1)
        m=bpy.data.meshes.new('ear'); m.from_pydata(V,[],F); [m.materials.append(z) for z in(st,s2,s3)]; m.polygons.foreach_set('material_index',M_); return m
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
    for k,m in enumerate((st,s2,s3)): q=np.arange(N)%3==k; quads(np.stack([np.stack([gx-w_,gy,g0],1),np.stack([gx+w_,gy,g0],1),np.stack([gx+lx+w_*1.3,gy,g0+hh],1),np.stack([gx+lx-w_*1.3,gy,g0+hh],1)],1)[q],m)
    def pz(r_): # never in front of the boy on the cover
        while 1:
            y=r_.uniform(-2.1,5.5); x=.15+r_.uniform(-1,1)*(.05+.20*(y+6.2))
            if not(abs(x)<.66 and -2.3<y<.3): return x,y,(.72 if y<-2.2 else 1.25)*r_.uniform(.95,1.3)
    poppies(rn,lambda x,y: float(gz(x,y))+.06,70,pz)
    cf=mat('corn3',hexc('#2c55c8'),.6); Q=[]
    for _ in range(46): # cornflowers
        y=rn.uniform(-2.1,2.2); x=.15+rn.uniform(-1,1)*(.05+.20*(y+6.2)); z=rn.uniform(.36,.56)*(.55 if y<-2.2 else 1); wire([(x,y,0),(x+.01,y,z*.6),(x,y,z)],.0035,mat('cst',hexc('#5d7040'),.8) if 'cst' not in bpy.data.materials else bpy.data.materials['cst'])
        for a in range(11): A=a*.571+rn.random(); R1=rn.uniform(.026,.036); u,v=math.cos(A),math.sin(A); Q.append([(x,y,z),(x+u*R1-v*.008,y+v*R1+u*.008,z+.018),(x+u*R1*1.25,y+v*R1*1.25,z+.014),(x+u*R1+v*.008,y+v*R1-u*.008,z+.018)])
    quads(np.array(Q),cf)
    N=9000; ux=nr.uniform(-1.3,1.3,N); uy=nr.uniform(-4.2,-2.2,N); uh=nr.uniform(.08,.26,N); u0=gz(ux,uy); ua=nr.normal(0,.09,N); ub=nr.normal(0,.05,N)
    for k,m in enumerate((st,s3,mat('gr3',hexc('#8f8a3a'),.8))): q=np.arange(N)%3==k; quads(np.stack([np.stack([ux-.006,uy,u0],1),np.stack([ux+.006,uy,u0],1),np.stack([ux+ua+.0015,uy+ub,u0+uh],1),np.stack([ux+ua-.0015,uy+ub,u0+uh],1)],1)[q],m)
    # the mast of the power line, as in the trailer
    sl=mat('mast3',hexc('#39424c'),.6,.5); px,py=3.1,15.5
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
    for (x0,y0,z0),(x1,y1,z1) in zip(A_,B_): wire([(x0+(x1-x0)*u,y0+(y1-y0)*u,z0+(z1-z0)*u-2.2*u*(1-u)) for u in [k/12 for k in range(13)]],.012,sl); wire([(x0+(x0-x1)*.9*u,y0+(y0-y1)*u*1.1,z0+1.6*u-1.5*u*(1-u)) for u in [k/12 for k in range(13)]],.011,sl)
    # his father's tractor, far off, and its dust
    e_=put(tape('iron-boy',4,.6),.0,0,h/2-.02,rx=-3,ry=-2.5,rz=16)
    notfor(sun((.62,.42,-.62),4.4,1.0,(1,.93,.78)),e_); spot((-3.0,2.2,3.4),(-.2,0,1.2),420,(1,.90,.66),42,.8,.15); spot((2.8,2.4,2.6),(.3,0,1.2),260,(.66,.84,1),42,.8,.15)
    soft((-2.2,-4.6,3.0),(0,0,1.0),1.8,112,(1,.97,.92)); soft((2.8,-3.4,1.6),(.2,0,1),1.6,34,(.70,.86,1)); view(1.28,1.0,9,2)
LIFT.update(j1=70,j2=16,j3=128); TOPS.update(j2=.235,j3=.245)
E_LIST=dict(j1=('toy-story-5',4,-5,(46,(1,.92,.90)),1),j2=('tangles',3.5,-4,(68,(1,1,1)),-1),j3=('iron-boy',4,4,(36,(1,.96,.90)),1))
for _n_,(_s,_v,_r,_k,_d) in E_LIST.items(): globals()[_n_]=_e(globals()[_n_],_s,_v,_r,_k,sink=0,side=_d)
