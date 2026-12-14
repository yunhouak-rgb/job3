from common import *
from p_main import BIRTH

BUY27 = 'https://www.latpeed.com/products/Ux_cu'
HASH27 = '236694ae69a89b01a41960dd8402aa8f71b22fbe442836e7012d16775a888d86'


def ny2027():
    body = f'''<p class="center" style="color:var(--sub);margin:-8px 0 0">생년월일만 넣으면 2027년 내 운이 강한 달을 알려 드려요</p>
<section class="card">{BIRTH.format(id='nb')}<div style="margin-top:14px"><button class="btn gold w" onclick="calc(true)">2027 신년운세 보기 🧧</button></div></section>
<div id="out"></div>
<section class="card prose"><h2 class="mt0">2027년은 어떤 해인가요?</h2>
<p>2027년은 <b>정미년(丁未年)</b>이에요. 천간 정(丁)은 촛불 같은 불(화), 지지 미(未)는 양을 뜻해서 ‘붉은 양의 해’라고 불러요. 사주에서 새해는 양력 1월 1일이 아니라 <b>입춘(2월 초)</b>에 바뀐다고 봐요.</p>
<h2>신년운세는 어떻게 풀어요?</h2>
<p>내 일간(태어난 날의 천간)과 2027년의 천간 정(丁), 그리고 매달 바뀌는 월의 천간이 어떤 관계인지 십신으로 읽어요. 예를 들어 일간이 임수인 사람에게 정화는 ‘정재’라서 차곡차곡 모으는 해로 풀어요. 달마다 직장·재물·연애·대인관계를 별점으로 보여 드려요.</p>
<h2>2027년 삼재띠는?</h2>
<p>삼재는 띠별로 9년 주기에 3년씩 돌아온다고 보는 전통 개념이에요. 2025년(사년)에 들어온 돼지·토끼·양띠의 삼재가 2027년(미년)에 끝나는 해, 곧 <b>날삼재</b>예요.</p>
<table class="t"><tr><th>띠</th><th>2027년 미(未)와의 관계</th></tr>
<tr><td>🐴 말띠</td><td>육합(오미합) — 협력과 인연에 힘이 붙어요</td></tr>
<tr><td>🐰 토끼·🐷 돼지띠</td><td>삼합(해묘미) — 사람 운이 붙어요 · 날삼재</td></tr>
<tr><td>🐑 양띠</td><td>본명년 — 자기 띠의 해 · 날삼재</td></tr>
<tr><td>🐮 소띠</td><td>충(축미충) — 이동·변화가 큰 흐름</td></tr>
<tr><td>🐭 쥐띠</td><td>원진(자미) — 가까운 사이 오해를 조심</td></tr></table></section>'''
    faq = [('2027년 신년운세는 언제부터 적용되나요?', '사주에서는 입춘(2027년 2월 4일 무렵)부터 정미년으로 봐요. 월운도 절기를 기준으로 바뀌어서 양력 날짜와 며칠 차이가 날 수 있어요.'),
           ('무료로 어디까지 볼 수 있나요?', '내 일주, 2027년 한 해 총평, 띠와 2027년의 관계, 1~3월 월별 운세는 무료예요. 친구에게 공유하면 4월도 열려요.'),
           ('12개월 전체는 어떻게 보나요?', '1회 결제로 12개월 월별 운세와 직장·재물·연애운 좋은 달, 조심할 달 요약을 볼 수 있어요. 결제 후 받은 이용 코드를 넣으면 바로 열려요.'),
           ('가족 운세도 볼 수 있나요?', '네. 이용 코드를 넣은 기기에서는 생년월일만 바꿔 넣으면 가족의 12개월 운세도 볼 수 있어요.')]
    js = r'''<script>
var BUY_URL='%BUY%',CODE_HASHES=['%HASH%'],LAST=null;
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
var MONTHS=[[1,7,1],[2,8,2],[3,9,3],[4,0,4],[5,1,5],[6,2,6],[7,3,7],[8,4,8],[9,5,9],[10,6,10],[11,7,11],[12,8,0]];
var AX=['직장','재물','연애','대인'];
function stars(n){return '★★★★★'.slice(0,n)+'☆☆☆☆☆'.slice(0,5-n);}
function unlocked(){return CODE_HASHES.indexOf(MG.load('nf27-unlock'))>=0;}
async function applyCode(v){var c=(v||(MG.$('code')&&MG.$('code').value)||'').trim().toUpperCase();if(!c)return;var h=await MG.hash(c);
 if(CODE_HASHES.indexOf(h)>=0){MG.save('nf27-unlock',h);MG.ev('mg27_unlock');calc();}else{var m=MG.$('cmsg');if(m)m.textContent='코드를 다시 확인해 주세요.';}}
function gz(r){return MG.S[r[1]]+MG.B[r[2]]+'('+MG.HS[r[1]]+MG.HB[r[2]]+')';}
function axes(t){return '<div style="display:grid;grid-template-columns:1fr 1fr;gap:0 12px;font-size:.84rem;margin:4px 0">'+AX.map(function(a,i){return '<span>'+a+' <span style="color:#ffae3b;letter-spacing:-1px">'+stars(TG[t][1][i])+'</span></span>';}).join('')+'</div>';}
function full(r,t,tag){var g=TG[t];return '<div class="month"><div class="h">2027년 '+r[0]+'월 · '+gz(r)+(tag?' <span class="badge mint">'+tag+'</span>':'')+'</div><b>'+g[0]+' — '+g[2]+'</b>'+axes(t)+'<div style="font-size:.9rem">'+g[3]+'</div></div>';}
function lockr(r,t){return '<div class="lock"><span>2027년 '+r[0]+'월 · '+MG.S[r[1]]+MG.B[r[2]]+' · <b>'+TG[t][0]+'</b></span><span>🔒</span></div>';}
function pick(rows,ax){return rows.filter(function(x){return TG[x[1]][1][ax]>=4;}).sort(function(a,b){return TG[b[1]][1][ax]-TG[a[1]][1][ax];}).slice(0,3).map(function(x){return x[0][0]+'월';});}
function calc(scroll){
 var v=MG.$('nb').value,p=MG.parse(v),out=MG.$('out');if(!p){if(scroll)alert('생년월일을 넣어 주세요');return;}
 var late=MG.$('nbLate').checked;MG.rememberBirth(v,late);
 var idx=MG.dayIdx(p[0],p[1],p[2],late),st=idx%10,br=idx%12;LAST=st;
 var yt=MG.ten(st,3),rows=MONTHS.map(function(r){return [r,MG.ten(st,r[1])];}),nm=MG.ilju(st,br);
 var html='<div class="card fade"><div class="big"><span class="emo">'+MG.ANI[br][0]+'</span><small>나의 일주</small><b>'+nm+' · '+MG.animal(st,br)+'</b><div class="chips"><span class="chip">2027 = '+TG[yt][0]+'의 해</span></div></div>'
  +'<h3 style="margin-top:16px">🧧 2027 정미년 총평</h3><p>'+YEAR[yt]+'</p>';
 var zb=MG.zodiac(p[0],p[1],p[2]);
 var ZREL=['원진 — 가까운 사이 오해를 조심할 흐름','충(축미충) — 이동·변동이 큰 흐름','뚜렷한 합·충 없음 — 일간 흐름이 더 크게 작용','삼합(해묘미) — 사람 운이 붙는 흐름','뚜렷한 합·충 없음 — 무난한 흐름','방합(사오미) — 흐름을 타기 쉬운 해','육합(오미합) — 협력·인연에 힘이 붙는 흐름','본명년 — 자기 띠의 해','뚜렷한 합·충 없음 — 일간 흐름이 더 크게 작용','뚜렷한 합·충 없음 — 무난한 흐름','형·파 — 계획·약속이 어긋나기 쉬운 흐름','삼합(해묘미) — 사람을 통해 기회가 오는 흐름'];
 var sam=(zb===11||zb===3||zb===7)?' · <b>2027년 날삼재</b>':'';
 html+='<h3>'+MG.ANI[zb][0]+' '+MG.ANI[zb][1]+'띠 × 2027 양</h3><p>'+ZREL[zb]+sam+'</p><p class="note">띠는 입춘 기준이에요(2월 2일 이전 출생은 앞 해 띠, 2월 3~5일 출생은 그해 입춘 시각에 따라 다를 수 있어요).</p></div>';
 var shared=MG.load('nf27-shared')==='1';
 if(unlocked()){
  var q=[0,1,2,3].map(function(k){var s=0;rows.slice(k*3,k*3+3).forEach(function(x){s+=TG[x[1]][1].reduce(function(a,b){return a+b;},0);});return s;}),bq=q.indexOf(Math.max.apply(null,q));
  var cau=rows.filter(function(x){return x[1]==='geopjae';}).map(function(x){return x[0][0]+'월';}),talk=rows.filter(function(x){return x[1]==='sanggwan';}).map(function(x){return x[0][0]+'월';});
  html+='<div class="card"><h3>📅 2027년 월별 운세 (1~12월)</h3>'+rows.map(function(x){return full(x[0],x[1]);}).join('')+'</div>'
   +'<div class="card"><h3>🧭 2027년 한눈에 보기</h3><ul style="padding-left:18px;margin:0">'
   +'<li><b>직장운 좋은 달:</b> '+(pick(rows,0).join(', ')||'뚜렷한 달 없음')+'</li><li><b>재물운 좋은 달:</b> '+(pick(rows,1).join(', ')||'뚜렷한 달 없음')+'</li>'
   +'<li><b>연애운 좋은 달:</b> '+(pick(rows,2).join(', ')||'뚜렷한 달 없음')+'</li><li><b>사람 운 좋은 달:</b> '+(pick(rows,3).join(', ')||'—')+'</li>'
   +'<li><b>지출·큰 결정 조심할 달:</b> '+(cau.join(', ')||'없음')+'</li><li><b>말조심할 달:</b> '+(talk.join(', ')||'없음')+'</li>'
   +'<li><b>가장 힘이 실리는 분기:</b> '+(bq+1)+'분기('+(bq*3+1)+'~'+(bq*3+3)+'월)</li></ul></div>';
 }else{
  var open=function(i){return i<3||(shared&&i<4);},c={a:0,b:0,d:0};rows.forEach(function(x){var a=TG[x[1]][1];if(a[0]>=4)c.a++;if(a[1]>=4)c.b++;if(a[2]>=4)c.d++;});
  html+='<div class="card" id="pay"><h3>📅 '+nm+'의 2027 운세 달력</h3><div class="grid g3 center" style="grid-template-columns:repeat(3,1fr);margin:6px 0 10px"><div class="tile t-yel" style="padding:10px"><b>'+c.a+'개월</b><small>직장운 강한 달</small></div><div class="tile t-mint" style="padding:10px"><b>'+c.b+'개월</b><small>재물운 강한 달</small></div><div class="tile t-pink" style="padding:10px"><b>'+c.d+'개월</b><small>연애운 강한 달</small></div></div>'
   +'<p class="note">'+(shared?'1~4월':'1~3월')+'은 무료로 열어 두었어요.</p>'+rows.map(function(x,i){return open(i)?full(x[0],x[1],'무료'):lockr(x[0],x[1]);}).join('')+'</div>'
   +(shared?'':'<div class="card center"><b>친구에게 공유하면 4월을 바로 열어 드려요 💌</b><p class="note">카카오톡·인스타·문자 등 공유창으로 보내요. PC에서는 링크가 복사돼요.</p><button class="btn ghost w" onclick="shareUnlock()">공유하고 4월 열기</button></div>')
   +'<div class="pay"><h3>🔓 12개월 전체 달력 열기</h3><ul><li>📅 1~12월 직장·재물·연애·대인운 별점과 풀이</li><li>🧭 운이 좋은 달·조심할 달 타이밍 요약</li><li>📈 한 해 중 가장 힘이 실리는 분기</li><li>👨‍👩‍👧 같은 기기에서 가족 생일도 넣어 보기</li></ul>'
   +'<a class="btn gold w" href="'+BUY_URL+'" target="_blank" rel="noopener" onclick="MG.ev(\'mg27_buy_click\')">'+nm+' 12개월 전체 보기 →</a>'
   +'<div class="trust"><span>✓ 가입 없이 결제</span><span>✓ 결제 후 전용 코드로 바로 열림</span><span>1회 결제 4,900원</span></div>'
   +'<details style="margin-top:12px"><summary class="note" style="cursor:pointer">이미 구매했어요 (이용 코드 입력)</summary><div class="row" style="margin-top:8px"><input class="in" id="code" placeholder="이용 코드" style="flex:1"><button class="btn" onclick="applyCode()">열기</button></div><div id="cmsg" class="note"></div></details>'
   +'<p class="note">디지털 콘텐츠 특성상 이용 코드를 확인한 뒤에는 청약철회가 제한될 수 있어요.</p></div>';
  MG.ev('mg27_paywall_view');
 }
 html+='<p class="note" style="margin-top:12px">일간과 해·달 천간의 십신 관계로 풀이한 재미 콘텐츠이며 미래를 예측하지 않아요. 해는 입춘, 달은 절기를 경계로 바뀌어 양력 날짜와 며칠 차이가 날 수 있어요.</p>';
 out.innerHTML=html;if(scroll)out.scrollIntoView({behavior:'smooth'});
 var sb=MG.$('sticky');if(sb)sb.style.display=(!unlocked()&&MG.$('pay'))?'block':'none';
 MG.ev('mg27_calc',{year_god:yt});}
function shareUnlock(){MG.share('2027 정미년, 내 운이 강한 달은?','생년월일만 넣으면 2027년 월별 운세를 알려줘요 🧧',location.origin+'/2027',function(){MG.save('nf27-shared','1');MG.ev('mg27_share_unlock');calc();});}
document.addEventListener('DOMContentLoaded',function(){var q=new URLSearchParams(location.search).get('code');MG.fillBirth('nb','nbLate');if(q)applyCode(q);else if(MG.$('nb').value)calc(false);});
</script>
<div id="sticky"><a class="btn gold" href="#pay" onclick="MG.ev('mg27_sticky')">🔓 2027년 12개월 전체 보기</a></div>'''.replace('%BUY%', BUY27).replace('%HASH%', HASH27)
    return page('/2027', '2027 신년운세 무료 — 정미년 월별 운세 (생년월일) | 몽글운세', '2027 정미년 신년운세를 생년월일로 무료 확인. 내 일주로 보는 한 해 총평, 띠별 관계·삼재, 1~3월 월별 직장·재물·연애운까지.', '2027 신년운세 🧧 정미년 내 운은?', body, js, faq, [('2027 신년운세', '/2027')], og_title='2027 정미년, 내 운이 강한 달은? 🧧', kw='2027 신년운세,2027 운세,신년운세 무료,정미년 운세,2027 삼재')
