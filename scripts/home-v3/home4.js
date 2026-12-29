/* 메인 v3 */
(function(){
var D=document,Q=function(s,r){return [].slice.call((r||D).querySelectorAll(s));},rm=matchMedia('(prefers-reduced-motion: reduce)').matches;
function ev(n,p){try{gtag('event',n,p||{});}catch(e){}}
var kv=D.querySelector('.kv'),dk=Q('.dk'),st=Q('.st'),im=Q('.kv__obj img'),cur=0,dock=kv.querySelector('.dock'),ind=dock.querySelector('s');
function mv(){var b=dk[cur];ind.style.width=b.offsetWidth+'px';ind.style.transform='translateX('+b.offsetLeft+'px)';}
function go(i,from){
  if(i===cur)return;var b=dk[i];im[i].loading='eager';
  dk.forEach(function(d,j){d.setAttribute('aria-selected',j===i);d.tabIndex=j===i?0:-1;});
  st.forEach(function(s,j){s.classList.toggle('on',j===i);});
  im.forEach(function(m,j){m.classList.toggle('off',j===cur);m.classList.toggle('on',j===i);});
  kv.dataset.s=i;cur=i;mv();
  if(from==='auto'){dock.classList.remove('auto');void dock.offsetWidth;dock.classList.add('auto');}else ev('home_stage',{stage:b.id.slice(2)});
  if(dock.scrollWidth>dock.clientWidth)dock.scrollTo({left:b.offsetLeft-30,behavior:rm?'auto':'smooth'});
}
mv();addEventListener('resize',mv);if(D.fonts&&D.fonts.ready)D.fonts.ready.then(mv);
var tm=null,n=0;
function stop(){if(tm){clearTimeout(tm);tm=null;}dock.classList.remove('auto');}
function next(){if(n++>=4){stop();return;}go((cur+1)%5,'auto');tm=setTimeout(next,6500);}
dk.forEach(function(b,i){b.addEventListener('click',function(){stop();go(i);});b.addEventListener('keydown',function(e){var d=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(d){e.preventDefault();stop();var j=(i+d+5)%5;go(j);dk[j].focus();}});});
if(!rm){dock.classList.add('auto');tm=setTimeout(next,6500);
 ['pointerdown','focusin','keydown'].forEach(function(e){kv.addEventListener(e,stop,{passive:true});});
 addEventListener('scroll',function(){if(scrollY>240)stop();},{passive:true});
 var o=kv.querySelector('.kv__obj'),tx=0,ty=0,cx=0,cy=0,run=false;
 if(matchMedia('(hover:hover)').matches)kv.addEventListener('pointermove',function(e){tx=(e.clientX/innerWidth-.5);ty=(e.clientY/innerHeight-.5);if(!run){run=true;requestAnimationFrame(f);}});
 function f(){cx+=(tx-cx)*.09;cy+=(ty-cy)*.09;o.style.transform='perspective(900px) translate('+cx*-30+'px,'+cy*-22+'px) rotateY('+cx*13+'deg) rotateX('+cy*-10+'deg)';if(Math.abs(tx-cx)+Math.abs(ty-cy)>.002)requestAnimationFrame(f);else run=false;}
}
/* 시연 */
var ds=Q('.dm__s'),v=D.querySelector('.dm__v'),sn=v?Q('.sn',v):[];
if(innerWidth>900){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){var i=ds.indexOf(e.target);ds.forEach(function(d,j){d.classList.toggle('on',i===j);});sn.forEach(function(d,j){d.classList.toggle('on',i===j);});}});},{rootMargin:'-48% 0px -48% 0px'});ds.forEach(function(d){io.observe(d);});}
else{ds.forEach(function(d,i){var m=d.querySelector('.dm__m');m.classList.add('gl');m.appendChild(sn[i]);});var i2=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting)e.target.classList.add('on');});},{threshold:.35});sn.forEach(function(s){s.classList.remove('on');i2.observe(s);});}
/* 공채 */
var g=Q('.gr'),sg=Q('.seg button');
sg.forEach(function(b,i){b.addEventListener('click',function(){sg.forEach(function(x,j){x.setAttribute('aria-pressed',i===j);g[j].classList.toggle('on',i===j);g[j].classList.remove('go');});void g[i].offsetWidth;g[i].classList.add('go');ev('home_season',{half:i+1});});});
var dd=D.getElementById('dday');function num(){var n=new Date();n.setHours(0,0,0,0);return Math.round((new Date(2027,2,4)-n)/864e5);}
var left=num();if(left<0){dd.parentNode.hidden=true;}
new IntersectionObserver(function(es,io){if(es[0].isIntersecting){io.disconnect();g.forEach(function(x){x.classList.add('go');});if(left>0&&!rm){var s=null;requestAnimationFrame(function k(t){s=s||t;var p=Math.min(1,(t-s)/1300);p=1-Math.pow(1-p,4);dd.textContent=Math.round(left*p)+'일';if(p<1)requestAnimationFrame(k);});}else dd.textContent=left+'일';}},{threshold:.2}).observe(D.querySelector('.gc'));
/* 짧은 답 */
Q('.q button').forEach(function(b){b.addEventListener('click',function(){var q=b.closest('.q'),o=q.classList.toggle('on');b.setAttribute('aria-expanded',o);if(o)ev('home_answer',{q:b.textContent.slice(0,40)});});});
var qf=Q('.qa__f button');qf.forEach(function(b){b.addEventListener('click',function(){qf.forEach(function(x){x.setAttribute('aria-pressed',x===b);});Q('.q').forEach(function(q){q.hidden=b.dataset.c!=='all'&&q.dataset.c!==b.dataset.c;});});});
/* 글자수 */
var ta=D.getElementById('wct'),bar=D.querySelector('.wc__b i'),a=D.getElementById('wca'),s2=D.getElementById('wcs');
function cnt(){var t=ta.value,n=[].concat(Array.from(t)).length,m=Array.from(t.replace(/\s/g,'')).length;a.textContent=n+'자';s2.textContent='공백 빼고 '+m+'자';bar.style.width=Math.min(100,n/5)+'%';bar.style.background=n>500?'#b3263a':'#2f54d8';}
ta.addEventListener('input',cnt);cnt();
Q('[data-e]').forEach(function(x){x.addEventListener('click',function(){ev(x.dataset.e,{to:x.getAttribute('href')});});});
})();
