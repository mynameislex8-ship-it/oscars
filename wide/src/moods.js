// Moods on iPad and PC: the open list takes the colours of its mood, the mask answers the mouse, Tab stays in the open list
(function(){
var wide=matchMedia('(min-width:700px)'),open=function(){return sh.classList.contains('in')};
// the x is cream on the mask's sheet and takes the colour of the letters over the list
function ink(){var r=sh.querySelector('.rm');if(!r||!wide.matches)return;var o=innerWidth>=1024||sh.scrollTop>sh.querySelector('.hd3').offsetHeight-76;sh.classList.toggle('overlist',o);sh.style.setProperty('--ink',o?r.style.getPropertyValue('--t'):'#fff8ea')}
sh.addEventListener('scroll',ink,{passive:true});
function paint(){var r=sh.querySelector('.rm');if(!r)return;if(!wide.matches){sh.style.removeProperty('--pa');sh.style.removeProperty('--ink');return}
var L=innerWidth>=1024,a=r.style.getPropertyValue('--a');sh.style.setProperty('--pa',a);sh.style.setProperty('--pb',r.style.getPropertyValue('--b'));ink();
// a long name is set smaller, never broken
var h=sh.querySelector('.hd3 h2');if(h){var l=Math.max.apply(0,h.textContent.split(/[ -]/).map(function(x){return x.length}));h.style.fontSize=!L&&l>9?Math.round(innerWidth*.104*9/l)+'px':''}}
new MutationObserver(paint).observe(sh,{childList:true});addEventListener('resize',paint);
g.addEventListener('pointerover',function(e){if(!wide.matches||e.pointerType!=='mouse'||open())return;var c=e.target.closest('.c');if(c&&!c.contains(e.relatedTarget))feel(N[+c.dataset.i])});
g.addEventListener('pointerout',function(e){if(!wide.matches||e.pointerType!=='mouse'||open())return;if(!e.relatedTarget||!e.relatedTarget.closest||!e.relatedTarget.closest('.c'))feel('')});
addEventListener('keydown',function(e){if(!wide.matches||e.key!=='Tab'||!open())return;var l=[].slice.call(sh.querySelectorAll('button,a[href]')),i=l.indexOf(document.activeElement);if(e.shiftKey?i<=0:i<0||i===l.length-1){e.preventDefault();l[e.shiftKey?l.length-1:0].focus()}});
})();
