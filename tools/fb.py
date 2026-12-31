import re,sys
sys.path.insert(0,'tools');import caticons as C
for f in('6505fe2c','501ab8a7'):
    t=open(f'home/one-{f}.html').read()
    for ic,n in re.findall(r'<span class="g"><svg[^>]*>(.*?)</svg></span>(?:<b class="w">.*?</b><span>|<span>)(.*?)(?:<small|</span>)',t):print(f[:2],n,'->',next(k for k,v in C.I.items() if v==ic))
