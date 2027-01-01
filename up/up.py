import ncnn,numpy as np,sys,time
from PIL import Image
net=ncnn.Net(); net.opt.use_vulkan_compute=False; net.opt.num_threads=2; net.load_param('m/realesrgan-x4plus.param'); net.load_model('m/realesrgan-x4plus.bin')
def up(a): # a h,w,3 0..255, in strips so that it stays small
    h,w,_=a.shape; T,P=120,12; out=np.zeros((h*4,w*4,3),np.float32); a=a.astype(np.float32)/255
    for y in range(0,h,T):
        y0,y1=max(0,y-P),min(h,y+T+P); t=np.ascontiguousarray(a[y0:y1].transpose(2,0,1)); e=net.create_extractor(); e.input('data',ncnn.Mat(t)); _,o=e.extract('output'); o=np.array(o).transpose(1,2,0); Y=min(h,y+T); out[y*4:Y*4]=o[(y-y0)*4:(y-y0)*4+(Y-y)*4]
    return (out.clip(0,1)*255).astype(np.uint8)
for src,dst in [x.split('=') for x in sys.argv[1:]]:
    t=time.time(); i=Image.open(src)
    if i.mode in('RGBA','LA'):
        i=i.convert('RGBA'); A=np.array(i.getchannel('A')); rgb=np.array(i.convert('RGB')).astype(float)
        from scipy import ndimage as N
        k=N.distance_transform_edt(A<200,return_distances=False,return_indices=True); rgb=rgb[k[0],k[1]]   # the colour runs on under the soft edge
        o=up(rgb); al=up(np.repeat(A[...,None],3,2))[...,0]; Image.fromarray(np.dstack([o,al]),'RGBA').save(dst)
    else: Image.fromarray(up(np.array(i.convert('RGB')))).save(dst)
    print(dst,Image.open(dst).size,round(time.time()-t))
