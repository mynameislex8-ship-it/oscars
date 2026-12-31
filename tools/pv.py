from PIL import Image
s=Image.new('RGB',(2000,1700),'white')
for q in range(9): s.paste(Image.open(f'home/v{q}.png').convert('RGB'),(400*(q%5),852*(q//5)))
s.save('home/chk.png')
