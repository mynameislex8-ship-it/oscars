import subprocess,re,html,time
UA='OscarsAppMockupBot/1.0 (personal, low-volume, automated client)'
for t in ('99th_Academy_Awards','80th_British_Academy_Film_Awards','79th_Directors_Guild_of_America_Awards','42nd_Independent_Spirit_Awards','79th_Writers_Guild_of_America_Awards'):
    for k in range(2):
        o=subprocess.run(['curl','-sL','--max-time','12','-A',UA,'-w','\n%{http_code}','https://en.wikipedia.org/wiki/'+t],capture_output=True,text=True).stdout
        if o.endswith('200'): break
        time.sleep(3)
    x=html.unescape(re.sub(r'<[^>]+>',' ',re.sub(r'(?s)<(script|style).*?</\1>','',o))); x=re.sub(r'\s+',' ',x)
    print('##',t,o[-3:]); print(' … '.join(dict.fromkeys(x[max(0,m.start()-110):m.end()+40] for m in list(re.finditer(r'(January|February|March) \d+, 2027|\d+ (January|February|March) 2027',x))[:14]))[:1900])
