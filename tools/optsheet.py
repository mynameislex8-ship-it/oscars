from PIL import Image,ImageDraw
m=Image.new('L',(780,1688),0);ImageDraw.Draw(m).rounded_rectangle((0,0,779,1687),76,fill=255)
for q,(k,n) in enumerate({'A':'details-option-1','B':'details-option-2','C':'details-option-3'}.items()):
  s=Image.new('RGB',(2580,1808),'#d9d4c8')
  for i in range(3): s.paste(Image.open(f'home/mv-{k}{i+1}.png').convert('RGB'),(60+840*i,60),m)
  s.save(f'home/{n}.png'); s.resize((1290,904)).save(f'home/chk{q+1}.png')
