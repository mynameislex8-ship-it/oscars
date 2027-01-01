"""The tape in the world of its movie, and the ticket with the punched stars as a real thing in the same scene."""
def ticket3d(sl,depth,sx,sy,frac,roll=-4,lean=14,curl=.05,turn=0,sink=None,glow=.24,v=5,pic=''):
    "stands where it is seen at (sx,sy) of the picture, as wide as frac of it"
    bpy.context.view_layer.update(); c=S.camera; k=c.data
    if sink is not None: # as far away as the ground allows: the lower edge touches it (sink: how much of the picture's height it goes in)
        u=k.sensor_height/2/k.lens; bt=sy+frac*9/16*150/316/2+.012-sink; D=[]; dg=bpy.context.evaluated_depsgraph_get(); M_=c.matrix_world
        for q in(-.5,-.33,-.17,0,.17,.33,.5):
            vv=Vector(((sx+q*frac-.5)*2*u*9/16+k.shift_x*2*u,(.5-(bt-q*math.tan(math.radians(roll))*frac*9/16))*2*u+k.shift_y*2*u,-1)); w_=(M_.to_3x3()@vv); hit,lo,*_=S.ray_cast(dg,M_.translation,w_.normalized())
            if hit: D.append(-(M_.inverted()@lo).z)
        depth=min(D)-.03 if D else depth; print('depth',[round(x,2) for x in D])
    hh=depth*k.sensor_height/2/k.lens; hw=hh*9/16; W_=2*hw*frac; H_=W_*150/316; bm=bmesh.new(); nx,ny=64,20; uv=bm.loops.layers.uv.new('u'); G=[[bm.verts.new(((i/nx-.5)*W_,(j/ny-.5)*H_,curl*W_*(.5*math.cos((i/nx-.5)*3.1+.5)+.25*math.sin(i/nx*6.3)*(j/ny-.5)))) for i in range(nx+1)] for j in range(ny+1)]
    for j in range(ny):
        for i in range(nx):
            f=bm.faces.new((G[j][i],G[j][i+1],G[j+1][i+1],G[j+1][i]))
            for l,(a,b) in zip(f.loops,((i,j),(i+1,j),(i+1,j+1),(i,j+1))): l[uv].uv=(a/nx,b/ny)
    m=mat('tkt',rough=.75,Specular_IOR_Level=.2); t=m.node_tree; im=t.nodes.new('ShaderNodeTexImage'); im.image=bpy.data.images.load(OS_.path.abspath(f's3/t/tk-{sl}{pic}.png')); im.interpolation='Cubic'; im.extension='CLIP'; p=t.nodes['Principled BSDF']; t.links.new(im.outputs[0],p.inputs['Base Color']); t.links.new(im.outputs[1],p.inputs['Alpha'])
    o=obj('tkt',bm,[m]); s_=o.modifiers.new('s','SOLIDIFY'); s_.thickness=.006; s_.use_rim=False
    cx=(sx-.5)*2*hw+k.shift_x*2*hh; cy=(.5-sy)*2*hh+k.shift_y*2*hh
    o.matrix_world=c.matrix_world@Matrix.Translation((cx,cy,-depth))@Matrix.Rotation(math.radians(roll),4,'Z')@Matrix.Rotation(math.radians(-lean),4,'X')@Matrix.Rotation(math.radians(turn),4,'Y')
    p.inputs['Emission Strength'].default_value=glow; t.links.new(im.outputs[0],p.inputs['Emission Color']); bump(m,70,.0016,6)
    e=bpy.data.objects.new('te',None); C.objects.link(e); e.matrix_world=o.matrix_world@Matrix.Rotation(math.radians(-90),4,'X'); k_=W_/316; g_=(242-38-29.6)/4; fm=one('foil',foil); q=fm.node_tree.nodes['Principled BSDF']; q.inputs['Emission Color'].default_value=hexc('#f2a71e'); q.inputs['Emission Strength'].default_value=.16
    for i in range(math.ceil(v)): # solid gold stars, pressed in relief, stuck on the dark band
        X_=19+14.8+i*g_-158; Y_=75-112; star(e,X_*k_,Y_*k_,18*k_,(-5,4,-3,6,-4)[i],i+1>v,i*7+2,curl*W_*(.5*math.cos(X_/316*3.1+.5)+.25*math.sin((X_/316+.5)*6.3)*(Y_/150))+.003)
    return o
def world_of(fn,lens,shift,after):
    global tape
    _t=tape; tape=lambda sl,v=0,y=.6,k=.185,hollow=False: _t(sl,0); fn(); tape=_t; k=S.camera.data; k.lens=lens; k.shift_y=shift; k.dof.aperture_fstop=max(7,k.dof.aperture_fstop); after()
def m1(pic=''): world_of(s1,44,-.105,lambda: ticket3d('odyssey',3.95,.50,.775,.86,-5,12,.03,4,sink=.012,glow=.30,v=4,pic=pic))
def m2(): world_of(s2,45,-.115,lambda: ticket3d('dune-part-three',3.95,.50,.775,.86,4,8,.03,-4,sink=.012,v=3))
def m3(): world_of(s3,26,-.085,lambda: ticket3d('backrooms',2.45,.50,.800,.86,-5,16,.03,6,sink=.0,glow=.34,v=3.5))
def m4(): world_of(s4,45,-.115,lambda: ticket3d('the-invite',3.35,.50,.795,.86,-4,20,.03,3,sink=.0,v=4.5))
def m5(): world_of(s5,39,-.115,lambda: ticket3d('you-can-see-everything',3.35,.50,.795,.86,5,6,.03,-5,sink=.0,glow=.36,v=4.5))
def m6(): m1('-type')
