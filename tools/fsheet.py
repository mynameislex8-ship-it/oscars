import sys;from PIL import Image
o,n,w=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);per=int(sys.argv[4]);S=sys.argv[5:];ims=[Image.open(f'films/{__import__('os').environ.get('PRE','s')}-{s}-{k}.png') for s in S for k in range(n)];h=round(w*ims[0].height/390)
O=Image.new('RGB',(per*(w+4),-(-len(ims)//per)*(h+4)))
for i,m in enumerate(ims):O.paste(m.convert('RGB').resize((w,h),Image.LANCZOS),(i%per*(w+4),i//per*(h+4)))
O.save(o)
