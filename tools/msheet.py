from PIL import Image,ImageDraw
m=Image.new('L',(780,1688),0);ImageDraw.Draw(m).rounded_rectangle((0,0,779,1687),76,fill=255)
N={'1':'movie-idea-1-programme','2':'movie-idea-2-board','3':'movie-idea-3-scenes'}
s2=Image.new('RGB',(2640,910),'white')
for q,k in enumerate('123'):
  s=Image.new('RGB',(1740,1808),'#d9d4c8')
  for i,x in enumerate('ab'): s.paste(Image.open(f'home/mv-{k}{x}.png').convert('RGB'),(60+840*i,60),m)
  s.save(f'home/{N[k]}.png'); s2.paste(s.resize((870,904)),(880*q,0))
s2.save('home/chk.png')
