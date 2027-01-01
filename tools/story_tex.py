import sys,json,os; sys.path.insert(0,'tools')
import tape as TP,home as H,films as F
SP=json.load(open('vhs/sp.json')); L=['The Invite','You Can See Everything','The Odyssey','Backrooms','Rose','Dune: Part Three','Fatherland','Fjord','Possible Love','All of a Sudden','NAZA','Tangles','Artificial','Club Kid','Coward','La Bola Negra']; X=TP.facts(set(L)); R='file://'+os.getcwd()+'/'; O={}
import home
for f in L:
    i=F.ID.get(f); p=f'films/p/{i}' if i else None
    if not p or not os.path.exists(p):
        import newhome as N; p=N.P[f]
    x=X[f]; s=SP[f]['sl']; O[f]=dict(sl=s,w=SP[f]['w'],bg=x['bg'],p=p)
    open(f's3/t/{s}.html','w').write(f'''<!DOCTYPE html><meta charset=utf-8><style>{H.FONTS}body{{margin:0;width:116px;height:184px;background:{x["bg"]};color:{x["bi"]};position:relative;overflow:hidden}}img{{width:116px;height:169px;object-fit:cover;object-position:50% 0;display:block}}em{{position:absolute;left:0;right:0;bottom:0;height:15px;padding:0 9px;display:flex;justify-content:space-between;align-items:center;font:italic 900 9px/1 Jost}}b{{font:italic 900 7.6px/1 Jost;letter-spacing:.01em;border:.75px solid;border-radius:1.2px;padding:.7px 2.4px .9px 2px}}s{{text-decoration:none;font:600 4.6px/1 Jost;letter-spacing:.09em}}u{{font:600 7px/1 Jost;text-decoration:none}}</style><img src="{R}{p}"><em><b>VHS</b><s>HI-FI STEREO</s><u>{x["mn"]} min</u></em>''')
json.dump(O,open('s3/t/list.json','w'))
