// Where to watch on iPad and PC. This page unpacks itself and throws its first document away, so the style sheets are hung in again afterwards.
(function(){var B=new URL('.',document.currentScript.src).href,d=document,S=['common.css','watch.css'];
function put(){if(!d.head||d.querySelector('link[data-wide]'))return;S.forEach(function(n){var l=d.createElement('link');l.rel='stylesheet';l.href=B+n;l.dataset.wide=1;d.head.appendChild(l)})}
var o=new MutationObserver(put);o.observe(d,{childList:true});o.observe(d.documentElement,{childList:true});d.addEventListener('DOMContentLoaded',function(){var n=0,t=setInterval(function(){put();if(++n>40)clearInterval(t)},100)});
// Esc goes back to the movie, the arrows change between the two lists
addEventListener('keydown',function(e){if(innerWidth<700||e.metaKey||e.ctrlKey||e.altKey)return;if(e.key==='Escape'){var b=d.querySelector('a[aria-label="Back to details"]');b&&b.click()}
  if(e.key==='ArrowLeft'||e.key==='ArrowRight'){var q=d.querySelectorAll('.wh button'),x=q[e.key==='ArrowRight'?1:0];if(x&&x.getAttribute('aria-pressed')!=='true'){e.preventDefault();x.click();if(d.activeElement&&d.activeElement.closest('.wh'))x.focus()}}});
// another list starts at its top; the wheel over the amber sheet moves the list
addEventListener('click',function(e){if(innerWidth>=700&&e.target.closest&&e.target.closest('.wh button'))setTimeout(function(){var g=d.querySelector(innerWidth>=1024?'.wr':'.wg');if(g)g.scrollTop=0},0)});
// the keys belong to this page as soon as it is the one in front
function mine(){try{if(innerWidth>=700&&frameElement.classList.contains('on')&&!/^(INPUT|TEXTAREA)$/.test(parent.document.activeElement.tagName))window.focus()}catch(x){}}
addEventListener('message',function(e){if(e.source===parent&&e.data&&e.data.oscarsIn)setTimeout(mine,60)});[300,900,2000].forEach(function(t){setTimeout(mine,t)});
})();
