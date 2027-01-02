# team A: scenes f1, f2 ...; helpers of story3d_new.py are all there
TA_SEEN=set(); LIFT.update(f2a=116,f1=10,f2=82,f3=135,f4=70); TOPS.update(f2a=.20,f1=.205,f2=.20,f3=.245,f4=.25)
def tA_done(): TA_SEEN.update(o.name for o in bpy.data.objects) # what was there before the ticket
def tA_cut(pic_,w_,hh,bend,seed): # a small thing cut from a picture, bent, with a real thickness of light
    n=14; u=np.linspace(0,1,n); U,V_=np.meshgrid(u,u); D=bend*(.9*(U-.5)**2+.5*(V_-.5)**2+.10*np.sin(U*6+seed)+.08*np.sin(V_*7+seed*2)); o=field((U-.5)*w_,(.5-V_)*hh*-1+0*D,D*w_,one('tAc'+pic_,lambda: bpy.data.materials.new(pic_))); m=o.data.materials[0]; lay=o.data.uv_layers.new(name='u'); L_=np.zeros(len(o.data.loops),int); o.data.loops.foreach_get('vertex_index',L_); lay.data.foreach_set('uv',np.stack([U.ravel()[L_],V_.ravel()[L_]],1).ravel())
    if not m.get('ok'):
        m['ok']=1; m.use_nodes=True; t=m.node_tree; t.nodes.clear(); A=t.nodes.new; im=A('ShaderNodeTexImage'); im.image=bpy.data.images.load(OS_.path.abspath(pic_)); d1=A('ShaderNodeBsdfDiffuse'); tl=A('ShaderNodeBsdfTranslucent'); gs=A('ShaderNodeBsdfGlossy'); gs.inputs['Roughness'].default_value=.38; mx=A('ShaderNodeMixShader'); mx.inputs[0].default_value=.35; m3=A('ShaderNodeMixShader'); m3.inputs[0].default_value=.07; tr=A('ShaderNodeBsdfTransparent'); m2=A('ShaderNodeMixShader'); ou=A('ShaderNodeOutputMaterial'); L=t.links
        for n_ in(d1,tl): L.new(im.outputs[0],n_.inputs['Color'])
        L.new(d1.outputs[0],mx.inputs[1]); L.new(tl.outputs[0],mx.inputs[2]); L.new(mx.outputs[0],m3.inputs[1]); L.new(gs.outputs[0],m3.inputs[2]); L.new(im.outputs[1],m2.inputs[0]); L.new(tr.outputs[0],m2.inputs[1]); L.new(m3.outputs[0],m2.inputs[2]); L.new(m2.outputs[0],ou.inputs[0])
    return o
def tA_uvplane(pic_,w_,hh,rough=.35,e=1.0): # a front with its own small lights
    m=pic(pic_,w_,hh,e); q=m.node_tree.nodes['Principled BSDF']; q.inputs['Roughness'].default_value=rough; q.inputs['Base Color'].default_value=(.05,.04,.055,1); return m
def tA_layer(n,c0,c1,c2,rough=(.28,.62),metal=.6,sc=1.0,edge='#c9bccf',kind=None,cell=(.014,.014),scr_=.30): # metal that has been used: stains, grain, scratches, dirt in the corners, bare edges
    m=mat(n,hexc(c1),.4,metal,Specular_IOR_Level=.5); t,A,L,q,co,noise,ramp,mixc,math_,bmp=nodes_(m); ge=A('ShaderNodeNewGeometry'); P=ge.outputs['Position']
    big=noise(2.3*sc,7,.6,.4,P); fine=noise(38*sc,6,.6,0,P); col=ramp(big,(.32,hexc(c0)),(.50,hexc(c1)),(.70,hexc(c2))); col=mixc(ramp(fine,(.35,(.62,.62,.62,1)),(.65,(1.18,1.18,1.18,1))),(0,0,0,1),col) if 0 else mixc(.55,col,ramp(fine,(.35,(.45,.45,.45,1)),(.65,(1,1,1,1))),'MULTIPLY')
    mp=A('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(3*sc,90*sc,60*sc); mp.inputs['Rotation'].default_value=(0,0,.5); L(P,mp.inputs[0]); sc_=noise(1.0,3,.5,.6,mp.outputs[0]); scr=ramp(sc_,(.66,(0,0,0,1)),(.72,(1,1,1,1))); col=mixc(math_('MULTIPLY',scr,scr_),col,hexc(edge))
    bv=A('ShaderNodeBevel'); bv.samples=4; bv.inputs[0].default_value=.008; dt=A('ShaderNodeVectorMath'); dt.operation='DOT_PRODUCT'; L(bv.outputs[0],dt.inputs[0]); L(ge.outputs['True Normal'],dt.inputs[1]); wear=ramp(dt.outputs['Value'],(.90,(1,1,1,1)),(.985,(0,0,0,1))); col=mixc(math_('MULTIPLY',math_('MULTIPLY',wear,ramp(noise(21,5,.6,0,P),(.42,(0,0,0,1)),(.56,(1,1,1,1)))),.75),col,hexc(edge))
    ao=A('ShaderNodeAmbientOcclusion'); ao.samples=4; ao.inputs['Distance'].default_value=.05; col=mixc(.8,col,ramp(ao.outputs['AO'],(.25,(.16,.14,.17,1)),(.85,(1,1,1,1))),'MULTIPLY'); h_=fine; nrm=bmp(fine,.0012); nrm=bmp(sc_,.0006,nrm)
    if kind: # perforated sheet, or a row of drives
        m2=A('ShaderNodeMapping'); m2.inputs['Scale'].default_value=(1/cell[0],0,1/cell[1]); L(co.outputs['Object'],m2.inputs[0]); vo=A('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value=1; vo.inputs['Randomness'].default_value=0; vo.distance='EUCLIDEAN' if kind=='perf' else 'CHEBYCHEV'; L(m2.outputs[0],vo.inputs['Vector']); d=vo.outputs['Distance']; hole=ramp(d,(.30,(1,1,1,1)),(.36,(0,0,0,1))) if kind=='perf' else ramp(d,(.42,(0,0,0,1)),(.455,(1,1,1,1))); col=mixc(hole,col,(.004,.003,.006,1)); nrm=bmp(math_('SUBTRACT',1,hole),.004,nrm)
    L(col,q.inputs['Base Color']); L(nrm,q.inputs['Normal']); mr=A('ShaderNodeMapRange'); mr.inputs[1].default_value=.35; mr.inputs[2].default_value=.65; mr.inputs[3].default_value=rough[0]; mr.inputs[4].default_value=rough[1]; L(noise(5*sc,7,.65,.8,P),mr.inputs[0]); L(mr.outputs[0],q.inputs['Roughness']); return m
def tA_rubber(n,c): # a cable: dull skin, grey dust on top, small shine where hands have been
    m=mat(n,hexc(c),.42); t,A,L,q,co,noise,ramp,mixc,math_,bmp=nodes_(m); ge=A('ShaderNodeNewGeometry'); P=ge.outputs['Position']; a=hexc(c); col=ramp(noise(6,6,.6,0,P),(.34,tuple(v*.62 for v in a[:3])+(1,)),(.52,a),(.70,tuple(min(1,v*1.18+.012) for v in a[:3])+(1,))); sp=A('ShaderNodeSeparateXYZ'); L(ge.outputs['Normal'],sp.inputs[0]); du=math_('MULTIPLY',ramp(sp.outputs['Z'],(.45,(0,0,0,1)),(1,(1,1,1,1))),ramp(noise(26,8,.7,0,P),(.44,(0,0,0,1)),(.66,(1,1,1,1)))); col=mixc(math_('MULTIPLY',du,.38),col,hexc('#9a8f9c')); ao=A('ShaderNodeAmbientOcclusion'); ao.samples=4; ao.inputs['Distance'].default_value=.06; col=mixc(.7,col,ramp(ao.outputs['AO'],(.2,(.25,.22,.27,1)),(.8,(1,1,1,1))),'MULTIPLY'); L(col,q.inputs['Base Color']); mr=A('ShaderNodeMapRange'); mr.inputs[3].default_value=.24; mr.inputs[4].default_value=.62; L(noise(11,6,.6,0,P),mr.inputs[0]); L(mr.outputs[0],q.inputs['Roughness']); L(bmp(noise(120,3,.6,0,P),.0006),q.inputs['Normal']); return m
def f1(): # Artificial: deep in the hall of machines hangs a thing that hundreds of cables feed
    world(.05,(.8,.7,1)); rn=random.Random(3); fr=tA_layer('tA_frame','#3d3549','#494056','#554b64',(.30,.55),.30,scr_=.06); fl=tA_layer('tA_tile','#483e54','#5f536c','#776985',(.08,.42),.18,.8,'#c3b6cc'); scw=mat('tA_screw',hexc('#a59bab'),.28,.9); r2=random.Random(77); gp=mat('tA_gap',hexc('#050406'),.6)
    box_(9,26,.05,(0,8,-.06),gp,0)
    for i in range(-3,4):
        for j in range(24): box_(.592,.592,.05,(i*.6,-5.1+j*.6,-.025+rn.uniform(-.002,.002)),fl,.006)
    SC=[(i*.6+a,-5.1+j*.6+b_,.0015,.0085) for i in range(-3,4) for j in range(14) for a in(-.262,.262) for b_ in(-.262,.262)]; dots(SC,scw,2)
    dots([(r2.uniform(-1.3,1.3),r2.uniform(-3.2,1.5),.002,r2.uniform(.0012,.0040)) for _ in range(900)],mat('tA_crumb',hexc('#8d8292'),.9),1)
    st1=tA_layer('tA_st1','#4a4157','#564c64','#62576f',(.26,.5),.30,scr_=.07); st2=tA_layer('tA_st2','#6a5e79','#776a87','#857795',(.24,.46),.30,scr_=.07); pf=tA_layer('tA_pf','#4f465d','#5b5169','#675c77',(.3,.55),.25,1.0,'#c9bccf','perf',(.0135,.0135),.05); dv=tA_layer('tA_dv','#453c52','#50475e','#5c526b',(.25,.5),.25,1.0,'#c9bccf','bay',(.052,.20),.05); LED={c:[] for c in('#ff8a2e','#ffb64e','#a67cff','#ff5a2a')}; lab9=mat('tA_labl',hexc('#d8cdb9'),.7); ink=mat('tA_ink',hexc('#2a2430'),.8); HN=[]; SR=[]; gl9=mat('tA_port',hexc('#060508'),.5)
    for s_ in(-1,1): # cabinets: a frame, and in it machines of different heights and depths
        for j in range(17):
            y=-3.6+j*.86; x=s_*1.42; near=y<5.5; box_(.60,.84,2.62,(x+s_*.335,y,1.31),fr,.008)
            for dy in(-.41,.41): box_(.07,.034,2.60,(x-s_*.015,y+dy,1.31),fr,.006)
            for z_ in(.045,2.575): box_(.07,.80,.07,(x-s_*.015,y,z_),fr,.006)
            z=.10
            while z<2.50:
                hh=r2.choice((.075,.075,.15,.15,.225,.30)); hh=min(hh,2.54-z); k_=r2.random(); d_=r2.uniform(.0,.030); m=pf if k_<.36 else dv if k_<.72 else st2 if k_<.86 else st1; xf=x-s_*(.005+d_); o=box_(.765,.05,hh-.008,(xf+s_*.022,y,z+hh/2),m,.004); o.rotation_euler=(0,0,math.radians(90*s_)); fx=xf-s_*.005
                if near:
                    for dy in(-.362,.362): SR.append((fx-s_*.0005,y+dy,z+hh/2,.0068))
                    if hh>.1 and r2.random()<.6:
                        for dy in(-.335,.335): HN.append([(fx,y+dy,z+.03),(fx-s_*.022,y+dy,z+.034),(fx-s_*.022,y+dy,z+hh-.042),(fx,y+dy,z+hh-.038)])
                    if r2.random()<.30: lz=z+hh*r2.uniform(.35,.65); ly=y+r2.uniform(-.25,.25); w_=r2.uniform(.06,.12); a_=r2.uniform(-.05,.05); o=box_(.002,w_,.026,(fx-s_*.0016,ly,lz),lab9,0); o.rotation_euler=(a_,0,0); [box_(.0006,w_*r2.uniform(.4,.8),.0028,(fx-s_*.003,ly,lz+q_),ink,0) for q_ in(-.006,.001,.008)]
                n9=r2.randint(3,13); y9=y+r2.uniform(-.30,.05); z9=z+hh*r2.choice((.28,.5,.72))
                for q_ in range(n9):
                    if r2.random()<.8: LED[r2.choice(('#ff8a2e','#ff8a2e','#ffb64e','#a67cff','#ff5a2a'))].append((fx-s_*.002,y9+q_*.026,z9,.0042 if near else .006))
                if m is dv:
                    for q_ in range(13):
                        if r2.random()<.6: LED[r2.choice(('#ff8a2e','#ffb64e','#a67cff'))].append((fx-s_*.002,y-.325+q_*.052,z+hh*.80,.0036 if near else .005))
                z+=hh
    for c,P_ in LED.items(): dots(P_,shine(hexc(c),16),1)
    dots(SR,scw,2); [wire(P_,.0045,scw) for P_ in HN]
    for s_ in(-1,1): # their lights colour the aisle
        for y_,z_,c_ in((.4,.8,'#ff8a3a'),(1.6,1.9,'#9a6cff'),(3.0,1.0,'#ff8a3a'),(4.6,1.7,'#9a6cff')): a_=area((s_*1.34,y_,z_),(0,y_-.6,z_-.3),.5,3.2 if c_=='#ff8a3a' else 15,hexc(c_)[:3],.9); a_.visible_camera=False; a_.visible_glossy=False
    TR=[]
    for x in(-.62,.62): # trays under the ceiling
        for dx in(-.17,.17): box_(.02,20,.07,(x+dx,5,2.86),fr,0)
        for j in range(44): box_(.34,.025,.015,(x,-4.6+j*.45,2.83),fr,0)
        for j in range(12):
            for dx in(-.17,.17): box_(.012,.012,.40,(x+dx,-3.2+j*1.5,3.05),scw,0)
        for k in range(9): TR.append([(x-.13+k*.032+r2.uniform(-.012,.012),-4.5+q_*1.1,2.855+r2.uniform(0,.03)) for q_ in range(17)])
    box_(3.6,24,.05,(0,7,3.25),mat('tA_ceil',hexc('#1a151f'),.8),0)
    for j in range(9): o=box_(.09,1.1,.02,(0,.9+j*1.9,3.19),shine(hexc('#cdb8ff'),11.0),0)
    K=[tA_rubber('tA_c%d'%k,c) for k,c in enumerate(('#2a2730','#35303c','#e0651c','#f08a3a','#7a48c8','#d9cfe2','#2a8f93'))]; pl_=mat('tA_plug',hexc('#d9d4de'),.22,Transmission_Weight=.35,IOR=1.45); [wire(P_,.014,K[k%2 if k%4 else 4]) for k,P_ in enumerate(TR)]
    for k in range(120): # every cable comes out of a machine and goes into its back
        s_=(-1,1)[k%2]; m=rn.choice(K); z0=rn.choice((.55,.9,1.25,1.6,1.95,2.3))+rn.uniform(-.06,.06); y0=rn.uniform(.7,4.6); xe=s_*rn.uniform(.05,.50); ze=min(1.95,max(.45,z0*.7+rn.uniform(-.2,.45))); ye=.16; sag=rn.uniform(.12,.55); P=[(s_*1.43,y0,z0),(s_*1.30,y0,z0-.01)]
        for i in range(1,8): u=i/8; P.append((s_*1.30+(xe-s_*1.30)*(u*u*(3-2*u)),y0+(ye+.22-y0)*u**.85,z0+(ze-z0)*u-sag*math.sin(u*math.pi)))
        wire(P+[(xe,ye+.14,ze),(xe,ye,ze)],rn.choice((.011,.014,.018)),m); box_(.05,.022,.022,(s_*1.40,y0,z0),pl_,.003)
    LAID=[]; TOPZ=[0]
    def laid(P,r_): # the same way over the floor, but one cable lies over the other, in contact, and comes down again
        P=np.array(P,float); n_=len(P)-1; kn=np.concatenate([[0]*3,np.linspace(0,1,n_-1),[1]*3]); u=np.linspace(0,1-1e-9,460); B=[((u>=kn[i])&(u<kn[i+1])).astype(float) for i in range(len(kn)-1)]
        for g in(1,2,3): B=[(np.where(kn[i+g]>kn[i],(u-kn[i])/max(kn[i+g]-kn[i],1e-12),0)*B[i] if kn[i+g]>kn[i] else 0*u)+((kn[i+g+1]-u)/max(kn[i+g+1]-kn[i+1],1e-12)*B[i+1] if kn[i+g+1]>kn[i+1] else 0*u) for i in range(len(B)-1)]
        Q=sum(b_[:,None]*p_[None] for b_,p_ in zip(B,P)); z=np.full(len(Q),r_+.0015)
        for q,rj in LAID: d=np.hypot(Q[:,None,0]-q[None,:,0],Q[:,None,1]-q[None,:,1]); R=r_+rj+.001; z=np.maximum(z,np.where(d<R,q[None,:,2]+np.sqrt(np.maximum(R*R-d*d,0)),0).max(1))
        s_l=np.concatenate([[0],np.cumsum(np.hypot(np.diff(Q[:,0]),np.diff(Q[:,1])))]); z=(z[None]-.34*np.abs(s_l[:,None]-s_l[None])).max(1); w=z.copy()
        for _ in range(14): w[1:-1]=np.maximum(z[1:-1],(w[:-2]+2*w[1:-1]+w[2:])/4)
        cl_=np.clip((np.abs(Q[:,1])-.36)/.5,0,1); w=w*cl_+(r_+.0015)*(1-cl_) # flat where the tape stands on them (nobody sees it there)
        Q[:,2]=w; LAID.append((Q,r_)); m_=np.abs(Q[:,1])<.34; TOPZ[0]=max(TOPZ[0],float((w[m_]+r_).max()) if m_.any() else 0); return Q
    for k in range(16): # the rest lies on the floor
        m=rn.choice(K); x=rn.uniform(-.9,.9); P=[(x,rn.uniform(.6,2.5),.02)]
        for i in range(10+k%4): P.append((P[-1][0]+rn.uniform(-.30,.30),P[-1][1]-rn.uniform(.25,.62),.018))
        r9=rn.choice((.011,.014)); Q=laid(P,r9); wire([tuple(q) for q in Q],r9,m); P=P[:-1]+[(P[-1][0],P[-1][1],max(.014,float(Q[-1,2])))]; d=Vector(P[-1])-Vector(P[-2]); o=box_(.030,.055,.026,P[-1],pl_,.003); o.rotation_euler=(0,0,math.atan2(d.y,d.x)-math.pi/2)
    for y_,c_,e_l in((.6,'#ffb27a',95),(2.9,'#b795ff',120),(5.4,'#ffa25e',130),(8.4,'#b795ff',150)): a_=soft((0,y_,3.12),(0,y_,0),.9,e_l,hexc(c_)[:3]); a_.data.size_y=1.7
    for s_ in(-1,1): a_=soft((-s_*.5,-1.6,1.9),(s_*1.42,.8,1.3),.5,34,(1,.86,.74) if s_>0 else (.84,.74,1))
    haze(3.2,17,3.4,(0,9.6,1.6),.022,(.86,.74,1),.45,0); spot((0,17,2.2),(0,0,1.4),3800,'#ff8a3a',34,.7,.3); dots([(0,16.6,1.55,.10)],shine((1,.45,.14,1),30),3)
    e_=put(tape('artificial',3.5,.6),0,0,h/2+TOPZ[0],rx=0,ry=0,rz=-9); print('on the cables',round(TOPZ[0],3))
    spot((-1.3,2.3,2.9),(-.1,0,1.2),170,'#a06cff',60,.7,.12); spot((1.3,2.2,2.7),(.3,0,1.2),240,'#ff7d2a',60,.7,.12); notfor(soft((-.6,-2.2,3.0),(0,1.4,2.5),.5,120,(1,.90,.80)),e_); notfor(soft((0,-2.6,1.2),(-1.4,1.0,1.2),.6,40,(1,.9,.8)),e_); onlyfor(soft((-2.0,-4.5,2.6),(0,0,1.1),1.4,265,(1,.96,.92)),e_); notfor(soft((-1.3,-3.9,2.9),(.3,-1.2,0),.6,135,(.98,.88,.92)),e_); [notfor(soft((-s_*.7,-2.6,2.3),(s_*1.42,1.2,1.3),.5,95,(.86,.80,1)),e_) for s_ in(-1,1)]; spot((.0,1.2,3.1),(0,-2.2,0),760,(.84,.78,1),62,.6,.10); soft((2.4,-3.2,1.4),(.2,0,1),1.2,70,(1,.62,.38)); cam((.0,-4.1,.72),(0,0,1.16),50,12,(0,-.2,1),0); tA_done()
def f2(): # All of a Sudden: the quay where they talk until morning; the metro crosses, maple leaves of Kyoto lie on the wet boards
    world(.010,(.6,.7,1)); rn=random.Random(8); nr=np.random.default_rng(2)
    r2=random.Random(41); lightsheet('s3/t/teamA-city2-base.png',22,11,(-1.0,24,4.95),1.0); lightsheet('s3/t/teamA-night.png',26,11,(-.5,25,6.6),.85); cloudsheet('s3/t/teamA-mist.png',26,2.6,(0,20,.55)); bpy.data.objects['s3/t/teamA-mist.png'].visible_glossy=False
    lightsheet('s3/t/teamA-city2-base.png',7.5,3.9,(.1,1.92,2.55),1.15); q=[o for o in bpy.data.objects if o.name.startswith('s3/t/teamA-city2-base')][-1]; q.visible_camera=False # what the puddles on the deck see
    nx,ny=300,520; x=np.linspace(-9,9,nx); y=1.75+22.1*np.linspace(0,1,ny)**1.6; X,Y=np.meshgrid(x,y); Z=-.42+.0042*np.sin(Y*5+1.4*np.sin(X*1.1)+.5*np.sin(X*3.1))+.0026*np.sin(Y*11+2*np.sin(X*.7+Y*.3))+.0016*np.sin(X*5+Y*3); wa=mat('tA_sein',hexc('#05070f'),.07,IOR=1.33); bump(wa,4,.0045,3); field(X,Y,Z,wa)
    def deck(n,c0,c1,c2,wet=1,rust=True): # old boards outdoors: grey and brown, grain that runs round the knots, cracks, dirt in the joints, water that stays
        m=mat(n,hexc(c1),.6,Specular_IOR_Level=.5); t,A,L,q,co,noise,ramp,mixc,math_,bmp=nodes_(m); oi=A('ShaderNodeObjectInfo'); ge=A('ShaderNodeNewGeometry'); P=ge.outputs['Position']; off=A('ShaderNodeVectorMath'); off.operation='MULTIPLY_ADD'; cb=A('ShaderNodeCombineXYZ'); [L(oi.outputs['Random'],cb.inputs[q_]) for q_ in(0,1)]; off.inputs[0].default_value=(1,1,1); ad=A('ShaderNodeVectorMath'); ad.operation='SCALE'; L(cb.outputs[0],ad.inputs[0]); ad.inputs['Scale'].default_value=37.0; av=A('ShaderNodeVectorMath'); av.operation='ADD'; L(co.outputs['Object'],av.inputs[0]); L(ad.outputs[0],av.inputs[1]); V=av.outputs[0]
        mk=A('ShaderNodeMapping'); mk.inputs['Scale'].default_value=(1.1,4.2,1); L(V,mk.inputs[0]); kn=A('ShaderNodeTexVoronoi'); kn.inputs['Scale'].default_value=1; L(mk.outputs[0],kn.inputs['Vector']); kd=kn.outputs['Distance']; near=ramp(kd,(.0,(1,1,1,1)),(.26,(0,0,0,1)))
        sp=A('ShaderNodeSeparateXYZ'); L(V,sp.inputs[0]); cy=math_('ADD',math_('MULTIPLY',sp.outputs['Y'],46),math_('MULTIPLY',near,5.5)); cg=A('ShaderNodeCombineXYZ'); L(math_('MULTIPLY',sp.outputs['X'],1.7),cg.inputs[0]); L(cy,cg.inputs[1]); gr=noise(1.0,7,.62,.5,cg.outputs[0]); cg2=A('ShaderNodeCombineXYZ'); L(math_('MULTIPLY',sp.outputs['X'],6),cg2.inputs[0]); L(math_('MULTIPLY',cy,3.4),cg2.inputs[1]); g2=noise(1.0,5,.6,.2,cg2.outputs[0])
        col=ramp(gr,(.30,hexc(c0)),(.50,hexc(c1)),(.72,hexc(c2))); col=mixc(.45,col,ramp(g2,(.34,(.38,.38,.40,1)),(.62,(1,1,1,1))),'MULTIPLY'); col=mixc(math_('MULTIPLY',ramp(kd,(.0,(1,1,1,1)),(.10,(0,0,0,1))),.85),col,hexc('#1c1216'))
        bd=ramp(oi.outputs['Random'],(0,(.58,.56,.62,1)),(.5,(.88,.86,.90,1)),(1,(1.0,1.0,1.0,1))); col=mixc(1,col,bd,'MULTIPLY'); grey=ramp(noise(1.1,7,.6,.5,P),(.42,(0,0,0,1)),(.62,(1,1,1,1))); col=mixc(math_('MULTIPLY',grey,.55),col,hexc('#7b7785'))
        cr=ramp(gr,(.255,(1,1,1,1)),(.285,(0,0,0,1))); col=mixc(math_('MULTIPLY',cr,.9),col,(.006,.004,.006,1)); so=A('ShaderNodeSeparateXYZ'); L(co.outputs['Object'],so.inputs[0]); ay=math_('ABSOLUTE',so.outputs['Y'],0); ej=math_('ADD',ay,math_('MULTIPLY',g2,.016)); col=mixc(.92,col,ramp(ej,(.086,(1,1,1,1)),(.108,(.12,.09,.11,1))),'MULTIPLY') # dirt along the joints
        if rust: # brown water has run from every nail
            pw=A('ShaderNodeSeparateXYZ'); L(P,pw.inputs[0]); lat=math_('ABSOLUTE',math_('SUBTRACT',ay,.060),0)
            for yn in(-3.2,-1.6): lo=math_('SUBTRACT',yn,pw.outputs['Y']); dn=math_('ADD',math_('ADD',math_('MULTIPLY',lat,1.0),math_('MULTIPLY',math_('MAXIMUM',lo,0),.085)),math_('MULTIPLY',math_('MAXIMUM',math_('SUBTRACT',-.010,lo),0),9)); dn=math_('ADD',dn,math_('MULTIPLY',g2,.008)); col=mixc(math_('MULTIPLY',ramp(dn,(.004,(1,1,1,1)),(.021,(0,0,0,1))),.80),col,hexc('#2a1512'))
        bv=A('ShaderNodeBevel'); bv.samples=4; bv.inputs[0].default_value=.010; dt=A('ShaderNodeVectorMath'); dt.operation='DOT_PRODUCT'; L(bv.outputs[0],dt.inputs[0]); L(ge.outputs['True Normal'],dt.inputs[1]); ed=ramp(dt.outputs['Value'],(.92,(1,1,1,1)),(.99,(0,0,0,1))); col=mixc(math_('MULTIPLY',math_('MULTIPLY',ed,ramp(noise(13,5,.6,0,P),(.45,(0,0,0,1)),(.60,(1,1,1,1)))),.55),col,hexc('#b3a8ad'))
        pu=noise(1.25,5,.52,.6,P); wt=ramp(pu,(.47,(0,0,0,1)),(.57,(1,1,1,1))) ; po=ramp(pu,(.575,(0,0,0,1)),(.595,(1,1,1,1))) ; col=mixc(math_('MULTIPLY',wt,.52*wet),col,(.05,.04,.055,1),'MIX') if 0 else mixc(math_('MULTIPLY',wt,.75*wet),col,(.34,.32,.37,1),'MULTIPLY'); L(col,q.inputs['Base Color'])
        ro=math_('ADD',math_('MULTIPLY',gr,.35),.42); ro=math_('SUBTRACT',ro,math_('MULTIPLY',wt,.34*wet)); ro=math_('MAXIMUM',math_('SUBTRACT',ro,math_('MULTIPLY',po,.6*wet)),.025); L(ro,q.inputs['Roughness']); n=bmp(gr,.010); n=bmp(g2,.0032,n); n=bmp(math_('SUBTRACT',1,cr),.009,n); mn=A('ShaderNodeMix'); mn.data_type='VECTOR'; L(math_('MULTIPLY',po,.97*wet),mn.inputs[0]); L(n,mn.inputs[4]); L(ge.outputs['Normal'],mn.inputs[5]); L(mn.outputs[1],q.inputs['Normal']); return m # still water lies level
    wd=deck('tA_deck','#272129','#4b434c','#736a74')
    for i in range(-22,23): # old boards that run to the water, none quite like the next
        y_=rn.uniform(-.2,.2)
        for k_ in(-3.9,.02): o=box_(3.9,.196,.06,(i*.209+.02,k_+(y_ if k_<0 else 0)+(-.25 if k_>0 else 0),-.03+rn.uniform(-.005,.005)),wd,.008); o.rotation_euler=(rn.uniform(-.010,.010),0,math.radians(90)+rn.uniform(-.004,.004))
    be=deck('tA_beam','#211a20','#453a42','#6d6068',.5,False) # the rim of the quay: three old beams, a mooring ring, and a rope made fast to it
    for x_,L9 in((-4.35,3.9),(-.05,4.6),(4.45,4.3)): o=box_(L9,.215,.17,(x_,1.66,.045+r2.uniform(-.006,.006)),be,.026,None,4); o.rotation_euler=(r2.uniform(-.02,.02),r2.uniform(-.004,.004),r2.uniform(-.008,.008))
    ir=tA_layer('tA_iron','#241a1c','#3d2c2a','#5d4138',(.45,.75),.5,2.0,'#8d6a58')
    nl=tA_layer('tA_nail','#2b1d1b','#4a302a','#6d4638',(.4,.7),.5,3.0,'#a88a78'); dots([(i*.209+.02+dx+r2.uniform(-.008,.008),y_+r2.uniform(-.018,.018),.0025,.0092) for i in range(-22,23) for y_ in(-3.2,-1.6,.1,1.45) for dx in(-.06,.06)],nl,2)
    for xr in(-1.72,1.62): # iron ring in its eye
        box_(.13,.13,.014,(xr,1.64,.137),ir,.004); wire([(xr+.05*math.cos(a),1.64,.15+.05*math.sin(a)) for a in [k_*math.pi/8 for k_ in range(9)]],.012,ir); q=wire([(xr+.085*math.cos(a),1.60+.030*math.sin(a),.155+.072*math.sin(a)-.055) for a in [k_*2*math.pi/20 for k_ in range(20)]],.0125,ir,True)
    rp=tA_rubber('tA_rope','#8a7a72'); bump(rp,70,.004,4) if 0 else None
    def rope(P,R): # three strands laid round each other
        P=np.array(P,float); u=np.linspace(0,1,len(P)); n_=420; U=np.linspace(0,1,n_); Q=np.stack([np.interp(U,u,P[:,k_]) for k_ in range(3)],1)
        for _ in range(40): Q[1:-1]=(Q[:-2]+2*Q[1:-1]+Q[2:])/4
        T_=np.gradient(Q,axis=0); ln=np.linalg.norm(T_,axis=1); T_/=ln[:,None]; s_l=np.cumsum(ln); a1=np.cross(T_,[0,0,1.]); a1/=np.linalg.norm(a1,axis=1)[:,None]+1e-9; a2=np.cross(a1,T_)
        for k_ in range(3): ph=s_l/(R*4.6)*math.pi*.9+k_*2*math.pi/3; W_=Q+R*.52*(np.cos(ph)[:,None]*a1+np.sin(ph)[:,None]*a2); wire([tuple(w_) for w_ in W_],R*.56,rp)
    rope([(1.60,1.56,.11),(1.56,1.40,.05),(1.44,1.28,.030),(1.24,1.24,.028),(1.14,1.10,.028),(1.26,.96,.028),(1.46,.98,.028),(1.58,1.12,.030),(1.52,1.26,.058),(1.34,1.30,.060),(1.20,1.16,.058),(1.30,1.02,.056),(1.50,1.04,.056),(1.70,.90,.030),(1.95,.84,.028),(2.3,.9,.028)],.026)
    nd=mat('tA_ndl',hexc('#4b3430'),.8) # needles and crumbs in the joints
    Q=[]
    for _ in range(420): i=r2.randint(-9,8); x=i*.209+.02+.1045+r2.gauss(0,.010); y=r2.uniform(-4.0,1.4); a=math.pi/2+r2.gauss(0,.30) if r2.random()<.8 else r2.uniform(0,3.1); L9=r2.uniform(.02,.062); c_,n_=math.cos(a),math.sin(a); z_=r2.uniform(.001,.007); Q.append([(x-c_*L9,y-n_*L9,z_),(x-n_*.0013,y+c_*.0013,z_+.002),(x+c_*L9,y+n_*L9,z_+r2.uniform(0,.006)),(x+n_*.0013,y-c_*.0013,z_+.002)])
    quads(np.array(Q),nd); dots([(r2.randint(-9,8)*.209+.1245+r2.gauss(0,.016),r2.uniform(-4,1.4),.002,r2.uniform(.0012,.0046)) for _ in range(900)],nd,1)
    LM={}
    def lmat(c,wet_): # veins and blade from the picture, light shines through, wet ones shine
        if (c,wet_) in LM: return LM[c,wet_]
        m=bpy.data.materials.new('tA_lf%d%d'%(c,wet_)); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); A=t.nodes.new; L=t.links.new; im=A('ShaderNodeTexImage'); im.image=bpy.data.images.load(OS_.path.abspath(f's3/t/teamA-leaf{c}.png')); d1=A('ShaderNodeBsdfPrincipled'); d1.inputs['Roughness'].default_value=.16 if wet_ else .52; tl=A('ShaderNodeBsdfTranslucent'); mx=A('ShaderNodeMixShader'); mx.inputs[0].default_value=.12 if wet_ else .36; tr=A('ShaderNodeBsdfTransparent'); m2=A('ShaderNodeMixShader'); ou=A('ShaderNodeOutputMaterial'); bw=A('ShaderNodeRGBToBW'); L(im.outputs[0],bw.inputs[0]); bp=A('ShaderNodeBump'); bp.inputs['Distance'].default_value=.006; L(bw.outputs[0],bp.inputs['Height']); L(bp.outputs[0],d1.inputs['Normal']); L(im.outputs[0],d1.inputs['Base Color']); L(im.outputs[0],tl.inputs['Color']); L(d1.outputs[0],mx.inputs[1]); L(tl.outputs[0],mx.inputs[2]); L(im.outputs[1],m2.inputs[0]); L(tr.outputs[0],m2.inputs[1]); L(mx.outputs[0],m2.inputs[2]); L(m2.outputs[0],ou.inputs[0]); LM[c,wet_]=m; return m
    def leaf(x,y,k,a,c,wet_=0,tx=0,ty=0,cu=1.0): # dry ones curl up at their points, wet ones lie down
        n=34; u=np.linspace(0,1,n); U,V_=np.meshgrid(u,u); rx_,ry_=U-.5,V_-.37; rr_=np.hypot(rx_,ry_); an=np.arctan2(ry_,rx_); sd=r2.uniform(0,9); cu_=.07 if wet_ else cu; D=cu_*(.95*rr_**2.1*(1+.55*np.sin(an*3+sd)+.35*np.sin(an*5+sd*2))+.035*np.sin(U*13+sd)*rr_+.02*np.sin(V_*17+sd)*rr_); o=field((U-.5)*k,(V_-.5)*k,np.maximum(D,0)*k,lmat(c,wet_)); lay=o.data.uv_layers.new(name='u'); L_=np.zeros(len(o.data.loops),int); o.data.loops.foreach_get('vertex_index',L_); lay.data.foreach_set('uv',np.stack([U.ravel()[L_],V_.ravel()[L_]],1).ravel()); o.rotation_euler=(tx,ty,a); o.location=(x,y,.0055+k*.33*(abs(math.sin(tx))+abs(math.sin(ty)))); return o
    for x_,y_,k,a,c,w_,tx,ty,cu in( # where the wind has put them: a small drift in front on the left, some in the joints and at the foot of the tape
        (-.50,-3.06,.235,.5,0,0,.10,-.06,1.0),(-.34,-3.22,.20,2.3,1,0,-.06,.16,.9),(-.57,-3.30,.17,4.0,3,0,.05,.10,1.2),(-.22,-3.00,.15,5.2,2,0,.28,.0,1.1),(-.40,-2.88,.16,1.2,4,0,.0,-.22,1.3),(-.12,-3.44,.19,3.3,0,1,0,0,1),
        (.30,-3.16,.215,.9,1,1,0,0,1),(.47,-2.90,.17,2.9,3,0,.12,.14,1.1),(.62,-3.34,.15,5.6,2,0,-.2,.05,1.2),(.16,-2.78,.13,1.9,4,0,.1,.3,1.3),
        (-.96,-.34,.20,.7,0,0,.35,.1,1.0),(-.78,-.48,.17,2.6,1,0,.1,-.2,1.1),(-1.12,-.62,.18,4.4,3,0,.05,.1,1),(-1.02,.30,.16,1.5,2,0,.2,0,1),(-1.25,.9,.17,3.0,0,0,.1,.1,1),(-1.06,-1.5,.19,5.4,1,0,0,.12,1),
        (1.02,-.30,.18,2.2,1,0,.3,-.1,1),(1.14,-1.05,.19,.4,0,0,.08,.1,1),(1.00,.45,.15,3.9,3,0,.1,.2,1.1),(1.22,.2,.14,1.1,2,0,.0,.1,1)): leaf(x_,y_,k,a,c,w_,tx,ty,cu)
    e_=put(tape('all-of-a-sudden',4,.6),0,0,h/2+.006,rx=0,ry=0,rz=-19)
    spot((-2.7,2.3,2.6),(-.2,0,1.1),760,'#ff86c0',50,.9,.22); spot((2.7,2.2,2.8),(.3,0,1.1),640,'#8fb2ff',50,.9,.22) # the city on both sides: rose, and cool blue
    notfor(spot((1.9,5.6,3.3),(-.25,-1.6,0),1150,(1,.72,.80),38,.8,.05),e_) # from behind: the tape throws its shadow over the wet boards
    notfor(spot((-1.1,-3.9,4.6),(.05,-2.2,0),300,(1,.78,.56),46,.9,.16),e_); notfor(soft((1.8,-2.6,2.6),(0,-3.0,0),1.6,20,(1,.78,.70)),e_); notfor(soft((-2.2,-2.2,2.6),(0,-2.6,0),1.6,26,(.60,.66,1)),e_); soft((-1.7,-4.9,2.9),(0,0,1.0),2.2,172,(1,.96,.94)); soft((2.9,-3.0,1.7),(.2,0,1),1.5,34,(1,.80,.66)); view(1.36,.94,11,1.2); tA_done()
def f2a(): # All of a Sudden, a sunset in the colours of its ticket: navy, violet-blue, periwinkle, pink; the first lamps of the city are on
    world(.022,(.62,.62,1)); rn=random.Random(8); nr=np.random.default_rng(2)
    r2=random.Random(41); lightsheet('s3/t/teamA-dusk.png',22,11,(-1.0,24,4.95),1.0); cloudsheet('s3/t/teamA-duskcl.png',24,9,(0,23.8,6.3)); cloudsheet('s3/t/teamA-umist0.png',26,3.4,(0,21,.55)); cloudsheet('s3/t/teamA-umist1.png',20,1.9,(.5,13,.16)); cloudsheet('s3/t/teamA-umist0.png',13,.95,(-.8,6.5,-.08)); [setattr(o,'visible_glossy',False) for o in bpy.data.objects if o.name.startswith('s3/t/teamA-umist')]
    lightsheet('s3/t/teamA-duskpud.png',7.5,3.9,(.1,1.92,2.55),2.6); q=[o for o in bpy.data.objects if o.name.startswith('s3/t/teamA-duskpud')][-1]; q.visible_camera=False; q.visible_diffuse=False # what the puddles on the deck see
    nx,ny=300,520; x=np.linspace(-9,9,nx); y=1.75+22.1*np.linspace(0,1,ny)**1.6; X,Y=np.meshgrid(x,y); Z=-.42+.0042*np.sin(Y*5+1.4*np.sin(X*1.1)+.5*np.sin(X*3.1))+.0026*np.sin(Y*11+2*np.sin(X*.7+Y*.3))+.0016*np.sin(X*5+Y*3); wa=mat('tA_sein',hexc('#0b1450'),.07,IOR=1.33); bump(wa,4,.0045,3); field(X,Y,Z,wa)
    def deck(n,c0,c1,c2,wet=1,rust=True): # old boards outdoors: grey and brown, grain that runs round the knots, cracks, dirt in the joints, water that stays
        m=mat(n,hexc(c1),.6,Specular_IOR_Level=.5); t,A,L,q,co,noise,ramp,mixc,math_,bmp=nodes_(m); oi=A('ShaderNodeObjectInfo'); ge=A('ShaderNodeNewGeometry'); P=ge.outputs['Position']; off=A('ShaderNodeVectorMath'); off.operation='MULTIPLY_ADD'; cb=A('ShaderNodeCombineXYZ'); [L(oi.outputs['Random'],cb.inputs[q_]) for q_ in(0,1)]; off.inputs[0].default_value=(1,1,1); ad=A('ShaderNodeVectorMath'); ad.operation='SCALE'; L(cb.outputs[0],ad.inputs[0]); ad.inputs['Scale'].default_value=37.0; av=A('ShaderNodeVectorMath'); av.operation='ADD'; L(co.outputs['Object'],av.inputs[0]); L(ad.outputs[0],av.inputs[1]); V=av.outputs[0]
        mk=A('ShaderNodeMapping'); mk.inputs['Scale'].default_value=(1.1,4.2,1); L(V,mk.inputs[0]); kn=A('ShaderNodeTexVoronoi'); kn.inputs['Scale'].default_value=1; L(mk.outputs[0],kn.inputs['Vector']); kd=kn.outputs['Distance']; near=ramp(kd,(.0,(1,1,1,1)),(.26,(0,0,0,1)))
        sp=A('ShaderNodeSeparateXYZ'); L(V,sp.inputs[0]); cy=math_('ADD',math_('MULTIPLY',sp.outputs['Y'],46),math_('MULTIPLY',near,5.5)); cg=A('ShaderNodeCombineXYZ'); L(math_('MULTIPLY',sp.outputs['X'],1.7),cg.inputs[0]); L(cy,cg.inputs[1]); gr=noise(1.0,7,.62,.5,cg.outputs[0]); cg2=A('ShaderNodeCombineXYZ'); L(math_('MULTIPLY',sp.outputs['X'],6),cg2.inputs[0]); L(math_('MULTIPLY',cy,3.4),cg2.inputs[1]); g2=noise(1.0,5,.6,.2,cg2.outputs[0])
        col=ramp(gr,(.30,hexc(c0)),(.50,hexc(c1)),(.72,hexc(c2))); col=mixc(.45,col,ramp(g2,(.34,(.38,.38,.40,1)),(.62,(1,1,1,1))),'MULTIPLY'); col=mixc(math_('MULTIPLY',ramp(kd,(.0,(1,1,1,1)),(.10,(0,0,0,1))),.85),col,hexc('#1c1216'))
        bd=ramp(oi.outputs['Random'],(0,(.58,.56,.62,1)),(.5,(.88,.86,.90,1)),(1,(1.0,1.0,1.0,1))); col=mixc(1,col,bd,'MULTIPLY'); grey=ramp(noise(1.1,7,.6,.5,P),(.42,(0,0,0,1)),(.62,(1,1,1,1))); col=mixc(math_('MULTIPLY',grey,.55),col,hexc('#7b7785'))
        cr=ramp(gr,(.255,(1,1,1,1)),(.285,(0,0,0,1))); col=mixc(math_('MULTIPLY',cr,.9),col,(.006,.004,.006,1)); so=A('ShaderNodeSeparateXYZ'); L(co.outputs['Object'],so.inputs[0]); ay=math_('ABSOLUTE',so.outputs['Y'],0); ej=math_('ADD',ay,math_('MULTIPLY',g2,.016)); col=mixc(.92,col,ramp(ej,(.086,(1,1,1,1)),(.108,(.12,.09,.11,1))),'MULTIPLY') # dirt along the joints
        if rust: # brown water has run from every nail
            pw=A('ShaderNodeSeparateXYZ'); L(P,pw.inputs[0]); lat=math_('ABSOLUTE',math_('SUBTRACT',ay,.060),0)
            for yn in(-3.2,-1.6): lo=math_('SUBTRACT',yn,pw.outputs['Y']); dn=math_('ADD',math_('ADD',math_('MULTIPLY',lat,1.0),math_('MULTIPLY',math_('MAXIMUM',lo,0),.085)),math_('MULTIPLY',math_('MAXIMUM',math_('SUBTRACT',-.010,lo),0),9)); dn=math_('ADD',dn,math_('MULTIPLY',g2,.008)); col=mixc(math_('MULTIPLY',ramp(dn,(.004,(1,1,1,1)),(.021,(0,0,0,1))),.80),col,hexc('#2a1512'))
        bv=A('ShaderNodeBevel'); bv.samples=4; bv.inputs[0].default_value=.010; dt=A('ShaderNodeVectorMath'); dt.operation='DOT_PRODUCT'; L(bv.outputs[0],dt.inputs[0]); L(ge.outputs['True Normal'],dt.inputs[1]); ed=ramp(dt.outputs['Value'],(.92,(1,1,1,1)),(.99,(0,0,0,1))); col=mixc(math_('MULTIPLY',math_('MULTIPLY',ed,ramp(noise(13,5,.6,0,P),(.45,(0,0,0,1)),(.60,(1,1,1,1)))),.55),col,hexc('#b3a8ad'))
        pu=noise(1.25,5,.52,.6,P); sx_=A('ShaderNodeSeparateXYZ'); L(P,sx_.inputs[0]); pu=math_('SUBTRACT',pu,.30); # no puddles: in this low light their edges read as the shadow of somebody
        wt=ramp(pu,(.47,(0,0,0,1)),(.57,(1,1,1,1))) ; po=ramp(pu,(.575,(0,0,0,1)),(.595,(1,1,1,1))) ; col=mixc(math_('MULTIPLY',wt,.52*wet),col,(.05,.04,.055,1),'MIX') if 0 else mixc(math_('MULTIPLY',wt,.24*wet),col,(.40,.36,.40,1),'MULTIPLY'); L(col,q.inputs['Base Color'])
        ro=math_('ADD',math_('MULTIPLY',gr,.35),.42); ro=math_('SUBTRACT',ro,math_('MULTIPLY',wt,.34*wet)); ro=math_('MAXIMUM',math_('SUBTRACT',ro,math_('MULTIPLY',po,.6*wet)),.025); L(ro,q.inputs['Roughness']); n=bmp(gr,.010); n=bmp(g2,.0032,n); n=bmp(math_('SUBTRACT',1,cr),.009,n); mn=A('ShaderNodeMix'); mn.data_type='VECTOR'; L(math_('MULTIPLY',po,.97*wet),mn.inputs[0]); L(n,mn.inputs[4]); L(ge.outputs['Normal'],mn.inputs[5]); L(mn.outputs[1],q.inputs['Normal']); return m # still water lies level
    wd=deck('tA_deck','#272129','#4b434c','#736a74')
    for i in range(-22,23): # old boards that run to the water, none quite like the next
        y_=rn.uniform(-.2,.2)
        for k_ in(-3.9,.02): o=box_(3.9,.196,.06,(i*.209+.02,k_+(y_ if k_<0 else 0)+(-.25 if k_>0 else 0),-.03+rn.uniform(-.005,.005)),wd,.008); o.rotation_euler=(rn.uniform(-.010,.010),0,math.radians(90)+rn.uniform(-.004,.004))
    be=deck('tA_beam','#211a20','#453a42','#6d6068',.5,False) # the rim of the quay: three old beams, a mooring ring, and a rope made fast to it
    for x_,L9 in((-4.35,3.9),(-.05,4.6),(4.45,4.3)): o=box_(L9,.215,.17,(x_,1.66,.045+r2.uniform(-.006,.006)),be,.026,None,4); o.rotation_euler=(r2.uniform(-.02,.02),r2.uniform(-.004,.004),r2.uniform(-.008,.008))
    ir=tA_layer('tA_iron','#241a1c','#3d2c2a','#5d4138',(.45,.75),.5,2.0,'#8d6a58')
    nl=tA_layer('tA_nail','#2b1d1b','#4a302a','#6d4638',(.4,.7),.5,3.0,'#a88a78'); dots([(i*.209+.02+dx+r2.uniform(-.008,.008),y_+r2.uniform(-.018,.018),.0025,.0092) for i in range(-22,23) for y_ in(-3.2,-1.6,.1,1.45) for dx in(-.06,.06)],nl,2)
    for xr in(-1.72,1.62): # iron ring in its eye
        box_(.13,.13,.014,(xr,1.64,.137),ir,.004); wire([(xr+.05*math.cos(a),1.64,.15+.05*math.sin(a)) for a in [k_*math.pi/8 for k_ in range(9)]],.012,ir); q=wire([(xr+.085*math.cos(a),1.60+.030*math.sin(a),.155+.072*math.sin(a)-.055) for a in [k_*2*math.pi/20 for k_ in range(20)]],.0125,ir,True)
    rp=tA_rubber('tA_rope','#8a7a72'); bump(rp,70,.004,4) if 0 else None
    def rope(P,R): # three strands laid round each other
        P=np.array(P,float); u=np.linspace(0,1,len(P)); n_=420; U=np.linspace(0,1,n_); Q=np.stack([np.interp(U,u,P[:,k_]) for k_ in range(3)],1)
        for _ in range(40): Q[1:-1]=(Q[:-2]+2*Q[1:-1]+Q[2:])/4
        T_=np.gradient(Q,axis=0); ln=np.linalg.norm(T_,axis=1); T_/=ln[:,None]; s_l=np.cumsum(ln); a1=np.cross(T_,[0,0,1.]); a1/=np.linalg.norm(a1,axis=1)[:,None]+1e-9; a2=np.cross(a1,T_)
        for k_ in range(3): ph=s_l/(R*4.6)*math.pi*.9+k_*2*math.pi/3; W_=Q+R*.52*(np.cos(ph)[:,None]*a1+np.sin(ph)[:,None]*a2); wire([tuple(w_) for w_ in W_],R*.56,rp)
    rope([(1.60,1.56,.11),(1.56,1.40,.05),(1.44,1.28,.030),(1.24,1.24,.028),(1.14,1.10,.028),(1.26,.96,.028),(1.46,.98,.028),(1.58,1.12,.030),(1.52,1.26,.058),(1.34,1.30,.060),(1.20,1.16,.058),(1.30,1.02,.056),(1.50,1.04,.056),(1.70,.90,.030),(1.95,.84,.028),(2.3,.9,.028)],.026)
    nd=mat('tA_ndl',hexc('#4b3430'),.8) # needles and crumbs in the joints
    Q=[]
    for _ in range(420): i=r2.randint(-9,8); x=i*.209+.02+.1045+r2.gauss(0,.010); y=r2.uniform(-4.0,1.4); a=math.pi/2+r2.gauss(0,.30) if r2.random()<.8 else r2.uniform(0,3.1); L9=r2.uniform(.02,.062); c_,n_=math.cos(a),math.sin(a); z_=r2.uniform(.001,.007); Q.append([(x-c_*L9,y-n_*L9,z_),(x-n_*.0013,y+c_*.0013,z_+.002),(x+c_*L9,y+n_*L9,z_+r2.uniform(0,.006)),(x+n_*.0013,y-c_*.0013,z_+.002)])
    quads(np.array(Q),nd); dots([(r2.randint(-9,8)*.209+.1245+r2.gauss(0,.016),r2.uniform(-4,1.4),.002,r2.uniform(.0012,.0046)) for _ in range(900)],nd,1)
    LM={}
    def lmat(c,wet_): # veins and blade from the picture, light shines through, wet ones shine
        if (c,wet_) in LM: return LM[c,wet_]
        m=bpy.data.materials.new('tA_lf%d%d'%(c,wet_)); m.use_nodes=True; t=m.node_tree; t.nodes.clear(); A=t.nodes.new; L=t.links.new; im=A('ShaderNodeTexImage'); im.image=bpy.data.images.load(OS_.path.abspath(f's3/t/teamA-leaf{c}.png')); d1=A('ShaderNodeBsdfPrincipled'); d1.inputs['Roughness'].default_value=.16 if wet_ else .52; tl=A('ShaderNodeBsdfTranslucent'); mx=A('ShaderNodeMixShader'); mx.inputs[0].default_value=.12 if wet_ else .36; tr=A('ShaderNodeBsdfTransparent'); m2=A('ShaderNodeMixShader'); ou=A('ShaderNodeOutputMaterial'); bw=A('ShaderNodeRGBToBW'); L(im.outputs[0],bw.inputs[0]); bp=A('ShaderNodeBump'); bp.inputs['Distance'].default_value=.006; L(bw.outputs[0],bp.inputs['Height']); L(bp.outputs[0],d1.inputs['Normal']); L(im.outputs[0],d1.inputs['Base Color']); L(im.outputs[0],tl.inputs['Color']); L(d1.outputs[0],mx.inputs[1]); L(tl.outputs[0],mx.inputs[2]); L(im.outputs[1],m2.inputs[0]); L(tr.outputs[0],m2.inputs[1]); L(mx.outputs[0],m2.inputs[2]); L(m2.outputs[0],ou.inputs[0]); LM[c,wet_]=m; return m
    def leaf(x,y,k,a,c,wet_=0,tx=0,ty=0,cu=1.0): # dry ones curl up at their points, wet ones lie down
        n=34; u=np.linspace(0,1,n); U,V_=np.meshgrid(u,u); rx_,ry_=U-.5,V_-.37; rr_=np.hypot(rx_,ry_); an=np.arctan2(ry_,rx_); sd=r2.uniform(0,9); cu_=.07 if wet_ else cu; D=cu_*(.95*rr_**2.1*(1+.55*np.sin(an*3+sd)+.35*np.sin(an*5+sd*2))+.035*np.sin(U*13+sd)*rr_+.02*np.sin(V_*17+sd)*rr_); o=field((U-.5)*k,(V_-.5)*k,np.maximum(D,0)*k,lmat(c,wet_)); lay=o.data.uv_layers.new(name='u'); L_=np.zeros(len(o.data.loops),int); o.data.loops.foreach_get('vertex_index',L_); lay.data.foreach_set('uv',np.stack([U.ravel()[L_],V_.ravel()[L_]],1).ravel()); o.rotation_euler=(tx,ty,a); o.location=(x,y,.0055+k*.33*(abs(math.sin(tx))+abs(math.sin(ty)))); return o
    for x_,y_,k,a,c,w_,tx,ty,cu in( # where the wind has put them: a small drift in front on the left, some in the joints and at the foot of the tape
        (-.50,-3.06,.235,.5,0,0,.10,-.06,1.0),(-.34,-3.22,.20,2.3,1,0,-.06,.16,.9),(-.57,-3.30,.17,4.0,3,0,.05,.10,1.2),(-.22,-3.00,.15,5.2,2,0,.28,.0,1.1),(-.40,-2.88,.16,1.2,4,0,.0,-.22,1.3),(-.12,-3.44,.19,3.3,0,1,0,0,1),
        (.30,-3.16,.215,.9,1,1,0,0,1),(.50,-2.94,.18,.6,3,0,.03,.04,.45),(.62,-3.34,.15,5.6,2,0,-.10,.05,.8),(.80,-2.72,.20,2.2,0,0,.05,-.04,.6),(.16,-2.78,.13,1.9,4,0,.1,.3,1.3),
        (-.96,-.34,.20,.7,0,0,.35,.1,1.0),(-.78,-.48,.17,2.6,1,0,.1,-.2,1.1),(-1.12,-.62,.18,4.4,3,0,.05,.1,1),(-1.02,.30,.16,1.5,2,0,.2,0,1),(-1.25,.9,.17,3.0,0,0,.1,.1,1),(-1.06,-1.5,.19,5.4,1,0,0,.12,1),
        (1.02,-.30,.18,2.2,1,0,.3,-.1,1),(1.14,-1.05,.19,.4,0,0,.08,.1,1),(1.00,.45,.15,3.9,3,0,.1,.2,1.1),(1.22,.2,.14,1.1,2,0,.0,.1,1)): leaf(x_,y_,k,a,c,w_,tx,ty,cu)
    e_=put(tape('all-of-a-sudden',4,.6),0,0,h/2+.006,rx=0,ry=0,rz=-19)
    lightsheet('s3/t/teamA-sunpath2.png',5,5,(4.4,23.8,3.2),5.0); q=bpy.data.objects['s3/t/teamA-sunpath2.png']; q.visible_camera=False; q.visible_diffuse=False # its path on the water, straight below the disc
    spot((-2.7,2.3,2.6),(-.2,0,1.1),680,'#7f98ff',50,.9,.22); spot((2.7,2.2,2.8),(.3,0,1.1),900,'#ff7fb4',50,.9,.22) # rose on the side of the sun, blue on the other
    sl=sun((-4.15/30.2,-1,-math.tan(math.radians(7.4))),2.7,.7,(1,.42,.60)); sl.name='tA_sun' # the one sun in the picture: behind on the right, just over the trees; everything throws its shadow to the front left
    l_=[soft((0,-1.2,6.5),(0,-1.4,0),5.5,185,(.56,.56,1)),soft((-2.6,-4.2,3.2),(0,-2.4,0),2.6,34,(.62,.62,1))]
    for k_,o in enumerate(l_): notfor(o,e_); o.name='tA_sky%d'%k_
    soft((-1.7,-4.9,2.9),(0,0,1.0),2.2,168,(1,.96,.94)); soft((2.9,-3.0,1.7),(.2,0,1),1.5,26,(1,.74,.82)); view(1.36,.94,11,1.2); tA_done()
def f3(): # Tender Loving Care: rain outside, a lamp, books, and somebody has tucked it in
    world(.006,(1,.8,.6)); rn=random.Random(6); nr=np.random.default_rng(5)
    wl=mat('tA_wall',hexc('#94705a'),.92); bump(wl,20,.004,8); box_(8,.1,6,(0,2.62,3),wl,0)
    sheet_w=box_(1.70,.01,1.15,(.78,2.55,2.72),pic('s3/t/teamA-rain.png',1.70,1.15,.95),0); wf=mat('tA_wf',hexc('#d9cdb8'),.5); bump(wf,30,.002,6)
    for x_,w_ in((-.10,.07),(.78,.045),(1.66,.07)): box_(w_,.07,1.25,(x_,2.52,2.72),wf,.008)
    for z_ in(2.12,2.76,3.33): box_(1.85,.08,.055,(.78,2.515,z_),wf,.008)
    shf=wood('#7a4f2e','#3f2614',1.0,.42); box_(5.4,.36,.045,(-.3,2.38,1.94),shf,.008)
    x=-2.15; rn=random.Random(21)
    while x<1.75: # books that have been read: cloth, paper, rubbed edges, no two the same height
        if -1.16<x<-.48: x=-.46; continue
        flat_=rn.random()<.04; w_=rn.uniform(.024,.060); hh=rn.uniform(.22,.38); dp=rn.uniform(.13,.21); c=rn.choice(('#7d332c','#a8894c','#33474a','#cbbd9f','#4b5a43','#96573c','#2a3446','#6b3c4a','#b58a76','#55473c','#d6c7a6','#86765c')); m=mat('tA_bk%d'%int(x*1000),hexc(c),.85); t=m.node_tree; A=t.nodes.new; nz=A('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=38; nz.inputs['Detail'].default_value=8; rp=A('ShaderNodeValToRGB'); rp.color_ramp.elements[0].position=.36; rp.color_ramp.elements[0].color=tuple(v*.5 for v in hexc(c)[:3])+(1,); rp.color_ramp.elements[1].position=.66; rp.color_ramp.elements[1].color=tuple(min(1,v*1.25+.02) for v in hexc(c)[:3])+(1,); co=A('ShaderNodeTexCoord'); t.links.new(co.outputs['Object'],nz.inputs['Vector']); t.links.new(nz.outputs[0],rp.inputs[0]); t.links.new(rp.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color']); bump(m,60,.004,6)
        if flat_:
            z_=1.963
            for _ in range(rn.randint(2,4)): t2=rn.uniform(.022,.042); o=box_(.27+rn.uniform(-.04,.02),.17,t2,(x+.15,2.27,z_+t2/2),m,.006); o.rotation_euler=(0,0,rn.uniform(-.12,.12)); z_+=t2+.001
            x+=.31; continue
        o=box_(w_-.003,dp,hh,(x+w_/2,2.34-dp/2,1.963+hh/2),m,min(.012,w_*.3)); tilt=rn.random()<.18; o.rotation_euler=(0,rn.uniform(.10,.22) if tilt else 0,0)
        if rn.random()<.5 and not tilt: box_(w_-.002,.002,rn.uniform(.03,.07),(x+w_/2,2.34-dp-.001,1.963+hh*.66),one('tA_lbl',lambda: mat('tA_lbl',hexc('#d9c79c'),.8)),0)
        x+=w_+(.05 if tilt else .001)
    lb=mat('tA_shade',hexc('#e08a3a'),.8); q=lb.node_tree.nodes['Principled BSDF']; q.inputs['Emission Color'].default_value=hexc('#ff9a3c'); q.inputs['Emission Strength'].default_value=1.5; bump(lb,120,.0015,3); cer=mat('tA_cer',hexc('#2d5a5c'),.18,Coat_Weight=.6)
    lathe([(0,0),(.075,0),(.085,.02),(.05,.05),(.075,.12),(.088,.18),(.06,.25),(.022,.29),(.018,.34),(0,.34)],cer,(-.82,2.24,1.963),48); lathe([(.145,0),(.20,0),(.205,.004),(.150,.30),(.145,.30),(.198,.004)] if 0 else [(.205,0),(.150,.30),(.146,.30),(.201,0),(.205,0)],lb,(-.82,2.24,2.27),56)
    l_=bpy.data.lights.new('tA_lamp','POINT'); l_.energy=40; l_.color=(1,.62,.28); l_.shadow_soft_size=.07; o=bpy.data.objects.new('tA_lamp',l_); C.objects.link(o); o.location=(-.82,2.24,2.40)
    cu=mat('tA_sofa',hexc('#7c4a3c'),.95,Sheen_Weight=.8); bump(cu,95,.012,2) # the back of the sofa
    for x_ in(-1.16,0.02,1.20): 
        bm=boxm(1.17,.44,1.18,.16,8); o=obj('sofa',bm,[cu]); o.location=(x_,1.18,1.02); o.rotation_euler=(-.20,0,0)
        for v in o.data.vertices: v.co.y-=.10*max(0,1-(v.co.x/.55)**2)*max(0,1-(v.co.z/.56)**2)*(1 if v.co.y<0 else 0)
    # the blanket: real stitches laid over everything
    st=.070; row=.056; NX=62; NY=104; S1=6; x0=-2.14
    def H(X,Y): # the seat, the fold it is tucked into, the hills of the knees
        b=.30+.05*np.sin(X*2.1+.6)+.04*np.sin(Y*2.7+X*1.1)+.025*np.sin(X*5+Y*3.1); tuck=(.27-.05*X)*np.exp(-((Y+.18)/.22)**2)*np.exp(-(X/.95)**4); back=np.clip((Y-.05)/.9,0,1)**1.4*.75; fold=.07*np.sin((X*.9+Y*1.6)*4.2)*np.exp(-((Y+1.2)/1.0)**2); return b+tuck+back+fold
    a=np.linspace(0,1,10); ring=np.linspace(0,2*np.pi,7)[:-1]; cols=['#24406b','#f3e3cb','#24406b','#24406b','#e0a040','#f3e3cb','#2f6a68','#2f6a68','#f3e3cb','#c9574f']; MM={c:mat('tA_yarn'+c,hexc(c),.95,Sheen_Weight=.9,Sheen_Roughness=.4) for c in set(cols)}; [bump(m,160,.004,4) for m in MM.values()]; G={c:([],[],0) for c in MM}; BV={c:[] for c in MM}; BF={c:[] for c in MM}; BN={c:0 for c in MM}
    jj,ii,ss=[q.ravel() for q in np.meshgrid(np.arange(NY),np.arange(NX),[-1,1],indexing='ij')]; cid=np.array([list(MM).index(cols[(j//3)%len(cols)]) for j in range(NY)])[jj]; u=a[None,:]; n_=len(jj); r1=lambda lo,hi: nr.uniform(lo,hi,n_)[:,None]
    px=(x0+ii*st)[:,None]+ss[:,None]*(.0025+.0305*u**.75)+r1(-.003,.003); py=(-4.55+jj*row)[:,None]+u*row*1.50; pz=.015*np.sin(u*np.pi)-.010*(u<.12); z_=H(px,py)+pz; r_=.0158*(1+r1(-.08,.08))*(1+.10*np.sin(u*19+r1(0,6)))*np.clip(np.sin(np.clip(u*.96+.05,0,1)*np.pi)*3,.35,1)
    PP=np.stack([px,py,z_],-1); T_=np.gradient(PP,axis=1); T_/=np.linalg.norm(T_,axis=-1,keepdims=True); n1=np.cross(T_,np.array([0,0,1.])); n1/=np.linalg.norm(n1,axis=-1,keepdims=True); n2=np.cross(n1,T_); VV=PP[:,:,None]+r_[:,:,None,None]*(np.cos(ring)[None,None,:,None]*n1[:,:,None]+np.sin(ring)[None,None,:,None]*n2[:,:,None]); m_=len(ring); nl=len(a); k_=np.arange(nl-1)[:,None]*m_; l0=np.arange(m_)[None]; l1=(l0+1)%m_; F0=np.stack([k_+l0,k_+l1,k_+m_+l1,k_+m_+l0],-1).reshape(-1,4)
    for q_,c in enumerate(MM):
        W_=VV[cid==q_]; k=len(W_); V_=W_.reshape(-1,3); F_=(F0[None]+np.arange(k)[:,None,None]*nl*m_).reshape(-1,4); me=bpy.data.meshes.new('knit'); me.vertices.add(len(V_)); me.vertices.foreach_set('co',V_.ravel()); me.loops.add(F_.size); me.loops.foreach_set('vertex_index',F_.ravel()); me.polygons.add(len(F_)); me.polygons.foreach_set('loop_start',np.arange(len(F_))*4); me.update(calc_edges=True); me.polygons.foreach_set('use_smooth',np.ones(len(F_),bool)); me.materials.append(MM[c]); o=bpy.data.objects.new('knit',me); C.objects.link(o)
    N_=26000; fx,fy=nr.uniform(-1.6,1.6,N_),nr.uniform(-4.2,.4,N_); fz=H(fx,fy)+.026; an=nr.uniform(0,6.28,N_); L_=nr.uniform(.012,.045,N_); dx,dy=np.cos(an)*L_,np.sin(an)*L_; up=nr.uniform(.0,.022,N_); w_=.0009; quads(np.stack([np.stack([fx-w_,fy,fz],1),np.stack([fx+w_,fy,fz],1),np.stack([fx+dx+w_,fy+dy,fz+up],1),np.stack([fx+dx-w_,fy+dy,fz+up],1)],1),mat('tA_fuzz',hexc('#f0c9b4'),.9))
    sb=np.linspace(-2.2,2.2,60),np.linspace(-4.6,.8,90); X,Y=np.meshgrid(*sb); field(X,Y,H(X,Y)-.012,mat('tA_under',hexc('#8f3f3a'),.95))
    e_=put(tape('tender-loving-care',4,.6),0,0,h/2+.30,rx=-14,ry=-6,rz=18)
    spot((-2.4,1.9,3.3),(-.1,0,1.5),520,'#ff9a44',60,.8,.12); spot((2.6,2.0,3.3),(.3,0,1.5),360,'#7d9cff',60,.8,.2); notfor(soft((-2.6,-1.6,3.4),(0,-2.2,.4),1.0,70,(1,.72,.46)),e_); soft((-2.1,-4.4,3.6),(0,0,1.3),1.4,175,(1,.94,.86)); notfor(soft((.3,-1.4,3.9),(0,1.2,1.5),.9,60,(1,.80,.58)),e_); soft((2.7,-3.2,2.4),(.2,0,1.2),1.4,30,(.74,.82,1)); view(2.25,1.02,10,-3); tA_done()
def f4(): # Fjord: still water between the walls; somebody has walked over it, after the ferry
    skyb([(-.3,'#0d2a33'),(-.01,'#a8c6c9'),(.06,'#86adb3'),(.20,'#4d7d88'),(.34,'#4a7d88'),(.55,'#8fbcc2'),(1,'#a9cdd0')],.95,1.0); rn=random.Random(4); nr=np.random.default_rng(7)
    def ridge(nx,ny,sd,f0): # rock: many sizes of sharp noise
        Z=0; am=1; w_=1
        for k in range(7): n_=1-np.abs(smooth_noise(nx,ny,int(f0*1.95**k)+1,sd+k)*2.6); n_=np.clip(n_,0,1)**2; Z=Z+am*n_*w_; w_=np.clip(n_*1.6,0,1); am*=.52
        return Z
    rk=mat('tA_rock',hexc('#2d4046'),.9); t=rk.node_tree; A=t.nodes.new; bump(rk,2.2,.16,10); ge=A('ShaderNodeNewGeometry'); sp=A('ShaderNodeSeparateXYZ'); co=A('ShaderNodeTexCoord'); sz=A('ShaderNodeSeparateXYZ'); nz=A('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=.9; nz.inputs['Detail'].default_value=9; L=t.links; L.new(ge.outputs['Normal'],sp.inputs[0]); L.new(co.outputs['Object'],sz.inputs[0]); L.new(co.outputs['Object'],nz.inputs['Vector'])
    m1_=A('ShaderNodeMath'); m1_.operation='MULTIPLY_ADD'; m1_.inputs[1].default_value=.034; L.new(sz.outputs['Z'],m1_.inputs[0]); m2_=A('ShaderNodeMath'); m2_.operation='MULTIPLY_ADD'; m2_.inputs[1].default_value=1.1; m2_.inputs[2].default_value=-.72; L.new(nz.outputs[0],m2_.inputs[0]); L.new(m2_.outputs[0],m1_.inputs[2]); m3_=A('ShaderNodeMath'); m3_.operation='ADD'; L.new(m1_.outputs[0],m3_.inputs[0]); L.new(sp.outputs['Z'],m3_.inputs[1]); rp=A('ShaderNodeValToRGB'); rp.color_ramp.elements[0].position=.58; rp.color_ramp.elements[0].color=hexc('#3d4e52'); rp.color_ramp.elements[1].position=.70; rp.color_ramp.elements[1].color=hexc('#dfe9ea'); L.new(m3_.outputs[0],rp.inputs[0]); L.new(rp.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color'])
    for sx,sd,y0,y1,top in((-1,3,15.5,46,14),(1,63,14.5,46,13.5),(0,44,48,74,20)): # two walls that stand in the water, and the head of the valley
        nx,ny=420,460; u=np.linspace(0,1,nx); y=np.linspace(y0,y1,ny); U,Y=np.meshgrid(u,y); R_=ridge(nx,ny,sd,4); fine=smooth_noise(nx,ny,70,sd+50)*.5+smooth_noise(nx,ny,150,sd+51)*.35
        if sx: X=sx*(2.6+.050*(Y-y0)+.6*np.sin(Y*.35+sd)+.4*np.sin(Y*.9+sd)+U*17); front=np.clip((Y-y0)/5.5,0,1)**.55; pr=np.clip(U*6,0,1)**.55*(.42+.58*np.clip(U*2.2,0,1))*front
        else: X=-22+U*44; pr=np.clip((Y-y0)/6,0,1)**.5*(1-.62*np.exp(-((U-.52)/.12)**2))
        Z=pr*top*(.36+.44*R_)+pr*(fine*1.5)-.12; o=field(X,Y,Z,rk); o.data.polygons.foreach_set('use_smooth',[False]*len(o.data.polygons))
    # the village at the foot of the wall
    wht=mat('tA_wht',hexc('#e9ebe6'),.7); red=mat('tA_red',hexc('#7c2522'),.8); rf=mat('tA_rf',hexc('#39464b'),.8); lit=shine(hexc('#ffc36a'),5); bo=mat('tA_post',hexc('#33302c'),.9)
    stn=mat('tA_stn',hexc('#2a3235'),.85); bump(stn,6,.03,8)
    for sx_ in(-1,1):
        for _ in range(150):
            y_=rn.uniform(8.6,16); x_=sx_*((2.15 if sx_>0 else 3.7)+.06*(y_-9)+rn.random()**1.5*3.4); r_=rn.uniform(.05,.20); bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=2,radius=1); sd_=rn.uniform(0,99)
            for v in bm.verts: q=1+.35*NO.noise(Vector(v.co)*1.3+Vector((sd_,0,0))); v.co*=q
            o=obj('stn',bm,[stn],False); o.location=(x_,y_,-.02+.04*abs(x_-sx_*2.0)); o.scale=(r_*1.5,r_*1.2,r_*.8); o.rotation_euler=(0,0,rn.uniform(0,6))
    dk2=wood('#6a5a4c','#332a24',1.0,.6) # a quay along the shore, the houses stand on it side by side
    for k in range(22): box_(.05,1.0,.03,(2.02+k*.062,9.3,.20),dk2,.003)
    for k in range(5): [box_(.045,.045,.55,(2.05+k*.32,yy_,-.06),dk2,.004) for yy_ in(8.84,9.7)]
    for x_,y_,k,c,a in((2.26,9.35,1.0,red,.12),(2.86,9.55,1.05,wht,-.08),(2.55,11.2,1.1,wht,.1),(3.25,11.5,1.1,red,-.1),(3.05,13.4,1.2,red,.15),(3.85,13.8,1.1,wht,0),(-3.75,15.0,1.1,red,.1),(-4.5,15.4,1.1,wht,-.1),(-3.3,16.6,1.1,red,.2)):
        g=bpy.data.objects.new('hus',None); C.objects.link(g); g.location=(x_,y_,.215 if y_<10 else .16+(y_-10.6)*.03); g.rotation_euler=(0,0,a); g.scale=(k*.44*rn.uniform(.9,1.5),k*.40,k*.36); box_(.62,.50,.46,(0,0,.23),c,0,g)
        bm=bmesh.new(); V=[bm.verts.new(v) for v in((-.34,-.30,.45),(.34,-.30,.45),(0,-.30,.80),(-.34,.30,.45),(.34,.30,.45),(0,.30,.80))]; [bm.faces.new([V[i] for i in f]) for f in((0,1,2),(3,5,4),(0,2,5,3),(1,4,5,2))]; obj('tak',bm,[c,rf],False).parent=g; o=g.children[-1]; o.data.polygons[2].material_index=1; o.data.polygons[3].material_index=1
        for dx in(-.16,.16): box_(.13,.01,.15,(dx,-.256,.27),wht,0,g); box_(.095,.012,.115,(dx,-.258,.27),lit if rn.random()<.45 else rf,0,g)
        for dx in(-.24,.24): box_(.03,.03,.34,(dx,-.2,-.16),bo,0,g)
    # the ferry, already leaving
    fw=mat('tA_fer',hexc('#dfe5e6'),.5); fd=mat('tA_ferd',hexc('#16384a'),.5); g=bpy.data.objects.new('ferje',None); C.objects.link(g); g.location=(-2.96,11.5,0); g.rotation_euler=(0,0,1.02); g.scale=(.46,)*3
    box_(2.5,.60,.24,(0,0,.13),fd,.05,g); box_(2.3,.56,.16,(0,0,.33),fw,.02,g); box_(1.7,.48,.20,(-.05,0,.51),fw,.02,g); box_(.62,.40,.16,(.15,0,.69),fw,.02,g); box_(.12,.14,.20,(-.35,0,.72),mat('tA_fun',hexc('#b3282d'),.5),.02,g); wire([(.2,0,.77),(.2,0,1.02)],.010,fw).parent=g
    for i in range(13): box_(.09,.01,.075,(-.78+i*.125,-.245,.52),lit,0,g)
    for i in range(5): box_(.08,.01,.06,(-.07+i*.11,-.205,.70),lit,0,g)
    for i in range(15): box_(.06,.01,.05,(-.98+i*.14,-.285,.34),lit if i%3 else fd,0,g)
    # the water, and the rings where the feet touched
    ST_=[(.42,-3.42,0),(.20,-3.06,.2),(-.02,-3.34,.1),(-.20,-2.92,.4),(-.42,-3.10,.3),(-.56,-2.55,.6),(-.80,-1.5,.9),(-.98,-.7,1.1),(-1.16,.3,1.3),(-1.38,1.4,1.5),(-1.62,2.7,1.7),(-1.86,4.1,1.9),(-2.1,5.6,2.1),(-2.35,7.2,2.3)]
    ST_=[] # no rings: he found them strange
    def water(x,y): X,Y=np.meshgrid(x,y); Z=.0022*np.sin(X*9+Y*4)+.0018*np.sin(Y*17-X*3); 
    rw_=random.Random(12); WV_=[(.11*1.19**k,1.45+rw_.gauss(0,.55),.0125*rw_.uniform(.7,1.2)) for k in range(12)]
    def wz(X,Y):
        Z=.0006*np.sin(X*5+Y*3)+.0005*np.sin(Y*9-X*3+np.sin(X*2))
        near=.16+.84*np.clip((.6-Y)/2.6,0,1)**1.2; wx=X+.09*np.sin(Y*2.3+1.1*X); wy=Y+.07*np.sin(X*2.9-.7*Y); gust=.55+.45*np.sin(X*1.7+Y*1.1+1.3*np.sin(Y*.9)+.6) # the water moves, down to the lower edge of the picture
        for lam,ang,am in WV_: k_=2*np.pi/lam; ph=k_*(wx*math.cos(ang)+wy*math.sin(ang))+ang*9; Z=Z+near*(.45+.55*gust)*am*lam*(np.exp(np.sin(ph)-1)-.47)
        for a_,b_,age in ST_: r_=np.hypot(X-a_,(Y-b_)); R0=.115+.05*age; Z=Z+(.014 if age<.5 else .0095)*np.cos((r_-R0)*2*np.pi/.070)*np.exp(-((r_-R0)/(.055+.02*age))**2)*(1-.18*age)-.006*np.exp(-((X-a_)/.035)**2-((Y-b_)/.075)**2)*(age<1)
        q_=np.maximum(np.abs(X+.1)-.86,0)**2+np.maximum(np.abs(Y-.05)-.16,0)**2; r_=np.sqrt(q_); Z=Z+.0055*np.cos(r_*2*np.pi/.085)*np.exp(-r_/.20)
        return Z
    wa=mat('tA_wat',hexc('#0d3944'),.04,IOR=1.75); bump(wa,3,.0012,3); x=np.linspace(-1.9,1.9,620); y=np.linspace(-4.6,2.2,1000); X,Y=np.meshgrid(x,y); field(X,Y,wz(X,Y),wa); nx,ny=260,420
    for xa,xb,ya,yb in((-30,30,2.2,62),(-9,-1.9,-4.6,2.2),(1.9,9,-4.6,2.2)): x=np.linspace(xa,xb,nx); y=ya+(yb-ya)*np.linspace(0,1,ny)**(2.0 if ya>0 else 1); X,Y=np.meshgrid(x,y); field(X,Y,wz(X,Y),wa)
    cloudsheet('s3/t/teamA-cloud.png',30,12,(.5,45,9.2)); haze(60,40,1.5,(0,37,.7),.030,(.82,.93,.95),.2,.25); haze(60,34,10,(0,31,5),.016,(.82,.93,.95),.2,.12)
    dots([(rn.uniform(-2.4,2.4)*(1+.2*max(0,y_)),y_,rn.uniform(0,3.4)*(1+.15*max(0,y_)),rn.uniform(.004,.010)) for y_ in [rn.uniform(-2.0,8) for _ in range(420)] ],mat('tA_snow',(.95,.97,1,1),.8),1)
    e_=put(tape('fjord',1.5,.6),0,0,h/2-.13,rx=-9,ry=7,rz=-13)
    notfor(sun((.55,.62,-.50),4.6,2,(1,.90,.78)),e_); spot((-3.0,3.0,3.2),(-.1,0,1.1),560,(.72,.92,1),44,.8,.2); spot((2.9,2.6,2.6),(.3,0,1.1),620,(1,.78,.56),44,.8,.15); soft((-2.2,-4.5,2.7),(0,0,1.0),1.7,104,(.95,.99,1)); soft((2.7,-3.2,1.5),(.2,0,1),1.5,28,(1,.84,.70)); view(1.02,1.0,16,0); tA_done()
E_LIST=dict(f1=('artificial',3.5,-5,(33,(1,.92,.84)),1),f2=('all-of-a-sudden',4,5,(46,(1,.95,.90)),-1),f2a=('all-of-a-sudden',4,5,(46,(1,.95,.90)),-1),f3=('tender-loving-care',4,-4,(46,(1,.94,.84)),1),f4=('fjord',1.5,4,(42,(.98,.99,1)),-1))
def tA_wrap(f): # nothing mirrors the ticket: its score changes, the picture under it does not
    def g():
        f()
        for o in bpy.data.objects:
            if o.name not in TA_SEEN and o.type!='LIGHT': o.visible_glossy=False
        for l_ in [o for o in bpy.data.objects if o.name.startswith('tA_sky')]: # the colour of the sky does not fall on the ticket
            c_=l_.light_linking.receiver_collection
            for o in bpy.data.objects:
                if o.name not in TA_SEEN and o.type!='LIGHT' and o.name not in c_.objects: c_.objects.link(o)
            for q in c_.collection_objects: q.light_linking.link_state='EXCLUDE'
    return g
for _n_,(_s,_v,_r,_k,_d) in E_LIST.items(): globals()[_n_]=tA_wrap(_e(globals()[_n_],_s,_v,_r,_k,sink=0,side=_d))
def f9(): # Obsession, bold 1: the light of a doorway falls over his table, and she stands in it
    global N
    globals()['ZB']=-1.172; globals()['COVER']={'obsession':'s3/t/obsession-fw-%s.png'%OS_.environ.get('OBS','jp')}; n0=N; N='e9'; e9(); N=n0; from bpy_extras.object_utils import world_to_camera_view as wv
    bpy.context.view_layer.update() # he wants tape and ticket larger; everything else keeps its place
    def grow(L,k,dz,dx=0,up=0):
        P=[o.matrix_world@Vector(c) for r in L for o in [r]+list(r.children_recursive) if o.type=='MESH' for c in o.bound_box]; c=Vector(((min(p.x for p in P)+max(p.x for p in P))/2,.20,(min(p.z for p in P)+max(p.z for p in P))/2)); D=Matrix.Translation(c+Vector((dx,-up,dz)))@Matrix.Scale(k,4)@Matrix.Translation(-c)
        for r in L: r.matrix_world=D@r.matrix_world
        bpy.context.view_layer.update()
    bpy.data.objects['box'].location.z+=.205; bpy.data.objects['phone'].location.x+=.085; bpy.data.objects['box'].location.x-=.01; bpy.context.view_layer.update() # the box lies above the tape, a finger's breadth away: they do not run into each other
    grow([TAPE],1.18,-.062,.020); grow([TKT['o'],TKT['e']],1.10,-.168)
    YT=.20; TK=[o for o in bpy.data.objects if o.name.startswith(('ticket','tk','TK'))]; bpy.context.view_layer.update()
    for o in bpy.data.objects: # the red of the room stays, but only as the dark between
        if o.type=='LIGHT':
            E_=o.data.energy; 0
            if E_>600: o.data.energy=E_*.13
            elif 240<E_<270: o.data.energy=E_*.30
            elif 140<E_<160: o.data.energy=E_*.05
            elif 60<E_<70: onlyfor(o,TAPE)
    c=S.camera; P=[(-1,-1),(1.5,-1),(1.5,2.6),(-1,2.6)]; A_=[]; b_=[]
    for x,z in P: q=wv(S,c,Vector((x,YT,z))); A_+=[[x,z,1,0,0,0,-q.x*x,-q.x*z],[0,0,0,x,z,1,-q.y*x,-q.y*z]]; b_+=[q.x,q.y]
    H=np.append(np.linalg.solve(np.array(A_),np.array(b_)),1).reshape(3,3); L0=np.array((.9,-8.6,-7.2)); K_=YT-L0[1]; C_=np.array([[K_,0,0],[0,0,K_],[0,0,0]],float) # a ray of the lamp -> the place on the table -> the place in the picture
    M=np.zeros((3,3))
    for r_ in range(3): M[r_]=(H[r_,0]*K_, H[r_,0]*L0[0]+H[r_,1]*L0[2]+H[r_,2], H[r_,1]*K_)
    def door(e,col,rad,name):
        l=bpy.data.lights.new(name,'POINT'); l.energy=e; l.color=col; l.shadow_soft_size=rad; l.use_nodes=True; t=l.node_tree; A=t.nodes.new; em=[n for n in t.nodes if n.type=='EMISSION'][0]; co=A('ShaderNodeNewGeometry'); D=[]
        for r_ in M: v=A('ShaderNodeVectorMath'); v.operation='DOT_PRODUCT'; v.inputs[1].default_value=tuple(r_/np.abs(M).max()); t.links.new(co.outputs['Incoming'],v.inputs[0]); D.append(v)
        cb=A('ShaderNodeCombineXYZ')
        for k in(0,1): d=A('ShaderNodeMath'); d.operation='DIVIDE'; t.links.new(D[k].outputs['Value'],d.inputs[0]); t.links.new(D[2].outputs['Value'],d.inputs[1]); m=A('ShaderNodeMath'); m.operation='MULTIPLY_ADD'; m.inputs[1].default_value=.5; m.inputs[2].default_value=.25; t.links.new(d.outputs[0],m.inputs[0]); t.links.new(m.outputs[0],cb.inputs[k])
        im=A('ShaderNodeTexImage'); im.image=bpy.data.images.load(OS_.path.abspath('s3/t/teamA-her.png')); im.image.colorspace_settings.name='Non-Color'; im.extension='EXTEND'; t.links.new(cb.outputs[0],im.inputs[0]); t.links.new(im.outputs[0],em.inputs['Strength']); o=bpy.data.objects.new(name,l); C.objects.link(o); o.location=tuple(L0); return o
    RED_=True; dl=door(30000 if RED_ else 21000,(1,.085,.045) if RED_ else (1,.66,.37),.022,'tA_door'); c_=bpy.data.collections.new('tA_not'); T_=[TAPE]+list(TAPE.children_recursive)+[TKT['o'],TKT['e']]+list(TKT['o'].children_recursive)+list(TKT['e'].children_recursive)
    for o in dict.fromkeys(T_): c_.objects.link(o)
    for q in c_.collection_objects: q.light_linking.link_state='EXCLUDE'
    dl.light_linking.receiver_collection=c_ # tape and ticket have their own clean light
    B_=bpy.data.objects['box']; d2=door(8500 if RED_ else 19000,(1,.17,.10) if RED_ else (1,.70,.44),.022,'tA_door2'); c4=bpy.data.collections.new('tA_box') # the pale box takes less of it
    for o in B_.children_recursive: c_.objects.link(o); c4.objects.link(o)
    for q in c_.collection_objects: q.light_linking.link_state='EXCLUDE'
    for q in c4.collection_objects: q.light_linking.link_state='INCLUDE'
    d2.light_linking.receiver_collection=c4
    LC_=dict(pink=((1,.045,.36),.95,None),violet=((.36,.07,1),1.5,None),teal=((.02,.62,.58),.9,None),amber=((1,.40,.07),.62,None),duo=((1,.045,.36),.95,(.02,.60,.62)),rg=((1,.07,.035),1.1,(.01,.62,.46)),gr=((.015,.62,.47),.95,(1,.05,.025))).get(OS_.environ.get('LC','amber')) # other colours of the light in the doorway
    if LC_:
        col_,k2_,sh_=LC_; w_=sum(col_)/3
        for o in bpy.data.objects:
            if o.type=='LIGHT' and o.data.color[0]>.9 and o.data.color[1]<.42 and not o.name.startswith('tA_door'): o.data.color=sh_ or col_; o.data.energy*=(2.2 if sh_ else 1)
        dl.data.color=col_; dl.data.energy*=k2_; d2.data.color=tuple(.72*v+.28*.8 for v in col_); d2.data.energy*=k2_*.9
        if sh_: q=soft((.4,-4.2,3.2),(.3,.2,.6),2.2,190,sh_); q.light_linking.receiver_collection=dl.light_linking.receiver_collection
    cT=dl.data.color; d3=door(1,tuple(.50*v+.50*w for v,w in zip(cT,(1,.90,.82))),.022,'tA_door3'); d3.data.energy=dl.data.energy*.95; c5=bpy.data.collections.new('tA_tape') # the same doorway falls on tape and ticket too: her silhouette runs over everything
    for o in dict.fromkeys(T_): c5.objects.link(o)
    for q in c5.collection_objects: q.light_linking.link_state='INCLUDE'
    d3.light_linking.receiver_collection=c5
    for o in bpy.data.objects: # what lights the tape alone goes down a little, so that lit and shaded differ
        if o.type=='LIGHT' and o.light_linking.receiver_collection and o.light_linking.receiver_collection.name.startswith('onlyfor'): o.data.energy*=.50
    k_=soft((-1.2,-5.0,1.6),(.15,.2,-.35),1.4,400,(1,.93,.86)); c2=bpy.data.collections.new('tA_tk')
    for o in dict.fromkeys([TKT['o'],TKT['e']]+list(TKT['o'].children_recursive)+list(TKT['e'].children_recursive)): c2.objects.link(o)
    for q in c2.collection_objects: q.light_linking.link_state='INCLUDE'
    k_.light_linking.receiver_collection=c2
    k3=soft((.2,-4.4,-3.0),(.2,.2,-1.2),.9,95,(1,.74,.50)); k3.name='tA_twig'; c3=bpy.data.collections.new('tA_tw')
    for o in bpy.data.objects:
        if o.type in('CURVE','MESH') and o.name.split('.')[0] in('tw','sp','lf'): c3.objects.link(o)
    for q in c3.collection_objects: q.light_linking.link_state='INCLUDE'
    k3.light_linking.receiver_collection=c3
