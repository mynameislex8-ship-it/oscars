timeout 100 node tools/tp.js; python3 -c "
from PIL import Image
n='home open sheet cats shortlists watch movies moods moodres picks picksheet soon fav2 both bola bola2 bola3 toy toy2 ody ody2 debut debut2 wh hop'.split()
O=Image.new('RGB',(9*222,3*486))
for i,k in enumerate(n): O.paste(Image.open(f'films/tp-{k}.png').convert('RGB').resize((219,475)),(i%9*222,i//9*486))
O.save('films/x.png')"
