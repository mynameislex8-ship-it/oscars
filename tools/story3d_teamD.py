# team D: scenes r1 (Harlem), r2 (NAZA), r3 (American Doctor), r4 (Musk); helpers of story3d_new.py are all there
LIFT.update(r1=46,r2=22,r3=62,r4=190); TOPS.update(r1=.265,r2=.25,r3=.265,r4=.22)
def d_uv(o,U,V): # a picture on a field
    lay=o.data.uv_layers.new(name='u'); L_=np.zeros(len(o.data.loops),int); o.data.loops.foreach_get('vertex_index',L_); lay.data.foreach_set('uv',np.stack([U.ravel()[L_],V.ravel()[L_]],1).ravel()); return o
def d_film(): # celluloid: the frames shine when light is behind
    m=bpy.data.materials.new('d_film'); m.use_nodes=True; t=m.node_tree; A=t.nodes.new; L=t.links; im=A('ShaderNodeTexImage'); im.image=bpy.data.images.load(OS_.path.abspath('s3/t/teamD-film.png')); im.extension='REPEAT'; p_=t.nodes['Principled BSDF']; L.new(im.outputs[0],p_.inputs['Base Color']); L.new(im.outputs[0],p_.inputs['Emission Color']); p_.inputs['Emission Strength'].default_value=.22; p_.inputs['Roughness'].default_value=.16; p_.inputs['Coat Weight'].default_value=.6; L.new(im.outputs[1],p_.inputs['Alpha']); return m
def d_ribbon(P,w_,m,tw=0,n_=None): # film along a path; n_: which way its breadth points
    P=np.array(P,float); s_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; B=np.array(n_ if n_ is not None else [(0,1,0)]*len(P),float); B/=np.linalg.norm(B,axis=1,keepdims=True); nv=5; v=np.linspace(-.5,.5,nv); G=P[:,None,:]+B[:,None,:]*v[None,:,None]*w_; o=field(G[...,0],G[...,1],G[...,2],m); return d_uv(o,np.repeat((s_/(w_*16*230/336))[:,None],nv,1),np.repeat((v+.5)[None],len(P),0))
def d_curl(x0,y0,z0,dx,dy,n,r0,r1,m,w_=.165,seed=1,lean=.5,ph=0): # a spring of film lying on the table
    rn=random.Random(seed); K=n*44; P=[];B=[]
    for k in range(K+1):
        u=k/K; a=ph+u*n*2*math.pi; r_=(r0+(r1-r0)*u)*(1+.13*math.sin(a*.37+seed)); ax=Vector((dx,dy,0)).normalized(); c=Vector((x0+dx*u+.05*math.sin(u*7+seed),y0+dy*u+.05*math.cos(u*6+seed),z0)); sd=Vector((-ax.y,ax.x,0)); P.append(c+ax*(r_*math.sin(a))*1.0+Vector((0,0,1))*(r_*(1-math.cos(a)))+sd*(.16*(u-.5)*n*lean)); B.append(sd+Vector((0,0,.22*math.sin(a*.5+seed))))
    return d_ribbon(P,w_,m,n_=B)
def d_reel(x,y,z,R_,rz,m,mf,spin=0): # a 16 mm reel: two plates with holes, film between
    g=bpy.data.objects.new('d_reel',None); C.objects.link(g); g.location=(x,y,z); g.rotation_euler=(0,0,math.radians(rz)); cu=bpy.data.curves.new('d_r','CURVE'); cu.dimensions='2D'; cu.fill_mode='BOTH'; cu.extrude=.004; cu.bevel_depth=.0025; cu.resolution_u=24
    def ring(cx,cy,r):
        s_=cu.splines.new('NURBS'); n=12; s_.points.add(n-1); s_.use_cyclic_u=True; s_.order_u=4
        for k,p_ in enumerate(s_.points): a=k*2*math.pi/n; p_.co=(cx+r*1.045*math.cos(a),cy+r*1.045*math.sin(a),0,1)
    ring(0,0,R_); ring(0,0,R_*.055)
    for k in range(5): a=spin+k*2*math.pi/5; ring(R_*.57*math.cos(a),R_*.57*math.sin(a),R_*.255)
    for k in range(5): a=spin+(k+.5)*2*math.pi/5; ring(R_*.84*math.cos(a),R_*.84*math.sin(a),R_*.06)
    for yy in(-.10,.10): o=bpy.data.objects.new('d_rp',cu); C.objects.link(o); cu.materials.append(m) if not cu.materials else None; o.parent=g; o.location=(0,yy,0); o.rotation_euler=(math.radians(90),0,0)
    q=lathe([(R_*.16,-.085),(R_*.70,-.085),(R_*.705,0),(R_*.70,.085),(R_*.16,.085),(R_*.16,-.085)],mf,(0,0,0),96); q.parent=g; q.rotation_euler=(math.radians(90),0,0); return g
def r1(): # Once upon a Time in Harlem: the party of 1972 lay in film cans for fifty years; now it runs through the projector
    world(.018,(1,.80,.62)); rn=random.Random(3); tb=wood('#8a5028','#4a2612',.9,.40); bump(tb,40,.0025,6); [box_(9,.62,.08,(0,-4.6+j*.625,-.04),tb,.006) for j in range(13)]
    wl=wood('#7c4522','#40200f',.8,.45); box_(12,.1,7,(0,4.3,3),wl,0); [box_(.10,.08,7,(x,4.22,3),wl,.02) for x in(-3.3,-2.2,-1.1,0,1.1,2.2,3.3)]; [box_(12,.09,.12,(0,4.2,z),wl,.02) for z in(1.2,3.2)]
    stl=mat('d_stl',(.62,.60,.56,1),.20,1); bump(stl,60,.0015,4); fe=mat('d_fe',hexc('#2a1710'),.35); fm=d_film(); crk=mat('d_crk',hexc('#3c4a46'),.5); bump(crk,160,.0016,3)
    d_reel(-.62,1.9,2.36,.44,8,stl,fe,.3); d_reel(.66,1.7,2.30,.47,-10,stl,fe,.9) # the projector, its reels above the tape
    box_(1.5,.34,.62,(.05,1.85,1.72),crk,.05); box_(.14,.10,.95,(-.60,1.98,2.1),crk,.03); box_(.14,.10,.9,(.66,1.86,2.0),crk,.03); q=lathe([(0,0),(.13,0),(.14,.02),(.14,.26),(.16,.27),(.16,.34),(.11,.345),(.10,.30),(0,.30)],stl,(-.72,1.7,1.9),48); q.rotation_euler=(0,math.radians(-90),0)
    Q=[(-.62+.41*math.cos(a),1.9,2.36+.41*math.sin(a)) for a in np.linspace(.9,-.2,14)]+[(-.1,1.88,2.18),(.05,1.86,2.12),(.2,1.82,2.15)]+[(.66+.44*math.cos(a),1.7,2.30+.44*math.sin(a)) for a in np.linspace(3.5,2.2,12)]; d_ribbon(Q,.15,fm)
    for a in((-1.5,.1,.0,.9,-.5,2,.34,.22,2,.5,.4),(1.65,.0,.0,-.9,-.5,2,.24,.32,5,.5,2.0),(-.95,-3.0,.0,.42,-.35,2,.10,.13,9,.35,1.2)): d_curl(a[0],a[1],a[2]+.004,a[3],a[4],a[5],a[6],a[7],fm,.20,a[8],a[9],a[10])
    can=mat('d_can',hexc('#a8a498'),.30,.9); bump(can,30,.004,7)
    for x,y,z,R_,rz in((-.98,.75,0,.52,0),(-.96,.78,.125,.52,0),(-1.0,.74,.25,.50,0),(1.08,.9,0,.52,0),(1.10,.86,.125,.50,0)): lathe([(0,0),(R_*.97,0),(R_,.01),(R_,.10),(R_*.985,.115),(R_*.93,.118),(R_*.91,.108),(R_*.60,.108),(R_*.58,.114),(0,.114)],can,(x,y,z),96)
    o=lathe([(0,0),(.41,0),(.42,.01),(.42,.085),(.412,.098),(.385,.10),(.372,.09),(0,.09)],can,(-.06,-3.42,.06),96); o.rotation_euler=(.10,-.06,0); g=ground('s3/t/teamD-can.png',.74,.74,(-.06,-3.42,.158)); g.rotation_euler=(.10,-.06,0)
    lightsheet('s3/t/beam.png',1.9,3.0,(0,0,0),4.2); b=bpy.data.objects['s3/t/beam.png']; b.rotation_euler=(0,math.radians(96),0); b.location=(-2.4,1.66,2.04); b.visible_glossy=False
    haze(8,7,5,(0,1.0,2.4),.014,(1,.80,.58),.35,.5)
    gs=mat('d_glass',(1,1,1,1),.02,IOR=1.48,Transmission_Weight=1); wk=mat('d_whisky',hexc('#e08a24'),.03,IOR=1.35,Transmission_Weight=.85)
    for x,y,k,lv in((.50,-3.20,.135,.10),(.74,-2.95,.15,.07),(1.0,.62,.50,.11)): # glasses of the party, not quite empty
        R_=k; Hg=k*2.1; lathe([(0,0),(R_*.90,0),(R_*.94,.006),(R_,Hg),(R_*.95,Hg),(R_*.88,Hg*.14),(0,Hg*.14)],gs,(x,y,.003),64); lathe([(0,Hg*.15),(R_*.872,Hg*.15),(R_*.90,Hg*.15+lv*(k/.155)),(0,Hg*.15+lv*(k/.155))],wk,(x,y,.003),64)
    area((-.4,1.2,4.3),(-.2,-2.6,0),2.0,22,(1,.80,.56))
    e_=put(tape('once-upon-a-time-in-harlem',4.5,.6),0,0,h/2+.03,rx=-9,ry=7,rz=-16)
    for a_,b_,w_ in(((-2.6,1.0,4.4),(-.9,4.2,2.0),110),((2.8,.8,3.8),(1.2,3.8,1.6),90),((.2,-.6,4.6),(.1,1.8,2.3),120),((.2,-4.6,3.6),(0,-3.3,0),70)): notfor(soft(a_,b_,1.3,w_,(1,.82,.58)),e_)
    spot((1.9,3.6,3.6),(.3,1.2,1.9),1500,'#ffb868',60,.8,.2); spot((-2.6,2.6,2.9),(-.2,0,1.2),620,'#ff8a3a',46,.7,.15); spot((2.7,1.6,2.4),(.3,0,1.1),460,'#3fb8a0',46,.7,.15); notfor(soft((-1.6,-3.6,4.2),(0,-1.0,.4),1.1,60,(1,.78,.52)),e_); notfor(spot((.6,-4.9,2.6),(-.1,-3.0,.05),26,(1,.84,.62),22,.7,.05),e_)
    soft((-2.1,-4.5,2.8),(0,0,1.0),1.4,150,(1,.95,.88)); soft((2.8,-3.0,1.5),(.2,0,1),1.3,30,(1,.60,.36)); cam((.25,-6.2,1.62),(0,0,.95),50,12,(0,-.2,1),3)
def d_matte(c): # no shine where the film is about the dead
    m=mat('d_star',hexc(c),.62); bump(m,40,.004,5); _m['foil']=m
def r2(): # NAZA: the talks were filmed at night on the roofs: two empty chairs, face to face
    d_matte('#b9a67a'); skyb([(-.3,'#020304'),(0,'#182530'),(.1,'#111b26'),(.4,'#080d15'),(1,'#03050a')],.7,1.0); rn=random.Random(6); cloudsheet('s3/t/teamD-city.png',52,30,(0,60,8.6))
    def plaster(n,c,ro,sp=.3): m=mat(n,hexc(c),ro,Specular_IOR_Level=sp); bump(m,4,.03,10); t=m.node_tree; A=t.nodes.new; co=A('ShaderNodeTexCoord'); nz=A('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=1.6; nz.inputs['Detail'].default_value=10; rp=A('ShaderNodeValToRGB'); E_=rp.color_ramp.elements; E_[0].position=.36; E_[0].color=tuple(v*.40 for v in hexc(c)[:3])+(1,); E_[1].position=.64; E_[1].color=hexc(c); t.links.new(co.outputs['Object'],nz.inputs['Vector']); t.links.new(nz.outputs[0],rp.inputs[0]); t.links.new(rp.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color']); return m
    flr=plaster('d_roof','#8d9298',.55,.5); bump(flr,55,.010,8); t=flr.node_tree; A=t.nodes.new; co=A('ShaderNodeTexCoord'); nz=A('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=1.15; nz.inputs['Detail'].default_value=5; mr=A('ShaderNodeMapRange'); mr.inputs[1].default_value=.50; mr.inputs[2].default_value=.56; mr.inputs[3].default_value=.62; mr.inputs[4].default_value=.05; t.links.new(co.outputs['Object'],nz.inputs['Vector']); t.links.new(nz.outputs[0],mr.inputs[0]); t.links.new(mr.outputs[0],t.nodes['Principled BSDF'].inputs['Roughness']) # it has rained
    nx,ny=300,420; x=np.linspace(-4,4,nx); y=np.linspace(-5.6,4.4,ny); X,Y=np.meshgrid(x,y); N=lambda f,s_: smooth_noise(nx,ny,f,s_); field(X,Y,.05*N(4,1)+.022*N(14,2)+.012*N(40,3)+.006*N(110,4)-.01,flr)
    for c,n in(('#9aa0a6',900),('#3b4046',700),('#c6cacd',260)): dots([(rn.uniform(-2.2,2.2),rn.uniform(-4.2,3.6),rn.uniform(-.006,.006),rn.uniform(.003,.008)) for _ in range(n)],mat('d_peb'+c,hexc(c),.9),1)
    wl=plaster('d_wall','#767c84',.92); box_(12,.30,.62,(0,4.3,.29),wl,.02); box_(12,.40,.07,(0,4.28,.63),wl,.02)
    tb=mat('d_tube',(.42,.44,.46,1),.28,.85); pl=mat('d_seat',hexc('#a5835f'),.52); bump(pl,16,.006,7); blk=mat('d_cab',(.02,.02,.022,1),.55)
    def chair(x,y,z,a,k=1): # a plain chair of steel tube and bent wood
        g=bpy.data.objects.new('d_ch',None); C.objects.link(g); g.location=(x,y,z); g.rotation_euler=(0,0,math.radians(a)); g.scale=(k,k,k); W_=.215
        for s_ in(-1,1):
            q=wire([(s_*W_,-.25,0),(s_*W_,-.245,.22),(s_*W_,-.235,.42),(s_*W_,-.16,.462),(s_*W_,.10,.462),(s_*W_,.20,.48),(s_*W_,.245,.66),(s_*W_,.30,.92)],.0125,tb); q.parent=g; q=wire([(s_*W_,.29,0),(s_*W_,.21,.24),(s_*W_,.14,.455)],.0125,tb); q.parent=g; q=wire([(s_*W_,-.25,.16),(s_*W_,.24,.16)],.008,tb); q.parent=g
            for yy in(-.25,.29): q=lathe([(0,0),(.019,0),(.019,.03),(0,.03)],blk,(s_*W_,yy,0),16); q.parent=g
        q=wire([(-W_,.24,.16),(W_,.24,.16)],.008,tb); q.parent=g
        u=np.linspace(-.5,.5,24); v=np.linspace(-.5,.5,20); U,V_=np.meshgrid(u,v); o=field(U*.44*(1-.06*V_),V_*.42-.03,.480-.022*np.cos(U*math.pi)-.045*np.clip(-V_-.30,0,1)**1.3,pl); o.parent=g; o.modifiers.new('s','SOLIDIFY').thickness=.014
        o=field(U*.45,.262+.075*(U*U-.25)+V_*.055+.02,.80+V_*.19,pl); o.parent=g; o.modifiers.new('s','SOLIDIFY').thickness=.013; return g
    chair(-1.44,1.75,0,68,1.45); chair(1.34,1.85,0,-70,1.45)
    gs=mat('d_glass',(1,1,1,1),.03,IOR=1.45,Transmission_Weight=1); cf=mat('d_coffee',hexc('#1c0e08'),.12) # two glasses of coffee, left on the floor
    for x,y in((-.30,-3.36),(.26,-3.44)): lathe([(0,0),(.052,0),(.056,.004),(.070,.150),(.066,.150),(.053,.014),(0,.014)],gs,(x,y,.01),48); lathe([(0,.015),(.0525,.015),(.060,.082),(0,.084)],cf,(x,y,.01),48)
    wire([(-1.5,-2.2,.03),(-.9,-2.85,.02),(-.5,-2.95,.02),(.0,-3.15,.02),(.12,-3.62,.02),(.5,-3.70,.02),(.8,-3.3,.02),(1.5,-3.0,.02)],.009,blk)
    e_=put(tape('naza',4,.6),0,0,h/2,rx=-5,ry=-3,rz=23)
    spot((-3.0,3.0,3.6),(-.2,0,1.2),900,'#a9c6ff',42,.8,.25); spot((3.0,2.8,3.0),(.3,0,1.1),620,'#ffe2b8',42,.8,.25)
    notfor(spot((-2.9,-1.2,4.6),(-1.6,1.55,.7),760,'#c6d6f2',40,.9,.3),e_); notfor(spot((2.9,-1.4,4.4),(1.5,1.6,.7),700,'#ffe2ba',40,.9,.3),e_); notfor(spot((-3.4,3.9,3.4),(-1.5,1.5,.9),520,'#9dbcff',44,.9,.2),e_); notfor(spot((3.4,3.9,3.4),(1.5,1.6,.9),520,'#9dbcff',44,.9,.2),e_); notfor(spot((.4,-5.2,3.0),(0,-3.0,0),90,'#cfdcf2',34,.9,.2),e_)
    haze(9,7,4,(0,1.5,1.8),.010,(.8,.9,1),.3,.5); soft((-2.3,-4.5,2.8),(0,0,1.0),1.8,150,(.90,.95,1)); soft((2.8,-3.2,1.5),(.2,0,1),1.5,34,(1,.90,.76)); cam((.20,-6.2,1.30),(0,0,.95),50,20,(0,-.2,1),0)
def r3(): # American Doctor: the lamp of the operating room is the only light
    d_matte('#c9b27c'); world(.010,(.6,.9,1)); rn=random.Random(8); nx,ny=520,900; x=np.linspace(-2.6,2.6,nx); y=np.linspace(-6.4,1.9,ny); X,Y=np.meshgrid(x,y); N=lambda f,s_: smooth_noise(nx,ny,f,s_)
    cr=lambda U,w_,a: a*np.exp(-np.abs(U)/w_); w1=.05*N(4,2); dv=lambda V_,p: (V_+p/2)%p-p/2 # ironed creases, and the long soft folds of a cloth that hangs over a table
    lf=np.sin(X*5.2+2.4*N(3,8)+.5*Y); Z=cr(dv(X+w1,.62),.018,.020)+cr(dv(Y+.25+w1,.70),.018,.018)+.030*np.sign(lf)*np.abs(lf)**.7*np.clip((-Y-2.3)/.9,0,1)+.035*np.exp(-((X*.8+Y+3.35+.25*N(3,5))/.055)**2)+.030*np.exp(-((X*-.9+Y+3.15+.2*N(3,6))/.05)**2)+.026*N(6,4)+.010*N(20,7)-.045-.60*np.clip((Y-1.0)/.9,0,1)**1.5
    cl=mat('d_drape',hexc('#23808a'),.80,Sheen_Weight=.35); t=cl.node_tree; A=t.nodes.new; co=A('ShaderNodeTexCoord'); bs=[]
    for dr in('X','Y'): wv=A('ShaderNodeTexWave'); wv.bands_direction=dr; wv.inputs['Scale'].default_value=46; wv.inputs['Distortion'].default_value=.6; t.links.new(co.outputs['Object'],wv.inputs['Vector']); bs.append(wv)
    ad=A('ShaderNodeMath'); t.links.new(bs[0].outputs[1],ad.inputs[0]); t.links.new(bs[1].outputs[1],ad.inputs[1]); bu=A('ShaderNodeBump'); bu.inputs['Distance'].default_value=.0016; t.links.new(ad.outputs[0],bu.inputs['Height']); t.links.new(bu.outputs[0],t.nodes['Principled BSDF'].inputs['Normal']); field(X,Y,Z,cl)
    zf=lambda a,b: float(Z[int(np.clip((b+6.4)/8.3*(ny-1),0,ny-1)),int(np.clip((a+2.6)/5.2*(nx-1),0,nx-1))])
    tl=mat('d_tile',hexc('#5f828a'),.16,Coat_Weight=.5); gr=mat('d_grout',hexc('#1a2428'),.9); box_(9,.05,7,(0,4.62,2.6),gr,0); t0=obj('d_ti',boxm(.236,.05,.236,.010,2),[tl]); P=[]
    for j in range(26):
        for i in range(-14,15):
            if rn.random()<.05: continue
            P.append((i*.25,4.57+rn.uniform(-.004,.004),-.9+j*.25,rn.uniform(-.01,.01),1))
    many(t0,P); wh=mat('d_enam',hexc('#d9dcd6'),.26,Coat_Weight=.5); bump(wh,18,.003,8); sl=mat('d_sl',(.62,.64,.64,1),.2,1); dk=mat('d_dkg',hexc('#252b2d'),.4)
    g=bpy.data.objects.new('d_lamp',None); C.objects.link(g); g.location=(.06,1.05,2.58); g.rotation_euler=(math.radians(-38),0,math.radians(5)); g.scale=(.74,)*3 # a glass face with many small lights, not seven eyes
    def ad_(P_,m,n=128,loc=(0,0,0)): q=lathe(P_,m,loc,n); q.parent=g; return q
    ad_([(0,.30),(.30,.29),(.66,.21),(.93,.08),(1.0,0),(1.0,-.045),(.97,-.06),(.945,-.045)],wh); ad_([(.955,-.064),(1.016,-.03),(1.018,.014),(.99,.024)],dk); ad_([(0,-.020),(.945,-.020)],mat('d_back',hexc('#cfc7b2'),.5))
    gf=mat('d_face',(1,.97,.9,1),.10,IOR=1.45,Transmission_Weight=1); ad_([(0,-.060),(.945,-.056),(.945,-.050),(0,-.054)],gf); le=shine((1,.90,.70,1),13); cu_=mat('d_cup',(.8,.78,.72,1),.15,1)
    for R_,n_ in((.30,8),(.50,14),(.70,20),(.86,26)):
        for k in range(n_): a=k*2*math.pi/n_+R_*3; ad_([(0,-.026),(.030,-.026),(.030,-.034),(0,-.040)],le,16,(R_*math.cos(a),R_*math.sin(a),0)); ad_([(.034,-.022),(.062,-.046),(.066,-.046),(.066,-.022)],cu_,20,(R_*math.cos(a),R_*math.sin(a),0))
    ad_([(0,-.05),(.11,-.05),(.115,-.075),(.07,-.11),(.060,-.34),(.045,-.38),(0,-.39)],wh,40)
    wire([(.12,1.45,2.92),(.30,1.7,3.12),(1.0,1.9,3.2),(1.35,2.0,4.6)],.042,wh)
    wire([(1.20,1.0,-.3),(1.20,1.0,2.50),(1.20,1.0,2.58)],.014,sl); wire([(1.05,1.0,2.46),(1.06,1.0,2.54),(1.20,1.0,2.58),(1.34,1.0,2.54),(1.35,1.0,2.46)],.008,sl)
    bg=mat('d_bag',(.86,.95,.95,1),.12,IOR=1.25,Transmission_Weight=.75); box_(.22,.07,.38,(1.09,1.0,2.22),bg,.034,None,6); wire([(1.09,1.0,2.04),(1.09,1.0,1.8),(1.14,.96,1.3),(1.06,.9,.6),(1.2,.6,.1)],.007,bg)
    # on the cloth: a stethoscope, whole
    nv=mat('d_st',hexc('#101d26'),.30,Coat_Weight=.5); on=lambda L_,u=.016: [(a,b,zf(a,b)+u) for a,b in L_]; wire(on([(-.34,-3.36),(-.20,-3.56),(-.02,-3.66),(.18,-3.62),(.30,-3.48),(.26,-3.34),(.12,-3.32),(.02,-3.42)]),.0135,nv); lathe([(0,0),(.046,0),(.050,.007),(.050,.019),(.035,.026),(.019,.030),(.018,.046),(0,.048)],sl,(-.02,-3.46,zf(-.02,-3.46)+.004),48)
    for L_ in([(-.34,-3.36),(-.44,-3.30),(-.52,-3.34),(-.55,-3.42)],[(-.34,-3.36),(-.40,-3.45),(-.48,-3.54),(-.56,-3.56)]): wire(on(L_),.0075,sl); dots([(*on([L_[-1]],.018)[0],.014)],nv,2)
    haze(5,5,5,(0,.9,2.2),.045,(1,.95,.86),.45,0)
    e_=put(tape('american-doctor',4,.6),0,0,h/2+.02,rx=-3,ry=3,rz=-7)
    notfor(spot((.06,.55,2.62),(.0,-.9,0),900,(1,.90,.72),74,.6,.30),g); spot((-.1,-.5,4.9),(0,-3.3,0),1100,(1,.92,.78),36,.7,.25); notfor(soft((-3.4,1.6,1.6),(0,4.6,1.8),1.2,70,(.40,.70,.95)),e_)
    spot((-2.8,2.2,2.0),(-.2,0,1.0),460,(.40,.70,1),44,.7,.2); spot((2.8,2.0,2.2),(.3,0,1.1),420,(.45,.75,1),44,.7,.2)
    soft((-1.9,-4.4,3.1),(0,0,1.0),1.3,92,(1,.94,.84)); soft((2.8,-3.0,1.2),(.2,0,1),1.4,20,(.55,.78,1)); cam((.22,-6.2,.95),(0,0,1.0),50,34,(0,-.2,1),0)
def r4(): # Musk: the whole Earth, and his satellites closing round it
    q_=bpy.data.worlds.new('w'); S.world=q_; q_.use_nodes=True; q_.node_tree.nodes['Background'].inputs[0].default_value=(.0015,.002,.004,1); rn=random.Random(5)
    R_=3.05; ce=Vector((.15,2.3,-2.05)); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=256,v_segments=128,radius=R_)
    m=mat('d_earth',(1,1,1,1),.55); t=m.node_tree; A=t.nodes.new; L=t.links; p_=t.nodes['Principled BSDF']; co=A('ShaderNodeTexCoord')
    def tx(f,cs=None): i=A('ShaderNodeTexImage'); i.image=bpy.data.images.load(OS_.path.abspath(f)); i.projection='SPHERE' if 0 else 'FLAT'; i.interpolation='Cubic'; (setattr(i.image.colorspace_settings,'name',cs) if cs else 0); return i
    se=A('ShaderNodeSeparateXYZ'); L.new(co.outputs['Object'],se.inputs[0]); nr_=A('ShaderNodeVectorMath'); nr_.operation='NORMALIZE'; L.new(co.outputs['Object'],nr_.inputs[0]); L.new(nr_.outputs[0],se.inputs[0]); at_=A('ShaderNodeMath'); at_.operation='ARCTAN2'; L.new(se.outputs['Y'],at_.inputs[0]); L.new(se.outputs['X'],at_.inputs[1]); u_=A('ShaderNodeMath'); u_.operation='MULTIPLY_ADD'; u_.inputs[1].default_value=1/(2*math.pi); u_.inputs[2].default_value=.5; L.new(at_.outputs[0],u_.inputs[0]); as_=A('ShaderNodeMath'); as_.operation='ARCSINE'; L.new(se.outputs['Z'],as_.inputs[0]); v_=A('ShaderNodeMath'); v_.operation='MULTIPLY_ADD'; v_.inputs[1].default_value=1/math.pi; v_.inputs[2].default_value=.5; L.new(as_.outputs[0],v_.inputs[0]); cb=A('ShaderNodeCombineXYZ'); L.new(u_.outputs[0],cb.inputs[0]); L.new(v_.outputs[0],cb.inputs[1])
    day,nig,clo,wtr=tx('s3/t/teamD-nasa-day.jpg'),tx('s3/t/teamD-nasa-day.jpg'),tx('s3/t/teamD-cloudp.png','Non-Color'),tx('s3/t/teamD-nasa-water.png','Non-Color')
    for i in(day,nig,clo,wtr): L.new(cb.outputs[0],i.inputs[0])
    mx=A('ShaderNodeMix'); mx.data_type='RGBA'; cq=A('ShaderNodeMapRange'); cq.inputs[1].default_value=.12; cq.inputs[2].default_value=.95; cq.inputs[4].default_value=.85; L.new(clo.outputs[0],cq.inputs[0]); L.new(cq.outputs[0],mx.inputs[0]); L.new(day.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=(.85,.90,.95,1); L.new(mx.outputs[2],p_.inputs['Base Color']); mr=A('ShaderNodeMapRange'); mr.inputs[3].default_value=.75; mr.inputs[4].default_value=.28; L.new(wtr.outputs[0],mr.inputs[0]); L.new(mr.outputs[0],p_.inputs['Roughness'])
    ge=A('ShaderNodeNewGeometry'); dt=A('ShaderNodeVectorMath'); dt.operation='DOT_PRODUCT'; sd=Vector((-.72,.10,.52)).normalized(); dt.inputs[1].default_value=sd; L.new(ge.outputs['True Normal'],dt.inputs[0]); nm=A('ShaderNodeMapRange'); nm.inputs[1].default_value=.10; nm.inputs[2].default_value=-.22; nm.inputs[3].default_value=0; nm.inputs[4].default_value=.05; L.new(dt.outputs['Value'],nm.inputs[0]); hv=A('ShaderNodeMix'); hv.data_type='RGBA'; hv.blend_type='MULTIPLY'; hv.inputs[0].default_value=1; L.new(nig.outputs[0],hv.inputs[6]); hv.inputs[7].default_value=(.4,.6,1,1); L.new(hv.outputs[2],p_.inputs['Emission Color']); L.new(nm.outputs[0],p_.inputs['Emission Strength'])
    bp=A('ShaderNodeBump'); bp.inputs['Distance'].default_value=.02; L.new(cq.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],p_.inputs['Normal'])
    E_=obj('d_ea',bm,[m]); E_.location=ce; E_.rotation_euler=(math.radians(-38),math.radians(8),math.radians(150)) # which side looks at us
    am=bpy.data.materials.new('d_atm'); am.use_nodes=True; t=am.node_tree; t.nodes.clear(); A=t.nodes.new; lw=A('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; rp=A('ShaderNodeValToRGB'); e_=rp.color_ramp.elements; e_[0].position=.0; e_[0].color=(0,0,0,1); e_[1].position=1; e_[1].color=(0,0,0,1); k=rp.color_ramp.elements.new(.80); k.color=(.10,.34,1,1); k=rp.color_ramp.elements.new(.55); k.color=(.01,.05,.22,1); em=A('ShaderNodeEmission'); g2=A('ShaderNodeNewGeometry'); d2=A('ShaderNodeVectorMath'); d2.operation='DOT_PRODUCT'; d2.inputs[1].default_value=sd; mr2=A('ShaderNodeMapRange'); mr2.inputs[1].default_value=-.35; mr2.inputs[2].default_value=.7; mr2.inputs[3].default_value=.15; mr2.inputs[4].default_value=2.4; tr=A('ShaderNodeBsdfTransparent'); ad=A('ShaderNodeAddShader'); ou=A('ShaderNodeOutputMaterial'); L=t.links; L.new(lw.outputs['Facing'],rp.inputs[0]); L.new(rp.outputs[0],em.inputs[0]); L.new(g2.outputs['Normal'],d2.inputs[0]); L.new(d2.outputs['Value'],mr2.inputs[0]); L.new(mr2.outputs[0],em.inputs[1]); L.new(em.outputs[0],ad.inputs[0]); L.new(tr.outputs[0],ad.inputs[1]); L.new(ad.outputs[0],ou.inputs[0])
    bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=192,v_segments=96,radius=R_*1.035); o=obj('d_at',bm,[am]); o.location=ce; o.visible_shadow=False; o.visible_diffuse=False
    st=[]
    for _ in range(1500): y=rn.uniform(28,40); st.append((rn.uniform(-.24,.24)*(y+6),y,1+rn.uniform(-.30,.34)*(y+6),.008+.030*rn.random()**8))
    dots(st,shine((1,.97,.9,1),2.4),1)
    bd=mat('d_sbd',(.75,.74,.70,1),.3,.9); pn=mat('d_spn',(.02,.05,.16,1),.12,.3,Coat_Weight=1); gf=mat('d_gf',hexc('#e0a63a'),.22,1)
    def sat(): # a flat body and one long wing
        g=bpy.data.objects.new('d_sat',None); C.objects.link(g); box_(.42,.22,.028,(0,0,0),bd,.006,g); [box_(.085,.16,.010,(-.15+i*.10,0,-.018),gf if i%2 else mat('d_w',(.8,.8,.8,1),.4),.002,g) for i in range(4)]; wire([(0,.11,.01),(0,.16,.05)],.008,bd).parent=g
        for i in range(8): box_(.30,.098,.006,(0,.205+i*.105,.055),pn,.001,g); box_(.31,.006,.009,(0,.153+i*.105,.055),bd,0,g)
        return g
    base=sat(); kids=list(base.children)
    def putsat(loc,rot,k):
        g=bpy.data.objects.new('s_',None); C.objects.link(g); g.location=loc; g.rotation_euler=rot; g.scale=(k,k,k)
        for c in kids: o=c.copy(); C.objects.link(o); o.parent=g
    for l_,r_,k in(((-1.05,1.5,2.40),(1.15,.25,.9),.62),((1.02,1.9,2.52),(1.05,-.5,-.55),.66),((.10,4.2,2.95),(1.2,.2,.3),.60),((-1.95,4.6,2.0),(1.1,-.3,1.2),.60),((1.16,.5,1.28),(1.2,.35,.35),.42),((.34,-3.05,.20),(.75,-.35,-.95),.20),((-.50,-2.5,-.02),(.9,.4,.6),.15),((2.3,6,2.9),(1.1,.1,-.8),.6)): putsat(l_,r_,k)
    for c in kids: c.hide_render=True
    e_=put(tape('musk',3,.6),0,0,h/2+.05,rx=13,ry=21,rz=-15)
    sun(-sd,5.2,.6,(1,.96,.90)); [notfor(spot(a_,b_,w_,(1,.95,.88),50,.8,.2),e_) for a_,b_,w_ in(((-3.2,-3.6,4.6),(-.2,2.3,2.6),1500),((3.6,-2.6,3.4),(1.4,2.3,1.6),800))]; spot((-2.8,2.0,3.2),(-.2,0,1.2),2600,(1,.86,.62),40,.7,.1); spot((2.8,2.0,1.4),(.3,0,1.1),2400,(.28,.52,1),44,.7,.25); spot((.2,2.6,-1.2),(0,0,.9),1800,(.30,.55,1),50,.8,.3)
    soft((-2.1,-4.5,2.7),(0,0,1.0),1.3,92,(1,.97,.92)); soft((2.8,-3.0,1.0),(.2,0,1),1.3,26,(.55,.75,1)); cam((.25,-6.2,1.15),(0,0,.98),50,20,(0,-.2,1),-3)
E_LIST=dict(r1=('once-upon-a-time-in-harlem',4.5,4,(46,(1,.94,.84)),-1),r2=('naza',4,-3,(46,(.94,.97,1)),1),r3=('american-doctor',4,3,(40,(1,.95,.86)),-1),r4=('musk',3,6,(40,(1,.98,.94)),-1))
for _n_,(_s,_v,_r,_k,_d) in E_LIST.items(): globals()[_n_]=_e(globals()[_n_],_s,_v,_r,_k,sink=None if _n_=='r4' else 0,side=_d)
