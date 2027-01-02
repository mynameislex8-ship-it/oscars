"""The tape in the world of its movie, and the ticket with the punched stars as a real thing in the same scene."""
def ticket3d(sl,depth,sx,sy,frac,roll=-4,lean=14,curl=.05,turn=0,sink=None,glow=.24,v=5,pic='',key=None):
    V_=OS_.environ.get('V')
    if STORY: frac,sy=globals().get('TFRAC',.86),.690
    if V_: v=float(V_); tag=f'{v:g}'
    else: tag=''
    "stands where it is seen at (sx,sy) of the picture, as wide as frac of it"
    bpy.context.view_layer.update(); c=S.camera; k=c.data
    if sink is not None: # as far away as the ground allows: the lower edge touches it (sink: how much of the picture's height it goes in)
        u=k.sensor_height/2/k.lens; bt=sy+frac*9/16*150/(354 if pic=='-own' else 316)/2+.012-sink; D=[]; dg=bpy.context.evaluated_depsgraph_get(); M_=c.matrix_world
        for q in(-.5,-.33,-.17,0,.17,.33,.5):
            vv=Vector(((sx+q*frac-.5)*2*u*9/16+k.shift_x*2*u,(.5-(bt-q*math.tan(math.radians(roll))*frac*9/16))*2*u+k.shift_y*2*u,-1)); w_=(M_.to_3x3()@vv); hit,lo,*_=S.ray_cast(dg,M_.translation,w_.normalized())
            if hit: D.append(-(M_.inverted()@lo).z)
        depth=min(D)-.03 if D else depth; print('depth',[round(x,2) for x in D])
    hh=depth*k.sensor_height/2/k.lens; hw=hh*9/16; W_=2*hw*frac; TW=354 if pic=='-own' else 316; H_=W_*150/TW; bm=bmesh.new(); nx,ny=64,20; uv=bm.loops.layers.uv.new('u'); G=[[bm.verts.new(((i/nx-.5)*W_,(j/ny-.5)*H_,curl*W_*(.5*math.cos((i/nx-.5)*3.1+.5)+.25*math.sin(i/nx*6.3)*(j/ny-.5)))) for i in range(nx+1)] for j in range(ny+1)]
    for j in range(ny):
        for i in range(nx):
            f=bm.faces.new((G[j][i],G[j][i+1],G[j+1][i+1],G[j+1][i]))
            for l,(a,b) in zip(f.loops,((i,j),(i+1,j),(i+1,j+1),(i,j+1))): l[uv].uv=(a/nx,b/ny)
    m=mat('tkt',rough=.75,Specular_IOR_Level=.2); t=m.node_tree; im=t.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(OS_.path.abspath(f's3/t/tk-{sl}{pic}{tag}.png')); im.interpolation='Cubic'; im.extension='CLIP'; p=t.nodes['Principled BSDF']; t.links.new(im.outputs[0],p.inputs['Base Color']); t.links.new(im.outputs[1],p.inputs['Alpha'])
    o=obj('tkt',bm,[m]); s_=o.modifiers.new('s','SOLIDIFY'); s_.thickness=.006; s_.use_rim=False
    cx=(sx-.5)*2*hw+k.shift_x*2*hh; cy=(.5-sy)*2*hh+k.shift_y*2*hh
    o.matrix_world=c.matrix_world@Matrix.Translation((cx,cy,-depth))@Matrix.Rotation(math.radians(roll),4,'Z')@Matrix.Rotation(math.radians(-lean),4,'X')@Matrix.Rotation(math.radians(turn),4,'Y')
    if key: # a lamp of its own, above the left shoulder of the camera, as strong as the distance asks
        M3=c.matrix_world.to_3x3(); g_=o.matrix_world.translation; w0=g_+M3@Vector((-.55*depth,.95*depth,.95*depth)); spot(tuple(w0),tuple(g_),key[0]*depth*depth,key[1],58,.9,.12*depth)
    p.inputs['Emission Strength'].default_value=glow; t.links.new(im.outputs[0],p.inputs['Emission Color']); bump(m,70,.0016,6)
    e=bpy.data.objects.new('te',None); C.objects.link(e); e.matrix_world=o.matrix_world@Matrix.Rotation(math.radians(-90),4,'X'); k_=W_/TW; g_=(242-38-29.6)/4; fm=one('foil',foil); q=fm.node_tree.nodes['Principled BSDF']; q.inputs['Emission Color'].default_value=hexc('#f2a71e'); q.inputs['Emission Strength'].default_value=.16
    if OS_.environ.get('BOX'):
        R_=S.render; R_.use_border=True; R_.use_crop_to_border=False; a_=frac*9/16*150/(354 if pic=='-own' else 316)/2+.055; R_.border_min_x,R_.border_max_x,R_.border_min_y,R_.border_max_y=0,1,max(0,1-sy-a_),1-sy+a_
    globals()['TKT']=dict(o=o,im=im,e=e,k_=k_,TW=TW,sl=sl,curl=curl,W_=W_,v=v)
    if pic=='-own':
        for i,(x_,y_,r_) in enumerate(json.load(open('s3/t/stars.json'))[sl]):
            if i<v: X_,Y_=x_-TW/2,75-y_; star(e,X_*k_,Y_*k_,r_*1.10*k_,(-5,4,-3,6,-4)[i],i+1>v,i*7+2,curl*W_*(.5*math.cos(X_/TW*3.1+.5)+.25*math.sin((X_/TW+.5)*6.3)*(Y_/150))+.003)
        return o
    for i in range(math.ceil(v)): # solid gold stars, pressed in relief, stuck on the dark band
        X_=19+14.8+i*g_-158; Y_=75-112; star(e,X_*k_,Y_*k_,18*k_,(-5,4,-3,6,-4)[i],i+1>v,i*7+2,curl*W_*(.5*math.cos(X_/316*3.1+.5)+.25*math.sin((X_/316+.5)*6.3)*(Y_/150))+.003)
    return o
def peek(e,up=.20):
    "the black tape looks out of the top of its sleeve, with the ribs, the arrow and the letters pressed into the plastic"
    g=cassette(e,0); L_=1.80; g.location=(0,0,h/2-L_/2+up); f=-.235/2; top=L_/2; grey=mat('gry',(.055,.055,.06,1),.35); lab=mat('pl',(.34,.34,.35,1),.5)
    def add(bm,m,loc,rot=None): o=obj('k',bm,[m]); o.parent=g; o.location=loc; o.rotation_euler=rot or (0,0,0); return o
    add(boxm(1.02,.010,.020,.004,2),grey,(0,f-.002,top-.030)); add(boxm(1.02,.010,.010,.003,2),grey,(0,f-.002,top-.062))
    t_=text('VHS',.10,.004,lab,.0008); t_.parent=g; t_.location=(-.36,f-.003,top-.160); t_.rotation_euler=(math.radians(90),0,0); t_.data.shear=.25
    bm=bmesh.new(); V=[bm.verts.new(q) for q in((-.045,0,-.035),(.045,0,-.035),(0,0,.04))]; bm.faces.new(V); q=bmesh.ops.extrude_face_region(bm,geom=bm.faces[:]); bmesh.ops.translate(bm,vec=(0,-.005,0),verts=[z for z in q['geom'] if isinstance(z,bmesh.types.BMVert)]); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); add(bm,lab,(.05,f,top-.122))
    for x in(-.50,.50): # the screws in the corners
        bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=32,radius1=.026,radius2=.022,depth=.008); bmesh.ops.rotate(bm,matrix=Matrix.Rotation(math.radians(90),3,'X'),verts=bm.verts); add(bm,grey,(x*.93,f-.002,top-.11))
    return e
SIDE=0
def aside(e,out=.53):
    "the black tape slides out sideways, on the side away from the drawn spine, with a window and a reel to be seen"
    g=cassette(e,0); d_=SIDE; ky=min(1,(e['d']/2-.012)/(.235/2+.024)); g.scale=(1,ky,1); g.location=(d_*out,0,0); g.rotation_euler=(0,math.pi if d_>0 else 0,0); f=-.235/2*ky; lab=mat('pl',(.34,.34,.35,1),.5); grey=mat('gry',(.055,.055,.06,1),.35)
    def add(bm,m,loc): o=obj('k',bm,[m]); o.parent=e; o.location=loc; return o
    x=d_*(out+1.09/2); add(boxm(.012,.010,1.66,.003,2),grey,(x-d_*.035,f-.002,0)); pass
    for z in(-.82,.82):
        bm=bmesh.new(); bmesh.ops.create_cone(bm,cap_ends=True,segments=32,radius1=.026,radius2=.022,depth=.008); bmesh.ops.rotate(bm,matrix=Matrix.Rotation(math.radians(90),3,'X'),verts=bm.verts); add(bm,grey,(x-d_*.09,f-.002,z))
    return e
STORY=0
FBOT=.635
def edge_(e): # how high the cover itself is in the picture, as part of the height
    from bpy_extras.object_utils import world_to_camera_view as wv
    bpy.context.view_layer.update(); c=S.camera; sl_=[o for o in e.children_recursive if o.name.startswith('sleeve')][0]; q=[wv(S,c,sl_.matrix_world@Vector((x_,-e['d']/2,z_))) for x_ in(-w/2,w/2) for z_ in(-h/2,h/2)]; return (math.hypot((q[1].x-q[0].x)*9/16,q[1].y-q[0].y)+math.hypot((q[3].x-q[2].x)*9/16,q[3].y-q[2].y))/2
def frame_story(e,top=None,bottom=None,wide=.90):
    "Instagram covers the upper 14 and the lower 20 hundredths: the tape fills the free part, its middle on the middle of the picture"
    from bpy_extras.object_utils import world_to_camera_view as wv
    top=top or globals().get('TOPS',{}).get(N,.150); bottom=bottom or FBOT; c=S.camera; k=c.data; R_=S.render; R_.resolution_x,R_.resolution_y=1080,1920; k.shift_x=k.shift_y=0
    def box():
        bpy.context.view_layer.update(); P=[wv(S,c,o.matrix_world@Vector(q)) for o in e.children_recursive if o.type=='MESH' and not(o.parent and o.parent.name.startswith(('crown','cam_','scr'))) for q in o.bound_box]; return min(p.x for p in P),max(p.x for p in P),1-max(p.y for p in P),1-min(p.y for p in P)
    a,b,t,u=box(); k.lens*=min((bottom-top)/(u-t),wide/(b-a)); a,b,t,u=box()
    if N not in('o1','o2','o3','o4','o5','w2','p2','p3','e9'): # the cover is as high as in the first eight (.42 to .46); a little less where something important stands above it
        k.lens*=(.40 if N in globals().get('ROOM',()) else .43)/edge_(e); a,b,t,u=box(); top=bottom-(u-t)
        if b-a>wide: k.lens*=wide/(b-a); a,b,t,u=box(); top=bottom-(u-t)
    k.shift_x=((a+b)/2-.5)*9/16; k.shift_y=-((t+u)/2-(top+bottom)/2); print('tape',[round(x,3) for x in box()]); print('edge',round(edge_(e),3))
def world_of(fn,lens,shift,after,turn_=1.55):
    global tape
    _t=tape; tape=lambda sl,v=0,y=.6,k=.185,hollow=False: _E.append((aside if SIDE else peek)(_t(sl,0))) or _E[-1]; _E=[]; fn(); _E[0].rotation_euler.z*=turn_; _E[0].location.x-=SIDE*.27; tape=_t; k=S.camera.data; k.lens=lens*(.925 if SIDE else 1); k.shift_y=shift; k.dof.aperture_fstop=max(7,k.dof.aperture_fstop); frame_story(_E[0]) if STORY else None; globals()['TAPE']=_E[0]; lift_() if 'lift_' in globals() else None; after()
def m1(pic=''): world_of(s1,44,-.105,lambda: ticket3d('odyssey',3.95,.50,.775,.86,-5,12,.03,4,sink=.012,glow=.30,v=4,pic=pic))
def m2(pic=''): world_of(s2,45,-.115,lambda: ticket3d('dune-part-three',3.95,.50,.775,.86,4,8,.03,-4,sink=.012,v=3,pic=pic))
def m3(pic=''): world_of(s3,26,-.085,lambda: ticket3d('backrooms',2.45,.50,.800,.86,-5,16,.03,6,sink=.0,glow=.34,v=3.5,pic=pic))
def m4(pic=''): world_of(s4,43.5,-.110,lambda: ticket3d('the-invite',3.35,.50,.795,.86,-4,20,.03,3,sink=.0,v=4.5,pic=pic))
def m5(pic=''): world_of(s5,39,-.115,lambda: ticket3d('you-can-see-everything',3.35,.50,.795,.86,5,6,.03,-5,sink=.0,glow=.36,v=4.5,pic=pic))
def m6(): m1('-type')
def _n(f,d,p_='-type'):
    def g():
        global SIDE,STORY,RUST
        STORY=RUST=p_=='-own'; SIDE=d; f(p_)
    return g
n1,n2,n3,n4,n5=[_n(f,d) for f,d in((m1,1),(m2,-1),(m3,-1),(m4,-1),(m5,-1))]
o1,o2,o3,o4,o5=[_n(f,d,'-own') for f,d in((m1,1),(m2,-1),(m3,-1),(m4,-1),(m5,-1))]
