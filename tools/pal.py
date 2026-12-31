"colours taken from the poster itself, in three ways: A full colour, B daylight, C two colours"
import colorsys,io
from PIL import Image
def lum(c):
    f=lambda v:v/12.92 if v<=.03928 else ((v+.055)/1.055)**2.4
    return sum(k*f(v) for k,v in zip((.2126,.7152,.0722),c))
def tone(h,s,Y):
    "the colour of this hue and strength that is exactly this bright to the eye"
    a,b=0,1
    for _ in range(24):
        m=(a+b)/2
        if lum(colorsys.hls_to_rgb(h%1,m,s))<Y: a=m
        else: b=m
    return colorsys.hls_to_rgb(h%1,a,s)
hx=lambda c:'#%02x%02x%02x'%tuple(round(v*255) for v in c)
def con(a,b): a,b=sorted((lum(a),lum(b)),reverse=True); return (a+.05)/(b+.05)
def hues(im):
    "the poster's own colours, strongest first: [(hue, strength, share)]"
    im=im.convert('RGB').resize((96,144)); B=[0]*36; S=[0]*36; T=0
    for r,g,b in im.getdata():
        h,l,s=colorsys.rgb_to_hls(r/255,g/255,b/255); c=(max(r,g,b)-min(r,g,b))/255; T+=1
        if c>.13 and .06<l<.94: k=int(h*36)%36; w=c**2.1*(.25 if .02<h<.11 and s<.78 else 1); B[k]+=w; S[k]+=w*min(1,s)
    G=[B[i]+.7*(B[i-1]+B[(i+1)%36]) for i in range(36)]; out=[]
    for _ in range(4):
        i=max(range(36),key=lambda k:G[k])
        if G[i]<=0: break
        n=[(i-1)%36,i,(i+1)%36]; w=sum(B[k] for k in n) or 1; d=sum(B[k]*o for k,o in zip(n,(-1,0,1)))/w
        out.append((((i+.5+d)/36)%1,sum(S[k] for k in n)/w,w/T))
        for k in range(36):
            if min((k-i)%36,(i-k)%36)<=4: G[k]=0
    return out
def deep(h):
    "yellow and orange turn to mud when dark, so their dark side leans to red, as in paint"
    d=h*360
    if 14<d<=70: d=14-(d-14)*.12
    elif 70<d<100: d=d+38
    return d/360
def light(h):
    "the light side of red and orange leans to gold; otherwise it turns to skin pink"
    d=h*360; return (30+max(0,d)*.35)/360 if d<46 else h
def ink(lg):
    "the colour of the film's own lettering, if it has one"
    if lg is None: return None
    q=[p[:3] for p in lg.convert('RGBA').resize((90,40)).getdata() if p[3]>200]; H={}
    for r,g,b in q:
        if max(r,g,b)-min(r,g,b)>70 and max(r,g,b)>120: k=int(colorsys.rgb_to_hsv(r/255,g/255,b/255)[0]*24); H.setdefault(k,[]).append((r,g,b))
    if not H: return None
    k=max(H,key=lambda k:len(H[k])); v=H[k]
    if len(v)<.3*len(q): return None
    return tuple(sum(x[i] for x in v)/len(v)/255 for i in range(3))
def make(im,mode,lg=None):
    H=hues(im); own=ink(lg)
    grey=not H or H[0][2]<.004; h1,s1,w1=H[0] if not grey else (.08,.1,0)
    two=next((x for x in H[1:] if x[2]>max(.0015,w1*.06)),None); h2=two[0] if two else None
    if grey: h1=.62
    if grey and own: oh,_,_=colorsys.rgb_to_hls(*own); grey=False; h1=oh; s1=.55; h2=None
    s=.10 if grey else min(.82,max(.62,s1*1.1)); warm=lambda h:.02<h<.2
    if mode in 'AC':
        bg=tone(deep(h1),s,.062 if not grey else .03); p2=tone(deep(h1),s,.115 if not grey else .06); li=tone(deep(h1),s*.8,.26); mu=tone(h1,.55,.66); cr=tone(h1,.8,.92)
        a=h2 if h2 is not None else (h1 if warm(h1) else .125); am=tone(light(a),.95,.6 if .1<light(a)<.2 else .5)
        if own:
            oh,_,os_=colorsys.rgb_to_hls(*own); am=tone(oh,max(.7,os_),max(.42,min(.66,lum(own))))
        if con(am,bg)<5: am=tone(light(a),.95,.62)
        o=dict(bg=bg,p2=p2,li=li,mu=mu,cr=cr,am=am)
        if mode=='C':
            d=h1*360; v=(14+(d-14)*.2)/360 if 14<d<=70 else h1; s=.10 if grey else min(.92,max(.72,s1*1.15)); y=.145 if not grey else .06
            o=dict(bg=tone(v,s,y),p2=tone(v,s,y*1.45),li=tone(h1,.7,.42),mu=tone(light(h1),.8,.84),cr=tone(h1,.9,.955)); q=light(a) if not own else colorsys.rgb_to_hls(*own)[0]; q=light(q); o['am']=tone(q,1,.76 if .1<q<.2 else .7)
    else:
        bg=tone(h1,.75 if not grey else .15,.80 if not grey else .84); p2=tone(h1,.7,.68); cr=tone(deep(h1),.8 if not grey else .2,.018); a=h2 if h2 is not None and not .12<h2<.2 else h1
        am=tone((14+(a*360-14)*.35)/360 if 14<a*360<=70 else a,.85 if not grey else .2,.115); mu=tone(deep(h1),.55 if not grey else .1,.075); li=tone(h1,.5,.5)
        o=dict(bg=bg,p2=p2,li=li,mu=mu,cr=cr,am=am)
    return {k:hx(v) for k,v in o.items()}
