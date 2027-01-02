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
    st=grainy('B1st','#8f8d89','#4c4b49',5); wl=grainy('B1wall','#77756f','#333230',2.2); fl=grainy('B1fl','#4b4a47','#1c1b1a',3.2,.80)
    nx,ny=420,620; x=np.linspace(-4.5,4.5,nx); y=np.linspace(-5.7,9,ny); X,Y=np.meshgrid(x,y); N=lambda f,s_: smooth_noise(nx,ny,f,s_); hp=.62*np.exp(-((X+1.5)/.75)**2-((Y-1.2)/1.3)**2)+.55*np.exp(-((X-1.55)/.7)**2-((Y-.9)/1.2)**2)+.30*np.exp(-((X-.1)/1.1)**2-((Y-.35)/.45)**2)+1.0*np.clip((Y-3.2)/3.5,0,1); fr_=.22+.78*np.clip((Y+.9)/1.2,0,1); Zg=hp+fr_*(.10*N(9,1)+.06*N(26,2)+.045*N(70,3)+.030*N(150,4)+.016*N(260,5))-.05*fr_-.045*(1-fr_); gz=lambda a,b: max(.028 if b<-1.0 else -9,float(Zg[min(ny-1,max(0,int(round((b+5.7)/14.7*(ny-1))))),min(nx-1,max(0,int(round((a+4.5)/9*(nx-1)))))])); field(X,Y,Zg,fl)
    tl1=grainy('B1t1','#6b6862','#33312e',4,.88); tl2=grainy('B1t2','#242322','#0f0f0f',4,.80) # what is left of the chequered floor
    for j in range(13):
        for i in range(-7,8):
            a,b=i*.46+.02,-5.5+j*.46
            if rn.random()<.07 or (b>-1.0 and rn.random()<.45): continue
            o=box_(.448,.448,.06,(a,b,-.004+rn.gauss(0,.006)),(tl1,tl2)[(i+j)%2],.006); o.rotation_euler=(rn.gauss(0,.012),rn.gauss(0,.012),rn.gauss(0,.012)) if rn.random()<.8 else (rn.gauss(0,.05),rn.gauss(0,.05),rn.gauss(0,.05))
    O=rocks_(st,range(1,10)); P=[]
    for _ in range(620):
        a,b=rn.uniform(-3.2,3.2),-5.2+11.5*rn.random()**.9; k=.035+.30*rn.random()**4.2; 
        if abs(a)<.72 and -.9<b<.25: k=min(k,.07)
        if b<-2.6: k=min(k,.055+.10*rn.random()**3)
        if abs(a)<1.0 and -3.4<b<-.6 and k>.09: continue
        if abs(a-.03)<.75 and -4.35<b<-3.75 and k>.02: continue
        P.append((a,b,gz(a,b)+k*.10,k))
    P+=[(-.98,.15,.20,.50),(-1.30,-.35,.12,.34),(1.02,.05,.18,.44),(1.26,-.5,.08,.30),(-.55,-.40,.03,.20),(.62,-.36,.03,.24),(.10,-.48,.02,.16),(-1.5,1.4,.7,.62),(1.65,1.5,.7,.66),(-.80,-3.75,-.01,.13),(.90,-3.5,-.01,.15),(-.45,-4.42,-.02,.05)]
    P=P[:-12]+[(a,b,gz(a,b)+k*.14,k) for a,b,_,k in P[-12:]]; brk=grainy('B1bk','#6a655f','#3a3733',9,.9); BO=[]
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
    ch=mat('B1ch',(.030,.029,.028,1),.8); bump(ch,18,.03,9)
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
    tin=mat('B1tin',(.50,.50,.50,1),.30,.95); bump(tin,5,.006,5); t=tin.node_tree; A=t.nodes.new; co=A('ShaderNodeTexCoord'); nz=A('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=3.5; nz.inputs['Detail'].default_value=9; rp=A('ShaderNodeValToRGB'); rp.color_ramp.elements[0].position=.40; rp.color_ramp.elements[0].color=(.16,.16,.16,1); rp.color_ramp.elements[1].position=.60; rp.color_ramp.elements[1].color=(.70,.70,.69,1); t.links.new(co.outputs['Object'],nz.inputs['Vector']); t.links.new(nz.outputs[0],rp.inputs[0]); t.links.new(rp.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color']); mr=A('ShaderNodeMapRange'); mr.inputs[3].default_value=.42; mr.inputs[4].default_value=.20; t.links.new(nz.outputs[0],mr.inputs[0]); t.links.new(mr.outputs[0],t.nodes['Principled BSDF'].inputs['Roughness'])
    wd=wood('#3a3733','#171614',1.4,.5); dk=mat('B1dk',(.008,.008,.008,1),.9)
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
    for c,r_,z1 in((-1.62,.60,3.52),(-.02,.72,3.72)): # the carved heads of the towers
        for k in range(3): wire([(c+r_*.66*math.cos(t_),yo-.30*math.sin(t_)*.9,z1+.05*k+.02*math.sin(t_*9)) for t_ in [i/12*math.pi for i in range(13)]],.028-.004*k,wd)
    pipe(-1.75,1.0,.55,1.9,.10,math.radians(74),math.radians(-38)); pipe(1.9,1.9,.9,1.8,.085,math.radians(-64),math.radians(-30)) # two that came down
    iv=mat('B1iv',hexc('#d6d2c6'),.42); bump(iv,40,.0015,4); eb=mat('B1eb',(.010,.010,.010,1),.32); kg=bpy.data.objects.new('B1kb',None); C.objects.link(kg); kg.location=(.06,-4.02,.105); kg.rotation_euler=(.30,-.05,.16); box_(1.30,.30,.035,(0,.04,-.030),wd,.006,kg); box_(1.30,.05,.085,(0,.205,.012),wd,.006,kg); [box_(.045,.34,.10,(s_*.66,.04,.0),wd,.008,kg) for s_ in(-1,1)]
    nk=27; kw=1.24/nk
    for i in range(nk):
        x_=-.62+kw*(i+.5); 
        if i in(6,19,20): continue
        o=box_(kw*.93,.205,.022,(x_,.02+(.02 if i==11 else 0),.004),iv,.003,kg); o.rotation_euler=(-.11 if i in(4,14,23) else rn.gauss(0,.008),rn.gauss(0,.01),.09 if i==11 else rn.gauss(0,.004))
        if i%7 not in(2,6) and i not in(18,5,25): box_(kw*.52,.125,.030,(x_+kw/2,.060,.026),eb,.004,kg)
    for _ in range(26): a_,b_=rn.uniform(-.6,.6),rn.uniform(-.12,.12); o=rn.choice(O).copy(); C.objects.link(o); o.hide_render=False; o.parent=kg; o.location=(a_,b_,.022); k_=rn.uniform(.008,.022); o.scale=(k_,k_,k_); o.rotation_euler=(rn.uniform(0,6),0,0)
    # light through the window, dust in it
    notfor(spot((2.2,17,11.5),(-.2,1.2,.6),60000,(1,1,1),19,.35,.35),None) if 0 else spot((3.4,15,11.0),(-.1,.4,.7),34000,(1,1,1),17,.35,.25); notfor(spot((2.6,.6,5.6),(-.1,-2.2,0),620,(1,1,1),30,.55,.06),None) if 0 else 0
    for a,z,rt,w_,k,e,yy in((1.55,4.9,27,1.5,5.8,.62,3.4),(.35,5.0,24,.9,5.8,.38,3.2),(2.5,4.4,31,1.1,5.0,.50,1.9),(1.9,4.2,29,.7,5.0,.16,-.9)):
        lightsheet('s3/t/teamB-beam.png',w_,k,(0,0,0),e); o=last('s3/t/teamB-beam'); q=math.radians(rt); o.rotation_euler=(0,q,0); o.location=(a-k/2*math.sin(q),yy,z-k/2*math.cos(q)); o.visible_glossy=False
    haze(9,11,7,(0,5.0,3.0),.010,(1,1,1),.5,.5); dots([(rn.uniform(-2.2,2.2),rn.uniform(.5,4.0),rn.uniform(.6,3.6),rn.uniform(.0018,.0050)) for _ in range(420)],shine((1,1,1,1),.5),1)
    e_=put(tape('fatherland',4,.6),0,0,h/2-.13,rx=-11,ry=-8,rz=19)
    grey_(e_); notfor(soft((-3.8,-1.2,4.4),(0,4.3,2.6),1.1,210,(1,1,1)),e_); notfor(spot((3.6,6.8,4.6),(-.4,4.0,2.4),2200,(1,1,1),60,.7,.2),e_); spot((2.9,2.6,3.6),(.1,0,1.2),900,(1,1,1),40,.7,.15); spot((-2.8,2.4,2.8),(-.2,0,1.2),420,(1,1,1),40,.7,.15)
    soft((-2.3,-4.5,2.8),(0,0,1.0),1.5,132,(1,1,1)); soft((2.8,-3.2,1.5),(.2,0,1),1.5,34,(1,1,1)); notfor(soft((-1.9,-3.6,2.6),(.1,-3.8,0),1.6,105,(1,1,1)),e_); notfor(spot((2.4,-1.6,3.6),(.0,-4.0,.1),300,(1,1,1),38,.6,.25),e_); onlyfor(soft((-.6,-4.9,2.0),(0,0,1.0),1.6,48,(1,1,1)),e_); view(.66,1.04,13,-3)

def crow_(flap,seed): # one crow, its feathers one by one; forward is +y
    rn=random.Random(seed); bm=bmesh.new(); bk=one('B2crow',lambda: mat('B2crow',(.0045,.0050,.0080,1),.60,Specular_IOR_Level=.32)); be=one('B2beak',lambda: mat('B2beak',(.02,.02,.022,1),.28)); ey=one('B2eye',lambda: mat('B2eye',(.10,.05,.02,1),.05))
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
        q=random.Random(seed); bm=bmesh.new(); z=.04
        while z<.985:
            R_=.20*(1-z)**.85+.006; n=int(8+15*(1-z)); a0=q.uniform(0,6)
            for i in range(n):
                a1=a0+i*2*math.pi/n+q.uniform(-.25,.25); L1_=R_*q.uniform(.42,1.18)
                for da,lk in((0,1),(-.30,.74),(.30,.74)):
                    a=a1+da; L_=L1_*lk; dz=-.34*L_*q.uniform(.5,1.5); w_=L_*.105; c,s_=math.cos(a),math.sin(a); V=[bm.verts.new(v) for v in((0,0,z+.012),(c*L_*.55-s_*w_,s_*L_*.55+c*w_,z+dz*.38-.008),(c*L_,s_*L_,z+dz+.012*L_/.2),(c*L_*.55+s_*w_,s_*L_*.55-c*w_,z+dz*.38-.008),(c*L_*.5,s_*L_*.5,z+dz*.30+.006))]
                    for t in((0,1,4),(1,2,4),(2,3,4),(3,0,4)): bm.faces.new([V[k] for k in t])
            z+=.012+.020*(1-z)
        bmesh.ops.create_cone(bm,cap_ends=False,segments=6,radius1=.012,radius2=.001,depth=1,matrix=Matrix.Translation((0,0,.5))); o=obj('fir',bm,[m],False); o.scale=(H_,H_,H_); return o
    F=lambda c,mist,k: (lambda m: (m.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].__setattr__('default_value',hexc(mist)),m.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].__setattr__('default_value',k),m)[2])(mat('B2fir'+c[1:],hexc(c),.9))
    for k,(y0,y1,n,c,mist,e,zt,Hh) in enumerate(((3.2,5.5,13,'#1b2f2c','#2b4450',.10,-1.75,2.6),(7,11,36,'#2a4a47','#48677a',.26,-1.35,3.4),(13,19,62,'#3d5f62','#7592a2',.46,-.95,4.6),(24,34,110,'#5a7480','#a2b3bd',.70,-.3,6.5))):
        V=[fir(1,k*10+j,F(c,mist,e)) for j in range(3)]
        for _ in range(n): y=rn.uniform(y0,y1); ds=y+6.2; x=.25-.04*ds+ds*rn.uniform(-.27,.27); H_=Hh*rn.uniform(.7,1.2); top=(-50 if (k==1 and y<9 and abs(x+.15)<.95 or k==0 and abs(x+.15)<.40) else .95)+ds*(-.02 if k==3 else -.06 if k==2 else -.13 if k==1 else -.25)+rn.uniform(-.5,.55)*(1+.25*k); o=rn.choice(V).copy(); C.objects.link(o); o.location=(x,y,top-H_); o.rotation_euler=(rn.uniform(-.03,.03),rn.uniform(-.03,.03),rn.uniform(0,6)); o.scale=(H_*1.15,H_*1.15,H_)
        for o in V: o.hide_render=True
    def fog(w_,hh,loc,c,a): # a bank of mist
        t,A,im,tr,ou=sheet_('s3/t/teamB-fog.png',w_,hh,loc); em=A('ShaderNodeEmission'); em.inputs[0].default_value=hexc(c); ml=A('ShaderNodeMath'); ml.operation='MULTIPLY'; ml.inputs[1].default_value=a; mx=A('ShaderNodeMixShader'); t.links.new(im.outputs[1],ml.inputs[0]); t.links.new(ml.outputs[0],mx.inputs[0]); t.links.new(tr.outputs[0],mx.inputs[1]); t.links.new(em.outputs[0],mx.inputs[2]); t.links.new(mx.outputs[0],ou.inputs[0]); last('s3/t/teamB-fog').visible_glossy=False
    for w_,hh,loc,c,a in((8,2.9,(-.5,6.3,-3.5),'#8ea6b4',.80),(8,2.2,(.2,6.2,-2.5),'#8ea6b4',.45),(11,3.4,(1,12,-2.3),'#a9bac2',.85),(17,4.2,(-2,21,-1.5),'#d3c6bb',.80),(30,6.5,(1,37,1.0),'#ead0b8',.75),(5,1.5,(.8,2.6,-2.1),'#7893a4',.55)): fog(w_,hh,loc,c,a)
    # the bridge: a gothic tower of green steel, cables, a deck
    gr=mat('B2br',hexc('#2f7059'),.5); p_=gr.node_tree.nodes['Principled BSDF']; p_.inputs['Emission Color'].default_value=hexc('#9db4b8'); p_.inputs['Emission Strength'].default_value=.13; bump(gr,5,.03,6)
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
    hs=bpy.data.objects.new('B2hs',None); C.objects.link(hs); hs.location=(-.15,7.4,-4.95); hs.scale=(.74,.74,.74); hs.rotation_euler=(0,0,.35); sw=mat('B2sw',hexc('#8d8577'),.9); bump(sw,9,.03,8); ro=mat('B2ro',hexc('#7a3527'),.85); bump(ro,24,.03,6); wl_=shine(hexc('#ffb351'),4.5); tk_=mat('B2tk',hexc('#3c332b'),.9)
    for w_,d_,hh,x_,y_ in((1.5,1.0,1.0,0,0),(.62,.62,1.35,-.72,-.32),(.50,.50,1.15,.74,-.30)): box_(w_,d_,hh,(x_,y_,hh/2),sw,.015,hs); box_(w_*1.06,d_*1.06,.05,(x_,y_,hh),tk_,.01,hs); box_(w_*1.04,d_*1.04,.035,(x_,y_,hh*.5),tk_,.01,hs)
    for x_,y_,z_,r_,hh,sg in((-.72,-.32,1.36,.50,.85,4),(.74,-.30,1.16,.41,.70,4),(.0,0,1.02,1.02,.62,4)): q=lathe([(r_,0),(r_*.93,.02),(r_*.42,hh*.52),(.02,hh),(0,hh+.16)],ro,(0,0,0),sg,False); q.parent=hs; q.location=(x_,y_,z_); q.rotation_euler=(0,0,math.pi/4)
    for x_,y_,z_,a_w in((-.84,-.635,.95,.10),(-.60,-.635,.95,.10),(-.84,-.635,.38,.10),(-.60,-.635,.38,.10),(-.28,-.505,.72,.11),(.0,-.505,.72,.11),(.28,-.505,.72,.11),(-.28,-.505,.26,.11),(.28,-.505,.26,.11),(.74,-.555,.80,.11),(.74,-.555,.30,.11)): box_(a_w*1.35,.012,.285,(x_,y_+.004,z_),tk_,0,hs); box_(a_w,.02,.24,(x_,y_,z_),wl_,0,hs); box_(.010,.03,.24,(x_,y_,z_),tk_,0,hs); box_(a_w,.03,.010,(x_,y_,z_+.02),tk_,0,hs)
    box_(.17,.02,.36,(0,-.505,.18),shine(hexc('#ff9a3c'),3),0,hs); l_=bpy.data.lights.new('B2hl','POINT'); l_.energy=34; l_.color=(1,.62,.28); l_.shadow_soft_size=.2; o=bpy.data.objects.new('B2hl',l_); C.objects.link(o); o.location=(-.4,6.2,-4.3)
    # the crows
    a_=(0,0,h/2+.06,8,-13,-17,-1); M_=tape_at(*a_); V=[crow_(f,i) for i,f in enumerate((1.02,.55,.10,-.42))]
    def fly(k,x,y,z,s_,hd,bank=0,pit=0): o=V[k].copy(); C.objects.link(o); o.location=(x,y,z); o.scale=(s_,s_,s_); o.rotation_euler=(pit,bank,hd); [(lambda q:(C.objects.link(q),setattr(q,'parent',o)))(c.copy()) for c in V[k].children]; return o
    hold=[(-.34,-.07,h/2,1,.68,.18,.10,(-.10,.05,.36),.55),(.16,-.07,h/2,0,.66,-.25,-.05,(.04,.05,.335),.60),(.50,-.07,h/2,1,.62,-1.15,-.25,(.20,.05,.31),.50),(-1.06,-.05,.86,1,.62,.45,.22,(-.13,.04,.29),.55)]
    for lx,ly,lz,k,s_,hd,bk_,off,pt in hold: # wings up, legs stretched, claws over the edge
        b=M_@Vector((lx,ly,lz)); g=fly(k,b.x+off[0],b.y+off[1],b.z+off[2],s_,hd,bk_,pt); crow_legs(g,[Vector((b.x+off[0]+d,b.y+off[1]-.02,b.z+off[2]-.085*s_)) for d in(-.03,.03)],[b+Vector((d,0,.0)) for d in(-.055,.055)])
    for k,x,y,z,s_,hd,bk_ in((2,-2.55,7.5,3.35,.95,-1.0,.45),(1,1.95,5.0,3.05,.85,.9,-.4),(3,.55,13,5.05,.95,-.8,.3),(2,-1.15,15,5.65,.95,1.2,-.4),(1,3.05,11,4.0,.95,-1.2,.3),(3,1.32,3.4,1.55,.72,1.9,.5),(0,-1.62,4.6,1.15,.75,-.6,.3),(2,2.5,10.5,2.2,.95,.5,.45),(1,-3.9,16,2.9,1,.3,-.3),(1,-.90,-1.1,.16,.42,.8,.45),(2,2.0,7.0,-.25,.85,-.9,-.5),(3,-2.6,9.5,-.5,.95,.9,.4),(1,1.02,-.7,-.28,.42,-1.0,.3)): fly(k,x,y,z,s_,hd,bk_,rn.uniform(-.2,.3))
    for o in V: o.hide_render=True; [setattr(c,'hide_render',True) for c in o.children]
    def plume(x,y,z,k): # a feather that came loose
        bm=bmesh.new(); L1=[];L2=[];M=[]
        for i in range(13): u=i/12; ww=.10*(math.sin(min(1,u*3)*math.pi/2) if u>.16 else 0)*math.sqrt(max(0,1-u**3))*(1+.05*math.sin(u*40)); c=Vector((.10*math.sin(u*2.2),u,.10*math.sin(u*2.6))); M.append(bm.verts.new(c)); L1.append(bm.verts.new(c+Vector((ww+.004,.05,.02)))); L2.append(bm.verts.new(c+Vector((-ww*.7-.004,.05,.02))))
        for i in range(12): bm.faces.new((M[i],L1[i],L1[i+1],M[i+1])); bm.faces.new((L2[i],M[i],M[i+1],L2[i+1]))
        o=obj('plume',bm,[bpy.data.materials['B2crow']]); o.location=(x,y,z); o.scale=(k,k,k); o.rotation_euler=(rn.uniform(0,6),rn.uniform(0,6),rn.uniform(0,6))
    e_=put(tape('wildwood',4,.6),*a_[:3],rx=a_[3],ry=a_[4],rz=a_[5])
    spot((-3.6,3.2,1.6),(-.1,0,1.3),1500,(1,.66,.40),44,.8,.25); spot((3.2,2.6,3.6),(.3,0,1.5),240,(.55,.76,1),44,.8,.25); notfor(soft((-2.8,-3.2,1.2),(0,.2,2.2),1.2,26,(1,.80,.62)),e_); notfor(spot((1.9,3.0,4.3),(-.1,.1,2.25),900,(.55,.74,1),40,.7,.12),e_); notfor(soft((2.2,-2.6,4.2),(.1,.2,2.2),1.0,70,(.62,.80,1)),e_)
    soft((-2.2,-4.5,2.7),(0,0,1.1),1.5,106,(1,.93,.86)); soft((2.8,-3.2,1.5),(.2,0,1),1.5,40,(.60,.80,1)); notfor(sun((.75,.30,-.35),1.5,2,(1,.80,.60)),e_); onlyfor(soft((-.9,-4.9,2.1),(.05,0,1.1),1.7,120,(1,.96,.90)),e_); onlyfor(soft((2.9,-2.2,2.2),(.4,0,1.1),1.6,44,(.90,.95,1)),e_); onlyfor(spot((-2.8,2.2,2.4),(-.4,0,1.3),900,(1,.74,.48),40,.7,.12),e_); view(.95,1.0,12,4)

def i3(): # Coyote vs. Acme: the desert, the sunshine, and the one thing that always comes down
    skyb([(-.3,'#7a3f22'),(-.01,'#ffd9a0'),(.05,'#f6c58e'),(.14,'#9fc7cf'),(.32,'#4f9cc4'),(1,'#1f6ea6')],.85,1.0); rn=random.Random(31); nr=np.random.default_rng(5)
    cloudsheet('s3/t/clouds.png',52,24,(4,46,13)); 
    nx,ny=420,640; x=np.linspace(-5,5,nx); y=np.linspace(-5.7,14,ny); X,Y=np.meshgrid(x,y); N=lambda f,s_: smooth_noise(nx,ny,f,s_); hz=lambda a,b: 0
    Rr=np.sqrt((X+.02)**2+(Y+.05)**2); an=np.arctan2(Y+.05,X+.02); ck=np.zeros_like(X) # the ground has been hit before
    for k in range(13):
        a=k*2*math.pi/13+rn.uniform(-.2,.2); L_=rn.uniform(.9,2.1); w0=rn.uniform(.018,.032); aa=a+.16*np.sin(Rr*5+k*2)+.09*np.sin(Rr*13+k); d=Rr*np.abs(np.sin(an-aa)); ck=np.maximum(ck,np.where(np.cos(an-aa)>0,np.exp(-(d/(w0*(1.25-Rr/L_).clip(.1,1)))**2),0)*(Rr<L_)*(Rr>.25))
    Z=.16*N(6,1)+.07*N(16,2)+.035*N(44,3)+.018*N(110,4)+.008*N(200,5)+.10*np.exp(-((Rr-.95)/.22)**2)*(.7+N(20,7))-.07*np.exp(-(Rr/.75)**4)-.13*ck-.02
    gz3=lambda a,b: float(Z[min(ny-1,max(0,int(round((b+5.7)/19.7*(ny-1))))),min(nx-1,max(0,int(round((a+5)/10*(nx-1)))))]); gd=grainy('B3gd','#d08a4e','#9a5228',4.5,.95); field(X,Y,Z,gd)
    st=grainy('B3rk','#b8683a','#6e3419',3.5); O=rocks_(st,range(21,29)); P=[]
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
    # the anvil
    def sm(a,b,k): h_=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h_)+a*h_-k*h_*(1-h_)
    bx=lambda X,Y,Z,c,hf,r_: (lambda q0,q1,q2: np.sqrt(np.maximum(q0,0)**2+np.maximum(q1,0)**2+np.maximum(q2,0)**2)+np.minimum(np.maximum(q0,np.maximum(q1,q2)),0)-r_)(np.abs(X-c[0])-hf[0]+r_,np.abs(Y-c[1])-hf[1]+r_,np.abs(Z-c[2])-hf[2]+r_)
    def fa(X,Y,Z):
        top=bx(X,Y,Z,(.03,0,.20),(.36,.145,.085),.016); hx=np.clip((X+.33)/-.42,0,1); hr=.118*(1-hx)**.75+.012; horn=np.maximum(np.sqrt(Y**2+((Z-.205-.045*hx**2)*1.15)**2)-hr,np.maximum(X+.31,-X-.76)); stp=bx(X,Y,Z,(-.33,0,.165),(.07,.125,.07),.014)
        wst=bx(X,Y,Z,(.03,0,-.02),(.145-.05*0+.9*np.clip(np.abs(Z+.02)-.05,0,1)**1.25,.095+.25*np.clip(np.abs(Z+.02)-.06,0,1),.19),.03); bs=bx(X,Y,Z,(.03,0,-.245),(.31,.185,.065),.022); ft=np.sqrt((X-.03)**2+(Z+.335)**2)-.135
        d=sm(sm(np.minimum(top,np.minimum(horn,stp)),wst,.07),bs,.05); d=np.maximum(d,-np.maximum(ft,-10)); hd=np.maximum(np.abs(X-.31)-.022,np.abs(Y)-.022); d=np.maximum(d,-np.maximum(hd,-(Z-.18))); return d
    irn=mat('B3ir',(.060,.062,.068,1),.40,.85); bump(irn,26,.010,8); bump(irn,7,.012,4); g=bpy.data.objects.new('anv',None); C.objects.link(g); a=sdfmesh('teamB-anvil',fa,irn,(-.80,-.24,-.34),(.44,.24,.32),170); a.parent=g
    tx_=text('ACME',.150,.014,mat('B3wh',hexc('#f2e6cf'),.7),.002); tx_.parent=g; tx_.location=(.045,-.146,.155); tx_.rotation_euler=(math.radians(90),0,0); t2=text('500 lbs',.060,.010,bpy.data.materials['B3wh'],.001); t2.parent=g; t2.location=(.03,-.186,-.262); t2.rotation_euler=(math.radians(90),0,0)
    g.location=(.34,-.42,2.00); g.rotation_euler=(.06,.34,.20); g.scale=(.86,.86,.86)
    rp_=mat('B3rp',hexc('#c9a266'),.9); bump(rp_,60,.004,3)
    tg=bpy.data.objects.new('B3tg',None); C.objects.link(tg); tg.location=(-.47,-.34,1.70); tg.rotation_euler=(.10,.30,.10); o=leaf_('s3/t/teamB-tag.png',.60,.327,.10,1.3) if 0 else ground('s3/t/teamB-tag.png',.60,.327,(0,0,0)); o.parent=tg; o.rotation_euler=(math.radians(90),0,0); q=o.modifiers.new('s','SOLIDIFY'); q.thickness=.006
    tw_=mat('B3tw',hexc('#d8c49a'),.9); hl_=Matrix.Translation(tg.location)@tg.rotation_euler.to_matrix().to_4x4()@Vector((-.242,0,0)); en=Vector((.02,-.40,2.10)); wire([hl_,hl_+Vector((-.05,-.02,.10)),hl_+Vector((.10,-.02,.30)),hl_.lerp(en,.6)+Vector((0,-.02,.13)),en],.0065,tw_); wire([hl_,hl_+Vector((-.03,.01,.09)),hl_+Vector((.13,.01,.27)),hl_.lerp(en,.62)+Vector((0,.01,.10)),en],.0065,tw_)
    # a broken crate of the firm, and the seed that never worked
    for x_,y_,a_,b_,L_ in((-.14,-3.92,.09,.0,.74),(-.42,-3.66,-.38,.0,.52)):
        zz=gz3(x_,y_)+.035; g2=bpy.data.objects.new('B3pk',None); C.objects.link(g2); g2.location=(x_,y_,zz+b_); g2.rotation_euler=(.14,.03,a_); pm=printed('B3pl%d'%int(L_*100),'s3/t/teamB-plank.png','X',.74,.163,rough=.85,wear=0); o=box_(L_,.030,.163,(0,0,0),pm,.004,g2); o.rotation_euler=(math.radians(-90),0,0)
        for s_ in(-1,1): q=dots([(s_*(L_/2-.03),.045,.016,.008),(s_*(L_/2-.03),-.045,.016,.008)],mat('B3nl',(.05,.05,.055,1),.4,.9),1); q.parent=g2
    SD=[mat('B3s%d'%k,hexc(c),.6) for k,c in enumerate(('#f0c04a','#d99a2e','#f7dc8a'))]
    for m in SD: dots([(a,b,gz3(a,b)+max(0,.045*(1-math.hypot(a-.36,(b+3.88)*1.2)/.20))*rn.random()+.004,rn.uniform(.0055,.0090)) for a,b in [(.36+rn.gauss(0,.10),-3.88+rn.gauss(0,.075)) for _ in range(260)]],m,1)
    # what the blow has thrown up
    strew(rocks_(st,(41,42,43)),[(x_,y_,z_,k_) for x_,y_,z_,k_ in [(rn.uniform(-1.0,1.1),rn.uniform(-1.2,.6),rn.uniform(.25,1.5),rn.uniform(.010,.040)) for _ in range(60)] if abs(x_-.02)>.66 or y_>.2],rn)
    e_=put(tape('coyote-vs-acme',4,.6),0,0,h/2-.13,rx=-10,ry=16,rz=-13)
    notfor(sun((.62,.46,-.66),4.3,.7,(1,.88,.70)),e_); spot((3.0,2.4,2.9),(.3,0,1.3),700,(1,.72,.42),42,.7,.15); spot((-2.8,2.6,3.2),(-.2,0,1.4),520,(.66,.86,1),42,.7,.15)
    soft((-2.2,-4.5,2.9),(0,0,1.0),1.5,118,(1,.95,.88)); soft((2.8,-3.2,1.5),(.2,0,1),1.5,40,(1,.70,.44)); notfor(soft((-1.4,-2.8,3.4),(.1,.1,2.4),.8,46,(1,.95,.88)),e_); onlyfor(spot((.75,-2.1,5.0),(.05,-.1,1.2),620,(1,.92,.78),40,.5,.03),e_); view(.78,1.02,14,-3)
LIFT.update(i2=55,i3=85); TOPS.update(i1=.255,i2=.27,i3=.265)
E_LIST=dict(i1=('fatherland',4,-4,(42,(1,1,1)),1),i2=('wildwood',4,6,(44,(1,.95,.88)),-1),i3=('coyote-vs-acme',4,-3,(36,(1,.96,.90)),-1))
for _n_,(_s,_v,_r,_k,_d) in E_LIST.items(): globals()[_n_]=_e(globals()[_n_],_s,_v,_r,_k,sink=None if _n_=='i2' else 0,side=_d)
