"""Step 7 of STORY-PICTURE-MANUAL.md: new tickets beside the approved eight. python3 tools/beside.py slug ... → tr/beside.jpg"""
import sys
from PIL import Image
E8='dune-part-three backrooms the-invite odyssey you-can-see-everything club-kid coward la-bola-negra'.split(); N=[a for a in sys.argv[1:] if not a.endswith('.jpg')]; OUT=next((a for a in sys.argv if a.endswith('.jpg')),'tr/beside.jpg')
o=Image.new('RGB',(4*400,(2+-(-len(N)//4))*180+24),'#8a8f86')
for i,s in enumerate(E8): a=Image.open(f's3/t/tk-{s}-own.png').resize((392,166),3); o.paste(a,(i%4*400+4,i//4*180+4),a)
o.paste((23,17,16),(0,2*180,1600,2*180+14))
for i,s in enumerate(N): a=Image.open(f's3/t/tk-{s}-own.png').resize((392,166),3); o.paste(a,(i%4*400+4,2*180+20+i//4*180),a)
o.save(OUT,quality=92)
