from common import *
from p_main import BIRTH



def ny2027():
    body = f'''<div class="center" style="margin-top:-14px"><img src="/img/p-ny27.webp" class="hero-img" alt="2027 붉은 양"></div><p class="center" style="color:var(--sub);margin:0">생년월일만 넣으면 2027년 내 운이 강한 달을 알려 드려요</p>
<section class="card">{BIRTH.format(id='nb')}<div style="margin-top:14px"><button class="btn gold w" onclick="calc(true)">2027 신년운세 보기 🧧</button></div><p class="note center" style="margin:10px 0 0">가입 없이 무료 · 입력한 생일은 이 기기에만 저장돼요</p></section>
<section class="card" id="zq"><h2 class="mt0" style="font-size:1.15rem">생일 넣기 전에, 띠만 톡 눌러 보기</h2><div class="zpick">'''+''.join(f'<button type="button" onclick="zq({i},this)"><img src="/img/z{i}.webp" alt="" width="44" height="44" loading="lazy">{n}</button>' for i,n in enumerate(['쥐','소','호랑이','토끼','용','뱀','말','양','원숭이','닭','개','돼지']))+'''</div><div id="zqo" aria-live="polite"></div></section>
<div id="out"></div>
<section class="card prose"><h2 class="mt0">2027년은 어떤 해인가요?</h2>
<p>2027년은 <b>정미년(丁未年)</b>이에요. 천간 정(丁)은 촛불 같은 불(화), 지지 미(未)는 양을 뜻해서 ‘붉은 양의 해’라고 불러요. 사주에서 새해는 양력 1월 1일이 아니라 <b>입춘(2월 초)</b>에 바뀐다고 봐요.</p>
<h2>신년운세는 어떻게 풀어요?</h2>
<p>내 일간(태어난 날의 천간)과 2027년의 천간 정(丁), 그리고 매달 바뀌는 월의 천간이 어떤 관계인지 십신으로 읽어요. 예를 들어 일간이 임수인 사람에게 정화는 ‘정재’라서 차곡차곡 모으는 해로 풀어요. 달마다 직장·재물·연애·대인관계를 별점으로 보여 드려요.</p>
<h2>2027년 삼재띠는?</h2>
<p>삼재는 12년 가운데 3년 동안 머문다고 보는 전통 개념이에요. 2025년(사년)에 들어온 돼지·토끼·양띠의 삼재가 2027년(미년)에 끝나는 해, 곧 <b>날삼재</b>예요.</p>
<table class="t"><tr><th>띠</th><th>2027년 미(未)와의 관계</th></tr>
<tr><td>🐴 말띠</td><td>육합(오미합) — 협력과 인연에 힘이 붙어요</td></tr>
<tr><td>🐰 토끼·🐷 돼지띠</td><td>삼합(해묘미) — 사람 운이 붙어요 · 날삼재</td></tr>
<tr><td>🐑 양띠</td><td>본명년 — 자기 띠의 해 · 날삼재</td></tr>
<tr><td>🐮 소띠</td><td>충(축미충) — 이동·변화가 큰 흐름</td></tr>
<tr><td>🐭 쥐띠</td><td>원진(자미) — 가까운 사이 오해를 조심</td></tr></table>
<h2>띠별 2027 운세</h2><p>'''+' · '.join(f'<a href="/tti/{s}">{n}띠</a>' for s,n in zip(['rat','ox','tiger','rabbit','dragon','snake','horse','goat','monkey','rooster','dog','pig'],['쥐','소','호랑이','토끼','용','뱀','말','양','원숭이','닭','개','돼지']))+'''</p></section>'''
    faq = [('2027년 신년운세는 언제부터 적용되나요?', '사주에서는 입춘(2027년 2월 4일 무렵)부터 정미년으로 봐요. 월운도 절기를 기준으로 바뀌어서 양력 날짜와 며칠 차이가 날 수 있어요.'),
           ('무료로 어디까지 볼 수 있나요?', '내 일주, 2027년 한 해 총평, 띠와 2027년의 관계, 1~3월 월별 운세는 무료예요. 친구에게 공유하면 4월도 열려요.'),
           ('12개월 전체는 어떻게 보나요?', '1회 결제로 12개월 월별 운세와 직장·재물·연애운 좋은 달, 조심할 달 요약을 볼 수 있어요. 결제 후 받은 이용 코드를 넣으면 바로 열려요.'),
           ('가족 운세도 볼 수 있나요?', '네. 이용 코드를 넣은 기기에서는 생년월일만 바꿔 넣으면 가족의 12개월 운세도 볼 수 있어요. 온 가족을 표 하나로 보거나 부모님께 링크로 보내려면 <a href="/family">가족 신년운세</a>를 이용해 주세요.')]
    js = r'''<script src="/assets/report.js" defer></script>
<script>
var LAST=null;
var TG={
 jeonggwan:['정관',[5,3,4,4],'인정과 안정이 오는 달','일과 관계 모두 정해진 틀 안에서 신뢰가 쌓이는 때예요. 평가·계약·약속처럼 공식적인 일을 진행하기 좋고, 진지한 인연이 이어지기 쉬운 달로 봐요.'],
 pyeongwan:['편관',[3,2,3,2],'압박 속 변화가 오는 달','해야 할 일이 몰리고 주변 상황이 바뀌기 쉬운 때예요. 지출이 갑자기 생길 수 있으니 여유 자금을 두고, 강하게 끌리는 일일수록 한 번 더 따져 보세요.'],
 jeongjae:['정재',[3,5,3,3],'꾸준한 재물이 모이는 달','고정 수입을 챙기고 저축·가계부를 정리하기 좋은 때예요. 큰 한 방보다 새는 돈을 막는 쪽에서 성과가 나요.'],
 pyeonjae:['편재',[4,5,4,4],'기회가 넓어지는 달','사람과 정보가 많이 오가서 새 기회와 부수입의 흐름이 열리기 쉬운 때예요. 들어온 만큼 쓰기 쉬우니 조건을 비교하고 결정하세요.'],
 siksin:['식신',[4,4,4,4],'여유와 결과물이 따르는 달','마음이 편해지고 한 일이 결과로 보이는 때예요. 일·돈·관계가 고르게 무난해서 미뤄 둔 일을 마무리하기 좋아요.'],
 sanggwan:['상관',[3,3,4,2],'표현력이 살아나는 달','말과 아이디어가 힘을 얻어 연애·모임에서 눈에 띄기 쉬운 때예요. 대신 윗사람·가까운 사람과 말로 부딪히기 쉬우니 표현의 수위를 조절하세요.'],
 jeongin:['정인',[3,3,3,5],'도움과 문서운의 달','주변의 도움을 받기 좋고 공부·자격·계약 같은 문서 일이 풀리는 때예요. 계약서는 이달에 꼼꼼히 확인하세요.'],
 pyeonin:['편인',[2,2,2,3],'생각이 깊어지는 달','혼자 파고드는 공부와 계획에 좋은 때예요. 생각이 많아 결정을 미루기 쉬우니 기한을 정해 두세요.'],
 bigyeon:['비견',[3,2,3,4],'나란히 가는 사람이 생기는 달','친구·동료처럼 비슷한 사람과 어울릴 일이 늘어나는 때예요. 함께하면 힘이 나지만 돈은 나뉘기 쉬우니 공동 지출은 미리 정하세요.'],
 geopjae:['겁재',[2,1,2,2],'지출과 경쟁을 조심할 달','경쟁이 세지고 충동적인 지출이나 결정이 나오기 쉬운 때예요. 큰돈이 드는 결정과 보증·투자는 다음 달로 미루는 편이 좋다고 봐요.']};
var YEAR={
 bigyeon:'나와 비슷한 사람들과 나란히 가는 해예요. 친구·동료와 함께할 일이 늘어 힘이 되지만, 돈과 성과는 나뉘기 쉬워 내 몫을 분명히 해 두는 게 중요해요.',
 geopjae:'경쟁과 지출이 함께 커지는 해예요. 남과 비교하며 무리하기 쉬워서, 큰 투자나 보증보다 내 것을 지키는 쪽이 유리한 흐름으로 봐요.',
 siksin:'여유와 결과가 함께 따르는 해예요. 꾸준히 해 온 일이 성과로 보이고, 생활과 관계도 무난하게 흐르는 편안한 해로 풀어요.',
 sanggwan:'표현력과 매력이 살아나는 해예요. 새로운 사람을 만나고 아이디어를 펼치기 좋지만, 말로 부딪히기 쉬워 가까운 사이일수록 말을 고르는 게 관건이에요.',
 pyeonjae:'기회가 넓게 열리는 해예요. 사람과 정보가 많이 오가 부수입·새 일의 흐름이 생기기 쉬운 대신, 씀씀이도 커지기 쉬운 해로 봐요.',
 jeongjae:'차곡차곡 모으는 해예요. 고정 수입과 저축처럼 안정적인 재물에 힘이 실려서 돈 관리 습관을 바꾸기 좋은 해로 풀어요.',
 pyeongwan:'압박과 변화가 함께 오는 해예요. 일이 몰리고 환경이 바뀌기 쉽지만, 버티며 결단하면 한 단계 올라서는 계기가 되는 해로 봐요.',
 jeonggwan:'인정과 안정의 해예요. 일에서는 평가·승진, 관계에서는 진지한 인연처럼 정해진 틀 안에서 신뢰가 쌓이는 흐름이에요.',
 pyeonin:'혼자 깊게 파고드는 해예요. 공부·전환 준비·새 분야 탐색에 좋지만, 생각이 많아 결정을 미루기 쉬우니 기한을 정해 두세요.',
 jeongin:'도움과 배움이 따르는 해예요. 주변의 지원을 받기 좋고, 자격·계약·문서처럼 나를 든든하게 하는 일에 힘이 실려요.'};
var TIP={
 jeonggwan:['미뤄 둔 신청·서류·면담을 이달에 잡기','약속 시간과 규칙 어기기'],
 pyeongwan:['할 일을 세 가지로 줄이고 체력 챙기기','급하게 떠안는 부탁, 무리한 일정'],
 jeongjae:['고정 지출 정리하고 자동이체 저축 늘리기','한 번에 크게 벌려는 욕심'],
 pyeonjae:['새 모임·새 제안에 한 번은 나가 보기','분위기에 휩쓸린 결제'],
 siksin:['벌여 둔 일 하나를 끝까지 마무리하기','편하다고 미루는 습관'],
 sanggwan:['발표·글·콘텐츠처럼 나를 보여 주는 일','윗사람 앞의 직설, 늦은 밤 메시지'],
 jeongin:['자격증·공부 시작, 도움 요청하기','읽지 않고 하는 서명'],
 pyeonin:['혼자 계획 세우는 시간, 배우던 것 깊게 파기','생각만 하다 놓치는 마감'],
 bigyeon:['친구·동료와 함께하는 프로젝트','정산 없이 넘어가는 공동 지출'],
 geopjae:['지출 한도 정해 두기, 내 몫 챙기기','보증·충동구매·큰 계약']};
function rel(b){var h=[1,0,11,10,9,8,7,6,5,4,3,2],d=LB;if(h[d]===b)return '💞 내 일지와 합이 드는 달 — 사람 덕에 일이 풀리기 쉬워요';if((d+6)%12===b)return '🌪️ 내 일지와 충이 되는 달 — 이동·변동이 생기기 쉬우니 일정에 여유를 두세요';if(d===b)return '🪞 내 일지와 같은 글자의 달 — 내 고집이 또렷해지는 때예요';return '';}
var LB=0;
var ZREL=['원진 — 가까운 사이 오해를 조심할 흐름','충(축미충) — 이동·변동이 큰 흐름','뚜렷한 합·충 없음 — 일간 흐름이 더 크게 작용','삼합(해묘미) — 사람 운이 붙는 흐름','뚜렷한 합·충 없음 — 무난한 흐름','방합(사오미) — 흐름을 타기 쉬운 해','육합(오미합) — 협력·인연에 힘이 붙는 흐름','본명년 — 자기 띠의 해','뚜렷한 합·충 없음 — 일간 흐름이 더 크게 작용','뚜렷한 합·충 없음 — 무난한 흐름','형·파 — 계획·약속이 어긋나기 쉬운 흐름','삼합(해묘미) — 사람을 통해 기회가 오는 흐름'];
function TN(i){return i===10?'개':MG.ANI[i][1];}
function zq(i,b){document.querySelectorAll('.zpick button').forEach(function(x){x.classList.toggle('on',x===b);});var sam=i===11||i===3||i===7;
 MG.$('zqo').innerHTML='<div class="mdo" style="margin-top:12px"><b>'+TN(i)+'띠 × 2027 양의 해</b><br>'+ZREL[i]+(sam?'<br>🎉 2027년이 삼재 마지막 해(날삼재)예요':'')+'<br><small>1월~입춘 전 출생은 앞 해 띠예요</small></div><p style="margin:12px 0 8px">같은 '+TN(i)+'띠라도 태어난 날에 따라 좋은 달이 달라요.</p><button class="btn gold w" onclick="zgo()">내 생일로 월별 운세 보기 (무료)</button>';MG.ev('mg_zq',{z:i});}
function zgo(){var t=MG.$('nbT')||MG.$('nb');if(MG.$('nb').value){calc(true);return;}t.scrollIntoView({block:'center'});t.focus({preventScroll:true});}
var MONTHS=[[1,7,1],[2,8,2],[3,9,3],[4,0,4],[5,1,5],[6,2,6],[7,3,7],[8,4,8],[9,5,9],[10,6,10],[11,7,11],[12,8,0]];
var AX=['직장','재물','연애','대인'];
function stars(n){return '★★★★★'.slice(0,n)+'☆☆☆☆☆'.slice(0,5-n);}
function gz(r){return MG.S[r[1]]+MG.B[r[2]]+'('+MG.HS[r[1]]+MG.HB[r[2]]+')';}
function axes(t){return '<div style="display:grid;grid-template-columns:1fr 1fr;gap:0 12px;font-size:.84rem;margin:4px 0">'+AX.map(function(a,i){return '<span>'+a+' <span style="color:#ffae3b;letter-spacing:-1px">'+stars(TG[t][1][i])+'</span></span>';}).join('')+'</div>';}
function full(r,t,tag){var g=TG[t];return '<div class="month"><div class="h">2027년 '+r[0]+'월 · '+gz(r)+(tag?' <span class="badge mint">'+tag+'</span>':'')+'</div><b>'+g[0]+' — '+g[2]+'</b>'+axes(t)+'<div style="font-size:.9rem">'+g[3]+'</div><div class="mdo">✅ <b>해볼 일</b> '+TIP[t][0]+'<br>⚠️ <b>조심할 일</b> '+TIP[t][1]+(rel(r[2])?'<br>'+rel(r[2]):'')+'</div></div>';}
function lockr(r,t){return '<div class="lock"><span>2027년 '+r[0]+'월 · '+MG.S[r[1]]+MG.B[r[2]]+' <span style="filter:blur(4px)" aria-hidden="true">'+TG[t][2]+'</span></span><span>🔒</span></div>';}
function pick(rows,ax){return rows.filter(function(x){return TG[x[1]][1][ax]>=4;}).sort(function(a,b){return TG[b[1]][1][ax]-TG[a[1]][1][ax];}).slice(0,3).map(function(x){return x[0][0]+'월';});}
function summ(rows){var q=[0,1,2,3].map(function(k){var s=0;rows.slice(k*3,k*3+3).forEach(function(x){s+=TG[x[1]][1].reduce(function(a,b){return a+b;},0);});return s;}),bq=q.indexOf(Math.max.apply(null,q));
 var so=function(a){return a.slice().sort(function(x,y){return parseInt(x)-parseInt(y);});};return {job:so(pick(rows,0)),money:so(pick(rows,1)),love:so(pick(rows,2)),ppl:so(pick(rows,3)),cau:rows.filter(function(x){return x[1]==='geopjae';}).map(function(x){return x[0][0]+'월';}),talk:rows.filter(function(x){return x[1]==='sanggwan';}).map(function(x){return x[0][0]+'월';}),bq:bq,top:(function(){var v=rows.map(function(x){return TG[x[1]][1].reduce(function(a,b){return a+b;},0);}),m=Math.max.apply(null,v);return rows.filter(function(x,i){return v[i]===m;}).map(function(x){return x[0][0];});})()};}
function sumHtml(S){return '<div class="card"><h3>🧭 2027년 한눈에 보기</h3><ul style="padding-left:18px;margin:0">'
   +'<li><b>직장운 좋은 달:</b> '+(S.job.join(', ')||'뚜렷한 달 없음')+'</li><li><b>재물운 좋은 달:</b> '+(S.money.join(', ')||'뚜렷한 달 없음')+'</li>'
   +'<li><b>연애운 좋은 달:</b> '+(S.love.join(', ')||'뚜렷한 달 없음')+'</li><li><b>사람 운 좋은 달:</b> '+(S.ppl.join(', ')||'—')+'</li>'
   +'<li><b>지출·큰 결정 조심할 달:</b> '+(S.cau.join(', ')||'없음')+'</li><li><b>말조심할 달:</b> '+(S.talk.join(', ')||'없음')+'</li>'
   +'<li><b>가장 힘이 실리는 달:</b> '+S.top.join('월, ')+'월</li></ul>'
   +'</div>';}
var LS=null,LN='',GIFT=null;
var RD=null;
async function rep(k,b){if(!RD)return;var o=b.textContent;b.disabled=true;b.textContent='만드는 중…';try{
 if(k==='full'){var r=await MG.rep.full(RD,function(n,t){b.textContent='만드는 중… '+n+'/'+t+'쪽';});MG.viewer({title:'2027 신년운세 리포트',btn:'전체 리포트 저장하기 (PDF)',main:{b:r.pdf,n:'2027-unse-report.pdf'},files:r.pages.map(function(p,i){return {b:p,n:'2027-unse-'+(i+1)+'.jpg'};})});}
 else{var c=await MG.rep[k](RD);MG.viewer({title:k==='card'?'2027 요약 카드':'2027 배경화면',files:[{b:c,n:k==='card'?'2027-unse-card.jpg':'2027-unse-wallpaper.jpg'}]});}
 MG.ev('mg27_rep',{k:k});}catch(e){alert('파일을 만들지 못했어요. 화면을 새로고침한 뒤 다시 눌러 주세요.');}
 b.disabled=false;b.textContent=o;}
function dlHtml(f){return '<div class="card center dlbox"><h3 class="mt0">'+(f?'내 리포트 저장하기':'내 카드 저장하기')+'</h3>'+(f?'<p style="margin:0">12개월 풀이 전체를 11쪽 파일로 받아 두세요.</p><button class="btn gold w" onclick="rep(\'full\',this)">전체 리포트 받기 (PDF 11쪽)</button>':'<img class="pv" id="pv" alt="내 2027 요약 카드 미리보기" onclick="this.nextElementSibling.click()">')+'<button class="btn '+(f?'ghost':'gold')+' w" onclick="rep(\'card\',this)">요약 카드 받기</button><button class="btn ghost w" onclick="rep(\'wall\',this)">휴대폰 배경화면 받기</button></div>';}
async function pv(){var g=MG.$('pv');if(!g)return;try{g.src=URL.createObjectURL(await MG.rep.card(RD));}catch(e){g.remove();}}
/* 무료 1~3월 배경화면: 위쪽 1/4은 잠금화면 시계 자리로 비워 둔다 */
async function wall3(){if(!R3)return;var F='Pretendard,"Apple SD Gothic Neo","Malgun Gothic",sans-serif',c=document.createElement('canvas');c.width=1080;c.height=1920;var x=c.getContext('2d');
 x.fillStyle='#f8ebd5';x.fillRect(0,0,1080,1920);x.fillStyle='#fbdcae';x.beginPath();x.arc(540,1990,760,0,7);x.fill();
 x.textAlign='center';x.fillStyle='#c4472f';x.font='800 42px '+F;x.fillText(LN+' · 2027 정미년',540,520);x.fillStyle='#33466b';x.font='800 76px '+F;x.fillText('나의 1월·2월·3월',540,612);
 R3.forEach(function(r,i){var y=670+i*224,g=TG[r[1]];x.fillStyle='#fffdf8';x.beginPath();x.roundRect?x.roundRect(80,y,920,204,34):x.rect(80,y,920,204);x.fill();
  x.fillStyle='#33466b';x.beginPath();x.roundRect?x.roundRect(110,y+34,136,136,30):x.rect(110,y+34,136,136);x.fill();x.fillStyle='#fff';x.textAlign='center';x.font='800 62px '+F;x.fillText(r[0][0]+'월',178,y+124);
  x.textAlign='left';x.fillStyle='#2c3142';fit(x,g[2],284,y+88,680,'800',46,F);x.fillStyle='#6b6356';fit(x,TIP[r[1]][0],284,y+148,680,'600',34,F);});
 var im=new Image();im.src='/img/tg-fan.webp';try{await im.decode();x.drawImage(im,330,1374,420,420*im.naturalHeight/im.naturalWidth);}catch(e){}
 x.fillStyle='#33466b';x.fillRect(0,1752,1080,168);x.textAlign='center';x.fillStyle='#fff';x.font='800 44px '+F;x.fillText('unse.jobok.co.kr',540,1822);x.fillStyle='#d3dbea';x.font='600 30px '+F;x.fillText('운세보는 호랭이 · 생일로 보는 2027 달력',540,1872);
 MG.saveImg(c,'2027-1-3.png','무료 1~3월 배경화면');MG.ev('mg27_wall_free');}
function fit(x,t,l,y,w,wt,s,F){do{x.font=wt+' '+s+'px '+F;s-=2;}while(x.measureText(t).width>w&&s>22);x.fillText(t,l,y);}
var R3=null;
function calc(scroll){
 var v=MG.$('nb').value,p=MG.parse(v),out=MG.$('out');if(!p){if(scroll)alert('생년월일을 넣어 주세요');return;}
 var late=MG.$('nbLate').checked,own=!!(GIFT&&GIFT.b===v),U=own||MG.unlocked('ny27');if(!own)MG.rememberBirth(v,late);
 var idx=MG.dayIdx(p[0],p[1],p[2],late),st=idx%10,br=idx%12;LAST=st;LB=br;
 var yt=MG.ten(st,3),rows=MONTHS.map(function(r){return [r,MG.ten(st,r[1])];}),nm=MG.ilju(st,br);
 var html='<div class="card fade"><div class="big">'+MG.img('z'+br,'res-img')+'<small>나의 일주</small><b>'+nm+' · '+MG.animal(st,br)+'</b><div class="chips"><span class="chip">2027 = '+TG[yt][0]+'의 해</span></div></div>'
  +'<h3 style="margin-top:16px">🧧 2027 정미년 총평</h3><p>'+YEAR[yt]+'</p>';
 var zb=MG.zodiac(p[0],p[1],p[2]);
 var sam=(zb===11||zb===3||zb===7)?' · <b>2027년 날삼재</b>':'';
 html+='<h3>'+MG.ANI[zb][0]+' '+TN(zb)+'띠 × 2027 양</h3><p>'+ZREL[zb]+sam+'</p><p class="note">띠는 입춘 기준이에요(1월~입춘 전 출생은 앞 해 띠, 입춘 당일 출생은 시각에 따라 다를 수 있어요).</p></div>';
 var shared=MG.load('nf27-shared')==='1';
 LS=summ(rows);LN=nm;R3=rows.slice(0,3);
 var c={a:0,b:0,d:0};rows.forEach(function(x){var a=TG[x[1]][1];if(a[0]>=4)c.a++;if(a[1]>=4)c.b++;if(a[2]>=4)c.d++;});
 if(U||MG.unlocked('ny27s'))RD={rows:rows,yt:yt,br:br,LS:LS,name:MG.animal(st,br),ilju:nm,birth:p[0]+'년 '+p[1]+'월 '+p[2]+'일생',year:YEAR[yt],zb:zb,year1:YEAR[yt].split('. ')[0].replace(/해예요$/,'해'),zname:zb===10?'개':TN(zb),zrel:ZREL[zb],sam:!!sam,rel:rel,gz:gz};
 if(!U&&MG.unlocked('ny27s'))html='<div id="mysum" class="fade" style="scroll-margin-top:76px">'+sumHtml(LS).replace('🧭 2027년 한눈에 보기','✅ 내 요약 카드 (구매한 상품)')+dlHtml(false)+'</div>'+html;
 if(U){
  html=dlHtml(true)+html;
  html+='<div class="card"><h3>📅 2027년 월별 운세 (1~12월)</h3>'+rows.map(function(x){return full(x[0],x[1]);}).join('')+'</div>'+sumHtml(LS);
 }else{
  var open=function(i){return i<3||(shared&&i<4);};
  html+='<div class="card" id="cal"><h3>📅 '+nm+'의 2027 운세 달력</h3><div class="grid g3 center" style="grid-template-columns:repeat(3,1fr);margin:6px 0 10px"><div class="tile t-yel" style="padding:10px"><b>'+c.a+'개월</b><small>직장운 강한 달</small></div><div class="tile t-mint" style="padding:10px"><b>'+c.b+'개월</b><small>재물운 강한 달</small></div><div class="tile t-pink" style="padding:10px"><b>'+c.d+'개월</b><small>연애운 강한 달</small></div></div>'
   +'<p class="note">내 재물운이 가장 강한 달은 <b>?월</b>, 큰 결정을 미루면 좋은 달은 <b>?월</b> 🔒<br>'+(shared?'1~4월':'1~3월')+'은 무료로 열어 두었어요.</p>'+rows.map(function(x,i){return open(i)?full(x[0],x[1],'무료'):(i>0&&open(i-1)?MG.mid(x[0][0]):'')+lockr(x[0],x[1]);}).join('')+'<button class="btn ghost w" style="margin-top:14px" onclick="wall3()">무료 1~3월을 폰 배경화면으로 저장</button></div>'
   +(shared?'':'<div class="card center"><b>친구에게 공유하면 4월을 바로 열어 드려요 💌</b><p class="note">카카오톡·인스타·문자 등 공유창으로 보내요. PC에서는 링크가 복사돼요.</p><button class="btn ghost w" onclick="shareUnlock()">공유하고 4월 열기</button></div>')
   +MG.tiers({from:'2027',kicker:'✦ '+p[0]+'년 '+p[1]+'월 '+p[2]+'일생 전용',title:'내 4월~12월, 이어서 볼까요?',seasonal:'사주에서 새해는 입춘(2027년 2월 4일)에 시작돼요. 한 해 계획은 입춘 전에 세워 두세요.',cta:'12개월 전체 보기'});
  MG.ev('mg27_paywall_view');
 }
 html+=(own?'':MG.more('2027',p[0]))+(p[0]>1977?MG.xjob(c.a,'2027'):'');
 html+='<p class="note" style="margin-top:12px">일간과 해·달 천간의 십신 관계로 풀이한 재미 콘텐츠이며 미래를 예측하지 않아요. 해는 입춘, 달은 절기를 경계로 바뀌어 양력 날짜와 며칠 차이가 날 수 있어요.</p>';
 out.innerHTML=html;pv();MG.seen(['mid','pay','det']);if(scroll)out.scrollIntoView({behavior:'smooth'});
 if(!U&&MG.$('pay'))MG.sticky('내 4월~12월 이어서 보기 · 4,900원');else MG.unsticky();
 if(own){}else if(MG.dSeol()>0)out.insertAdjacentHTML('beforeend',MG.seolCard('2027'));else out.insertAdjacentHTML('beforeend','<a class="card shop-card" href="/family" onclick="MG.ev(\'mg_2027_fam\')"><img src="/img/tg-read.webp" alt="" loading="lazy"><span><b>부모님·배우자·아이는 어떤 해일까?</b><small>생일만 넣으면 가족 달력 1~3월을 무료로 보여 드려요</small></span></a>');
 if(U&&!own)out.insertAdjacentHTML('beforeend',MG.det('buyer')+MG.crossSell('ny27'));
 MG.ev('mg27_calc',{year_god:yt});}
function shareUnlock(){MG.share('2027 정미년, 내 운이 강한 달은?','생년월일만 넣으면 2027년 월별 운세를 알려줘요 🧧',location.origin+'/2027',function(){MG.save('nf27-shared','1');MG.ev('mg27_share_unlock');calc();});}
document.addEventListener('DOMContentLoaded',async function(){var OP=await MG.codeFromUrl();GIFT=await MG.readGift();if(GIFT){MG.$('nb').value=GIFT.b;var gt=document.createElement('p');gt.className='card center';gt.style.background='#fff8e9';gt.style.scrollMarginTop='76px';gt.innerHTML='<b style="font-size:1.15rem"></b><br>가족이 보낸 2027년 12개월 운세예요. 아래로 내려서 보세요.';gt.firstChild.textContent='🎁 '+(GIFT.n==='나'?'':GIFT.n+', ')+'선물이 도착했어요';MG.$('out').before(gt);MG.ev('mg_gift_open');calc(false);gt.scrollIntoView({block:'start'});return;}MG.fillBirth('nb','nbLate');if(MG.$('nb').value)calc(OP||location.hash==='#go');});
</script>
'''
    return page('/2027', '2027 운세 무료 — 2027년 신년운세·월별 운세 보기 | 운세보는 호랭이', '2027 운세를 생년월일로 무료 확인. 내 일주로 보는 한 해 총평, 띠별 관계·삼재, 1~3월 월별 직장·재물·연애운까지.', '2027 신년운세 🧧 정미년 내 운은?', body, js, faq, [('2027 신년운세', '/2027')], og_title='2027 정미년, 내 운이 강한 달은? 🧧', kw='2027 신년운세,2027 운세,신년운세 무료,정미년 운세,2027 삼재')
