from PIL import Image
for a in('650','501'):
    o=Image.new('RGB',(2080,2252))
    for i,x in enumerate((0,1,2,'p0','p1',3,4,5)): o.paste(Image.open(f'home/aw-{a}-{x}.png').resize((516,1117)),(520*(i%4),1126*(i//4)))
    o.save(f'home/aw-{a}.png')
o=Image.new('RGB',(2340,1560))
for i,x in enumerate('ABC'):
    o.paste(Image.open(f'home/aw-650-b{x}.png').crop((0,0,780,1560)),(780*i,0))
o=o.crop((0,130,2340,1090)); o.save('home/oscar-ideas.png')
