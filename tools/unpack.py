import re,json,base64,gzip,sys,os,collections
src,out=sys.argv[1:3]
h=open(src,encoding='utf8').read()
for m in re.finditer(r'<script type="__bundler/(\w+)">(.*?)</script>',h,re.S):
    n,b=m.groups(); d=json.loads(b); print(n,len(b),type(d).__name__)
    if n=='manifest':
        for k,v in d.items():
            r=base64.b64decode(v['data']); r=gzip.decompress(r) if v['compressed'] else r
            ext=v['mime'].split('/')[-1].split(';')[0]
            open(f'{out}/{k}.{ext}','wb').write(r); print(k,v['mime'],len(r))
    elif n=='template': open(f'{out}/template.html','w').write(d); print('template',len(d))
    else: print(json.dumps(d)[:3000])
