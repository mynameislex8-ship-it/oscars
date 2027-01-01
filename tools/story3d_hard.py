"""Worlds for the movies that are hard to picture: a real place or thing from the story, never from the title alone."""
import numpy as np
def quads(P,m,nm='q'): # P: n x 4 x 3
    P=np.asarray(P,float); n=len(P); me=bpy.data.meshes.new(nm); me.from_pydata(P.reshape(-1,3).tolist(),[],np.arange(n*4).reshape(-1,4).tolist()); o=bpy.data.objects.new(nm,me); C.objects.link(o); me.materials.append(m); return o
def field(X,Y,Z,m):
    ny,nx=Z.shape; V=np.stack([X,Y,Z],-1).reshape(-1,3); i=(np.arange(ny-1)[:,None]*nx+np.arange(nx-1)[None]).ravel(); me=bpy.data.meshes.new('f'); me.from_pydata(V.tolist(),[],np.stack([i,i+1,i+nx+1,i+nx],1).tolist()); me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool)); o=bpy.data.objects.new('f',me); C.objects.link(o); me.materials.append(m); return o
def wire(P,r,m,cyc=False):
    c=bpy.data.curves.new('w','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=3; s=c.splines.new('NURBS'); s.points.add(len(P)-1); s.order_u=4; s.use_endpoint_u=True; s.use_cyclic_u=cyc; s.resolution_u=7
    for k,p in enumerate(P): s.points[k].co=(*p,1)
    o=bpy.data.objects.new('w',c); C.objects.link(o); c.materials.append(m); return o
def pic(p,sx,sz,e): # a picture that gives its own light
    m=mat('pic',(0,0,0,1),.9); t=m.node_tree; L=t.links; A=t.nodes.new; co=A('ShaderNodeTexCoord'); se=A('ShaderNodeSeparateXYZ'); L.new(co.outputs['Object'],se.inputs[0]); cb=A('ShaderNodeCombineXYZ')
    for o,j,z in(('X','X',sx),('Z','Y',sz)): u=A('ShaderNodeMath'); u.operation='MULTIPLY_ADD'; u.inputs[1].default_value=1/z; u.inputs[2].default_value=.5; L.new(se.outputs[o],u.inputs[0]); L.new(u.outputs[0],cb.inputs[j])
    im=A('ShaderNodeTexImage'); im.image=bpy.data.images.load(OS_.path.abspath(p)); L.new(cb.outputs[0],im.inputs[0]); q=t.nodes['Principled BSDF']; L.new(im.outputs[0],q.inputs['Emission Color']); q.inputs['Emission Strength'].default_value=e; return m
def h1(): # All of a Sudden: the letters they wrote, caught by a gust
    skyb([(-.5,'#3a2f63'),(-.05,'#8a6aa8'),(.06,'#f0a7bd'),(.22,'#8f8fd0'),(.6,'#3e4f9a'),(1,'#232c62')],.85,1.2); rn=random.Random(5); M_=[]
    for n in range(3): M_.append(printed(f'le{n}',f's3/t/letter{n}.png','X',.44,.61,rough=.8,wear=0))
    me=[]
    for k in range(9):
        bm=bmesh.new(); G=[[None]*13 for _ in range(17)]; a,b,c_=rn.uniform(-.16,.16),rn.uniform(-.14,.14),rn.uniform(-.1,.1)
        for j in range(17):
            for i in range(13): u,v=i/12-.5,j/16-.5; G[j][i]=bm.verts.new((u*.44,a*(2*u)**2+b*(2*v)**2+c_*4*u*v+.02*math.sin(7*u+k),v*.61))
        for j in range(16):
            for i in range(12): bm.faces.new((G[j][i],G[j][i+1],G[j+1][i+1],G[j+1][i]))
        o=obj('pg',bm,[M_[k%3]]); me.append(o.data); C.objects.unlink(o)
    n=0
    while n<330:
        t=rn.random(); a=t*17+rn.gauss(0,.35); q=(.95+.75*t**1.2)+rn.gauss(0,.20); x,y,z=q*math.cos(a)*1.05,q*math.sin(a)*1.15,-1.3+5.6*t+rn.gauss(0,.12)
        if y<.25 and abs(x)<.92 and -.02<z<2.12: 
            n+=.25; continue
        o=bpy.data.objects.new('pg',rn.choice(me)); C.objects.link(o); o.location=(x,y,z); o.rotation_euler=(rn.uniform(-1.3,1.3),rn.uniform(-1,1),a+math.pi/2+rn.gauss(0,.7)); s_=rn.uniform(.62,1.05); o.scale=(s_,)*3; n+=1
    put(tape('all-of-a-sudden',4.5,.735),.02,0,h/2+.1,rx=6,ry=-9,rz=18); sun((.5,-.85,-.10),2.6,2,(1,.62,.66)); area((-2.8,-4.6,3),(0,0,1),2.8,190,(1,.95,.93)); area((3,-3.5,-.5),(0,0,1),2,60,(1,.65,.75)); cam((.2,-7.2,.55),(.02,0,1.16),64,3.5,(0,-.3,1),-6)
def h2(): # Possible Love: four strangers, four trails that cross at the tape
    skyb([(-.2,'#0a1420'),(0,'#3b6f9a'),(.14,'#2a5580'),(.5,'#12284a'),(1,'#081226')],1.25,1.1); rn=random.Random(2); x=np.linspace(-5,5,1150); y=np.linspace(-5.2,5,1150); X,Y=np.meshgrid(x,y); Z=.05*np.sin(X*1.1+.6*Y)+.045*np.sin(Y*1.5-X*.5+1)+.010*np.sin(9*X+4*Y+2*np.sin(2*Y))+.008*np.sin(13*Y-5*X+1.5*np.sin(3*X)); nr=np.random.default_rng(1); Z+=nr.standard_normal(Z.shape)*.0016
    def foot(cx,cy,a,sd,L_=.25):
        dx,dy=X-cx,Y-cy; u=dx*math.cos(a)+dy*math.sin(a); v=(-dx*math.sin(a)+dy*math.cos(a))*sd; m=(np.abs(u)<.3)&(np.abs(v)<.2)
        so=np.hypot((u-.055)/.088,(v-.004)/.050); he=np.hypot((u+.085)/.050,v/.040); w=np.hypot((u+.01)/.09,(v+.006)/.030); d=np.minimum(np.minimum(so,he),w); Z[m]+=(-.050*np.clip(1.25-d,0,.45)/.45+.016*np.exp(-((d-1.42)/.20)**2))[m]
    for (ax,ay),(bx,by),bend in(((-2.1,-4.6),(-.42,-.55),.35),((2.3,-4.9),(.50,-.50),-.4),((-3.9,2.9),(-.72,.38),-.3),((3.9,3.3),(.75,.40),.35)):
        n_=int(math.hypot(ax-bx,ay-by)/.235); 
        for i in range(n_+1):
            t=i/n_; px,py=ax+(bx-ax)*t,ay+(by-ay)*t; nx,ny=-(by-ay),bx-ax; l=math.hypot(nx,ny); o_=bend*math.sin(math.pi*t); d=math.atan2(by-ay+bend*math.pi*math.cos(math.pi*t)*ny/l,bx-ax+bend*math.pi*math.cos(math.pi*t)*nx/l); sd=1 if i%2 else -1; foot(px+nx/l*o_-sd*.072*math.sin(d),py+ny/l*o_+sd*.072*math.cos(d),d+sd*.10,sd)
    field(X,Y,Z,bump(mat('sd',hexc('#a9a597'),.95,Specular_IOR_Level=.1),260,.003,3)); put(tape('possible-love',4,.63),0,0,h/2-.05,rx=-3,ry=3,rz=17)
    N=190000; nr=np.random.default_rng(3); B=[(rn.uniform(-9,9),rn.uniform(5.2,8.5),rn.uniform(.4,5.6)**1.0,rn.uniform(.7,1.5)) for _ in range(150)]; B=np.array([b for b in B if b[2]<(1.9 if b[0]<-.3 else 1.9+.95*min(2.2,b[0]+.3))+rn.uniform(-.5,.3)]); k=nr.integers(0,len(B),N); dv=nr.standard_normal((N,3)); dv/=np.linalg.norm(dv,axis=1)[:,None]; P=B[k,:3]+dv*(B[k,3]*nr.uniform(.72,1.05,N))[:,None]; a=nr.standard_normal((N,3)); a/=np.linalg.norm(a,axis=1)[:,None]; b=np.cross(a,nr.standard_normal((N,3))); b/=np.linalg.norm(b,axis=1)[:,None]; s=nr.uniform(.035,.085,N)[:,None]; quads(np.stack([P-a*s,P-b*s*.45,P+a*s,P+b*s*.45],1),mat('lf',hexc('#1d4a38'),.6)); 
    G=9000; gx=nr.uniform(-8,8,G); gy=nr.uniform(3.4,5.4,G); hh=nr.uniform(.18,.62,G); lx=nr.normal(0,.10,G); w_=.010; quads(np.stack([np.stack([gx-w_,gy,0*gx-.05],1),np.stack([gx+w_,gy,0*gx-.05],1),np.stack([gx+lx+.002,gy,hh],1),np.stack([gx+lx-.002,gy,hh],1)],1),mat('gs',hexc('#39583f'),.8))
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96,ring_count=48,radius=1.9,location=(-3.6,42,6.3)); q=bpy.context.object; q.data.materials.append(shine((1,.96,.86,1),3.2)); q.visible_shadow=False; [setattr(p,'use_smooth',True) for p in q.data.polygons]
    sun((.42,-.55,-.34),3.4,1.5,(.66,.80,1)); area((-2.6,-4.4,3.2),(0,0,.9),2.2,210,(1,.94,.86)); area((3,2.5,3),(0,0,.9),1.6,150,(.55,.75,1)); cam((.35,-6.9,2.75),(.0,.2,1.10),56,roll=-3)
def h3(): # NAZA: filmed from a rooftop at night; one window is lit. Plain white stars, no gold
    _m['foil']=mat('chalk',(.80,.80,.77,1),.9); _m['pap']=mat('chp',(.05,.05,.05,1),.9); skyb([(-.2,'#05070a'),(0,'#232c36'),(.25,'#10161e'),(1,'#05070b')],1.5,.35); rn=random.Random(7); co=bump(mat('co',hexc('#4b4f52'),.95,Specular_IOR_Level=.1),7,.02,8); dk=mat('dkw',(.006,.007,.009,1),.12); fr=mat('frm',hexc('#2b2e30'),.7); warm=shine((1,.66,.30,1),2.6)
    wb=box_(13,.3,13,(0,7.15,4.0),co,0)
    for r_ in range(9):
        for c_ in range(-5,6):
            x,z=c_*1.16+.1,-.8+r_*1.28; lit=(c_,r_)==(1,5); box_(.66,.06,.84,(x,6.985,z),warm if lit else dk,0); box_(.80,.16,.07,(x,6.95,z-.47),fr,.01); box_(.80,.10,.06,(x,6.95,z+.45),fr,.01); [box_(.06,.10,.92,(x+s_*.37,6.95,z),fr,.01) for s_ in(-1,1)]; box_(.04,.08,.84,(x,6.95,z),fr,.0)
            if not lit and rn.random()<.45: box_(.66,.05,.84*rn.uniform(.2,.7),(x,6.96,z+.20),mat('sh%d%d'%(r_,c_+5),hexc('#565b5e'),.8),.0)
            if rn.random()<.18: box_(.42,.26,.28,(x+.05,6.85,z-.66),fr,.03)
    box_(14,1.5,.5,(0,.25,-.25),co,.03); gl=bpy.data.lights.new('p','AREA'); gl.energy=130; gl.size=.7; gl.color=(1,.66,.34); o=bpy.data.objects.new('p',gl); C.objects.link(o); o.location=(1.26,6.7,5.6); o.rotation_euler=(Vector((0,0,1))-Vector(o.location)).to_track_quat('-Z','Y').to_euler()
    st=mat('stl',hexc('#6b7075'),.45,.8)
    for x,y,hh in((-1.75,1.5,2.9),(1.95,1.9,2.2)):
        box_(.035,.035,hh,(x,y,hh/2),st,0)
        for k in range(5): q=box_(.62-.07*k,.014,.014,(x,y,hh-.12-.13*k),st,0); q.rotation_euler=(0,0,.5)
    wire([(-1.75,1.5,2.5),(-.6,1.7,2.12),(.7,1.8,1.95),(1.95,1.9,2.05)],.007,mat('wr',(.01,.01,.01,1),.6)); wire([(-7,2.2,3.3),(-2,2.2,2.75),(2,2.2,2.95),(7,2.2,3.8)],.008,mat('wr2',(.01,.01,.01,1),.6))
    area((-5,1.5,7),(0.5,7,4.2),3,520,(.55,.70,1)); put(tape('naza',5,.21),0,.02,h/2,rx=-3,rz=17); sun((-.9,.3,-.5),.0001); area((-2.6,-4.0,3.4),(0,0,1),2.0,175,(.84,.92,1)); area((3.4,-1.2,2.4),(0,0,.9),1.4,26,(1,.72,.45)); cam((.35,-6.3,.95),(.05,0,1.42),50,roll=0)
def h4(): # Tangles: the thread runs away with her memory; only the stars and one thread keep their colour
    sweep('#dcdcdc',4.2); rn=random.Random(12); ink=mat('ink',(.012,.012,.012,1),.55,Sheen_Weight=.4); red=mat('red',hexc('#d8a11f'),.5); e=put(tape('tangles',3.5,.775),0,0,h/2+.34,rx=-4,ry=8,rz=17)
    def out(p):
        x,y,z=p
        if y<.2 and abs(x-.02)<.86 and .22<z<2.45: k=.95/max(.05,abs(x)) if z<1.9 else 1; x=x*k if z<1.9 else x; y=y if z<1.9 else .3; 
        return (x,y,max(.03,z))
    def clear(P):
        "fine steps along the thread; in front of the cover it swings behind the tape"
        R2=[]
        for k in range(len(P)-1):
            p0,p1,p2,p3=[Vector(P[max(0,min(len(P)-1,k+j))]) for j in(-1,0,1,2)]; n=max(3,int((p2-p1).length/.10))
            for q in range(n): t=q/n; v=.5*((2*p1)+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(3*p1-p0-3*p2+p3)*t**3); R2.append(v)
        for v in R2:
            a_=max(0,min(1,(1.55-abs(v.x))/.62)); a_=a_*a_*(3-2*a_); b_=max(0,min(1,(v.z-.16)/.22)); v.y=v.y+(max(v.y,.5)-v.y)*a_*b_; v.z=max(.03,v.z)
        return [tuple(v) for v in R2]
    for i in range(70):
        a=rn.uniform(0,6.28); P=[]; z=rn.uniform(.05,2.6)*rn.random()**.5; q=rn.uniform(.9,1.7); da=rn.choice((-1,1))*rn.uniform(.5,1.0)
        for k in range(rn.randint(9,20)): a+=da*rn.uniform(.4,1.5); q=min(2.3,max(.72,q+rn.gauss(0,.30))); z=min(3.1,max(.03,z+rn.gauss(-.06,.34))); P.append(out((q*math.cos(a)*(1-.10*z),q*math.sin(a)*.85,z)))
        wire(clear(P),rn.choice((.010,.014,.019,.025)),ink)
    for i in range(46): # the heap on the floor
        a=rn.uniform(0,6.28); P=[]
        for k in range(14): a+=rn.uniform(.3,1.4); q=rn.uniform(.3,2.5); P.append((q*math.cos(a)*1.0,q*math.sin(a)*.8-.15,abs(rn.gauss(0,.13))*(1.6-.5*q if q<2 else .6)+.02))
        wire(clear(P),rn.choice((.012,.017,.023)),ink)
    d=e['d']/2
    def on(x,z,o=.035): return e.matrix_basis@Vector((x,-d-o,z))
    for A_,B_ in(((-.95,.62),(.95,.90)),((-.95,-.10),(.95,-.24))):
        P=[(-1.5,.7,1.6)]+[tuple(on(A_[0]+(B_[0]-A_[0])*t/6,A_[1]+(B_[1]-A_[1])*t/6+.05*math.sin(t*2),.035 if 0<t<6 else -.05)) for t in range(7)]+[(1.5,.7,1.5)]; wire(P,.018,ink)
    P=[tuple(on(.62,.55,-.1)),(1.1,-.5,1.9),(.95,-.9,.8),(1.3,-1.3,.10),(.5,-1.7,.03),(-.3,-1.45,.03),(-.75,-1.9,.03),(-.1,-2.4,.03),(.45,-2.9,.03),(.1,-4.2,.03)]; wire(P,.022,red)
    world(.6); sun((-.55,.7,-.6),2.1,1.2,(1,1,1)); area((-3,-5,4),(0,0,1),3,120); cam((.25,-8.4,1.7),(.0,0,1.38),70,roll=-4)
def h5(): # Artificial: he is fired; his things are in a box on the long table, the city below
    world(.16,(.7,.6,.9)); rn=random.Random(9); tb=mat('tb',hexc('#1c1412'),.10,Coat_Weight=.8); box_(4.6,9,.10,(0,2.4,-.05),tb,.03); bay=box_(16,.02,9.6,(1.2,13,3.1),pic('s3/t/bay.png',16,9.6,1.5),0); fm=mat('fm',(.01,.01,.012,1),.35)
    for x in(-4.6,-1.55,1.5,4.55): box_(.12,.2,11,(x,8,3),fm,.01)
    box_(14,.2,.14,(0,8,3.7),fm,.01); box_(14,8,.06,(0,4,-1.9),mat('flr',hexc('#2a2130'),.5),0)
    kb=mat('kraft',hexc('#b98748'),.9,Specular_IOR_Level=.15); bump(kb,120,.003,4); W2,D2,H2=1.95,1.35,.98
    for x,y,a,b in((0,-D2/2,W2,.035),(0,D2/2,W2,.035),(-W2/2,0,.035,D2),(W2/2,0,.035,D2)): box_(a,b,H2,(x,y,H2/2+.005),kb,.008)
    box_(W2,D2,.02,(0,0,.02),kb,0)
    for s_ in(-1,1): o=box_(.56,D2,.03,(s_*(W2/2+.20),0,H2-.16),kb,.006); o.rotation_euler=(0,math.radians(s_*52),0)
    o=box_(W2,.5,.03,(0,-D2/2-.15,H2-.20),kb,.006); o.rotation_euler=(math.radians(63),0,0); lt=box_(.44,.02,.15,(0,-D2/2-.022,.42),fm,.07)
    put(tape('artificial',2.5,.50),-.12,-.10,H2/2+h/2+.34,rx=-7,ry=-6,rz=15)
    pot=mat('pot',(.85,.83,.78,1),.35); lathe([(0,0),(.17,0),(.23,.36),(.215,.37),(.16,.05),(0,.05)],pot,(.66,.30,.72)); gr=mat('gr',hexc('#2f6b3c'),.45,Coat_Weight=.2); Q=[]
    for i in range(34):
        a=rn.uniform(0,6.28); L_=rn.uniform(.45,.95); b=rn.uniform(.25,1.0); w_=rn.uniform(.022,.040); pv=None
        for t in np.linspace(0,1,9): r_=L_*b*t**1.4; z=1.05+L_*(t-.50*b*t*t); ww=w_*math.sin(math.pi*min(.98,t*.9+.1)); c_=(.66+r_*math.cos(a),.30+r_*math.sin(a),z); l=(c_[0]-ww*math.sin(a),c_[1]+ww*math.cos(a),z); r2=(c_[0]+ww*math.sin(a),c_[1]-ww*math.cos(a),z); Q.append([pv[0],pv[1],r2,l]) if pv else None; pv=(l,r2)
    quads(Q,gr)
    sil=mat('sil',(.6,.6,.62,1),.25,1); wht=mat('wt',(.85,.85,.85,1),.3); wire([(-.78,.35,.7),(-.80,.35,1.5),(-.70,.33,1.95),(-.42,.25,2.18)],.018,sil); lathe([(0,.16),(.05,.16),(.17,-.06),(.165,-.065),(.04,.14)],mat('lmp',hexc('#c2412d'),.35,Coat_Weight=.4),(0,0,0)).matrix_world=Matrix.Translation((-.36,.22,2.14))@Matrix.Rotation(math.radians(-38),4,'Y')
    lathe([(0,0),(.145,0),(.15,.02),(.15,.33),(.142,.335),(.138,.03),(0,.03)],wht,(1.02,-1.25,0)); wire([(1.16,-1.25,.27),(1.27,-1.25,.27),(1.28,-1.25,.10),(1.16,-1.25,.08)],.018,wht); lathe([(0,.27),(.139,.27)],mat('cof',hexc('#2a1206'),.1),(1.02,-1.25,0))
    ch=mat('ch',(.014,.014,.016,1),.5); 
    for x,y,rz in((-3.05,1.2,90),(-3.05,3.4,84),(-3.05,5.4,92),(3.05,2.6,-90),(3.05,4.6,-84)):
        g=bpy.data.objects.new('g',None); C.objects.link(g); g.location=(x,y,0); g.rotation_euler=(0,0,math.radians(rz)); box_(1.0,.12,1.5,(0,.42,.75),ch,.06,g,5); box_(1.0,.95,.14,(0,0,-.32),ch,.06,g,5)
    area((-2.4,-4.4,3.6),(0,0,1.2),2.0,210,(1,.93,.86)); area((3.2,-2.5,2),(0,0,1.2),1.6,50,(.75,.65,1)); sun((.35,-.8,-.25),1.3,2,(1,.60,.55)); cam((.55,-6.9,2.35),(.02,0,1.36),52,3.2,(0,-.6,1.2),4)
