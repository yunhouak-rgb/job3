/* 글 → 도구 연결 (2026-12-29). 생일은 주소에 넣지 않고 이 탭 안에서만 넘긴다 */
(function(){
function ev(n,p){try{if(typeof gtag!=='undefined')gtag('event',n,p||{});}catch(e){}}
var page=location.pathname;
function ymd(v){var t=(v||'').replace(/\D/g,'');if(t.length===6){t=(+t.slice(0,2)>30?'19':'20')+t;}
  if(t.length!==8)return '';var y=+t.slice(0,4),m=+t.slice(4,6),d=+t.slice(6),x=new Date(y,m-1,d);
  if(y<1930||x>new Date()||x.getMonth()!==m-1||x.getDate()!==d)return '';return t.slice(0,4)+'-'+t.slice(4,6)+'-'+t.slice(6);}
document.querySelectorAll('form[data-fn]').forEach(function(f){
  f.addEventListener('submit',function(e){e.preventDefault();
    var i=f.querySelector('input'),b=ymd(i.value),er=f.querySelector('.fn__err');
    if(!b){er.textContent='생년월일 8자리를 숫자로 입력해 주세요. 예: 19990512';i.focus();return;}
    try{sessionStorage.setItem('jb-birth',b);}catch(x){}
    ev('funnel_submit',{kind:f.dataset.fn,to:f.getAttribute('action'),page:page});location.href=f.getAttribute('action');});
});
document.querySelectorAll('[data-fq]').forEach(function(q){
  var ok=+q.dataset.fq,bs=q.querySelectorAll('.fn__opts button'),x=q.querySelector('.fn__ex'),done=false;
  bs.forEach(function(b,k){b.addEventListener('click',function(){if(done)return;done=true;
    bs[ok].classList.add('is-ok');if(k!==ok)b.classList.add('is-no');
    x.textContent=(k===ok?'맞았습니다. ':'정답은 '+(ok+1)+'번입니다. ')+x.dataset.ex;ev('funnel_answer',{kind:'aptitude',ok:k===ok?1:0,page:page});});});
});
document.querySelectorAll('[data-fd]').forEach(function(q){
  q.querySelectorAll('.fn__opts button').forEach(function(b){b.addEventListener('click',function(){
    try{var a=JSON.parse(localStorage.getItem('dx-prog')||'{}')||{};a[q.dataset.fd]=+b.dataset.v;localStorage.setItem('dx-prog',JSON.stringify(a));}catch(e){}
    ev('funnel_submit',{kind:'diagnosis',to:'/diagnosis',page:page});location.href='/diagnosis';});});
});
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('.fn a.fn__go');if(a)ev('funnel_submit',{kind:'link',to:a.getAttribute('href'),page:page});});
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){io.unobserve(x.target);ev('funnel_view',{kind:x.target.dataset.k||'',page:page});}});},{threshold:.4});
document.querySelectorAll('.fn').forEach(function(x){io.observe(x);});}
})();
