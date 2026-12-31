import sys,re,html
h=open(sys.argv[1],encoding='utf8',errors='replace').read()
h=re.sub(r'(?s)<(script|style|noscript|nav|header|footer|svg).*?</\1>','',h)
h=re.sub(r'<(br|/p|/li|/h\d|/div|/tr)[^>]*>','\n',h); t=html.unescape(re.sub(r'<[^>]+>','',h))
t='\n'.join(x.strip() for x in t.split('\n') if x.strip()); print(t)
