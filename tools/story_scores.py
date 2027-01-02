"""The ten scores of one movie: the scene is built once, only the ticket changes, only the ticket is rendered → shr/{slug}-{score}.png, shr/{slug}.json
bl/bin/python tools/story_scores.py SCENE SLUG [scores]"""
import sys,os,json
SC,SL=sys.argv[1:3]; VS=[float(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else [k/2 for k in range(1,11)]; sys.argv=['x',SC,'tr/none.png','1080','20']
src=open('tools/story3d.py').read(); i=src.index('R=S.render; R.engine'); exec(src[:i]); tail=src[i:].replace('bpy.ops.render.render(write_still=True)','')
exec(tail); K=TKT; bpy.context.view_layer.update()
from bpy_extras.object_utils import world_to_camera_view as wv_
H_=K['W_']*150/K['TW']; P=[wv_(S,S.camera,K['o'].matrix_world@Vector((x*K['W_'],y*H_,0))) for x in(-.505,312/354-.5) for y in(-.5,.5)]
W2,H2=1080,1920; x0,x1=int(max(0,min(p.x for p in P))*W2),int(min(1,max(p.x for p in P))*W2)+1; y0,y1=int((1-max(p.y for p in P))*H2)-6,int((1-min(p.y for p in P))*H2)+6
# where the seal goes: the lower corner of the stub, as it really lies in the picture
c_=wv_(S,S.camera,K['o'].matrix_world@Vector((.435*K['W_'],-.37*H_,0))); json.dump([round(c_.x*1080),round((1-c_.y)*1920),round(138*K['W_']/ (wv_.__globals__ and K['W_']) if 0 else 138*abs((P[2].x-P[0].x))/(.505+312/354-.5)/.86)],open(f'shr/{SL}-seal.json','w')) if SC[0] in 'efijr' or SC.startswith('ob') else None
R.use_border=True; R.use_crop_to_border=True; R.border_min_x,R.border_max_x,R.border_min_y,R.border_max_y=x0/W2,x1/W2,1-y1/H2,1-y0/H2; R.use_persistent_data=True; json.dump([x0,y0,x1-x0,y1-y0],open(f'shr/{SL}.json','w')); ST_=json.load(open('s3/t/stars.json'))[K['sl']]
for v in VS:
    if os.path.exists(f'shr/{SL}-{v:g}.png'): continue
    for o in list(K['e'].children_recursive): bpy.data.objects.remove(o,do_unlink=True)
    K['im'].image=bpy.data.images.load(os.path.abspath(f"s3/t/tk-{K['sl']}-own{v:g}.png"))
    for i,(x_,y_,r_) in enumerate(ST_):
        if i<v: X_,Y_=x_-K['TW']/2,75-y_; star(K['e'],X_*K['k_'],Y_*K['k_'],r_*1.10*K['k_'],(-5,4,-3,6,-4)[i],i+1>v,i*7+2,K['curl']*K['W_']*(.5*math.cos(X_/K['TW']*3.1+.5)+.25*math.sin((X_/K['TW']+.5)*6.3)*(Y_/150))+.003)
    R.filepath=os.path.abspath(f'shr/{SL}-{v:g}.png'); bpy.ops.render.render(write_still=True)
