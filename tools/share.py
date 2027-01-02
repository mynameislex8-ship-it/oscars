"""The picture for an Instagram story, from the review part of a movie page.
pack(): shr/*.png (the ten scores, tools/story_scores.py) + the finished scene -> home/stories/{slug}.jpg and {slug}-{score}.jpg
CSS, JS, button(): used by tools/one.py and tools/films.py. Nothing is fetched before the stars are given and the button is in sight."""
import os,json,glob,hashlib
SCENE={'dune-part-three':'o2','the-odyssey':'o1','backrooms':'o3','the-invite':'o4','you-can-see-everything':'o5','club-kid':'w2','coward':'p2','la-bola-negra':'p3',
 'wild-horse-nine':'ob5','project-hail-mary':'e2','the-debut':'e3','possible-love':'e4','i-play-rocky':'e5','elsinore':'e6','obsession':'f9','rose':'e8','artificial':'f1','all-of-a-sudden':'f2a','tender-loving-care':'f3','fjord':'f4','fatherland':'i1','wildwood':'i2','coyote-vs-acme':'i3','toy-story-5':'j1','tangles':'j2','iron-boy':'j3','once-upon-a-time-in-harlem':'r1','naza':'r2','american-doctor':'r3','musk':'r4'}
O='home/stories'
POSTER={'the-odyssey':'odyssey','the-debut':'debut'} # where the cover has another short name
def pack():
    from PIL import Image,ImageDraw,ImageFilter
    import relight as R # the tape gets the light the real poster has
    import seal as SEAL # the app's wax seal, in a colour of the movie
    os.makedirs(O,exist_ok=True); m={}
    for s,n in SCENE.items():
        L=[f'shr/{s}-{k/2:g}.png' for k in range(1,11)]
        if os.environ.get('DRAFT') and os.path.exists(L[-1]): L=[x if os.path.exists(x) else L[-1] for x in L]
        if not all(os.path.exists(x) for x in L) or not os.path.exists(f's3/F-{n}.png') or not os.path.exists(f'shr/{s}.json'): print('not ready:',s); continue
        F=f's3/F-{n}.png'; RL=os.path.exists(f's3/mask/{n}.png'); up=(lambda im,x0=0,y0=0: R.light(im,n,F,POSTER.get(s,s),x0,y0)) if RL else (lambda im,x0=0,y0=0: im); b=up(Image.open(F).convert('RGB')); x,y,w,h=json.load(open(f'shr/{s}.json')); cut=b.crop((x,y,x+w,y+h)); k=Image.new('L',(w,h),0); ImageDraw.Draw(k).rectangle((14,14,w-15,h-15),fill=255); k=k.filter(ImageFilter.GaussianBlur(5)) # melts into the scene at its edge
        bb=b.copy(); SEAL.put(bb,s); bb.save(f'{O}/{s}.jpg',quality=88,subsampling=0,optimize=True,progressive=True)
        for v,f in zip((q/2 for q in range(1,11)),L): a=cut.copy(); a.paste(up(Image.open(f).convert('RGB').resize((w,h)),x,y),(0,0),k); z=b.copy(); z.paste(a,(x,y)); SEAL.put(z,s); a=z.crop((x,y,x+w,y+h)); a.save(f'{O}/{s}-{v:g}.jpg',quality=90,subsampling=0,optimize=True)
        m[s]=[x,y,hashlib.sha256(b''.join(open(z,'rb').read() for z in sorted(glob.glob(f'{O}/{s}.jpg')+glob.glob(f'{O}/{s}-*.jpg')))).hexdigest()[:8]]
    json.dump(m,open('home/stories.json','w'))
    if m: print(len(m),'movies',round(sum(os.path.getsize(f) for f in glob.glob(O+'/*.jpg'))/1e6,1),'MB, one share',max(os.path.getsize(f'{O}/{s}.jpg')+max(os.path.getsize(z) for z in glob.glob(f'{O}/{s}-*.jpg')) for s in m)//1000,'KB')
CSS='''
/* the picture for a story: only there once the movie has its stars */
#you .stb{display:none;width:100%;height:56px;margin-top:26px;border:0;border-radius:28px;background:var(--am);color:var(--bg);align-items:center;justify-content:center;gap:10px;font:500 17px/20px Jost,sans-serif;letter-spacing:0;transition:transform .15s}.rated #you .stb.ok{display:flex}#you .stb:active{transform:scale(.97)}
.phv .sh3{top:0;max-height:none;border-radius:0;background:var(--bg);align-items:center;justify-content:center;gap:18px;padding:calc(20px + var(--up,0px)) 24px 34px;box-sizing:border-box}.phv .phw{position:relative;flex:0 1 auto;height:min(620px,calc(100vh - 214px - var(--up,0px)));aspect-ratio:9/16;border-radius:10px;overflow:hidden;background:rgba(0,0,0,.25);box-shadow:0 0 0 1px rgba(255,246,222,.16),0 24px 40px -14px rgba(0,0,0,.75)}.phv img{position:absolute;inset:0;width:100%;height:100%;display:block;-webkit-touch-callout:default;-webkit-user-select:auto;user-select:auto;opacity:0;transform:translateY(26px);transition:opacity .3s,transform .6s cubic-bezier(.22,1,.36,1)}.phv img.phi{opacity:1;transform:none}
.phv .phm{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;padding:28px;text-align:center;font:300 24px/29px Fr,serif;color:var(--cr)}.phv .phg{display:block;text-align:center;width:100%;height:56px;flex:none;border:0;border-radius:28px;background:var(--am);color:var(--bg);font:500 17px/20px Jost,sans-serif;transition:opacity .2s,transform .15s}.phv .phg:active{transform:scale(.97)}.phv .phg[disabled]{opacity:.45}.phv .phn{min-height:20px;margin:-6px 0 0;flex:none;text-align:center;font:400 15px/20px Jost,sans-serif;color:var(--cr)}.phv .x{position:absolute;right:12px;top:calc(8px + var(--up,0px));z-index:3;width:44px;height:44px;border:0;border-radius:22px;background:rgba(0,0,0,.45);color:#fff6de;display:flex;align-items:center;justify-content:center}
.phv .phn:empty{display:none}
@media(prefers-reduced-motion:reduce){.phv img{transition:none;transform:none}}
'''
def button(): return '<button class="stb" type="button"><svg width="23" height="23" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 15V3.500M7.500 7.500L12 3l4.500 4.500M5 11.500V20h14v-8.500"/></svg><span>Share to Stories</span></button>'
JS=r'''
// ---- the picture for a story. Two small files: the movie's scene and the ticket with exactly these stars. They are asked for once the stars are given and the button is in sight, so that one tap opens the phone's own share sheet
(()=>{const P=STP_[SLUG],b=$('.stb');if(!P||!b)return;b.classList.add('ok');const base=/\/(screens|films)\//.test(location.pathname)?'../stories/':'stories/';let v=null,url='',turn=0,HAVE=null,JOB=null,see=false,wt=0,busy=false;
const pic=n=>new Promise((y,z)=>{const i=new Image;i.onload=()=>(i.decode?i.decode().catch(()=>{}):Promise.resolve()).then(()=>y(i));i.onerror=z;i.src=base+n+'.jpg?v='+P[2]});
const can=f=>{try{return!!(navigator.share&&navigator.canShare&&navigator.canShare({files:[f]}))}catch(e){return false}};
const draw=async r=>{const[a,t]=await Promise.all([pic(SLUG),pic(SLUG+'-'+r)]),c=document.createElement('canvas');c.width=1080;c.height=1920;const x=c.getContext('2d');x.drawImage(a,0,0);x.drawImage(t,P[0],P[1]);const q=await new Promise(y=>c.toBlob(y,'image/jpeg',.93));c.width=c.height=0;if(!q)throw 0;return new File([q],SLUG+'.jpg',{type:'image/jpeg'})};
function make(){const r=me.r;if(JOB&&JOB.r===r)return JOB.p;const o={r};JOB=o;o.p=draw(r).then(f=>{if(JOB===o)HAVE={r,f};return f},e=>{if(JOB===o)JOB=null;throw e});return o.p}
const soon=()=>{clearTimeout(wt);if(me.r&&see)wt=setTimeout(()=>{if(me.r&&see)make().catch(()=>{})},450)};new IntersectionObserver(e=>{see=e[e.length-1].isIntersecting;soon()}).observe(b);addEventListener('click',e=>{if(e.target.closest&&e.target.closest('[data-r]'))soon()});
async function give(f){if(busy)return true;busy=true;try{await navigator.share({files:[f]});return true}catch(e){return!!e&&e.name==='AbortError'}finally{busy=false}}
function shut(){if(!v)return;const o=v,u=url;v=null;url='';turn++;o.classList.remove('on');$('.sh3',o).style.transform='';S.inert=false;b.focus({preventScroll:true});setTimeout(()=>{o.remove();if(u)URL.revokeObjectURL(u)},calm.matches?0:320)}
// the large view is only the way round: the picture is not ready yet, or this phone does not hand pictures over
function open(){if(v)return;const my=++turn;let file=null;v=document.createElement('div');v.className='ov phv';v.innerHTML='<div class="sh3" role="dialog" aria-modal="true" aria-label="Your picture"><button class="x" type="button" aria-label="Close"><svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button><div class="phw"><div class="phm" role="status"></div></div><button class="phg" type="button" disabled>Share</button><p class="phn" role="status"></p></div>';const o=v,pm=$('.phm',o),go=$('.phg',o),note=$('.phn',o);document.body.append(o);o.offsetWidth;o.classList.add('on');S.inert=true;$('.x',o).focus({preventScroll:true});
const load=async()=>{go.disabled=true;go.textContent='Share';pm.textContent='Getting your picture';note.textContent='';try{const f=await make();if(my!==turn)return;url=URL.createObjectURL(f);const i=new Image;i.alt=$('.dpo').getAttribute('aria-label').replace(' poster','')+', '+me.r+' of 5 stars, on a cinema ticket';i.src=url;await i.decode().catch(()=>{});if(my!==turn)return;file=f;$('.phw',o).append(i);i.offsetWidth;i.classList.add('phi');pm.textContent='';go.disabled=false;if(!can(f)){go.textContent='Save picture';note.textContent='Or hold the picture to save it'}}
catch(e){if(my!==turn)return;pm.textContent='No connection. The picture needs the internet once.';go.disabled=false;go.textContent='Try again'}};
o.addEventListener('click',async e=>{e.stopPropagation();if(e.target.closest('.x')||e.target===o)return shut();if(!e.target.closest('.phg'))return;if(!file)return load();if(can(file)){if(await give(file))return;note.textContent='Hold the picture to save it, then add it to your story';return}const a=document.createElement('a');a.href=url;a.download=file.name;document.body.append(a);a.click();a.remove()});load()}
b.addEventListener('click',async()=>{if(HAVE&&HAVE.r===me.r&&can(HAVE.f)){if(!await give(HAVE.f))open()}else open()});
addEventListener('keydown',e=>{if(!v)return;e.stopImmediatePropagation();if(e.key==='Escape')shut();else if(e.key==='Tab'){const L=[...v.querySelectorAll('button:not([disabled])')],i=L.indexOf(document.activeElement);e.preventDefault();L[(i+(e.shiftKey?-1:1)+L.length)%L.length].focus()}},true)})();
'''
def js():
    m=json.load(open('home/stories.json')) if os.path.exists('home/stories.json') else {}
    return JS.replace('STP_',json.dumps(m,separators=(',',':')))
if __name__=='__main__': pack()
