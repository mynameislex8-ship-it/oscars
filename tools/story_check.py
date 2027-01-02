"""Is the cover washed out? python3 tools/story_check.py picture.png ... : looks at the front of the tape only.
blown = share of the cover that is almost white · black = how dark its darkest parts still are (a veil lifts them) · colour = how much colour is left"""
import sys,numpy as np
from PIL import Image
for f in sys.argv[1:]:
    a=np.asarray(Image.open(f).convert('RGB').resize((1080,1920)),float)[330:1060,390:830]; L=a@[.2126,.7152,.0722]; mx,mn=a.max(-1),a.min(-1); b=(L>238).mean()*100; k=np.percentile(L,3); c=((mx-mn)/np.maximum(mx,1)).mean()
    bad=[w for w,t in(('blown out',b>6),('veil over the cover',k>34),('pale',c<.12)) if t]; print(f"{f.split('/')[-1]:34} blown {b:4.1f}%  black {k:4.0f}  colour {c:.2f}  {'LOOK AGAIN: '+', '.join(bad) if bad else 'ok'}")
