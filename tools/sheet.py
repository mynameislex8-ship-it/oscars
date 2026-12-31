from PIL import Image
s=Image.new('RGB',(2000,1700),'white')
for r in (0,1):
    for i,k in enumerate((5,6,7,8,9)): s.paste(Image.open(f'home/m{r}{k}.png').convert('RGB'),(400*i,852*r))
s.save('home/chk.png')
