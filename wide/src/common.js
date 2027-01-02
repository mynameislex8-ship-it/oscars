// iPad and PC, shared: nothing here acts on a phone
(function(){var W=function(){return innerWidth>=700};
// 1 to 5 change the page; only when nobody is typing
addEventListener('keydown',function(e){if(!W()||e.metaKey||e.ctrlKey||e.altKey||/^(INPUT|TEXTAREA|SELECT)$/.test(e.target.tagName)||e.target.isContentEditable)return;var n=+e.key,a=document.querySelectorAll('nav a')[n-1];if(n>=1&&n<=5&&a&&!document.querySelector('.sheet.in')){e.preventDefault();a.click()}});
// the menu's words can be reached with the keyboard too
document.querySelectorAll('nav a').forEach(function(a){if(!a.hasAttribute('href')&&!a.hasAttribute('tabindex')){a.tabIndex=0;a.setAttribute('role','link');a.addEventListener('keydown',function(e){if(W()&&(e.key==='Enter'||e.key===' ')){e.preventDefault();a.click()}})}});
})();
