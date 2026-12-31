"rating lives on the details page; a rated film shows star + number in the top right corner of both film pages"
import re
STAR='M12 2.8l2.8 5.9 6.4.8-4.7 4.4 1.2 6.3-5.7-3.1-5.7 3.1 1.2-6.3-4.7-4.4 6.4-.8z'
def block(t,i,tag='div'):
    n=0
    for m in re.finditer(r'<(/?)%s\b'%tag,t[i:]):
        n+=-1 if m[1] else 1
        if n==0: return i+m.end()+1
def corner(t,amber,link):
    i=t.index('sc-camel-on-click="{{ toggleList }}"'); i=t.rindex('<button',0,i); j=t.index('</button>',i)+9; b=t[i:j]
    top=re.search(r'top: ?(\d+)px',b)[1]
    st=f"position: absolute; right: 24px; top: {top}px; height: 44px; min-width: 44px; display: flex; align-items: center; justify-content: flex-end; gap: 6px; text-decoration: none; color: {amber}; font-family: 'Instrument Serif', serif; font-size: 30px; line-height: 44px; font-variant-numeric: lining-nums"
    inner=f'<svg width="22" height="22" sc-camel-view-box="0 0 24 24" aria-hidden="true" style="display: block; flex: none"><path d="{STAR}" fill="{amber}" stroke="{amber}" stroke-width="1.4" stroke-linejoin="round"></path></svg><span>{{{{ ratedNum }}}}</span>'
    g=f'<a href="{link}" aria-label="{{{{ ratedLabel }}}}" style="{st}">{inner}</a>' if link else f'<div role="img" aria-label="{{{{ ratedLabel }}}}" style="{st}">{inner}</div>'
    return t[:i]+f'<sc-if value="{{{{ rated }}}}" hint-placeholder-val="{{{{ false }}}}">{g}</sc-if><sc-if value="{{{{ unrated }}}}" hint-placeholder-val="{{{{ true }}}}">{b}</sc-if>'+t[j:]
# the two pages are separate frames: they tell each other about a new rating through the page around them
def sync(t,key,poster):
    a='class Component extends DCLogic {'; assert t.count(a)==1
    return t.replace(a,'''let RC = null, RV = null;
window.addEventListener('message', (e) => {
  const d = e.data;
  if (e.source !== window.parent || !d || d.oscarsRating !== 'data' || !d.ratings || typeof d.ratings['%s'] !== 'number') return;
  try { localStorage.setItem('rating:%s', String(d.ratings['%s'])); } catch (x) {}
  RV = d.ratings['%s'];
  const show = () => RC && RC.setState({ hover: 0%s });
  show(); setTimeout(show, 400); setTimeout(show, 1500);
});
'''%(key,key,key,key,', f: null' if poster else '')+a)
ASK="if (!preset && RC !== this) { const first = !RC; RC = this; if (first) if (window.parent !== window) window.parent.postMessage({ oscarsRating: 'get' }, '*'); }\n"
VALS="    rated: !!r, unrated: !r, ratedNum: String(r), ratedLabel: 'Your rating: ' + r + ' of 5',\n"
def move(P,D,amber,line,page):
    key=re.search(r"rating:([\w-]+)'",P)[1]
    # cut the row and its pattern line out of the poster page
    i=P.index('>YOUR RATING<')
    while True:
        i=P.rindex('<div',0,i)
        if 'height: 52px' in P[i:P.index('>',i)]: break
    j=block(P,i); row=P[i:j]; P=P[:i]+P[j:]
    i=P.index('<div aria-hidden="true" style="position: absolute; left: ',P.index('expected nominations</div>')); j=P.index('</div>',i)+6; band=P[i:j]; assert 'height: 12px' in band
    P=P[:i]+f'<div aria-hidden="true" style="position: absolute; left: 24px; right: 24px; top: 786px; height: 1px; background: {line}"></div>'+P[j:]
    CLEAN,c=re.subn(r'\s*<div style="[^"]*">99TH OSCARS</div>','',P); assert c==1
    a='const r = s.rating === undefined ? (preset || saved) : s.rating;'; assert P.count(a)==1; P=P.replace(a,'const r = s.rating !== undefined ? s.rating : preset || (RV === null ? saved : RV);')
    k="  const half = (v) =>"; assert P.count(k)==1; P=P.replace(k,'  '+ASK+k)
    k='    ratingText:'; assert P.count(k)==1; P=P.replace(k,VALS+k)
    # details page
    band=re.sub(r'position: absolute; left: [\d.]+px; top: \d+px;','margin: 20px auto 0;',band)
    o=row[:row.index('>')+1]; keep=re.sub(r'position: absolute; |left: \d+px; |right: \d+px; |top: \d+px; ','',o); keep=keep.replace('height: 52px;','height: 52px; margin: 12px 0 0;'); row=keep+row[len(o):]
    D=corner(D,amber,None); D=sync(D,key,False)
    i=D.index('{{ film.story }}'); i=max(D.rindex('<p',0,i),D.rindex('<div',0,i)); D=D[:i]+band+'\n    '+row+'\n    '+D[i:]
    lg=P[P.index('  const preset ='):P.index('  return {',P.index('  const preset ='))]
    a="    this.setState({ rating: next, hover: 0 });"; assert lg.count(a)==1
    lg=lg.replace(a,"    if (preset) this.setState({ rating: next, hover: 0 }); else { RV = next; this.setState({ hover: 0 }); }"+"\n    if (!preset && window.parent !== window) window.parent.postMessage({ oscarsRating: 'set', film: '%s', v: next }, '*');"%key)
    a="this.save({ watched: true, list: false })"; assert lg.count(a)==1
    lg=lg.replace(a,"this.save({ watched: true, list: false, date: this.get().date || new Date().toLocaleDateString('en-US', { month: 'short', day: 'numeric', year: 'numeric' }) })")
    s=P[P.index('    stars: [1, 2'):]; s=s[:s.index('\n',s.index('leave:'))+1]
    k=D.index('renderVals() {'); a='  const s = this.state || {};\n'; m=D.index(a,k)+len(a); D=D[:m]+lg+D[m:]
    a='...this.actions(),\n'; assert D.count(a)==1; D=D.replace(a,a+s)
    return CLEAN,D
