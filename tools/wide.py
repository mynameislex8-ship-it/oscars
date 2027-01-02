"""iPad and PC: puts the wide pages into a finished build. python3 tools/wide.py FOLDER   (app, site or a try-out folder)
Source of truth: wide/src. Only acts when tools/wide.on exists or when called with a folder of its own. A phone loads none of it: a page asks for these files only from 700 px."""
import os,re,sys,json,glob,shutil,hashlib
def apply(D,hd=True):
    W='wide/src/'; s=open(D+'/index.html',encoding='utf-8').read()
    def put(f,t):
        if os.path.exists(f): os.remove(f)
        open(f,'w',encoding='utf-8').write(t)
    def q(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:90]); s=s.replace(a,b)
    q("if(wide){s=Math.min(1.35,(h-32)/844);H=844}","window.PW=390;var full=w>=700&&h>=560;document.documentElement.classList.toggle('full',full);if(full){s=w<1180?1:Math.min(1.3,Math.max(1,Math.min(w/1440,h/900)));H=h/s;PW=w/s}else if(wide){s=Math.min(1.35,(h-32)/844);H=844}")
    q("f[k].style.height=H+'px';f[k].style.transform='translate('+(w-390*s)/2+'px,'","f[k].style.width=PW+'px';f[k].style.height=H+'px';f[k].style.transform='translate('+(w-PW*s)/2+'px,'")
    q("var g=r.width/390;TAP","var g=r.width/(window.PW||390);TAP"); q(".wide .board iframe{border-radius:32px}",".wide:not(.full) .board iframe{border-radius:32px}")
    # the keys of a keyboard always go to the page that is on screen
    q("f[n].tabIndex=n===k?0:-1});","f[n].tabIndex=n===k?0:-1});if(window.PW>390)setTimeout(function(){try{if(now===k)f[k].contentWindow.focus()}catch(e){}},60);")
    # the tapped poster grows into the picture at the left
    q("g=innerWidth/390,q=r[2]/innerWidth,H=parseFloat(x.style.height);","W=window.PW||390,g=innerWidth/W,v=0;if(W>390)try{v=parseFloat(x.contentDocument.getElementById('scr').style.getPropertyValue('--pw'))}catch(e){}v=v||W;var q=r[2]/(v*g),H=parseFloat(x.style.height);")
    q("clipPath:'inset(0px 0px '+Math.max(0,H-r[3]/q/g)","clipPath:'inset(0px '+(W-v).toFixed(1)+'px '+Math.max(0,H-r[3]/q/g)")
    q("RS[old].from===k&&w<=600","RS[old].from===k"); q("!back&&BOX&&w<=600","!back&&BOX"); q('img:j.mini||j.art','img:innerWidth>=700?j.art:j.mini||j.art'); put(D+'/index.html',s)
    shutil.rmtree(D+'/wide',ignore_errors=True); shutil.copytree(W[:-1],D+'/wide',ignore=shutil.ignore_patterns('*.rep.json',*([] if hd else ['hd','hd-home'])))
    h=lambda f:hashlib.sha256(open(W+f,'rb').read()).hexdigest()[:8]; n9=0
    for f in sorted(glob.glob(D+'/screens/*.html')):
        n=os.path.basename(f)[:-5]; k={'odyssey':'film','debut':'film'}.get(n,n); t=open(f,encoding='utf-8').read()
        o="o.animate([{transform:'translateX('+(n[d.from].offsetLeft-o.offsetLeft)+'px)'},"; t=t.replace(o,"o.animate([{transform:'translate('+(n[d.from].offsetLeft-o.offsetLeft)+'px,'+(innerWidth>1023?n[d.from].offsetTop-o.offsetTop:0)+'px)'},")
        if os.path.exists(W+k+'.rep.json'):
            for a,b in json.load(open(W+k+'.rep.json',encoding='utf-8')): assert t.count(a)==1,(k,t.count(a),a[:90]); t=t.replace(a,b)
        end=''
        if n=='film': # the movie may arrive before the wide layout has loaded: the page asks for it, and takes it, only when everything is there
            for a,b in(("function ask(){if(!on)","window.WASK=ask;function ask(){if(!on&&!window.WIDEWAIT)"),("if(!d||e.source!==parent||on)return;","if(!d||e.source!==parent||on||window.WIDEWAIT)return;")): assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
            i=re.search(r'<head[^>]*>',t,re.I).end(); t=t[:i]+"<script>window.WIDEWAIT=innerWidth>=700</script>"+t[i:]; end='<script>window.WIDEWAIT=0;WASK()<\\/script>'
        C=[x+'.css' for x in('common',k) if os.path.exists(W+x+'.css')]; J=[x+'.js' for x in('common',k) if os.path.exists(W+x+'.js')]
        L=json.dumps([['../wide/'+x+'?'+h(x) for x in C],['../wide/'+x+'?'+h(x) for x in J]],separators=(',',':'))
        # at once while the page is being read; later only if a small window grows
        add="<script>(function(){var F="+L+",C=F[0].map(function(u){return'<link rel=\"stylesheet\" href=\"'+u+'\">'}),J=F[1];if(innerWidth>=700){document.write(C.join('')+J.map(function(u){return'<script src=\"'+u+'\"><\\/script>'}).join('')+'"+end+"');return}addEventListener('resize',function g(){if(innerWidth<700)return;removeEventListener('resize',g);var n=F[0].length,go=function(){if(--n)return;(function nx(){var u=J.shift();if(!u){dispatchEvent(new Event('resize'));return}var s=document.createElement('script');s.src=u;s.onload=s.onerror=nx;document.head.appendChild(s)})()};F[0].forEach(function(u){var l=document.createElement('link');l.rel='stylesheet';l.href=u;l.onload=l.onerror=go;document.head.appendChild(l)})})})()</script>"
        if k=='film': # its styles stand in the head from the start: moving them there later would load them twice
            add=add.replace("document.write(C.join('')+J","document.write(J"); j=t.index('</head>')
            t=t[:j]+"<script>if(innerWidth>=700)document.write("+json.dumps(''.join('<link rel="stylesheet" href="../wide/'+x+'?'+h(x)+'">' for x in C)).replace('</','<\\/')+")</script>"+t[j:]
        i=t.rfind('</body>'); put(f,t[:i]+add+t[i:] if i>0 else t+add); n9+=1
    print('wide pages in',D,n9)
if __name__=='__main__': apply(sys.argv[1],hd='--nohd' not in sys.argv)
