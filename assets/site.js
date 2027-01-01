
(function(){
var root=document.documentElement;
function setTheme(t){root.setAttribute('data-theme',t);try{localStorage.setItem('punom-theme',t)}catch(e){}
var b=document.getElementById('theme-toggle');if(b){b.setAttribute('aria-label',t==='dark'?'Switch to light theme':'Switch to dark theme');b.textContent=t==='dark'?'\u2600':'\u263E';}}
var saved=null;try{saved=localStorage.getItem('punom-theme')}catch(e){}
setTheme(saved==='light'||saved==='dark'?saved:'dark');
document.addEventListener('DOMContentLoaded',function(){
setTheme(root.getAttribute('data-theme')||'dark');
var tb=document.getElementById('theme-toggle');
if(tb)tb.addEventListener('click',function(){setTheme(root.getAttribute('data-theme')==='dark'?'light':'dark')});
var mb=document.getElementById('menu-btn'),mn=document.getElementById('mobile-nav');
if(mb&&mn)mb.addEventListener('click',function(){var o=mn.classList.toggle('open');mb.setAttribute('aria-expanded',o?'true':'false')});
var sb=document.getElementById('search-btn'),sp=document.getElementById('search-panel'),si=document.getElementById('search-input');
if(sb&&sp)sb.addEventListener('click',function(){var o=sp.classList.toggle('open');sb.setAttribute('aria-expanded',o?'true':'false');if(o&&si)si.focus()});
if(si)si.addEventListener('input',function(){var q=si.value.toLowerCase();
document.querySelectorAll('.search-results a').forEach(function(a){a.style.display=a.textContent.toLowerCase().indexOf(q)>-1?'':'none'})});
var chips=document.querySelectorAll('.chips button[data-filter]');
var note=document.getElementById('filter-note');
chips.forEach(function(ch){ch.addEventListener('click',function(){
chips.forEach(function(c){c.setAttribute('aria-pressed','false')});
ch.setAttribute('aria-pressed','true');
var f=ch.getAttribute('data-filter'),shown=[];
document.querySelectorAll('.pillar[data-cat]').forEach(function(p){
var show=f==='all'||p.getAttribute('data-cat').split(' ').indexOf(f)>-1;
p.hidden=!show;if(show)shown.push(p.querySelector('h3').textContent);});
if(note)note.textContent='Showing '+shown.join(' \u00B7 ')+'.';
var first=document.querySelector('.pillars');if(first&&window.innerWidth>640){first.scrollIntoView({behavior:'smooth',block:'nearest'})}
})});
var form=document.getElementById('enquiry-form');
if(form)form.addEventListener('submit',function(ev){ev.preventDefault();
var name=document.getElementById('f-name').value.trim();
var topic=document.getElementById('f-topic').value;
var msg=document.getElementById('f-message').value.trim();
var box=document.getElementById('enquiry-summary');
box.textContent='Enquiry summary prepared on this device only. Nothing was sent.\n\nName: '+(name||'Not stated')+'\nTopic: '+topic+'\nMessage: '+(msg||'Not stated')+'\n\nContact address for Punom: Not stated yet. Please keep this summary until a public address is published.';
box.classList.add('show');box.focus();});
});

function applyBaseUrl(){
var cfg=window.PUNOM_CONFIG||{};var base=(cfg.baseUrl||'').replace(/\/+$/,'');if(!base)return;
document.querySelectorAll('link[rel="canonical"][data-route]').forEach(function(el){el.href=base+'/'+el.getAttribute('data-route')});
document.querySelectorAll('meta[property="og:url"][data-route]').forEach(function(el){el.setAttribute('content',base+'/'+el.getAttribute('data-route'))});
var canon=document.querySelector('link[rel="canonical"][data-route]');
document.querySelectorAll('[data-share]').forEach(function(el){el.href=canon?canon.href:base+'/'});
document.querySelectorAll('script[type="application/ld+json"]').forEach(function(el){
try{var data=JSON.parse(el.textContent);data.url=base+'/';el.textContent=JSON.stringify(data)}catch(e){}});
}
applyBaseUrl();
})();
