/* 메인 v5 */
(function(){
var D=document,Q=function(s){return [].slice.call(D.querySelectorAll(s));};
function ev(n,p){try{gtag('event',n,p||{});}catch(e){}}
var dk=Q('.dk'),st=Q('.st'),im=Q('.pa__o img'),ind=D.querySelector('.tb s'),cur=0;
function mv(){ind.style.width=dk[cur].offsetWidth+'px';ind.style.transform='translateX('+dk[cur].offsetLeft+'px)';}
function go(i){im[i].loading='eager';cur=i;dk.forEach(function(d,j){d.setAttribute('aria-selected',j===i);d.tabIndex=j===i?0:-1;st[j].classList.toggle('on',j===i);im[j].classList.toggle('on',j===i);});mv();ev('home_stage',{stage:dk[i].id.slice(2)});}
dk.forEach(function(b,i){b.addEventListener('click',function(){if(i!==cur)go(i);});b.addEventListener('keydown',function(e){var d=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(d){e.preventDefault();var j=(i+d+5)%5;go(j);dk[j].focus();}});});
mv();addEventListener('resize',mv);if(D.fonts&&D.fonts.ready)D.fonts.ready.then(mv);
var g=Q('.gr'),sg=Q('.seg button');
sg.forEach(function(b,i){b.addEventListener('click',function(){sg.forEach(function(x,j){x.setAttribute('aria-pressed',i===j);g[j].classList.toggle('on',i===j);});ev('home_season',{half:i+1});});});
var n=new Date();n.setHours(0,0,0,0);var left=Math.round((new Date(2027,2,4)-n)/864e5);if(left>0)D.getElementById('dday').textContent=left+'일';
Q('.q button').forEach(function(b){b.addEventListener('click',function(){var o=b.closest('.q').classList.toggle('on');b.setAttribute('aria-expanded',o);if(o)ev('home_answer',{q:b.textContent.slice(0,40)});});});
var ta=D.getElementById('wct'),bar=D.querySelector('.wc__b i'),a=D.getElementById('wca'),s2=D.getElementById('wcs');
function cnt(){var t=ta.value,k=Array.from(t).length,m=Array.from(t.replace(/\s/g,'')).length;a.textContent=k+'자';s2.textContent='공백 빼고 '+m+'자';bar.style.width=Math.min(100,k/5)+'%';bar.style.background=k>500?'#b3263a':'#2f54d8';}
ta.addEventListener('input',cnt);cnt();
Q('[data-e]').forEach(function(x){x.addEventListener('click',function(){ev(x.dataset.e,{to:x.getAttribute('href')});});});
})();
