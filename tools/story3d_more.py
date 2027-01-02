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
def facets(R_,nu,nv,m,loc,jit=.012): # a mirror ball: every little mirror sits a bit crooked
    rn=random.Random(3); P=[]
    for j in range(nv):
        t0,t1=math.pi*(j+.06)/nv,math.pi*(j+.94)/nv; k=max(4,int(nu*math.sin((t0+t1)/2)))
        for i in range(k):
            a0,a1=2*math.pi*(i+.05)/k,2*math.pi*(i+.95)/k; w1,w2=rn.gauss(0,jit),rn.gauss(0,jit); q=[]
            for t,a,e in((t0,a0,w1),(t0,a1,-w1),(t1,a1,-w2),(t1,a0,w2)): r_=R_*(1+e); q.append((loc[0]+r_*math.sin(t)*math.cos(a),loc[1]+r_*math.sin(t)*math.sin(a),loc[2]+r_*math.cos(t)))
            P.append(q[::-1])
    quads(P,m,'mirrors'); bm=bmesh.new(); bmesh.ops.create_uvsphere(bm,u_segments=48,v_segments=24,radius=R_*.965); o=obj('core',bm,[mat('core',(.02,.02,.022,1),.5)]); o.location=loc
def beam(a,b,r0,r1,col,e): # light you can see in the haze
    a,b=Vector(a),Vector(b); L_=(b-a).length; bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=False,segments=64,radius1=r0,radius2=r1,depth=L_); m=bpy.data.materials.new('bm'); m.use_nodes=True; t=m.node_tree; A=t.nodes.new; out=[n for n in t.nodes if n.type=='OUTPUT_MATERIAL'][0]; tr=A('ShaderNodeBsdfTransparent'); em=A('ShaderNodeEmission'); em.inputs[0].default_value=hexc(col); em.inputs[1].default_value=e; lw=A('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.35; iv=A('ShaderNodeMath'); iv.operation='SUBTRACT'; iv.inputs[0].default_value=1; t.links.new(lw.outputs['Facing'],iv.inputs[1]); pw=A('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=2.2; t.links.new(iv.outputs[0],pw.inputs[0]); mu=A('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=.17; t.links.new(pw.outputs[0],mu.inputs[0]); mx=A('ShaderNodeMixShader'); t.links.new(mu.outputs[0],mx.inputs[0]); t.links.new(tr.outputs[0],mx.inputs[1]); t.links.new(em.outputs[0],mx.inputs[2]); t.links.new(mx.outputs[0],out.inputs[0]); o=obj('beam',bm,[m]); o.location=(a+b)/2; o.rotation_euler=(b-a).to_track_quat('Z','Y').to_euler(); o.visible_shadow=False; return o
def haze(x,y,z,loc,dens,col=(1,1,1),an=.35,noise=0): # air you can see
    bm=bmesh.new(); bmesh.ops.create_cube(bm,size=1); bmesh.ops.scale(bm,vec=(x,y,z),verts=bm.verts); m=bpy.data.materials.new('hz'); m.use_nodes=True; t=m.node_tree; A=t.nodes.new; out=[n for n in t.nodes if n.type=='OUTPUT_MATERIAL'][0]; [t.nodes.remove(n) for n in list(t.nodes) if n.type=='BSDF_PRINCIPLED']; v=A('ShaderNodeVolumeScatter'); v.inputs['Color'].default_value=(*col,1); v.inputs['Density'].default_value=dens; v.inputs['Anisotropy'].default_value=an
    if noise: nz=A('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=noise; nz.inputs['Detail'].default_value=5; co=A('ShaderNodeTexCoord'); t.links.new(co.outputs['Object'],nz.inputs['Vector']); mr=A('ShaderNodeMapRange'); mr.inputs[1].default_value=.38; mr.inputs[2].default_value=.68; mr.inputs[3].default_value=dens*.15; mr.inputs[4].default_value=dens*2.2; t.links.new(nz.outputs[0],mr.inputs[0]); t.links.new(mr.outputs[0],v.inputs['Density'])
    t.links.new(v.outputs[0],out.inputs['Volume']); o=obj('haze',bm,[m],False); o.location=loc; S.cycles.volume_step_rate=2; S.cycles.volume_max_steps=128; S.cycles.volume_bounces=1; return o
def notfor(l,e): # this lamp leaves the tape alone: what the flowers need would wash out the cover
    c=bpy.data.collections.new('notfor'); [c.objects.link(o) for o in [e]+list(e.children_recursive)]
    for o in c.collection_objects: o.light_linking.link_state='EXCLUDE'
    l.light_linking.receiver_collection=c; return l
def spot(a,b,e,col,ang=16,bl=.25,r=.05):
    l=bpy.data.lights.new('sp','SPOT'); l.energy=e; l.color=col if not isinstance(col,str) else hexc(col)[:3]; l.spot_size=math.radians(ang); l.spot_blend=bl; l.shadow_soft_size=r; o=bpy.data.objects.new('sp',l); C.objects.link(o); o.location=a; o.rotation_euler=(Vector(b)-Vector(a)).to_track_quat('-Z','Y').to_euler(); return o
def g1(): # Club Kid: the floor at four in the morning; the light of the poster comes through the smoke behind the tape
    world(.012,(.5,.4,.8)); rn=random.Random(6); fl=mat('fl',(.055,.048,.066,1),.13,Coat_Weight=.18,Coat_Roughness=.32); t=fl.node_tree; nz=t.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=1.7; nz.inputs['Detail'].default_value=7; mr=t.nodes.new('ShaderNodeMapRange'); mr.inputs[3].default_value=.20; mr.inputs[4].default_value=.46; co=t.nodes.new('ShaderNodeTexCoord'); t.links.new(co.outputs['Object'],nz.inputs['Vector']); t.links.new(nz.outputs[0],mr.inputs[0]); t.links.new(mr.outputs[0],t.nodes['Principled BSDF'].inputs['Roughness'])
    box_(30,30,.1,(0,6,-.105),fl,0); wl=mat('wl',(.02,.016,.026,1),.7); box_(30,.2,12,(0,12,5),wl,0)
    haze(13,13.5,7.5,(0,4.9,3.9),.075,an=.5,noise=.55)
    RAY=['#ffd21f','#ff8a2a','#ff4f4a','#ff3fa4','#b04bff','#4a5cff','#19c9a4','#ffd21f','#ff6a3d']
    for k,c in enumerate(RAY): # a fan that opens behind the tape
        a=math.radians(-74+k*18.5); spot((.10+.32*math.sin(a),4.4,1.15+.25*math.cos(a)),(6.5*math.sin(a)*.72,-1.4,1.15+5.6*math.cos(a)),13000,c,17,.45,.03)
    tr=mat('tr',(.02,.02,.022,1),.4,.6)
    for z in(4.15,4.45): box_(12,.05,.05,(0,3.2,z),tr,0)
    for k in range(24): o=box_(.03,.03,.44,(-6+k*.52,3.2,4.3),tr,0); o.rotation_euler=(0,.8 if k%2 else -.8,0)
    facets(.60,68,34,mat('mir',(.95,.95,.98,1),.035,1),(.04,1.25,2.26),.0045); box_(.012,.012,2,(.04,1.25,3.8),tr,0)
    for x_,c_,e_ in((-2.3,'#ff3fa4',26),(2.3,'#ffb01f',26),(0,'#7a5bff',20)): q_=area((x_,-.9,3.5),(.04,1.25,2.3),.7,e_,hexc(c_)[:3]); q_.visible_glossy=True
    RC=['#ffd21f','#ff7a2e','#ff2f97','#9a3bff','#3a55ff','#12c79c']; N_=18; RR=[0,.34,.74,1.20,1.74,2.38,3.14,4.05,5.15,6.5,8.2]; GL={}
    pt=lambda r_,k: (r_*math.cos(k*6.28318/N_),r_*math.sin(k*6.28318/N_))
    for a_ in range(len(RR)-1): # one ring, one colour; the glass between is dark
        o0=(a_%2)*.5; dim=max(.10,1-.10*a_)
        for k in range(N_):
            for w_,tri in enumerate(([(RR[a_],k+o0),(RR[a_],k+1+o0),(RR[a_+1],k+.5+o0)],[(RR[a_+1],k-.5+o0),(RR[a_+1],k+.5+o0),(RR[a_],k+o0)])):
                if a_==0 and w_==0: continue
                P=[pt(*q) for q in tri]; cx_,cy_=sum(q[0] for q in P)/3,sum(q[1] for q in P)/3; key_=RC[a_%6] if w_==1 else 'd'+RC[(a_+1)%6]; V,F,A_=GL.setdefault(key_,([],[],[])); sh=lambda q,f: (cx_+(q[0]-cx_)*f,cy_+(q[1]-cy_)*f); L_=math.hypot(P[0][0]-cx_,P[0][1]-cy_); f=max(.6,1-.024/max(.05,L_)); b0=len(V); u_=dim*(1 if w_==1 else .13)
                V.append((cx_,cy_,.004)); A_.append(u_)
                for q in P: V.append((*sh(q,f*.9),.004)); A_.append(u_*.72)
                for q in P: V.append((*sh(q,f),-.006)); A_.append(u_*.2)
                for e in range(3): n_=(e+1)%3; F+=[(b0,b0+1+e,b0+1+n_),(b0+1+e,b0+4+e,b0+4+n_,b0+1+n_)]
    g=bpy.data.objects.new('floor',None); C.objects.link(g); g.rotation_euler=(0,0,math.radians(-5)); g.location=(.10,-2.7,0)
    for q,(V,F,A_) in GL.items():
        C0=q[1:] if q[0]=='d' else q
        d=bpy.data.meshes.new('gl'); d.from_pydata(V,[],F); at=d.attributes.new('lit','FLOAT','POINT'); at.data.foreach_set('value',A_); o=bpy.data.objects.new('gl',d); C.objects.link(o); o.parent=g; m=mat('gls'+q,tuple(v*.07 for v in hexc(C0)[:3])+(1,),.16,Coat_Weight=.7,Coat_Roughness=.07); t=m.node_tree; n_=t.nodes.new('ShaderNodeAttribute'); n_.attribute_name='lit'; mr=t.nodes.new('ShaderNodeMapRange'); mr.inputs[3].default_value=.0; mr.inputs[4].default_value=.50; t.links.new(n_.outputs['Fac'],mr.inputs[0]); p_=t.nodes['Principled BSDF']; p_.inputs['Emission Color'].default_value=hexc(C0); t.links.new(mr.outputs[0],p_.inputs['Emission Strength']); d.materials.append(m)
    e_=put(tape('club-kid',4,.6),0,0,h/2,rz=-19)
    soft((-2.4,-4.4,3.0),(0,0,1),1.8,230,(1,.95,.92)); soft((2.8,-2.8,1.4),(0,0,.9),1.2,30,hexc('#ff5fb0')[:3]); cam((.25,-6.2,.95),(0,0,1.0),50,roll=-3)
def cloth(P0,P1,z0,z1,pinch,m,n=180,k=60): # a curtain tied to the side
    V=[]
    for j in range(k+1):
        t=j/k; z=z1+(z0-z1)*t; pu=math.exp(-((t-.60)/.16)**2); row=[]
        for i in range(n+1):
            u=i/n; w_=1-pinch*pu-.10*pinch*t; x=P0[0]+(P1[0]-P0[0])*u*w_; row.append((x,P0[1]+.085*math.sin(u*math.pi*17+.5*math.sin(t*4))*(1-.25*pu)+.03*math.sin(u*9+t*3),z))
        V.append(row)
    a=np.array(V); return field(a[...,0],a[...,1],a[...,2],m)
def drape(x0,x1,y,z0,z1,tie,m,seed,nx=420,nz=150): # a heavy curtain that hangs from nowhere, held to the side by a cord
    V=[]; xo,xi=x0,x1
    for j in range(nz+1):
        t=j/nz; z=z1+(z0-z1)*t; g=math.exp(-((t-tie)/.13)**2); op=1-.16*t; w_=(1-.47*g)*op+.10*max(0,t-tie)/(1-tie)*(1 if t>tie else 0); row=[]
        for i in range(nx+1):
            u=i/nx; f=.5*math.sin(u*math.pi*23+seed+.7*math.sin(t*3+u*4))+.22*math.sin(u*math.pi*51+2*t+seed); row.append((xo+(xi-xo)*u*w_,y+f*(.17-.09*g)+.10*math.sin(u*5+t*2.5+seed),z-.34*g*u+.03*math.sin(u*math.pi*23+seed)*t))
        V.append(row)
    a=np.array(V); return field(a[...,0],a[...,1],a[...,2],m)
def deadtree(x,y,h_,m,rn): # what the shells left
    def grow(p,d,L,r_,lv):
        P=[tuple(p)]; q=Vector(p); v=Vector(d)
        for _ in range(5): v=(v+Vector((rn.gauss(0,.13),rn.gauss(0,.08),rn.gauss(.02,.06)))).normalized(); q=q+v*L/5; P.append(tuple(q))
        c=wire(P,r_,m); c.data.splines[0].points[-1].radius=.35; n=len(P)
        for k in range(n): c.data.splines[0].points[k].radius=1-.62*k/(n-1)
        if lv<3:
            for _ in range(rn.randint(2,3)+(lv==0)): k=rn.randint(2,5); a=rn.choice((-1,1))*rn.uniform(.45,1.15); grow(P[k],(v.x*math.cos(a)+v.z*math.sin(a),v.y+rn.gauss(0,.25),abs(v.z*math.cos(a)-v.x*math.sin(a))*.9+.12),L*rn.uniform(.36,.58),r_*rn.uniform(.38,.52),lv+1)
    grow((x,y,-.1),(rn.gauss(0,.12),0,1),h_,.085*h_/3.4,0)
def poppies(rn,ground,n,zone): # a field of them
    rd=mat('pop',hexc('#d3241a'),.62,Subsurface_Weight=.35,Subsurface_Scale=.03); rd2=mat('pop2',hexc('#a81512'),.66,Subsurface_Weight=.35,Subsurface_Scale=.03); bk=mat('pk',(.012,.010,.014,1),.6); gr=mat('pg',hexc('#41562f'),.75); me=[]
    for s_ in range(8):
        V,F,M_=[],[],[]
        def grid(fn,nu,nv,mi):
            b=len(V); [V.append(fn(i/nu,j/nv)) for j in range(nv+1) for i in range(nu+1)]
            for j in range(nv):
                for i in range(nu): q=b+j*(nu+1)+i; F.append((q,q+1,q+nu+2,q+nu+1)); M_.append(mi)
        op=rn.uniform(.55,1.0); ph=rn.uniform(0,6)
        for a in range(5):
            A=a*1.2566+rn.gauss(0,.08); wd_=rn.uniform(1.5,1.8); k_=rn.uniform(0,6)
            def pet(u,w_,A=A,wd_=wd_,k_=k_,a=a): an=A+(u-.5)*wd_*(.45+.55*w_); rad=.095*(w_**.8)*(1+.07*math.sin(u*17+k_)); return (rad*math.cos(an)*op**.3,rad*math.sin(an)*op**.3,.028*w_+.055*w_*w_*(1.25-op)*1.6+.009*math.sin(u*13+k_)*w_+.004*(a%2))
            grid(pet,9,6,0 if s_%3 else 1)
        grid(lambda u,w_: (.021*math.sin(w_*math.pi)*math.cos(u*6.283),.021*math.sin(w_*math.pi)*math.sin(u*6.283),.022-.020*math.cos(w_*math.pi)),9,6,2)
        bx,by=rn.gauss(0,.05),rn.gauss(0,.05); H_=.42; grid(lambda u,w_: (.0055*math.cos(u*6.283)+bx*(1-w_)**2,.0055*math.sin(u*6.283)+by*(1-w_)**2,-H_*(1-w_)),5,6,3)
        for a in range(3):
            A=rn.uniform(0,6.28); z0=-H_*rn.uniform(.45,.85); grid(lambda u,w_,A=A,z0=z0: (w_*.13*math.cos(A)-(u-.5)*.036*math.sin(w_*math.pi)*math.sin(A),w_*.13*math.sin(A)+(u-.5)*.036*math.sin(w_*math.pi)*math.cos(A),z0+.10*w_-.09*w_*w_),2,6,3)
        d=bpy.data.meshes.new('poppy'); d.from_pydata(V,[],F); [d.materials.append(q) for q in(rd,rd2,bk,gr)]; d.polygons.foreach_set('material_index',M_); d.polygons.foreach_set('use_smooth',[True]*len(F)); me.append(d)
    for _ in range(n):
        x,y,q=zone(rn); o=bpy.data.objects.new('poppy',rn.choice(me)); C.objects.link(o); o.location=(x,y,ground(x,y)+.40*q); o.scale=(q,q,q); o.rotation_euler=(rn.gauss(.20,.24),rn.gauss(0,.24),rn.uniform(0,6.28))
def g2(): # Coward: the curtain opens in the middle of the battlefield, and the ground has turned into poppies
    skyb([(-.3,'#1b2a2a'),(-.02,'#d9cfae'),(.05,'#b8c0ad'),(.18,'#6f918f'),(.45,'#33585e'),(1,'#12292f')],.24,1.2); rn=random.Random(8)
    gz=lambda x,y: .12*math.sin(x*.9+.4)+.10*math.sin(y*.7+x*.3)+.05*math.sin(x*2.3-y*1.7)+.05*max(0,y-2)-.30-.10*math.exp(-(x*x+y*y)/1.2)
    x=np.linspace(-9,9,300); y=np.linspace(-5,15,330); X,Y=np.meshgrid(x,y); Z=.12*np.sin(X*.9+.4)+.10*np.sin(Y*.7+X*.3)+.05*np.sin(X*2.3-Y*1.7)+.05*np.maximum(0,Y-2)-.30-.10*np.exp(-(X*X+Y*Y)/1.2)+.02*np.sin(X*13+Y*9)*np.sin(Y*11); field(X,Y,Z,bump(mat('soil',hexc('#26301d'),.95),16,.03,8))
    def near(r): 
        while 1:
            x=r.uniform(-3.4,3.4); y=-4.3+7.3*r.random()**.85
            if not(abs(x)<.92 and -.30<y<.25): return x,y,r.uniform(.72,1.15)
    def far(r): y=3+9*r.random(); return r.uniform(-.5*y-2,.5*y+2),y,r.uniform(.9,1.3)
    poppies(rn,gz,2300,near); poppies(rn,gz,1500,far)
    gs=mat('gs',hexc('#3c4d2a'),.85); nr=np.random.default_rng(4); G=26000; gx=nr.uniform(-4,4,G); gy=nr.uniform(-4.4,8,G); hh=nr.uniform(.10,.34,G); g0=.12*np.sin(gx*.9+.4)+.10*np.sin(gy*.7+gx*.3)+.05*np.sin(gx*2.3-gy*1.7)+.05*np.maximum(0,gy-2)-.31-.10*np.exp(-(gx*gx+gy*gy)/1.2); lx=nr.normal(0,.05,G); ly=nr.normal(0,.05,G); w_=.005; quads(np.stack([np.stack([gx-w_,gy,g0],1),np.stack([gx+w_,gy,g0],1),np.stack([gx+lx+.0012,gy+ly,g0+hh],1),np.stack([gx+lx-.0012,gy+ly,g0+hh],1)],1),gs)
    vel=mat('vel',hexc('#9c1512'),.88,Sheen_Weight=.85,Sheen_Roughness=.38,Sheen_Tint=(1,.42,.36,1)); bump(vel,140,.002,3); gd=gold(.28)
    def fall(xo,xi,y,z0,z1,m,seed,nx=460,nz=90): # a curtain that simply hangs: round, even folds from top to bottom
        V=[]
        for j_ in range(nz+1):
            t=j_/nz; z=z1+(z0-z1)*t; row=[]
            for i_ in range(nx+1):
                u=i_/nx; q=u*math.pi*2*9+seed; d_=.115*math.sin(q+.35*math.sin(q))+.022*math.sin(u*math.pi*2*23+seed+t*1.3)+.03*math.sin(t*2.1+u*3); x_=xo+(xi-xo)*(u*(1-.05*t))+.030*math.cos(q); row.append((x_,y+d_*(1+.25*t),z+.02*math.sin(q)*t))
            V.append(row)
        a=np.array(V); return field(a[...,0],a[...,1],a[...,2],m)
    def swept(s_,y,m,seed,nx=460,nz=150): # the curtain is swept aside: it starts near the middle high above and has left the picture before it reaches the ground
        V=[]
        for j_ in range(nz+1):
            z=5.6-5.9*j_/nz; k=max(0,min(1,(4.3-z)/3.5)); xi=.10+1.72*k**2.1; xo=4.4; row=[]
            for i_ in range(nx+1):
                u=i_/nx; q=u*math.pi*2*(10)+seed; fo=.13*math.sin(q+.4*math.sin(q))+.03*math.sin(u*math.pi*2*27+seed+z); x_=xi+(xo-xi)*u+.03*math.cos(q); row.append((s_*x_,y+fo*(1-.25*k)+.10*math.sin(z*1.1+u*3),z+.04*math.sin(q)-.55*k*u))
            V.append(row)
        a=np.array(V); return field(a[...,0],a[...,1],a[...,2],m)
    for s_ in(-1,1): swept(s_,1.9,vel,.6 if s_>0 else 2.1)
    bark=mat('bark',hexc('#1d1a16'),.95); [deadtree(x_,y_,h_,bark,rn) for x_,y_,h_ in((-1.25,6.2,3.1),(1.50,7.6,3.5),(.35,11.5,3.9),(-2.7,10,3.6),(3.0,12,4.0),(-.55,14,3.8))]
    st=mat('wi',(.03,.028,.026,1),.6,.7); wd=wood('#4f3b25','#281c10',1.2,.9)
    for y_ in(3.4,6.4): 
        for x_ in(-1.75,-.1,1.55): o=box_(.07,.07,1.15,(x_,y_,.45),wd,.008); o.rotation_euler=(rn.gauss(0,.08),rn.gauss(0,.13),.3)
        for z_ in(.45,.72,.98): wire([(-2.4+4.8*k/300,y_-.05+.05*math.cos(k*.75),z_-.05*abs(math.sin(k/300*9.4))+.05*math.sin(k*.75)) for k in range(301)],.0055,st)
    haze(18,12,9,(0,7.1,4.0),.040,(.93,1,.98),.35,.35)
    spot((-1.1,.9,8.6),(0,.05,.75),6000,(1,.88,.68),17,.15,.05); e_=put(tape('coward',3.5,.6),0,0,h/2-.14,rx=-4,ry=-4,rz=-18); notfor(spot((-2.2,-5.2,4.2),(0,-1.0,.35),5200,(1,.90,.74),44,1.0,.3),e_); soft((-2.6,-4.2,2.6),(0,0,1.0),1.3,92,(1,.90,.76)); soft((2.8,-3.4,1.4),(0,0,.8),1.5,26,(1,.42,.34)); spot((2.9,1.2,2.2),(.4,0,1.1),70,(1,.42,.32),40,.8,.15); spot((-3.5,-1.0,6),(-1.7,1.9,1.9),2400,(1,.80,.62),46,.8,.2); spot((3.5,-1.0,6),(1.7,1.9,1.9),2400,(1,.80,.62),46,.8,.2); area((0,11,1.4),(0,0,1.2),6,420,(1,.76,.46),sy=1.3).visible_glossy=False; cam((.3,-6.2,1.25),(0,0,1.1),50,5.5,(0,-.4,1),2)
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
    put(tape('la-bola-negra',5,.6),.08,0,h/2-.13,rx=-5,ry=6,rz=-18); soft((-2.5,-4.4,2.7),(0,0,.9),1.9,215,(1,.94,.88)); soft((.6,1.7,3.4),(0,0,.9),1.2,120,(1,.58,.22)); soft((2.8,-2.4,1.2),(0,0,.8),1.2,34,(1,.72,.66)); soft((3.0,-.6,2.4),(1.16,.95,.3),.5,85,(1,.86,.70)).visible_glossy=True; spot((-1.6,-3.9,3.4),(.1,-.9,.25),1150,(1,.86,.66),26,.9,.20); c_=area((-.5,-5.6,3.6),(.2,-1,.3),2.6,75,(1,.80,.45),sy=1.4); c_.visible_glossy=True; spot((2.2,2.6,3.6),(.3,-.8,.3),420,(1,.62,.24),24,.8,.15); cam((.3,-6.0,.80),(0,0,.95),50,roll=-3)
def p1(): world_of(g1,45,0,lambda: ticket3d('club-kid',3,.5,.69,.86,4,12,.03,-4,sink=.0,glow=.10,v=4,pic='-own',key=(38,(1,.95,.90))))
def p2(): world_of(g2,45,0,lambda: ticket3d('coward',3,.5,.69,.86,-4,14,.03,4,sink=.0,glow=.05,v=3.5,pic='-own',key=(105,(1,.90,.76))))
def p3(): world_of(g3,45,0,lambda: ticket3d('la-bola-negra',3,.5,.69,.86,4,10,.03,-4,sink=.010,glow=.05,v=5,pic='-own'))
def _p(f):
    def g():
        global SIDE,STORY
        SIDE=-1; STORY=True; f()
    return g
p1,p2,p3=_p(p1),_p(p2),_p(p3)

CHALK=''; CX=-.03
RAYC=['#ffd21f','#ff8a2a','#ff4f4a','#ff3fa4','#b04bff','#4a5cff','#19c9a4','#ffd21f','#ff6a3d']
def disco(loc,R_,top): # a real mirror ball: small straight mirrors, dark joints, a few of them blazing, on a chain
    facets(R_,86,43,mat('mir',(.97,.97,1,1),.018,1),loc,.0022); st=mat('ch',(.35,.35,.37,1),.25,1); x,y,z=loc
    lathe([(0,0),(.055,0),(.055,.05),(.02,.07),(0,.07)],st,(x,y,z+R_-.01),32)
    for k in range(int((top-z-R_)/.055)): bm=bmesh.new(); bmesh.ops.create_circle(bm,segments=14,radius=.022); P=[(x+(v.co.x*.7 if k%2 else 0),y+(0 if k%2 else v.co.x*.7),z+R_+.08+k*.055+v.co.y*1.45) for v in bm.verts]; bm.free(); wire(P+P[:1],.0055,st)
def sheet_(pic,w,hh,loc):
    bm=bmesh.new(); V=[bm.verts.new(v) for v in((-w/2,0,-hh/2),(w/2,0,-hh/2),(w/2,0,hh/2),(-w/2,0,hh/2))]; f=bm.faces.new(V); uv=bm.loops.layers.uv.new('u')
    for l_,c_ in zip(f.loops,((0,0),(1,0),(1,1),(0,1))): l_[uv].uv=c_
    m=bpy.data.materials.new(pic); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); A=t.nodes.new; im=A('ShaderNodeTexImage'); im.image=bpy.data.images.load(OS_.path.abspath(pic)); o=obj(pic,bm,[m],False); o.location=loc; o.visible_shadow=False; o.visible_diffuse=False; return t,A,im,A('ShaderNodeBsdfTransparent'),A('ShaderNodeOutputMaterial')
def lightsheet(pic,w,hh,loc,e): # a picture that is only light: it adds itself to what is behind
    t,A,im,tr,ou=sheet_(pic,w,hh,loc); em=A('ShaderNodeEmission'); em.inputs[1].default_value=e; ad=A('ShaderNodeAddShader'); t.links.new(im.outputs[0],em.inputs[0]); t.links.new(em.outputs[0],ad.inputs[0]); t.links.new(tr.outputs[0],ad.inputs[1]); t.links.new(ad.outputs[0],ou.inputs[0])
def cutsheet(pic,w,hh,loc): # a silhouette
    t,A,im,tr,ou=sheet_(pic,w,hh,loc); df=A('ShaderNodeBsdfDiffuse'); df.inputs[0].default_value=(.004,.003,.006,1); mx=A('ShaderNodeMixShader'); t.links.new(im.outputs[1],mx.inputs[0]); t.links.new(tr.outputs[0],mx.inputs[1]); t.links.new(df.outputs[0],mx.inputs[2]); t.links.new(mx.outputs[0],ou.inputs[0])
def q1(): # the light, the smoke, the ball. Nothing else
    world(.0015,(.5,.4,.8)); rn=random.Random(6); fl=mat('fl',(.012,.010,.016,1),.27 if CHALK else .22,Coat_Weight=.25,Coat_Roughness=.22); bump(fl,24,.0016,6); box_(30,30,.1,(0,6,-.05),fl,0); box_(30,.2,12,(0,12,5),mat('wl',(.02,.016,.026,1),.7),0)
    haze(13,11,7.5,(0,6.15,3.7),.075,an=.45,noise=.8)
    for k,c in enumerate(RAYC): a=math.radians(-74+k*18.5); spot((.10+.32*math.sin(a),4.4,1.15+.25*math.cos(a)),(6.5*math.sin(a)*.72,-1.4,1.15+5.6*math.cos(a)),15000,c,9.5,.55,.03)
    bl=Vector((-.03,1.05,2.26)); disco(tuple(bl),.325,4.2)
    for x_,c_,e_ in((-1.6,'#fff0cf',2600),(1.7,'#ffb3dc',2200)): spot((x_,-1.3,3.7),tuple(bl),e_*1.6,c_,12,.3,.012)
    for x_,y_,z_,c_ in((-1.1,-.7,3.0,'#ffffff'),(1.0,-.6,2.9,'#ffd6ee'),(-.9,-.5,1.9,'#ffd21f'),(1.2,-.2,2.0,'#8a6bff'),(0,-1.2,3.2,'#fff3d8')): o=area((x_,y_,z_),tuple(bl),.30,30,hexc(c_)[:3]); o.visible_glossy=True; o.visible_diffuse=False; o.visible_volume_scatter=False
    lightsheet('s3/t/ball.png',6,6,(bl.x,1.52,bl.z),1.7); lightsheet('s3/t/low.png',4.42*1.15,1.7,(.0,3.3,.87),1.8); cutsheet('s3/t/crowd.png',4.42,1.7,(0,3.0,.82)); lightsheet('s3/t/smoke.png',4.3,1.72,(0,1.75,.86),.34)
    for _ in range(150): # the specks it throws
        x,y=rn.uniform(-3.4,3.4),rn.uniform(-3.4,6)
        if abs(x)<1.0 and y<.6: continue
        bm=bmesh.new(); w_=rn.uniform(.018,.032); bmesh.ops.create_grid(bm,x_segments=1,y_segments=1,size=w_); bmesh.ops.scale(bm,vec=(1,rn.uniform(1.1,1.9),1),verts=bm.verts); o=obj('sk',bm,[one('spk%d'%(_%4),lambda: shine(hexc(('#fff1c9','#ffc6e4','#ffe08a','#cfd6ff')[_%4]),.9))]); o.location=(x,y,.004); o.rotation_euler=(0,0,math.atan2(y-.75,x))
    if CHALK:
        m=mat('chalk',rough=.97,Specular_IOR_Level=.05); t=m.node_tree; im=t.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(OS_.path.abspath(f's3/t/chalk-{CHALK}.png')); im.interpolation='Cubic'; co=t.nodes.new('ShaderNodeTexCoord'); se=t.nodes.new('ShaderNodeSeparateXYZ'); cb=t.nodes.new('ShaderNodeCombineXYZ'); t.links.new(co.outputs['Object'],se.inputs[0])
        for o_,L_ in(('X',1.5),('Y',2.6)): u=t.nodes.new('ShaderNodeMath'); u.operation='MULTIPLY_ADD'; u.inputs[1].default_value=1/L_; u.inputs[2].default_value=.5; t.links.new(se.outputs[o_],u.inputs[0]); t.links.new(u.outputs[0],cb.inputs[o_])
        t.links.new(cb.outputs[0],im.inputs[0]); p_=t.nodes['Principled BSDF']; t.links.new(im.outputs[0],p_.inputs['Base Color']); t.links.new(im.outputs[1],p_.inputs['Alpha']); t.links.new(im.outputs[0],p_.inputs['Emission Color']); p_.inputs['Emission Strength'].default_value=.0; bm=bmesh.new(); bmesh.ops.create_grid(bm,x_segments=1,y_segments=1,size=.5); bmesh.ops.scale(bm,vec=(1.5,2.6,1),verts=bm.verts); o=obj('chalk',bm,[m],False); o.location=(.20,-2.50,.004); o.rotation_euler=(0,0,math.radians(-2)); area((-.3,-4.6,2.4),(.15,-3.1,0),1.0,15,(1,.95,.90))
    put(tape('club-kid',4,.6),0,0,h/2,rz=-19)
    # the tape stands in this light, not in a white one
    spot((-2.6,1.5,2.5),(-.3,0,1.0),620,'#ffb01f',40,.8,.12); spot((2.6,1.4,2.3),(.5,0,1.0),1000,'#ff3fa4',36,.8,.12); spot((.2,1.7,3.6),(0,0,1.7),420,'#9a5cff',30,.8,.12)
    soft((-2.1,-4.2,2.9),(0,0,1.0),1.5,120,(1,.93,.90)); soft((2.6,-3.0,1.2),(.2,0,.9),1.3,52,hexc('#ff6fb8')[:3]); cam((.25,-6.2,.95),(0,0,1.0),50,16,(0,0,1),-3)
def q2(): # a child's room at night; the party comes in through the door
    world(.018,(.45,.55,1)); rn=random.Random(3); wd=wood('#7a5536','#472d18',1.2,.38); bump(wd,50,.002,6)
    for i in range(-16,17): box_(.235,9,.05,(i*.24,-.6,-.026),wd,.004)
    from PIL import Image as I_,ImageDraw as D_
    im=I_.new('RGB',(1200,1200),'#24406b'); d=D_.Draw(im)
    for a_ in range(6):
        for b_ in range(6):
            x,y=a_*200+100+(b_%2)*100,b_*200+100; d.polygon([(x%1200+(34 if k%2==0 else 14)*math.cos(-1.57+k*.6283),y+(34 if k%2==0 else 14)*math.sin(-1.57+k*.6283)) for k in range(10)],fill='#e8c66a'); d.ellipse(((x+100)%1200-7,y+93,(x+100)%1200+7,y+107),fill='#8fb0dc')
    im.save('s3/t/wallp.png'); wp=mat('wp',rough=.9); t=wp.node_tree; A=t.nodes.new; co=A('ShaderNodeNewGeometry'); se=A('ShaderNodeSeparateXYZ'); t.links.new(co.outputs['Position'],se.inputs[0]); cb=A('ShaderNodeCombineXYZ')
    for o_,j_ in(('X','X'),('Z','Y')): u=A('ShaderNodeMath'); u.operation='MULTIPLY'; u.inputs[1].default_value=.62; t.links.new(se.outputs[o_],u.inputs[0]); t.links.new(u.outputs[0],cb.inputs[j_])
    ig=A('ShaderNodeTexImage'); ig.image=bpy.data.images.load(OS_.path.abspath('s3/t/wallp.png')); t.links.new(cb.outputs[0],ig.inputs[0]); t.links.new(ig.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color'])
    yw=2.5; dx0,dx1,dz=-1.02,1.22,2.86; wh=mat('wh',hexc('#e9e2d2'),.45,Coat_Weight=.2)
    box_(5,.16,6,(dx0-2.5,yw,3),wp,0); box_(5,.16,6,(dx1+2.5,yw,3),wp,0); box_(dx1-dx0,.16,3,((dx0+dx1)/2,yw,dz+1.5),wp,0)
    for x_ in(dx0-.06,dx1+.06): box_(.14,.24,dz+.10,(x_,yw-.02,dz/2),wh,.012)
    box_(dx1-dx0+.26,.24,.14,((dx0+dx1)/2,yw-.02,dz+.07),wh,.012); [box_(4,.05,.20,(x_,yw-.10,.10),wh,.01) for x_ in(dx0-2.13,dx1+2.13)]
    g=bpy.data.objects.new('door',None); C.objects.link(g); g.location=(dx1,yw-.06,0); g.rotation_euler=(0,0,math.radians(104)); box_(1.9,.07,dz-.03,(-.95,0,dz/2),wh,.008,g); [box_(1.4,.03,.95,(-.95,-.035,z_),mat('pn',hexc('#ddd4c1'),.5),.02,g) for z_ in(.75,2.05)]; k_=dots([(-1.42,-.11,1.45,.05)],gold(.2),3); k_.parent=g
    box_(14,.1,9,(0,9,4),pic('s3/t/club.png',14,9,.30),0); haze(9,6.2,5.2,(.1,5.75,2.65),.065,an=.5,noise=.6); haze(7,7,5,(0,-.95,2.55),.018,an=.55)
    disco((.12,3.9,2.50),.30,3.6); spot((-.8,2.75,2.7),(.12,3.9,2.50),260,'#fff0d0',18,.3,.02)
    for x_,z_,c_,tx,e_ in((-.5,2.5,'#ffd21f',-2.3,5200),(-.1,2.7,'#ff6a3d',-1.1,5200),(.25,2.8,'#ff3fa4',-.1,6200),(.6,2.7,'#b04bff',1.0,5200),(.9,2.5,'#22c9a8',2.2,4600)): spot((x_*.9+.1,6.6,z_),(tx,-2.4,0),e_*1.6,c_,13,.5,.05)
    put(tape('club-kid',4,.6),.0,0,h/2,rz=-19)
    spot((-.5,2.1,2.7),(-.2,0,1.1),700,'#ffb52a',50,.8,.15); spot((.9,2.0,2.6),(.4,0,1.1),900,'#ff3fa4',50,.8,.15)
    # what lies about in such a room
    BL=['#e2483a','#f0b429','#3d7cc9','#3fae74','#e77fb0']; 
    for x_,y_,z_,r_,c_ in((-1.34,.35,0,12,0),(-1.05,.55,0,-20,1),(-1.20,.45,.26,8,2),(1.52,-.15,0,24,3),(1.30,.75,0,-8,4)): box_(.25,.25,.25,(x_,y_,z_+.127),mat('bl%d'%c_,hexc(BL[c_]),.45,Coat_Weight=.25),.02).rotation_euler=(0,0,math.radians(r_))
    m=mat('bal',hexc('#f0b429'),.3,Coat_Weight=.5); dots([(1.36,-.72,.19,.19)],m,4); lathe([(.186,-.03),(.194,0),(.186,.03)],mat('bal2',hexc('#e2483a'),.3),(1.36,-.72,.19),64)
    soft((-2.3,-4.4,3.0),(0,0,1.0),1.8,215,(1,.92,.85)); soft((3.0,-3.2,2.4),(.3,0,.9),1.6,52,(.55,.68,1)); cam((.25,-6.2,1.05),(0,0,1.05),50,roll=0)
def q3(): # the lights of the club as the boy draws them: wax crayon on black paper, the real tape on top
    world(.50,(1,.97,.92)); yw=.40; m=printed('cray','s3/t/crayon.png','X',2.90,5.075,rough=.9,wear=0); bump(m,190,.0022,5); o=box_(2.90,.012,5.075,(0,0,0),m,0); o.location=(.0,yw,.47); tb=wood('#a7794a','#6d4826',1.0,.55); w_=box_(9,.05,9,(0,yw+.06,1),tb,0)
    put(tape('club-kid',4,.6),.10,0,h/2,rz=-10,ry=-4); rn=random.Random(2)
    def crayon(x,z,a,c,L_=.62,r_=.044):
        g=bpy.data.objects.new('cr',None); C.objects.link(g); g.location=(x,yw-.05,z); g.rotation_euler=(0,math.radians(a),0); wx=bump(mat('wx'+c,hexc(c),.5,Subsurface_Weight=.15),60,.0015); pa=mat('pa'+c,tuple(v*.72 for v in hexc(c)[:3])+(1,),.85); bk=mat('bk',(.02,.018,.02,1),.8)
        for pts,mm in(([(0,0),(r_*.92,0),(r_*.92,L_),(r_*.55,L_+.02),(r_*.30,L_+.10),(0,L_+.115)],wx),([(r_,.05),(r_*1.03,.05),(r_*1.03,L_-.10),(r_,L_-.10)],pa),([(r_*1.04,.09),(r_*1.05,.09),(r_*1.05,.115),(r_*1.04,.115)],bk),([(r_*1.04,L_-.16),(r_*1.05,L_-.16),(r_*1.05,L_-.135),(r_*1.04,L_-.135)],bk)): q=lathe(pts,mm,(0,0,0),40); q.parent=g
    for x,z,a,c in((-1.20,1.42,16,'#ffce28'),(.98,1.02,-17,'#ff46a0'),(.66,-1.34,62,'#1cbea0')): crayon(x,z,a,c)
    sun((.66,.56,-.80),3.3,2,(1,.92,.80)); soft((-2.6,-4.6,3.2),(0,0,1),2.2,48,(1,.95,.88)); soft((3,-4,.6),(0,0,1),2,24,(.85,.9,1)); cam((0,-6.4,1.05),(0,0,1.02),50,roll=-2)
def _q(fn,**k):
    def g():
        global SIDE,STORY
        SIDE=-1; STORY=True; world_of(fn,45,0,lambda: ticket3d('club-kid',k.get('d',3),.5,.69,.86,4,k.get('lean',12),.03,-4,sink=None if 'd' in k else 0,glow=.07,v=4,pic='-own',key=k['key']))
    return g
def _c(f,k):
    def g():
        global CHALK
        CHALK=k; f()
    return g
q4,q5=_c(q1,'a'),_c(q1,'b'); q4,q5=_q(q4,key=(32,(1,.90,.84))),_q(q5,key=(42,(1,.90,.84)))
q1,q2,q3=_q(q1,key=(42,(1,.90,.84))),_q(q2,key=(50,(1,.92,.84))),_q(q3,key=(3.2,(1,.96,.90)),lean=3,d=5.90)
