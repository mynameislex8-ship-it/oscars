from PIL import Image
def sh(o,L):
  s=Image.new('RGB',(400*len(L)-10,844),'white')
  for i,x in enumerate(L): s.paste(Image.open(f'home/{x}.png').convert('RGB'),(400*i,0))
  s.save(o)
sh('home/chk1.png',['h0','w0','l-c0','l-c1','x-mood0','x-mood3','x-soon0'])
sh('home/chk2.png',['x-soon2','g0','g2','g4','g5','v8'])
sh('home/chk3.png',['s-dp','s-d0','s-d1','s-d2','s-d3','s-d4','s-o0'])
