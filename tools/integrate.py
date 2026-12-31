from PIL import Image
for a, b in (('dcab9638_3e881d1b.jpeg', 'c-ody.jpg'), ('501ab8a7_b277bd04.opt.jpg', 'c-deb.jpg')):
    im = Image.open('assets/' + a).convert('RGB')
    im.resize((520, int(520 * im.size[1] / im.size[0])), Image.LANCZOS).save('assets/' + b, quality=84)

def ed(f, L):
    s = open(f).read()
    for a, b in L:
        assert s.count(a) >= 1, (f, a)
        s = s.replace(a, b)
    open(f, 'w').write(s)

ed('tools/home.py', [('assets/dcab9638_3e881d1b.jpeg', 'assets/c-ody.jpg'), ('assets/501ab8a7_b277bd04.opt.jpg', 'assets/c-deb.jpg'),
   ('.st small{', '.st .bd1{padding:1px 8px 2px;font-size:12px;white-space:nowrap}.st small{')])
ed('tools/moods.py', [('Three gay men’s lives', 'Three men’s lives'), ('his ear can also', 'his skills can also')])
ed('tools/build.py', [
 ("o=T(get(H,'template'),'outer')\n", """o=T(get(H,'template'),'outer')
# new screens, placed right after the home page
import uuid
sec=''
for title,fn in (('Moods','mood'),('My predictions','picks'),('Coming soon','soon')):
    k=str(uuid.uuid5(uuid.NAMESPACE_URL,'oscars/'+fn)); M[k]={'mime':'text/html','compressed':True,'data':base64.b64encode(gzip.compress(open('home/'+fn+'.html','rb').read(),9)).decode()}
    sec+=f'<section class="board"><h2>{title}</h2><iframe src="about:blank#{k}" title="{title}" width="390" height="844" loading="eager" style="width:390px;height:844px;border-radius:44px"></iframe></section>\\n'
o.r('<section class="board"><h2>Shortlists</h2>',sec+'<section class="board"><h2>Shortlists</h2>')
"""),
 ("files={'Main':0,'Results':1,'Film':2,'Poster':3,'Watch':4,'Debut':5,'DebutPoster':6}",
  "files={'Main':0,'Mood':1,'Picks':2,'Soon':3,'Results':4,'Film':5,'Poster':6,'Watch':7,'Debut':8,'DebutPoster':9}"),
 ("</script>\n</body>'''%json.dumps(files))", "'''%json.dumps(files)+open('tools/store.js').read()+'''</script>\n</body>''')"),
 ("    t.r('HOME +</a>','HOME +</a>')", """    i=t.t.index('<nav style="position: absolute; left: 24px'); j=t.t.index('</nav>',i)+6; links=''
    for h,w in (('Main','Home'),('Mood','Moods'),('Picks','My picks'),('Soon','Soon')):
        on=h=='Main'; links+=f'<a href="{h}.dc.html" style="flex: 1; height: 42px; border-radius: 22px; border: 1px solid {"#ffc06a" if on else "#8f4c2e"}; background: {"#ffc06a" if on else "#2b0f0a"}; color: {"#2b0f0a" if on else "#fbead0"}; display: flex; align-items: center; justify-content: center; white-space: nowrap; text-decoration: none">{w}</a>'
    t.t=t.t[:i]+'<nav aria-label="Main" style="position: absolute; left: 24px; right: 24px; bottom: 32px; display: flex; gap: 8px; font-size: 14px; font-weight: 500">'+links+'</nav>'+t.t[j:]"""),
 ("board of nine phone screens", "board of twelve phone screens"),
])
