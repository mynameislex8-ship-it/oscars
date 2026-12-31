import sys
from PIL import Image
L=[Image.open(f'tr/{x}.png').convert('RGB') for x in sys.argv[2:]]; h=max(i.height for i in L); o=Image.new('RGB',(sum(i.width+10 for i in L),h),'#888'); x=0
for i in L: o.paste(i,(x,0)); x+=i.width+10
o.save('tr/'+sys.argv[1]+'.jpg',quality=88)
