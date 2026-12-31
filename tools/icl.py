import sys;sys.path.insert(0,'tools')
import one as O
o=O.cic; S={}
def c(x):
    k=x.replace('Best ','');k=k if k in O.CI.I else next((y for y in O.CI.I if y.startswith(k) or k.startswith(y)),'FALLBACK');S[x]=k;return o(x)
O.cic=c
import runpy;runpy.run_path('tools/movie.py')
for a,b in S.items():print(a,'->',b)
