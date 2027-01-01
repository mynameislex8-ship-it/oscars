;
/* My predictions: one private document per category for whoever is signed in */
(function(){
var hold=null,held={},marks={},mnext={},mbusy={},keep=null,kept={},rated={},rbusy={},rnext={},store=null,ok=false,cache=null,busy={},next={};
function slug(c){return c.toLowerCase().replace(/[^a-z0-9]+/g,'-')}
function limit(p,ms){return Promise.race([p,new Promise(function(_,r){setTimeout(function(){r(new Error('slow'))},ms)})])}
var load=(async function(){
  try{
    if(!window.claude||!claude.use)return;
    var a=await limit(Promise.all([claude.use('db'),claude.use('user')]),20000);
    if(!a[0]||!a[1])return;
    var id=await limit(a[1].id(),10000);
    if(!id)return;
    var col=a[0].collection('data/users/'+id),s;
    for(var i=0;i<5;i++){
      s=await limit(col.get(),10000);
      if(!s.metadata||!s.metadata.fromCache)break;
      await new Promise(function(r){setTimeout(r,1500)});
    }
    if(s.metadata&&s.metadata.fromCache)return;
    cache={};kept={};held={};
    s.docs.forEach(function(d){var v=d.data();if(v&&typeof v.film==='string'&&v.mine&&typeof v.mine==='object')held[v.film]=v.mine;if(v&&typeof v.film==='string'&&typeof v.rating==='number')kept[v.film]=v.rating;if(v&&typeof v.category==='string'&&Array.isArray(v.picks))cache[v.category]=v.picks.filter(function(x){return typeof x==='string'})});
    store=function(c,p){return a[0].doc('data/users/'+id+'/'+slug(c)).set({category:c,picks:p})};
    keep=function(f,v){return a[0].doc('data/users/'+id+'/rating-'+slug(f)).set({film:f,rating:v})};
    hold=function(f,v){return a[0].doc('data/users/'+id+'/mine-'+slug(f)).set({film:f,mine:v})};
    ok=true;
  }catch(e){}
})();
async function save(w,c){
  if(busy[c])return;
  busy[c]=true;
  var good=true;
  while(next[c]){
    var p=next[c];
    next[c]=null;
    try{await store(c,p);good=true}catch(e){good=false}
  }
  busy[c]=false;
  w.postMessage({oscarsPicks:'saved',ok:good},'*');
}
/* Star ratings: shared between the film pages at once, then saved for whoever is signed in */
function mine(){return [].slice.call(document.querySelectorAll('.board iframe'))}
function tell(w){var o={},k;for(k in kept)o[k]=kept[k];for(k in rated)o[k]=rated[k];w.postMessage({oscarsRating:'data',ratings:o},'*')}
async function rate(f){
  await load;
  if(!ok||rbusy[f])return;
  rbusy[f]=true;
  while(f in rnext){
    var v=rnext[f];delete rnext[f];
    for(var i=0;i<3;i++){try{await keep(f,v);break}catch(e){await new Promise(function(r){setTimeout(r,1000)})}}
  }
  rbusy[f]=false;
}
window.addEventListener('message',function(e){
  var d=e.data;
  if(!d||(d.oscarsRating!=='get'&&d.oscarsRating!=='set'))return;
  if(!mine().some(function(x){return x.contentWindow===e.source}))return;
  if(d.oscarsRating==='get'){var w=e.source;tell(w);load.then(function(){tell(w)});return}
  if(typeof d.film!=='string'||!/^[a-z0-9-]{1,60}$/.test(d.film)||typeof d.v!=='number'||!(d.v>=0&&d.v<=5))return;
  rated[d.film]=rnext[d.film]=d.v;
  mine().forEach(function(x){if(x.contentWindow!==e.source)tell(x.contentWindow)});
  rate(d.film);
});
/* What came over from Letterboxd: already saved, here it only has to reach the pages */
window.LBNEW=function(l){load.then(function(){l.forEach(function(x){if(typeof x.rating==='number'&&!(x.film in rnext)){kept[x.film]=x.rating;delete rated[x.film]}if(x.mine&&!(x.film in mnext)){held[x.film]=x.mine;delete marks[x.film]}});mine().forEach(function(x){if(x.contentWindow){tell(x.contentWindow);show(x.contentWindow)}})})};
/* Watched, liked, watchlist and review: the same way */
function show(w){w.postMessage({oscarsMine:'data',mine:Object.assign({},held,marks)},'*')}
async function put(f){
  await load;
  if(!ok||mbusy[f])return;
  mbusy[f]=true;var good=true;
  while(f in mnext){
    if(!window.FILMV)await new Promise(function(r){setTimeout(r,500)});
    var v=mnext[f];delete mnext[f];good=false;
    for(var i=0;i<3;i++){try{await hold(f,v);good=true;break}catch(e){await new Promise(function(r){setTimeout(r,1000)})}}
  }
  mbusy[f]=false;mine().forEach(function(x){x.contentWindow.postMessage({oscarsMine:'saved',film:f,ok:good},'*')});
}
window.addEventListener('message',function(e){
  var d=e.data;
  if(!d||(d.oscarsMine!=='get'&&d.oscarsMine!=='set'))return;
  if(!mine().some(function(x){return x.contentWindow===e.source}))return;
  if(d.oscarsMine==='get'){var w=e.source;show(w);load.then(function(){show(w)});return}
  if(typeof d.film!=='string'||!/^[a-z0-9-]{1,60}$/.test(d.film)||!d.v||typeof d.v!=='object')return;
  marks[d.film]=mnext[d.film]={w:!!d.v.w,l:!!d.v.l,b:!!d.v.b,t:String(d.v.t===undefined?((marks[d.film]||held[d.film]||{}).t||''):d.v.t).slice(0,2000)};
  mine().forEach(function(x){if(x.contentWindow!==e.source)show(x.contentWindow)});
  if(d.v.t===undefined&&!ok)load.then(function(){var m=marks[d.film],h=held[d.film];if(m&&h&&!m.t&&h.t){m.t=h.t;mnext[d.film]=m}put(d.film)});else put(d.film);
});
window.addEventListener('message',function(e){
  var d=e.data;
  if(!d||(d.oscarsPicks!=='get'&&d.oscarsPicks!=='set'))return;
  if(![].some.call(document.querySelectorAll('.board iframe'),function(x){return x.contentWindow===e.source}))return;
  var w=e.source;
  if(d.oscarsPicks==='get'){load.then(function(){w.postMessage({oscarsPicks:'data',ok:ok,picks:cache||{}},'*')});return}
  if(typeof d.c!=='string'||!Array.isArray(d.picks))return;
  if(!ok){w.postMessage({oscarsPicks:'saved',ok:false},'*');return}
  next[d.c]=d.picks.slice(0,10).map(String);
  save(w,d.c);
});
})();
