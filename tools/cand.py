import os
C=[('noto-serif-display','full',"'wdth' 70"),('imbue','full',"'opsz' 60"),('playfair','full',"'wdth' 87.5"),('newsreader','full',"'opsz' 72"),('source-serif-4','full',"'opsz' 60"),('roboto-serif','full',"'wdth' 60,'opsz' 100"),('bodoni-moda','full',"'opsz' 40")]
h='<meta charset=utf-8><style>body{margin:0;background:#2b0f0a;color:#fbead0;padding:16px;width:1568px;display:grid;grid-template-columns:repeat(4,1fr);gap:14px}small{font:13px sans-serif;display:block;opacity:.7}p{margin:0}'
b=''
for n,k,v in C:
    p=f'fonts3/{n}/package/files/{n}-latin-{k}-normal.woff2'
    if not os.path.exists(p): p=p.replace(k,'wght')
    h+=f"@font-face{{font-family:'{n}';src:url(../{p});font-weight:100 900;font-stretch:50% 125%}}.{n}{{font-family:'{n}';font-variation-settings:{v}}}"
    b+=f'<div class="{n}"><small>{n}</small><p style="font-size:150px;line-height:140px;font-weight:200">1<b style="font-weight:800">7</b></p><p style="font-size:38px;line-height:42px;font-weight:250">What did you <b style="font-weight:800">think?</b></p><p style="background:#ffc06a;color:#2b0f0a;padding:10px;font-size:21px;font-weight:300">Christopher <b style="font-weight:800">Nolan</b><br>Samantha <b style="font-weight:800">Morton</b> <b style="font-weight:800">8.3 4.1 88</b></p></div>'
open('home/spec.html','w').write(h+'</style>'+b)
