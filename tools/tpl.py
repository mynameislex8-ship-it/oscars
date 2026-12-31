import re,json,glob,sys
h=open(glob.glob('new/%s*.html'%sys.argv[1])[0]).read(); t=json.loads(re.search(r'<script type="__bundler/template">\n?(.*?)</script>',h,re.S)[1])
print(re.sub(r'data:[^"\')]{80,}','DATA',t[t.index('<div style="width: 390px'):]))
