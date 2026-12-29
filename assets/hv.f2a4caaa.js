/* 메인 v5 */
(function(){
var D=document,Q=function(s){return [].slice.call(D.querySelectorAll(s));};
function ev(n,p){try{gtag('event',n,p||{});}catch(e){}}
var dk=Q('.dk'),st=Q('.st'),im=Q('.pa__o img'),ind=D.querySelector('.tb s'),cur=0;
function mv(){ind.style.width=dk[cur].offsetWidth+'px';ind.style.transform='translateX('+dk[cur].offsetLeft+'px)';}
function go(i){im[i].loading='eager';var pv=cur;cur=i;dk.forEach(function(d,j){d.setAttribute('aria-selected',j===i);d.tabIndex=j===i?0:-1;st[j].classList.toggle('on',j===i);im[j].classList.toggle('on',j===i);im[j].classList.toggle('off',j===pv);});mv();ev('home_stage',{stage:dk[i].id.slice(2)});}
dk.forEach(function(b,i){b.addEventListener('click',function(){if(i!==cur)go(i);});b.addEventListener('keydown',function(e){var d=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(d){e.preventDefault();var j=(i+d+5)%5;go(j);dk[j].focus();}});});
mv();addEventListener('resize',mv);if(D.fonts&&D.fonts.ready)D.fonts.ready.then(mv);
var rm=matchMedia('(prefers-reduced-motion: reduce)').matches;
/* 첫 화면 오브젝트: 마우스를 따라 살짝 기울임 */
var pa=D.querySelector('.pa'),ob=D.querySelector('.pa__o');
if(!rm&&matchMedia('(hover:hover)').matches)pa.addEventListener('pointermove',function(e){var r=pa.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;ob.style.transform='perspective(700px) rotateY('+x*18+'deg) rotateX('+y*-14+'deg)';});
if(ob)ob.style.transition='transform .3s ease-out';pa.addEventListener('pointerleave',function(){ob.style.transform='';});
/* 결과 예시 */
/* 예시를 누르면 그 카드의 시작 버튼을 한 번 강조 */
function hi(x){var p=x.closest('article');p=p&&p.querySelector('.go .pill');if(!p||rm)return;p.classList.remove('hi');void p.offsetWidth;p.classList.add('hi');}
var used={};function use(n){if(!used[n]){used[n]=1;ev('home_sample',{kind:n});}}
function group(sel,fn,name){var b=Q(sel);b.forEach(function(x,i){x.addEventListener('click',function(){b.forEach(function(y){y.setAttribute('aria-pressed',y===x);y.classList.toggle('on',y===x);});fn(x,i);use(name);hi(x);});});}
var ms=Q('.cl span');group('.ex6 button',function(x){var m=x.dataset.m.split(',');ms.forEach(function(s,i){s.classList.toggle('s',m.indexOf(String(i+1))>=0);});},'calendar');
group('.bt',function(x){D.querySelector('.f-bar .tip').textContent=x.dataset.t;},'aptitude');
var ci=Q('.rad circle');group('.rt',function(x,i){ci.forEach(function(c,j){c.classList.toggle('on',i===j);});D.querySelector('.f-rad .tip').textContent=x.dataset.t;},'diagnosis');
var ca=D.querySelector('.ca'),cb=D.querySelector('.cb');cb.addEventListener('click',function(){var o=ca.classList.toggle('b');ca.textContent=o?ca.dataset.b:ca.dataset.a;cb.textContent=o?'고치기 전 답 보기':'이 답 고쳐 보기';cb.setAttribute('aria-pressed',o);ca.classList.remove('sw');void ca.offsetWidth;ca.classList.add('sw');use('review');hi(cb);});
/* 공채 */
var g=Q('.gr'),sg=Q('.seg button'),se=D.querySelector('.seg');
sg.forEach(function(b,i){b.addEventListener('click',function(){se.classList.toggle('r',i===1);sg.forEach(function(x,j){x.setAttribute('aria-pressed',i===j);g[j].classList.toggle('on',i===j);});ev('home_season',{half:i+1});});});
var n=new Date();n.setHours(0,0,0,0);var left=Math.round((new Date(2027,2,4)-n)/864e5),dd=D.getElementById('dday');if(left>0)dd.textContent=left+'일';
function count(){if(left<1||rm)return;var t0=null;requestAnimationFrame(function f(t){t0=t0||t;var p=Math.min(1,(t-t0)/1100);p=1-Math.pow(1-p,4);dd.textContent=Math.round(left*p)+'일';if(p<1)requestAnimationFrame(f);});}
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){io.unobserve(e.target);e.target.classList.add('in');if(e.target.classList.contains('gc'))count();}});},{threshold:.3});Q('.fg,.gc').forEach(function(x){io.observe(x);});}else Q('.fg,.gc').forEach(function(x){x.classList.add('in');});
Q('.q button').forEach(function(b){b.addEventListener('click',function(){var o=b.closest('.q').classList.toggle('on');b.setAttribute('aria-expanded',o);if(o)ev('home_answer',{q:b.textContent.slice(0,40)});});});
var ta=D.getElementById('wct'),bar=D.querySelector('.wc__b i'),a=D.getElementById('wca'),s2=D.getElementById('wcs'),lim=500;
function cnt(){var t=ta.value,k=Array.from(t).length,m=Array.from(t.replace(/\s/g,'')).length;a.textContent=k+'자';s2.textContent=k>lim?(k-lim)+'자 넘었습니다':'공백 빼고 '+m+'자';bar.style.width=Math.min(100,k/lim*100)+'%';bar.style.background=k>lim?'#b3263a':'#2f54d8';}
ta.addEventListener('input',cnt);cnt();
var lb=Q('.lm button');lb.forEach(function(b){b.addEventListener('click',function(){lim=+b.dataset.l;lb.forEach(function(x){x.setAttribute('aria-pressed',x===b);});cnt();});});
Q('[data-e]').forEach(function(x){x.addEventListener('click',function(){ev(x.dataset.e,{to:x.getAttribute('href')});});});
})();
