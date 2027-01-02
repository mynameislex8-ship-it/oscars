# five places for Club Kid (t1..t5). In all: the tape, the ticket, the quiet hopscotch. Light and things only, no drawn people.
def chalk_(k=.0):
    m=mat('chalk',rough=.97,Specular_IOR_Level=.05); t=m.node_tree; im=t.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(OS_.path.abspath('s3/t/chalk-a.png')); im.interpolation='Cubic'; co=t.nodes.new('ShaderNodeTexCoord'); se=t.nodes.new('ShaderNodeSeparateXYZ'); cb=t.nodes.new('ShaderNodeCombineXYZ'); t.links.new(co.outputs['Object'],se.inputs[0])
    for o_,L_ in(('X',1.5),('Y',2.6)): u=t.nodes.new('ShaderNodeMath'); u.operation='MULTIPLY_ADD'; u.inputs[1].default_value=1/L_; u.inputs[2].default_value=.5; t.links.new(se.outputs[o_],u.inputs[0]); t.links.new(u.outputs[0],cb.inputs[o_])
    t.links.new(cb.outputs[0],im.inputs[0]); p_=t.nodes['Principled BSDF']; t.links.new(im.outputs[0],p_.inputs['Base Color']); t.links.new(im.outputs[1],p_.inputs['Alpha']); bm=bmesh.new(); bmesh.ops.create_grid(bm,x_segments=1,y_segments=1,size=.5); bmesh.ops.scale(bm,vec=(1.5,2.6,1),verts=bm.verts); o=obj('chalk',bm,[m],False); o.location=(.20,-2.50,.004); o.rotation_euler=(0,0,math.radians(-2)); area((-.3,-4.6,2.4),(.15,-3.1,0),1.0,15,(1,.95,.90))
def club(L,R_,T,rough=.25,wall=True,fill=120): # the room, the tape and the light that the place throws on it
    world(.0015,(.5,.4,.8)); fl=mat('fl',(.012,.010,.016,1),rough,Coat_Weight=.25,Coat_Roughness=.22); bump(fl,24,.0016,6); box_(30,40,.1,(0,8,-.05),fl,0)
    if wall: box_(30,.2,12,(0,12,5),mat('wl',(.02,.016,.026,1),.7),0)
    chalk_(); put(tape('club-kid',4,.6),0,0,h/2,rz=-19)
    spot((-2.6,1.5,2.5),(-.3,0,1.0),L[1],L[0],40,.8,.12); spot((2.6,1.4,2.3),(.5,0,1.0),R_[1],R_[0],36,.8,.12); spot((.2,1.7,3.6),(0,0,1.7),T[1],T[0],30,.8,.12)
    soft((-2.1,-4.2,2.9),(0,0,1.0),1.5,fill,(1,.93,.90)); soft((2.6,-3.0,1.2),(.2,0,.9),1.3,48,hexc(R_[0])[:3]); cam((.25,-6.2,.95),(0,0,1.0),50,16,(0,0,1),-3)
def panel(loc,to,size,e,c,sy=None): # only mirrors see it
    o=area(loc,to,size,e,hexc(c)[:3],sy); o.visible_glossy=True; o.visible_diffuse=False; o.visible_volume_scatter=False; return o
def ball_(x=-.03,y=1.05,z=2.26,r=.325,e=1.0):
    was=set(bpy.data.objects); disco((x,y,z),r,4.6); only=bpy.data.collections.new('onlyball'); [only.objects.link(o) for o in set(bpy.data.objects)-was]
    for x_,c_,q in((-1.6,'#fff0cf',4200),(1.7,'#ffb3dc',3500)): spot((x_,y-2.3,z+1.4),(x,y,z),q*e,c_,12,.3,.012)
    for a,b,c,d in((-1.1,-1.7,.75,'#ffffff'),(1.0,-1.6,.65,'#ffd6ee'),(-.9,-1.5,-.36,'#ffd21f'),(1.2,-1.2,-.26,'#8a6bff'),(0,-2.2,.95,'#fff3d8'),(-.5,-1.7,-1.1,'#ff5fb4'),(.6,-1.5,-1.2,'#ffb44a')): panel((x+a,y+b,z+c),(x,y,z),.30,30*e,d).light_linking.receiver_collection=only
def r1(): # a sky of mirror balls
    club(('#ffb01f',620),('#ff3fa4',1000),('#9a5cff',420)); rn=random.Random(21); mir=mat('mirr',(.97,.97,1,1),.03,1); st=mat('ch',(.35,.35,.37,1),.25,1)
    B=[(-.03,1.05,2.26,.325),(-.86,1.5,2.42,.24),(.80,1.45,2.52,.27),(-.47,2.3,2.86,.22),(.46,2.5,2.80,.30),(1.22,2.2,1.98,.24),(-1.30,2.4,1.96,.29),(-1.14,3.2,2.88,.30),(1.42,3.2,2.86,.26),(.02,3.5,3.18,.28),(-1.55,4.0,2.42,.25),(1.62,4.2,2.26,.33),(.92,4.4,3.32,.30),(-.66,4.6,3.36,.27),(-1.95,5.4,3.3,.36),(2.1,5.6,3.2,.34),(-1.60,5.8,1.72,.30),(1.72,6.0,1.62,.27),(.3,5.8,3.75,.3),(-1.25,7.2,2.75,.34),(1.35,7.4,2.9,.36),(2.35,7.6,2.2,.34),(-2.4,7.8,2.15,.36)]
    was=set(bpy.data.objects)
    for x,y,z,r in B:
        facets(r,62,31,mir,(x,y,z),.003); lathe([(0,0),(.17*r,0),(.17*r,.15*r),(0,.2*r)],st,(x,y,z+r*.98),24); box_(.007,.007,6,(x,y,z+r+3),st,0)
    only=bpy.data.collections.new('balls'); [only.objects.link(o) for o in set(bpy.data.objects)-was]
    for a in((-3.4,-1.6,3.4,2.0,900,'#ff7a10'),(3.4,-1.2,3.4,2.0,900,'#ff1f8a'),(-3.6,2.0,1.0,1.6,700,'#ffc81f'),(3.6,2.2,1.0,1.6,800,'#3a4cff'),(-1.2,-2.0,5.6,1.4,700,'#8a2bff'),(1.4,-4.6,1.6,1.3,420,'#12c9a8'),(-1.6,-4.8,1.2,1.2,420,'#ff2f6a'),(-1.0,-3.6,4.4,.35,120,'#ffffff'),(1.5,-3.4,3.9,.3,100,'#fff0d8')): panel(a[:3],(0,2.4,2.5),a[3],a[4],a[5]).light_linking.receiver_collection=only
    lightsheet('s3/t/low.png',9,3.4,(0,10.5,1.5),.55); lightsheet('s3/t/ball.png',6,6,(-.03,1.62,2.26),.95); lightsheet('s3/t/ball.png',10,10,(.6,8.6,3.1),.6)
def r2(): # a tunnel of neon
    club(('#ffb01f',520),('#ff3fa4',900),('#9a5cff',520),.16); CC=['#ffd21f','#ffa01f','#ff6a2a','#ff3f5f','#ff2f97','#e02fd0','#a03bff','#6a4bff','#3a6bff','#1fa0ff','#14c9c0','#14d99a']
    body=mat('tb',(.03,.028,.035,1),.3,.6)
    for k in range(26):
        y=1.15+k*.50; w_,z1=1.24,2.96; rr=.60; P=[(-w_,y,.02),(-w_,y,z1-rr)]+[(-w_+rr-rr*math.cos(a),y,z1-rr+rr*math.sin(a)) for a in np.linspace(.12,math.pi/2,9)]+[(w_-rr+rr*math.sin(a),y,z1-rr+rr*math.cos(a)) for a in np.linspace(0,math.pi/2-.12,9)]+[(w_,y,z1-rr),(w_,y,.02)]
        Q=[(x+(-.09 if k%2==9 else 0),yy,z) for x,yy,z in P]; c=hexc(CC[int(k*.62)%12]); c=tuple(v**1.25 for v in c[:3])+(1,); wire(Q,.016,shine(c,2.6)); wire([(x*1.06,yy+.03,z*1.022) for x,yy,z in P],.040,body)
    lightsheet('s3/t/low.png',6,3.4,(0,14.8,1.3),1.2)
def r3(): # a curtain of foil strips: the club, and also every child's birthday
    club(('#ffb01f',620),('#ff3fa4',1000),('#9a5cff',420),.34,wall=False); rg=np.random.default_rng(3); V=[];F=[]; n=0; NZ=90; zt=np.linspace(4.2,-.02,NZ+1)
    for lay,(y0,N) in enumerate(((1.75,260),(1.90,260),(2.05,230))):
        for i in range(N):
            x=-2.3+4.6*(i+rg.random())/N; w=.0125; a=rg.uniform(-.9,.9)+np.cumsum(rg.normal(0,.05,NZ+1))+.8*np.sin(zt*rg.uniform(1.0,2.6)+rg.uniform(0,6.3))*rg.uniform(.2,1); px=x+.018*np.sin(zt*rg.uniform(.6,1.6)+rg.uniform(0,6))*(4.2-zt)/2; py=y0+.05*np.sin(x*5.2+lay)+.02*np.sin(zt*rg.uniform(.7,2)+rg.uniform(0,6)); c,s_=np.cos(a)*w,np.sin(a)*w
            A=np.stack([px-c,py-s_,zt],1); B=np.stack([px+c,py+s_,zt],1); V.append(np.stack([A,B],1).reshape(-1,3)); q=n+2*np.arange(NZ); F.append(np.stack([q,q+1,q+3,q+2],1)); n+=2*(NZ+1)
    me=bpy.data.meshes.new('foil'); me.from_pydata(np.concatenate(V).tolist(),[],np.concatenate(F).tolist()); me.materials.append(mat('foil',(.62,.58,.66,1),.15,1)); me.polygons.foreach_set('use_smooth',[True]*len(me.polygons)); o=bpy.data.objects.new('foil',me); C.objects.link(o)
    box_(12,.1,8,(0,2.5,3),mat('bk',(.006,.004,.01,1),.8),0)
    for a in((-3.2,-1.2,2.9,1.3,150,'#ff9a10'),(-2.3,-2.6,.9,.9,90,'#ff3a1a'),(3.2,-1.0,2.9,1.3,190,'#5a2bff'),(2.5,-2.6,.9,.9,110,'#1560ff'),(0,-1.6,4.8,1.3,170,'#ff1f8a'),(-.9,-4.4,3.6,.22,16,'#fff0e0')): panel(a[:3],(0,1.8,1.6),a[3],a[4],a[5])
    for x,c in((-1.6,'#ff8a1f'),(-.6,'#ff3f7a'),(.5,'#c03bff'),(1.5,'#3a6bff')): spot((x*1.1,.3,4.3),(x,1.9,1.2),420,c,24,.7,.05)
    ball_()
def r4(): # a wall of loudspeakers
    club(('#ff3fa4',900),('#3a7bff',1100),('#9a5cff',420)); haze(9,7,6,(0,4.2,3),.03,an=.5,noise=.6)
    cb=mat('cab',(.022,.020,.024,1),.55); bump(cb,260,.0012,3); rub=mat('rub',(.012,.012,.013,1),.36); cone=mat('cone',(.045,.043,.05,1),.42); cap_=mat('cap',(.03,.03,.033,1),.16,Coat_Weight=.6); rim=mat('rim',(.5,.5,.53,1),.28,1); scr=mat('scr',(.6,.6,.62,1),.3,1); rn=random.Random(4)
    def driver(x,z,r,y):
        for pts,m in(([(r*1.10,-.16),(r*1.10,.022),(r*1.0,.026),(r*.985,.008)],rim),([(r*(.90+.05*math.cos(a)+.035),.012+.034*math.sin(a)) for a in np.linspace(0,math.pi,12)],rub),([(r*.87,.010),(r*.80,-.012),(r*.60,-.062),(r*.40,-.100),(r*.28,-.118),(0,-.120)],cone),([(r*.30,-.118)]+[(r*.30*math.cos(a),-.118+.070*math.sin(a)) for a in np.linspace(.1,math.pi/2,10)],cap_)): o=lathe(pts,m,(x,y,z),72); o.rotation_euler=(math.radians(90),0,0)
        for k in range(8): a=k*.7854+.39; o=lathe([(0,.030),(r*.032,.030),(r*.032,.022)],scr,(x+r*1.05*math.cos(a),y,z+r*1.05*math.sin(a)),12); o.rotation_euler=(math.radians(90),0,0)
    def cab(x,z,w,hh,y,kind):
        fy=y+.16; box_(w-.014,.7,hh-.014,(x,fy+.35,z+hh/2),cb,.014)
        if 1:
            hole=mat('hole',(.004,.004,.005,1),.9)
        if kind=='sub': r=min(w,hh)*.405; driver(x,z+hh/2,r,fy-.135)
        if kind=='two': r=w*.215; driver(x-w*.24,z+hh/2,r,fy-.135); driver(x+w*.24,z+hh/2,r,fy-.135)
        if kind=='horn':
            for a,b,c in((.94,.72,0),(.80,.56,.05),(.62,.38,.10),(.40,.2,.15)): box_(w*a,.012,hh*b,(x,fy-.012+.0*c,z+hh/2),rub if c==0 else mat('hn%d'%int(c*100),(.016-.08*c*.18,)*3+(1,),.3),.01)
            for k in range(9): box_(w*.84,.02,.010,(x,fy-.03,z+hh*(.22+.07*k)),rim,.002)
    for x0,cols in((-.98,1),(0,1),(.98,1),(-1.96,1),(1.96,1)):
        z=0; y=2.1+(.10 if abs(x0)<.5 else 0)+rn.uniform(-.03,.03)
        for hh,kind in(((.92,'sub'),(.92,'sub'),(.46,'two'),(.34,'horn'),(.92,'sub'),(.92,'sub')) if abs(x0)>.5 and abs(x0)<1.5 else ((.92,'sub'),(.46,'two'),(.92,'sub'),(.34,'horn'),(.92,'sub'),(.92,'sub'))): cab(x0,z,.96,hh,y,kind); z+=hh
    spot((-2.9,.2,2.9),(-.5,2.2,1.6),3400,'#ff2f97',46,.7,.10); spot((2.9,.2,1.0),(.6,2.2,1.9),3600,'#2f6bff',46,.7,.10); spot((-2.2,-.6,.3),(-1.0,2.2,.9),620,'#ff8a1f',40,.8,.10)
    ball_(y=.85,e=.9)
def r5(): # lasers in the smoke
    club(('#ff3fa4',900),('#14d9b0',560),('#6a4bff',420)); lightsheet('s3/t/laser.png',5.4,6.0,(.0,1.75,2.30),1.5); ball_()
    for a in((-2.6,-.6,2.6,.4,60,'#ff2f97'),(2.6,-.4,2.4,.4,60,'#14e0b0')): panel(a[:3],(0,1,2.26),a[3],a[4],a[5])
def _t(fn,key):
    def g():
        global SIDE,STORY
        SIDE=-1; STORY=True; world_of(fn,45,0,lambda: ticket3d('club-kid',3,.5,.69,.86,4,12,.03,-4,sink=0,glow=.07,v=4,pic='-own',key=key))
    return g
t1,t2,t3,t4,t5=[_t(f,(32,(1,.90,.84))) for f in(r1,r2,r3,r4,r5)]

# five versions of the one the user liked: the coloured beams, the ball, the dark, the hopscotch
def beams(n=9,half=74,w=9.5,e=15000,bl=.55,hz=.060,noise=.8):
    haze(13,11,7.5,(0,6.15,3.7),hz,an=.45,noise=noise)
    for k in range(n):
        a=math.radians(-half+k*2*half/(n-1)); c=RAYC[k%8] if n>9 else RAYC[k]; spot((.10+.32*math.sin(a),4.4,1.15+.25*math.cos(a)),(6.5*math.sin(a)*.72,-1.4,1.15+5.6*math.cos(a)),e,c,w,bl,.03)
def floor_specks(N,e,seed=6):
    rn=random.Random(seed)
    for _ in range(N):
        x,y=rn.uniform(-3.4,3.4),rn.uniform(-3.4,6)
        if abs(x)<1.0 and y<.6: continue
        bm=bmesh.new(); w_=rn.uniform(.018,.034); bmesh.ops.create_grid(bm,x_segments=1,y_segments=1,size=w_); bmesh.ops.scale(bm,vec=(1,rn.uniform(1.1,1.9),1),verts=bm.verts); o=obj('sk',bm,[one('spk%d'%(_%5),lambda: shine(hexc(('#fff1c9','#ff8ec6','#ffd34a','#8f9bff','#5fe0bd')[_%5]),e))]); o.location=(x,y,.004); o.rotation_euler=(0,0,math.atan2(y-.75,x))
def first(fill=120): club(('#ffb01f',620),('#ff3fa4',1000),('#9a5cff',420),.27,fill=fill); ball_(y=1.05)
def w1(): first(); beams(); floor_specks(60,.5); lightsheet('s3/t/rays.png',6,6,(-.03,1.52,2.26),3.4); lightsheet('s3/t/low.png',6,1.9,(0,6.5,.85),.4)
def w2(): first(); beams(e=14000); floor_specks(260,1.0); lightsheet('s3/t/dots.png',5.4,5.4,(-.03,1.52,2.26),2.6); lightsheet('s3/t/dots.png',11,11,(.5,5.2,2.9),1.9); lightsheet('s3/t/rays.png',6,6,(-.03,1.54,2.26),.8)
def w3(): first(); beams(hz=.066,noise=1.0); floor_specks(40,.5); lightsheet('s3/t/rays.png',6,6,(-.03,1.52,2.26),1.0); lightsheet('s3/t/smoke2.png',4.6,2.3,(-.12,1.75,1.14),1.25)
def w4(): first(); beams(); lightsheet('s3/t/rays.png',6,6,(-.03,1.52,2.26),1.2); lightsheet('s3/t/low.png',4.42*1.15,1.9,(0,3.5,.95),2.3); cutsheet('s3/t/crowd.png',4.42,1.7,(0,3.0,.85))
def w5(): first(); beams(17,80,4.6,26000,.35); floor_specks(50,.5); lightsheet('s3/t/low.png',6,1.9,(0,6.5,.85),.4)
w1,w2,w3,w4,w5=[_t(f,(32,(1,.90,.84))) for f in(w1,w2,w3,w4,w5)]
