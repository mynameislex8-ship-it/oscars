from mathutils import noise as NO
RN=random.Random(4)
RUST=0
def s1(): # The Odyssey: out of a stormy sea, the sun going down behind it
    skyb([(-.2,'#3a1a14'),(0,'#ffb35e'),(.09,'#f07a34'),(.24,'#a8401c'),(.42,'#5a2016'),(.75,'#1f0f12')],.95) if RUST else skyb([(-.2,'#3a1a14'),(0,'#ff9a4a'),(.10,'#e8643a'),(.30,'#6d3550'),(.7,'#1d2244')],.9)
    bpy.ops.mesh.primitive_plane_add(size=1); o=bpy.context.object; m=o.modifiers.new('o','OCEAN'); m.geometry_mode='GENERATE'; m.repeat_x=3; m.repeat_y=4; m.spatial_size=9; m.resolution=m.viewport_resolution=15; m.wave_scale=.62; m.wave_scale_min=.02; m.choppiness=1.35; m.wind_velocity=7.5; m.time=3.1; m.random_seed=5; m.use_normals=False; m.use_foam=True; m.foam_coverage=.22; m.foam_layer_name='foam'; o.location=(-13.5,-8.2,0)
    w_=mat('sea',hexc('#0c3540'),.07,IOR=1.33); t=w_.node_tree; at=t.nodes.new('ShaderNodeVertexColor'); at.layer_name='foam'; nz=t.nodes.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=7; nz.inputs['Detail'].default_value=10; mu=t.nodes.new('ShaderNodeMath'); mu.operation='MULTIPLY'; t.links.new(at.outputs[0],mu.inputs[0]); mr=t.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value=.45; mr.inputs[2].default_value=.62; t.links.new(nz.outputs[0],mr.inputs[0]); t.links.new(mr.outputs[0],mu.inputs[1]); mx=t.nodes.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=hexc('#0c3540'); mx.inputs[7].default_value=(.85,.88,.86,1); t.links.new(mu.outputs[0],mx.inputs[0]); t.links.new(mx.outputs[2],t.nodes['Principled BSDF'].inputs['Base Color']); ro=t.nodes.new('ShaderNodeMapRange'); ro.inputs[3].default_value=.06; ro.inputs[4].default_value=.7; t.links.new(mu.outputs[0],ro.inputs[0]); t.links.new(ro.outputs[0],t.nodes['Principled BSDF'].inputs['Roughness']); o.data.materials.append(w_)
    put(tape('odyssey',4,.585),.02,0,h/2-.14,rx=-9,ry=-13,rz=16)
    P=[]
    for i in range(1500):
        a=RN.uniform(0,2*math.pi); u=RN.random()**1.6; q=.55+.75*u+RN.gauss(0,.08); P.append((q*math.cos(a)*1.15,q*math.sin(a)*.6-.05,.02+RN.random()**2.2*1.25*(1-.45*u),.0035+.014*RN.random()**4))
    dots(P,mat('drop',(.9,.95,1,1),.05,IOR=1.33,Transmission_Weight=.75)); sun((.35,-.9,-.16),5.5,1.5,(1,.55,.26)); area((-2.6,-4.2,2.6),(0,0,.9),2.6,230,(1,.93,.86)); area((3,-3.4,.9),(0,0,.6),1.8,46,(.55,.75,1)); cam((.25,-5.0,.42),(0,0,.86),50,roll=5)
def s2(): # Dune: half buried in the sand, in front of the sun
    skyb([(-.2,'#c9702a'),(0,'#ffc46a'),(.12,'#f8a04a'),(.4,'#d9652f'),(.9,'#8c3320')],1.0)
    def H_(x,y): 
        b=.42*NO.noise(Vector((x*.22+3.1,y*.30,0)))+.16*NO.noise(Vector((x*.7,y*.8,5))); d=math.hypot(x*.9,y); rp=math.sin(y*26+x*5+5*NO.noise(Vector((x*.9,y*.9,2))))*.011*(.6+.8*NO.noise(Vector((x*.6,y*.6,9)))); return b*min(1,max(0,(d-.5)/2.2))+rp+.17*math.exp(-((d-.62)/.28)**2)*(1+.5*math.sin(3*math.atan2(y,x)))+(max(0,y-4)*.16*(1+NO.noise(Vector((x*.18,y*.1,1)))) )
    bm=bmesh.new(); n=620; G=[]
    for j in range(n):
        y=-5+(j/(n-1))**1.9*24; G.append([bm.verts.new((x,y,H_(x,y))) for x in [(-.5+i/(n-1))*(3.2+(y+5)*1.25) for i in range(n)]])
    for j in range(n-1):
        for i in range(n-1): bm.faces.new((G[j][i],G[j][i+1],G[j+1][i+1],G[j+1][i]))
    obj('sand',bm,[bump(mat('sand',hexc('#e0913f'),.9,Specular_IOR_Level=.15),210,.004,3)])
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96,ring_count=48,radius=5.2,location=(1.6,40,7.6)); q=bpy.context.object; q.data.materials.append(shine((1,.86,.52,1),5)); q.visible_shadow=False; [setattr(p,'use_smooth',True) for p in q.data.polygons]
    put(tape('dune-part-three',3,.56),.0,0,h/2-.27,rx=-13,ry=14,rz=-19)
    P=[]
    for i in range(2600):
        x=RN.uniform(-2.2,2.4); z=.03+abs(RN.gauss(0,.22)); P.append((x,RN.uniform(-1.6,1.1),z+.10*x+.1,.0022+.005*RN.random()**3))
    dots(P,mat('gr',hexc('#f2b064'),.9)); sun((-.55,-.72,-.30),4.6,1.2,(1,.72,.42)); area((2.4,-4.4,2.6),(0,0,.8),2.6,230,(.86,.93,1)); cam((-.35,-5.1,.55),(.03,0,.90),52,roll=-5)
def s3(): # Backrooms: alone in the yellow maze
    world(.02); W_=mat('wall',hexc('#d3b94c'),.75); t=W_.node_tree; L=t.links; A=t.nodes.new; co=A('ShaderNodeTexCoord'); wv=A('ShaderNodeTexWave'); wv.bands_direction='DIAGONAL'; wv.inputs['Scale'].default_value=2.6; wv.wave_profile='SAW'; mp=A('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1.5,1.5,.0); L.new(co.outputs['Object'],mp.inputs[0]); L.new(mp.outputs[0],wv.inputs[0]); rr=A('ShaderNodeValToRGB'); rr.color_ramp.interpolation='CONSTANT'; rr.color_ramp.elements[0].color=hexc('#d8bf55'); rr.color_ramp.elements[1].position=.62; rr.color_ramp.elements[1].color=hexc('#c8ab3d'); L.new(wv.outputs[0],rr.inputs[0]); L.new(rr.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color'])
    base=mat('base',hexc('#a98a35'),.6)
    def wall(x,y,sx,sy): o=obj('w',boxm(sx,sy,3.0,0),[W_],False); o.location=(x,y,1.5); b=obj('b',boxm(sx+.03,sy+.03,.14,.004,1),[base],False); b.location=(x,y,.07)
    for a in((-2.35,1.5,.3,9),(2.45,-1.0,.3,6),(3.2,5.2,1.8,.3),(-.9,6.4,2.6,.3),(.95,8.6,.3,4.2),(2.2,11,3,.3),(-1.9,11.5,3.0,.3),(-3.2,9,.3,6),(4.2,9,.3,9),(0,16,12,.3),(1.9,3.4,.3,1.1)): wall(*a)
    f=obj('f',boxm(16,26,.02,0),[bump(mat('cp',hexc('#b59a52'),.97,Specular_IOR_Level=.1),130,.012,5)],False); f.location=(0,5,-.01)
    ce=mat('ce',hexc('#d8cb96'),.9); gr=mat('grid',hexc('#a89a66'),.6); c=obj('c',boxm(16,26,.02,0),[ce],False); c.location=(0,5,3.0)
    for i in range(-7,8): o=obj('g',boxm(.035,26,.03,0),[gr],False); o.location=(i*1.05+.5,5,2.98)
    for j in range(-7,18): o=obj('g',boxm(16,.035,.03,0),[gr],False); o.location=(0,j*1.05,2.98)
    li_=shine((1,.96,.78,1),11)
    for x,y in((0,0),(0,3),(0,6),(-2,4.5),(2.1,6),(0,9),(-2,9),(2.1,9),(0,12.5),(2.1,1.8),(-2,-2),(0,-3)): o=obj('l',boxm(.98,1.9,.02,0),[li_],False); o.location=(x*1.0-.025,y*1.05+.5,2.97)
    put(tape('backrooms',3.5,.66),.05,-.55,h/2,rz=-22); area((-1.7,-4.4,2.3),(0,-.5,.9),1.5,60,(1,.95,.80)); cam((.55,-3.75,.30),(.0,-.2,1.06),30,roll=9)
def s4(): # The Invite: served at the table
    world(.10,(.7,.85,1)); g=mat('cloth',(1,1,1,1),.9,Specular_IOR_Level=.15); t=g.node_tree; L=t.links; A=t.nodes.new; co=A('ShaderNodeTexCoord'); se=A('ShaderNodeSeparateXYZ'); L.new(co.outputs['Object'],se.inputs[0]); S_=[]
    for a in 'XY':
        k=A('ShaderNodeMath'); k.operation='PINGPONG'; k.inputs[1].default_value=.13; L.new(se.outputs[a],k.inputs[0]); j=A('ShaderNodeMath'); j.operation='GREATER_THAN'; j.inputs[1].default_value=.065; L.new(k.outputs[0],j.inputs[0]); S_.append(j)
    ad=A('ShaderNodeMath'); L.new(S_[0].outputs[0],ad.inputs[0]); L.new(S_[1].outputs[0],ad.inputs[1]); dv=A('ShaderNodeMath'); dv.operation='DIVIDE'; dv.inputs[1].default_value=2; L.new(ad.outputs[0],dv.inputs[0]); rp=A('ShaderNodeValToRGB'); rp.color_ramp.interpolation='CONSTANT'; rp.color_ramp.elements[0].color=hexc('#f6ead8'); rp.color_ramp.elements[1].position=.9; rp.color_ramp.elements[1].color=hexc('#b8202a'); q=rp.color_ramp.elements.new(.3); q.color=hexc('#dd7f7c'); L.new(dv.outputs[0],rp.inputs[0]); L.new(rp.outputs[0],t.nodes['Principled BSDF'].inputs['Base Color']); bump(g,420,.0012,2)
    def Z(x,y): return .012*NO.noise(Vector((x*1.3,y*1.3,3)))+.010*NO.noise(Vector((x*3,y*.8,7)))
    bm=bmesh.new(); n=220; V=[[bm.verts.new((-4+8*i/n,-3.2+7.4*j/n,Z(-4+8*i/n,-3.2+7.4*j/n))) for i in range(n+1)] for j in range(n+1)]
    for j in range(n):
        for i in range(n): bm.faces.new((V[j][i],V[j][i+1],V[j+1][i+1],V[j+1][i]))
    obj('cloth',bm,[g]); wl=obj('wall',boxm(14,.1,8,0),[mat('wl',hexc('#163f4d'),.8)],False); wl.location=(0,4.4,2.5)
    # a heavy curtain behind the table, with the light of a floor lamp on its folds
    import numpy as np
    x=np.linspace(-4.6,4.6,1500); z=np.linspace(-.6,6.2,70); X,Z_=np.meshgrid(x,z); wv=X+.035*np.sin(X*3.1)+.012*np.sin(Z_*1.3+X*5)*(1.2-Z_*.12); Y_=3.75+.150*np.sin(wv*8.2+.7*np.sin(X*1.7))+.045*np.sin(wv*19.5+1.1)+.018*np.sin(wv*41); cv=mat('cur4',hexc('#1c5763'),.86,Sheen_Weight=.9,Sheen_Roughness=.35,Sheen_Tint=hexc('#8fd0d0')); bump(cv,140,.002,4); CU4=field(X,Y_,Z_,cv)
    for a_,b_,e_,c_,g_ in(((-3.4,1.6,4.6),(-1.1,3.8,2.6),520,(1,.74,.44),58),((3.2,1.2,3.6),(1.4,3.8,2.2),260,(1,.70,.42),54),((0,1.5,5.4),(.2,3.8,3.0),170,(.60,.92,1),60)): onlyfor(spot(a_,b_,e_,c_,g_,.95,.25),CU4)
    por=mat('por',(.86,.84,.79,1),.12,Coat_Weight=.6); gls=mat('gls',(1,1,1,1),.0,IOR=1.47,Transmission_Weight=1); wine=mat('wine',hexc('#5d0714'),.02,IOR=1.34,Transmission_Weight=.55); wax=mat('wax',(.9,.85,.72,1),.45,Subsurface_Weight=.4); gold=mat('gold',hexc('#d9a441'),.2,1)
    def plate(x,y,k=1): lathe([(0,.03),(.42*k,.03),(.50*k,.045),(.72*k,.095),(.735*k,.10),(.73*k,.088),(.50*k,.025),(.40*k,.0),(0,.0)],por,(x,y,.02)); lathe([(.700*k,.0925),(.722*k,.0985)],gold,(x,y,.023))
    def glass(x,y,fill=.5,k=1):
        out=[(0,0),(.20,0),(.205,.008),(.19,.014),(.03,.03),(.018,.07),(.018,.40),(.04,.45),(.16,.52),(.225,.64),(.235,.76),(.20,.94),(.18,1.02)]; inn=[(.175,1.02),(.195,.94),(.229,.76),(.219,.64),(.155,.527),(.035,.468),(0,.462)]; lathe([(a*k,b*k) for a,b in out+inn],gls,(x,y,.02),96)
        if fill: zt=.527+(.20*fill); rt=.219 if zt>=.64 else .155+(zt-.527)/.113*.064; lathe([(a*k,b*k) for a,b in [(0,.466),(.034,.472),(.153,.531)]+([(.216,.643)] if zt>.64 else [])+[(rt-.003,zt),(0,zt)]],wine,(x,y,.02),96)
    def candle(x,y,z): lathe([(0,0),(.17,0),(.175,.02),(.05,.05),(.035,.12),(.075,.16),(.08,.24),(.058,.24)],gold,(x,y,.02)); lathe([(0,.18),(.055,.18),(.056,z),(.045,z+.012),(0,z-.004)],wax,(x,y,.02)); lathe([(0,0),(.018,.02),(.026,.06),(.016,.12),(0,.19)],shine((1,.55,.16,1),38),(x,y,z+.05),24); l=bpy.data.lights.new('p','POINT'); l.energy=16; l.color=(1,.62,.28); l.shadow_soft_size=.05; o=bpy.data.objects.new('p',l); C.objects.link(o); o.location=(x,y,z+.34)
    plate(0,0,1.25); put(tape('the-invite',4.5,.575),.02,.02,h/2+.055,rx=-4,rz=-17); plate(-1.75,.9,.95); plate(1.9,1.2,.95); glass(-.98,-.55,.9); glass(1.12,.52,.6); glass(-1.35,1.75,.8); glass(1.35,2.3,.5); candle(-.95,.95,1.55); candle(1.02,1.55,1.15); candle(.2,2.6,1.6)
    gp=mat('grape',hexc('#4b1233'),.22,Coat_Weight=.5,Subsurface_Weight=.1); P=[]
    for i in range(46): a=RN.uniform(0,6.3); u=RN.random()**.6; P.append((1.02+.30*u*math.cos(a),-.72+.20*u*math.sin(a),.085+RN.random()*.20*(1-u),.072+RN.random()*.012))
    dots(P,gp,3); dots([(RN.uniform(-1.3,1.4),RN.uniform(-1.3,-.5),.012,.005+.012*RN.random()**2) for i in range(70)],mat('cr',hexc('#c98f4a'),.9),1)
    area((-2.8,-3.6,3.4),(0,0,.9),2.0,120,(1,.88,.74)); area((3.2,-2.4,1.8),(0,0,.8),1.6,26,(.6,.8,1)); cam((.45,-4.55,1.85),(.02,0,.84),50,2.2,(.0,-.3,.9),-6)
def s5(): # You Can See Everything: everybody is watching
    world(.05,(.5,.7,1)); from PIL import Image as I_
    a=I_.open(T['you-can-see-everything']['p']).convert('RGB'); k_=a.width/2000; B=[(430,180,1290,825),(560,300,1120,720),(250,80,1500,1017),(640,380,1040,680),(20,2100,900,2760)]
    for i,b in enumerate(B): q=a.crop([int(v*k_) for v in b]).resize((800,600)); q.save(f's3/t/tv{i}.png')
    bd=[bump(mat('tv%d'%i,hexc(c),.42,Coat_Weight=.2),200,.0012) for i,c in enumerate(('#1c1b1d','#5a3a22','#c9c2b0','#26323c','#8a2b20'))]; bz=mat('bz',(.02,.02,.022,1),.3)
    def scr(i,g):
        m=mat('scr%d%s'%(i,g),(0,0,0,1),.08,Coat_Weight=1); t=m.node_tree; L=t.links; A=t.nodes.new; co=A('ShaderNodeTexCoord'); se=A('ShaderNodeSeparateXYZ'); L.new(co.outputs['Object'],se.inputs[0]); cb=A('ShaderNodeCombineXYZ')
        for o,j,z in(('X','X',.80),('Z','Y',.60)): u=A('ShaderNodeMath'); u.operation='MULTIPLY_ADD'; u.inputs[1].default_value=1/z; u.inputs[2].default_value=.5; L.new(se.outputs[o],u.inputs[0]); L.new(u.outputs[0],cb.inputs[j])
        im=A('ShaderNodeTexImage'); im.image=bpy.data.images.load(__import__('os').path.abspath(f's3/t/tv{i}.png')); L.new(cb.outputs[0],im.inputs[0]); wv=A('ShaderNodeTexWave'); wv.bands_direction='Z'; wv.inputs['Scale'].default_value=26; L.new(co.outputs['Object'],wv.inputs[0]); mr=A('ShaderNodeMapRange'); mr.inputs[3].default_value=.55*g; mr.inputs[4].default_value=1.5*g; L.new(wv.outputs[0],mr.inputs[0]); p=t.nodes['Principled BSDF']; L.new(im.outputs[0],p.inputs['Emission Color']); L.new(mr.outputs[0],p.inputs['Emission Strength']); return m
    kn=mat('kn',(.55,.55,.56,1),.25,1); n=0
    for r_ in range(6):
        for c_ in range(5):
            x=(c_-2)*1.18+(.12 if r_%2 else -.10)+RN.uniform(-.03,.03); z=.46+r_*.925; yy=1.15+RN.uniform(-.10,.12); g=bpy.data.objects.new('g',None); C.objects.link(g); g.location=(x,yy,z); g.rotation_euler=(0,0,math.radians(RN.uniform(-6,6)))
            o=obj('tvb',boxm(1.14,.9,.90,.05),[bd[(n*3+r_)%5]]); o.parent=g; o=obj('tvz',boxm(.90,.05,.70,.02),[bz]); o.parent=g; o.location=(-.08,-.45,.03); s_=obj('tvs',boxm(.80,.10,.60,.045,8),[scr([0,1,3,2,1,0,4][(n*2+r_)%7],[1.3,1.0,1.5,.9][n%4])]); s_.parent=g; s_.location=(-.08,-.455,.03)
            for q in range(3): o=lathe([(0,0),(.035,0),(.033,.03),(0,.032)],kn,(0,0,0),32); o.parent=g; o.location=(.455,-.45,.24-.13*q); o.rotation_euler=(math.radians(90),0,0)
            n+=1
    f=obj('fl',boxm(14,10,.02,0),[mat('fl',(.02,.03,.04,1),.18)],False); put(tape('you-can-see-everything',4.5,.715),.0,-.95,h/2+.30,rx=8,ry=15,rz=-20); area((-2.4,-4.4,3.4),(0,-.9,1.2),1.8,130,(1,.94,.88)); area((2.8,-2.6,.6),(0,-.9,1.1),1.4,34,(.45,.7,1)); cam((.5,-4.9,.75),(.0,0,1.34),44,2.8,(0,-1.1,1.2),8)
