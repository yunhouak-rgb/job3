/* 좋은 날 찾기(/good-day) · 내 인생 대운표(/daeun) — mse.js(MS), core.js(MG), report.js(MG._r) 필요 */
var LK=(function(){
var W='일월화수목금토',$=MG.$;
function two(n){return ('0'+n).slice(-2);}
/* 생일 입력: 8자리 + 양력/음력/윤달 */
function form(id,lab){return '<label class="f" for="'+id+'">'+lab+'</label><div class="lk-b"><input class="in" id="'+id+'" inputmode="numeric" maxlength="10" placeholder="예) 19590912"><select class="in" id="'+id+'c" aria-label="양력 음력"><option value="s">양력</option><option value="l">음력</option><option value="y">음력 윤달</option></select></div>';}
function wire(id){var e=$(id);e.addEventListener('input',function(){var s=e.value.replace(/\D/g,'').slice(0,8);e.value=s.slice(0,4)+(s.length>4?'.'+s.slice(4,6):'')+(s.length>6?'.'+s.slice(6):'');});}
function read(id,opt){var s=$(id).value.replace(/\D/g,''),c=$(id+'c').value;if(!s&&opt)return null;if(s.length!==8)return {err:'생년월일 8자리를 넣어 주세요. 예) 19590912'};
 var y=+s.slice(0,4),m=+s.slice(4,6),d=+s.slice(6);if(y<1930||y>2026)return {err:'1930년부터 2026년 생일까지 볼 수 있어요.'};
 if(c!=='s'){var r=MS.l2s(y,m,d,c==='y');if(!r||r.err)return {err:r?r.err:'날짜를 다시 확인해 주세요.'};return {d:r,t:'음력 '+y+'.'+m+'.'+d+(c==='y'?'(윤달)':'')+' → 양력 '+r.join('.')};}
 var t=new Date(Date.UTC(y,m-1,d));if(t.getUTCMonth()!==m-1||t.getUTCDate()!==d)return {err:'없는 날짜예요. 다시 확인해 주세요.'};return {d:[y,m,d],t:'양력 '+y+'.'+m+'.'+d};}
function zo(d){return MG.zodiac(d[0],d[1],d[2]);}
function wdi(y,m,d){return new Date(Date.UTC(y,m-1,d)).getUTCDay();}

/* ===== 좋은 날 ===== */
var HOL={'1-1':1,'2-6':1,'2-7':1,'2-8':1,'2-9':1,'3-1':1,'5-3':1,'5-5':1,'5-13':1,'6-6':1,'7-17':1,'7-19':1,'8-15':1,'8-16':1,'9-14':1,'9-15':1,'9-16':1,'10-3':1,'10-4':1,'10-9':1,'10-11':1,'12-25':1,'12-27':1};
var PU=[['mv','이사·입주',3,['jeongin','jeonggwan','siksin']],['ct','계약·도장',0,['jeongin','pyeonin','jeonggwan','jeongjae']],['op','개업·새 일',2,['jeongjae','pyeonjae','siksin']],['wd','결혼·상견례',2,['jeongin','jeonggwan','siksin','jeongjae']],['mt','모임·부탁',0,['jeongin','siksin','bigyeon']],['tr','여행·나들이',1,['siksin','pyeonjae','sanggwan']]];
var TW={jeongin:'도움과 문서의 기운',pyeonin:'문서와 배움의 기운',jeonggwan:'안정의 기운',jeongjae:'차곡차곡 쌓이는 돈 기운',pyeonjae:'크게 도는 돈 기운',siksin:'먹을 복과 여유',sanggwan:'말과 재주의 기운',bigyeon:'나란히 걷는 기운'};
var GUI=[[1,7],[0,8],[11,9],[11,9],[1,7],[0,8],[1,7],[2,6],[5,3],[5,3]];
var DAYS=null;
function days(){if(DAYS)return DAYS;DAYS=[];for(var m=1;m<=12;m++){var n=new Date(Date.UTC(2027,m,0)).getUTCDate();for(var d=1;d<=n;d++){var r=MS.saju(2027,m,d,12,0,true,true),l=MS.s2l(2027,m,d);DAYS.push({m:m,d:d,w:wdi(2027,m,d),h:!!HOL[m+'-'+d],s:r.P[1].s,b:r.P[1].b,k:r.P[1].k,mb:r.P[2].b,l:l,son:l.d%10===9||l.d%10===0});}}return DAYS;}
function per(d){var r=MS.saju(d[0],d[1],d[2],12,0,false,true);return {s:r.P[1].s,b:r.P[1].b,z:zo(d),k:r.P[1].k};}
/* 한 날을 나(와 함께 보는 사람) 기준으로 점수. null = 피할 날 */
function rate(x,ps,pu){var sc=0,why=[],i;if((x.b+6)%12===x.mb)return {no:'그 달과 부딪히는 날'};
 for(i=0;i<ps.length;i++){if((x.b+6)%12===ps[i].b)return {no:(i?'함께 보는 사람의 ':'내 ')+'태어난 날과 부딪힘'};if((x.b+6)%12===ps[i].z)return {no:(i?'함께 보는 사람의 ':'내 ')+'띠와 부딪힘'};}
 if(x.son&&pu[2]){sc+=pu[2];why.push('손 없는 날');}
 ps.forEach(function(p,j){var who=j?'함께 보는 사람 ':'',a=MG.brRel(x.b,p.b),z=MG.brRel(x.b,p.z),t=MG.ten(p.s,x.s),f=j?.6:1;
  if(a==='liuhe'){sc+=2.2*f;why.push(who+'태어난 날과 짝');}else if(a==='sanhe'){sc+=1.6*f;why.push(who+'태어난 날과 한 팀');}else if(a==='wonjin')sc-=1*f;
  if(z==='liuhe'){sc+=1.2*f;why.push(who+'띠와 짝');}else if(z==='sanhe'){sc+=.9*f;why.push(who+'띠와 한 팀');}else if(z==='wonjin')sc-=.6*f;
  if(GUI[p.s].indexOf(x.b)>=0){sc+=2*f;why.push(who+'귀인이 드는 날');}
  if(pu[3].indexOf(t)>=0){sc+=1.8*f;if(!j)why.push(TW[t]);}else if(t==='geopjae'&&(pu[0]==='ct'||pu[0]==='op'))sc-=1.5*f;});
 return {sc:sc,why:why};}
function pick(ps,pu,m,wk,n){var a=[];days().forEach(function(x){if(x.m!==m||(wk&&x.w!==0&&x.w!==6&&!x.h))return;var r=rate(x,ps,pu);if(!r.no&&r.sc>=1.5)a.push({x:x,sc:r.sc,why:r.why});});a.sort(function(p,q){return q.sc-p.sc||p.x.d-q.x.d;});return a.slice(0,n||3);}
function avoid(ps,m){return days().filter(function(x){if(x.m!==m)return false;return ps.some(function(p){return (x.b+6)%12===p.b||(x.b+6)%12===p.z;});});}
function dl(x){return x.m+'월 '+x.d+'일('+W[x.w]+')';}

/* ===== 대운 ===== */
var DT={
bigyeon:['내 힘으로 서는 10년','기댈 데가 마땅치 않아 혼자 정한 일이 많았던 때예요. 형제나 동료와 나란히 걸었지만, 마지막 결정은 늘 내 몫이었을 거예요.','남의 눈치를 덜 보고 내 방식대로 살게 되는 때예요. 마음 맞는 사람이 곁에 생기고, 혼자 하던 일을 나누기 좋아요.','오래 볼 사람 두세 명을 정하기','돈이 걸린 일은 친할수록 글로 남기기'],
geopjae:['나누고 지켜 내는 10년','번 것보다 나간 것이 많게 느껴졌을 때예요. 가족이나 가까운 사람 일로 쓴 돈, 말 못 한 경쟁이 있었을 수 있어요.','사람이 많이 모이고 그만큼 나갈 일도 생기는 때예요. 쓸 곳을 먼저 정해 두면 돈이 정으로 남아요.','달마다 쓸 한도를 먼저 정하기','보증과 공동 투자는 피하기'],
siksin:['먹을 복이 붙는 10년','일한 만큼 손에 쥐고, 사람들과 둘러앉아 먹은 기억이 많은 때예요. 내가 만든 것, 내가 키운 사람이 자리를 잡았을 거예요.','마음이 느긋해지고 먹고 사는 일이 편해지는 때예요. 취미나 손재주가 작은 수입이나 즐거움으로 이어지기 쉬워요.','좋아하는 일을 일주일에 하루 넣기','편하다고 미루지 말고 몸을 움직이기'],
sanggwan:['할 말은 하는 10년','틀에 갇히기 싫어서 바꾸고 옮긴 일이 있었을 때예요. 재주는 빛났지만 윗사람이나 규칙과는 자주 부딪혔을 수 있어요.','참던 말이 나오고 새로운 것을 배우고 싶어지는 때예요. 가르치고 보여 주는 일을 하면 사람이 따라요.','아는 것을 남에게 가르쳐 보기','화난 날 보낸 말은 하루 묵히기'],
pyeonjae:['크게 벌고 크게 움직이는 10년','돈이 크게 들어오고 크게 나간 때예요. 바깥일이 바빴고, 기회라고 생각해 벌인 일이 있었을 거예요.','사람을 타고 일거리와 기회가 들어오는 때예요. 움직인 만큼 생기지만, 다 잡으려 하면 손에 남는 게 적어요.','큰돈은 석 달 묵혔다가 쓰기','모르는 사람이 권하는 투자는 거절하기'],
jeongjae:['차곡차곡 쌓는 10년','허리띠를 졸라매고 모은 때예요. 집, 적금, 가족 살림처럼 눈에 보이는 것이 하나씩 늘었을 거예요.','들어오는 돈과 나가는 돈이 고르게 맞춰지는 때예요. 새로 벌이기보다 가진 것을 정리하고 굳히면 마음이 편해요.','고정으로 들어올 돈을 하나 만들기','너무 아끼다 사람을 놓치지 않기'],
pyeongwan:['어깨가 무거웠던 10년','책임이 몰리고 쉴 틈이 적었던 때예요. 갑자기 맡은 일, 버텨야 했던 자리가 있었을 거예요. 그때의 힘으로 지금까지 왔어요.','맡는 일이 생기고 부탁이 몰리는 때예요. 다 들어주면 지치니, 거절하는 법을 배우는 10년으로 쓰세요.','부탁은 셋 중 하나만 들어주기','무리한 날 다음에는 꼭 쉬기'],
jeonggwan:['자리를 잡는 10년','직장, 결혼, 집안일처럼 남들이 인정하는 자리를 잡은 때예요. 답답해도 지켜야 할 것이 분명했을 거예요.','사람들이 나를 믿고 맡기는 때예요. 서두르지 않아도 이름과 자리가 안정되고, 약속을 지킨 만큼 돌아와요.','맡은 역할 하나를 오래 지키기','체면 때문에 쓰는 돈 줄이기'],
pyeonin:['혼자 깊어지는 10년','생각이 많고 잠이 얕았던 때예요. 배움이나 믿음, 남들이 안 하는 일에 마음이 갔고, 외롭다고 느낀 날도 있었을 거예요.','눈썰미와 직감이 살아나는 때예요. 문서와 배움에 좋으니, 혼자 하는 공부나 기술 하나를 붙들면 든든해요.','서류는 낮에, 걱정은 밤에 하지 않기','혼자 결론 내기 전에 한 사람에게 묻기'],
jeongin:['도움을 받는 10년','부모나 윗사람, 선생 같은 사람이 길을 열어 준 때예요. 시험, 자격, 집 문서처럼 종이로 남는 일이 있었을 수 있어요.','챙겨 주는 사람이 생기고 마음이 놓이는 때예요. 그동안 준 것이 도움으로 돌아오니, 받는 것을 미안해하지 마세요.','도움받은 사람에게 먼저 안부 전하기','남이 다 해 주기를 기다리지 않기']};
var AG=[['','부모님 집안 분위기가 내 성격으로 남는 때예요.'],['공부와 첫 꿈에 마음이 쏠리는 나이예요.','친구와 어른 사이에서 내 자리를 찾던 때예요.'],['첫 직장, 첫사랑, 첫 독립이 겹치는 나이예요.','무엇이든 처음이라 실수도 많았을 거예요.'],['일과 가정이 한꺼번에 커지는 나이예요.','내 시간은 없고 할 일만 많았을 수 있어요.'],['책임이 가장 무거운 나이예요.','위로는 부모, 아래로는 자식을 챙기던 때예요.'],['일의 마무리와 다음 살림을 준비하는 나이예요.','빈자리와 새 자리가 함께 생기는 때예요.'],['내 이름으로 다시 사는 나이예요.','일보다 사람과 몸을 먼저 챙길 때예요.'],['베푼 것이 돌아오는 나이예요.','가까운 사람과 보내는 하루가 가장 큰 복이에요.'],['이야기가 곧 재산인 나이예요.','서두를 것 없이 좋아하는 사람 곁에 있으면 돼요.']];
var RT={liuhe:'태어난 날과 짝이 되는 글자가 들어와 사람 복이 붙어요.',sanhe:'태어난 날과 한 팀이 되는 글자가 들어와 일이 모여서 풀려요.',chung:'태어난 날과 부딪히는 글자라 이사, 직장, 관계에서 자리가 바뀌기 쉬워요.',wonjin:'이유 없이 서운한 일이 생기기 쉬운 글자예요. 말을 아끼면 지나가요.',same:'태어난 날과 같은 글자라 내 성격이 더 또렷해져요.',none:''};
var YT={bigyeon:['나란히 가는 해','마음 맞는 사람과 일을 나누기','돈거래는 글로 남기기'],geopjae:['나갈 곳이 많은 해','큰 지출은 미리 달력에 적기','보증과 공동 투자 피하기'],siksin:['먹을 복이 붙는 해','좋아하는 일을 꾸준히 하기','편하다고 누워만 있지 않기'],sanggwan:['말이 앞서는 해','배우고 가르치는 일 해 보기','화난 날 문자는 다음 날 보내기'],pyeonjae:['돈이 크게 도는 해','소개로 온 일은 만나 보기','급히 권하는 투자는 거절하기'],jeongjae:['차곡차곡 쌓이는 해','적금과 고정 수입 늘리기','너무 아껴 사람 놓치지 않기'],pyeongwan:['맡는 일이 많은 해','부탁은 셋 중 하나만 받기','무리한 다음 날은 쉬기'],jeonggwan:['자리가 잡히는 해','약속과 서류를 제때 챙기기','체면으로 쓰는 돈 줄이기'],pyeonin:['생각이 깊어지는 해','자격증이나 배움 하나 시작하기','밤에 혼자 결정하지 않기'],jeongin:['도움이 들어오는 해','문서 일과 계약을 정리하기','남이 다 해 주기를 기다리지 않기']};
function tot(k){return MG.TGS[k].reduce(function(a,b){return a+b;},0);}
function daeun(d,male,tm){var k=!!tm,r=MS.saju(d[0],d[1],d[2],k?tm[0]:12,k?tm[1]:0,k,male);if(!r)return null;var ds=r.P[1].s,db=r.P[1].b,doy=(Date.UTC(d[0],d[1]-1,d[2])-Date.UTC(d[0],0,1))/864e5/365.25,st=d[0]+doy+r.dys/3,now=2027.01,a=[];
 a.push({i:-1,y0:d[0],y1:Math.floor(st),k:'',t:null});
 r.du.forEach(function(g,i){var y0=Math.floor(st+i*10),t=MG.ten(ds,g.s),rel=MG.brRel(g.b,db),sc=tot(t)+({liuhe:1.6,sanhe:1.2,chung:-1.4,wonjin:-.8}[rel]||0),ag=y0-d[0];a.push({i:i,y0:y0,y1:y0+10,a0:ag,k:g.k,h:g.h,t:t,rel:rel,sc:sc});});
 var cur=a.findIndex(function(q){return q.y0<=2027&&2027<q.y1;});if(cur<0)cur=a.length-1;
 var end=a.length;for(var j=0;j<a.length;j++)if(a[j].t&&a[j].a0>=90){end=j;break;}end=Math.max(end,cur+1);a=a.slice(0,end);
 var ys=[];for(var y=2027;y<2037;y++){var q=MS.saju(y,7,1,12,0,true,true).P[3],t=MG.ten(ds,q.s);ys.push({y:y,k:q.k,t:t,rel:MG.brRel(q.b,db),z:MG.brRel(q.b,zo(d)),sc:tot(t)});}
 return {r:r,a:a,cur:cur,ys:ys,ds:ds,db:db,b:d,ilju:MG.ilju(ds,db),name:MG.animal(ds,db)};}
function ageTx(D,g,future){var n=Math.min(8,Math.max(0,Math.floor((g.a0+5)/10))),A=AG[n];return future?A[n>=5?1:0]||A[0]:A[1];}
function lv(s){return s>=15?2:s<=10.5?0:1;}
var LN=['천천히 가는 때','고른 때','힘이 실리는 때'];

/* ===== PDF ===== */
var N='#2f4268',R='#c4472f',S='#6f6759',K='#2c3142',L='#e7dac6',P='#fbf4e6',WH='#fffdf8',G='#5b8f6a',C3=['#aeb9cc','#e9c583','#e08a3c'];
async function fl(s){try{var f=document.fonts;await Promise.race([Promise.all(['500','700','800'].map(function(w){return f.load(w+' 40px Pretendard',s);}).concat([f.load('700 60px "Gowun Batang"',s)])),new Promise(function(r){setTimeout(r,6000);})]);}catch(e){}}
function pg(n,T,h,sub){var q=MG._r,c=q.mk(q.PW,q.PH);q.rr(0,0,q.PW,q.PH,0,P);if(h){q.t(h,70,132,58,N,{t:1,m:940});if(sub)q.t(sub,70,186,30,S,{m:940});}q.t('운세보는 호랭이 · 재미로 보는 풀이',70,q.PH-44,26,'#9a907f');q.t(n+' / '+T,q.PW-70,q.PH-44,26,'#9a907f',{a:'right'});return c;}
function cover(a,b,c,d,img){var q=MG._r,v=q.mk(q.PW,q.PH);q.rr(0,0,q.PW,q.PH,0,N);q.rr(44,44,q.PW-88,q.PH-88,0,null,'#d9b777',3);q.t(a,540,230,46,'#f2cf93',{a:'center'});q.t(b,540,350,96,'#fff',{a:'center',t:1,m:920});q.pic(img,300,470,480);q.rr(140,1060,800,230,36,WH);q.t(c,540,1160,62,R,{a:'center',t:1,m:720});q.t(d,540,1236,36,K,{a:'center',m:720});return v;}
async function out(fs,cb){var a=[];for(var i=0;i<fs.length;i++){a.push(await MG._r.blob(fs[i](i+1,fs.length)));if(cb)cb(i+1,fs.length);await new Promise(function(r){setTimeout(r,0);});}return {pages:a,pdf:await MG._r.pdf(a)};}
async function pdfDay(ps,tx,cb){var q=MG._r,im=await q.im('/img/tg-up.webp');await fl('2027 좋은 날 찾기 이사 입주 계약 도장 개업 새 일 결혼 상견례 모임 부탁 여행 나들이 피할 날 손 없는 귀인 짝 한 팀 태어난 띠 월 일 화 수 목 금 토'+tx);
 var fs=[function(){return cover('2027 정미년','내 좋은 날',ps[0].nm,tx,im);},
 function(n,T){var c=pg(n,T,'이렇게 쓰세요','큰일 날짜를 고를 때 펴 보세요');[['①','하려는 일의 쪽을 펴세요','이사, 계약, 개업, 결혼, 모임, 여행을 따로 골랐어요.'],['②','달마다 앞에 적힌 날이 먼저예요','점수가 높은 날부터 세 개까지 적었어요.'],['③','달력에서 ✕ 표시를 피하세요','내 띠나 태어난 날과 부딪히는 날이에요.'],['④','예약은 빨리 하세요','손 없는 날과 주말이 겹치면 이사 예약이 먼저 차요.'],['⑤','사정이 먼저예요','잔금일, 가족 일정, 날씨가 안 맞으면 다른 날도 괜찮아요.']].forEach(function(a,i){var b=236+i*190;q.rr(50,b,980,170,34,WH,L);q.t(a[0],90,b+104,62,R,{w:800});q.t(a[1],190,b+72,42,N,{w:800,m:800});q.t(a[2],190,b+124,32,K,{m:800});});
  q.para('고르는 기준: 손 없는 날(음력 끝자리 9·0), 태어난 날과 띠의 합과 충, 천을귀인, 그날 기운(십신). 수술, 출산, 투자, 소송 날짜는 이 달력으로 정하지 마세요.',70,1260,940,30,46,S);return c;}];
 PU.forEach(function(pu){fs.push(function(n,T){var c=pg(n,T,pu[1]+' 좋은 날','별이 많을수록 겹치는 이유가 많은 날 · 빨간 글씨는 주말과 공휴일');for(var m=1;m<=12;m++){var b=216+(m-1)*100,a=pick(ps,pu,m,false,3);q.rr(50,b,980,90,20,WH,L);q.rr(50,b,120,90,[20,0,0,20],N);q.t(m+'월',110,b+60,42,'#fff',{a:'center',w:800});if(!a.length)q.t('쉬어 가는 달',200,b+58,36,S);a.forEach(function(z,i){var l=196+i*280,r=z.x.w===0||z.x.w===6||z.x.h;q.t(z.x.d+'일('+W[z.x.w]+')',l,b+44,40,r?R:K,{w:800,m:260});q.t((z.sc>=5?'★★★ ':z.sc>=3.5?'★★ ':'★ ')+(z.why[0]||'무난한 날'),l,b+77,24,S,{m:262});});}return c;});});
 for(var h=0;h<6;h++)(function(h){fs.push(function(n,T){var c=pg(n,T,(h*2+1)+'월 · '+(h*2+2)+'월 달력','● 힘이 실리는 날   ✕ 피할 날   손 = 손 없는 날');[h*2+1,h*2+2].forEach(function(m,j){var top=216+j*610;q.rr(50,top,980,592,34,WH,L);q.t(m+'월',90,top+62,48,N,{w:800});'일월화수목금토'.split('').forEach(function(w,i){q.t(w,120+i*140,top+108,28,i===0?R:S,{a:'center'});});var D=days().filter(function(x){return x.m===m;}),f=D[0].w,av=avoid(ps,m).map(function(x){return x.d;}),best=PU.reduce(function(a,pu){return a.concat(pick(ps,pu,m,false,1).map(function(z){return z.x.d;}));},[]);
  D.forEach(function(x){var i=f+x.d-1,cx=120+(i%7)*140,cy=top+150+Math.floor(i/7)*76,bad=av.indexOf(x.d)>=0,good=best.indexOf(x.d)>=0;if(good)q.rr(cx-62,cy-34,124,68,18,'#f9dcb8');q.t(String(x.d),cx-(bad||x.son?18:0),cy+12,36,x.w===0||x.h?R:K,{a:'center',w:good?800:500});if(bad)q.t('✕',cx+30,cy+12,32,'#8b93a3',{a:'center',w:800});else if(x.son)q.t('손',cx+30,cy+10,25,G,{a:'center',w:800});});});return c;});})(h);
 return out(fs,cb);}
async function pdfDw(D,tx,cb){var q=MG._r,im=await q.im('/img/z'+D.db+'.webp');await fl('내 인생 대운표 지나온 운 앞으로 10년 지금 힘이 실리는 고른 천천히 가는 때'+tx+D.name);
 var A=D.a.filter(function(g){return g.t;}),fs=[function(){return cover('10년마다 바뀌는 큰 흐름','내 인생 대운표',D.name,tx,im);},
 function(n,T){var c=pg(n,T,'한눈에 보는 내 인생','막대가 높을수록 힘이 실리는 10년이에요');q.rr(50,226,980,640,34,WH,L);var w=920/A.length;A.forEach(function(g,i){var h=Math.max(60,Math.min(400,(g.sc-6)*40)),x=80+i*w,now=D.a.indexOf(g)===D.cur;q.rr(x+w*.12,760-h,w*.76,h,[14,14,4,4],now?R:C3[lv(g.sc)]);q.t(g.a0+'세',x+w/2,800,28,now?R:S,{a:'center',w:now?800:500,m:w});q.t(String(g.y0),x+w/2,838,24,S,{a:'center',m:w});if(now)q.t('지금',x+w/2,744-h,30,R,{a:'center',w:800});});
  var bf=A.filter(function(g){return D.a.indexOf(g)>=D.cur;}).sort(function(a,b){return b.sc-a.sc;})[0],bp=A.filter(function(g){return D.a.indexOf(g)<D.cur;}).sort(function(a,b){return b.sc-a.sc;})[0];
  [['지나온 길에서 가장 힘이 실린 때',bp],['지금부터 가장 힘이 실리는 때',bf]].forEach(function(z,i){var b=900+i*230;q.rr(50,b,980,210,34,i?'#fbe6df':WH,i?'#efc4b7':L);q.t(z[0],90,b+60,32,S);if(z[1]){q.t(z[1].y0+'~'+z[1].y1+'년',90,b+124,56,i?R:N,{w:800});q.t(DT[z[1].t][0],90,b+176,34,K,{m:900});}else q.t('아직 지나지 않았어요',90,b+124,40,N);});return c;}];
 for(var i=0;i<A.length;i+=2)(function(i){fs.push(function(n,T){var c=pg(n,T,'10년씩 자세히',i===0?'태어나서부터 차례로 읽어 보세요':'');A.slice(i,i+2).forEach(function(g,j){var b=216+j*620,ix=D.a.indexOf(g),fu=ix>=D.cur,X=DT[g.t],now=ix===D.cur;q.rr(50,b,980,596,34,WH,now?R:L,now?5:2);q.rr(50,b,980,96,[34,34,0,0],now?R:fu?N:'#8b93a3');q.t(g.y0+'~'+g.y1+'년 · 만 '+g.a0+'~'+(g.a0+10)+'세',90,b+64,42,'#fff',{w:800,m:700});q.t(now?'지금':LN[lv(g.sc)],990,b+62,32,'#fff',{a:'right',w:800});q.t(X[0],90,b+162,46,R,{t:1,m:640});q.t(g.k+'대운 · '+MG.TENK[g.t],990,b+160,28,S,{a:'right'});var y=q.para((fu?X[2]:X[1])+' '+ageTx(D,g,fu),90,b+222,900,34,50,K);if(RT[g.rel])y=q.para(RT[g.rel],90,y+54,900,30,44,'#8a5a1c',{w:700});
   if(!fu){q.t('그때 있었던 일 적어 보기',90,b+400,28,S);for(var l=0;l<3;l++)q.rr(90,b+450+l*50,900,2,0,L);}if(fu){q.rr(90,b+450,440,112,20,'#e6eee2');q.t('해볼 일',112,b+490,25,G,{w:800});q.para(X[3],112,b+524,400,26,32,K);q.rr(550,b+450,440,112,20,'#fbe6df');q.t('조심할 일',572,b+490,25,R,{w:800});q.para(X[4],572,b+524,400,26,32,K);}});return c;});})(i);
 [0,5].forEach(function(o){fs.push(function(n,T){var c=pg(n,T,(2027+o)+'~'+(2031+o)+'년, 해마다','앞으로 10년을 한 해씩 봤어요');D.ys.slice(o,o+5).forEach(function(y,i){var b=216+i*246,X=YT[y.t],v=y.sc>=15?2:y.sc<=10?0:1;q.rr(50,b,980,228,34,WH,L);q.rr(50,b,210,228,[34,0,0,34],C3[v]);q.t(String(y.y),155,b+106,56,v===2?'#fff':K,{a:'center',w:800});q.t(y.k+'년',155,b+154,30,v===2?'#fff':K,{a:'center'});q.t(X[0],296,b+64,42,N,{w:800});q.t('해볼 일  '+X[1],296,b+114,30,K,{m:700});q.t('조심할 일  '+X[2],296,b+156,30,K,{m:700});q.t(RT[y.rel]||(y.z==='chung'?'띠와 마주 보는 해라 이동이 잦아요.':'큰 변화 없이 흐름대로 가는 해예요.'),296,b+200,27,'#8a5a1c',{m:700,w:700});});return c;});});
 return out(fs,cb);}
return {form:form,wire:wire,read:read,PU:PU,W:W,per:per,pick:pick,avoid:avoid,dl:dl,daeun:daeun,DT:DT,YT:YT,RT:RT,LN:LN,lv:lv,ageTx:ageTx,pdfDay:pdfDay,pdfDw:pdfDw,days:days};
})();
