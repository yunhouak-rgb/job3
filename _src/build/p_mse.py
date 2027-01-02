from common import *
from p_main import IMG

CSS = '''<style>.ms-t{width:100%;border-collapse:separate;border-spacing:6px;text-align:center}.ms-t td{border-radius:14px;padding:10px 2px;font-weight:700}
.ms-t .hj{font-size:30px;display:block;line-height:1.2}.ms-t small{display:block;font-size:12px;font-weight:500;opacity:.85}.ms-t th{font-size:13px;color:var(--sub);font-weight:600}
.e0{background:#dff3e4;color:#1d6b3a}.e1{background:#ffe1df;color:#b3261e}.e2{background:#fff1c9;color:#8a6200}.e3{background:#eceef2;color:#4a4f5c}.e4{background:#dde9ff;color:#1f4aa8}
.ebar{display:flex;align-items:center;gap:8px;margin:6px 0}.ebar b{width:28px}.ebar i{display:block;height:18px;border-radius:9px}.du{display:flex;gap:6px;overflow-x:auto;padding-bottom:6px}.du div{min-width:58px;text-align:center;border-radius:12px;padding:8px 2px;font-weight:700}
.du small{display:block;font-size:11px;font-weight:500}.rad{display:flex;gap:8px;flex-wrap:wrap;margin:6px 0 10px}.rad label{border:2px solid var(--line,#eee);border-radius:999px;padding:6px 14px;cursor:pointer}.rad input{margin-right:4px}
.row3{display:grid;grid-template-columns:1.3fr 1fr 1fr;gap:8px}</style>'''

FORM = '''<div class="rad"><label><input type="radio" name="cal" value="s" checked>양력</label><label><input type="radio" name="cal" value="l">음력</label><label id="lpw" style="display:none"><input type="checkbox" id="lp">윤달</label></div>
<div class="row3"><div><label class="f" for="yy">년</label><input class="in" id="yy" type="number" min="1930" max="2049" placeholder="1990" inputmode="numeric"></div><div><label class="f" for="mm">월</label><input class="in" id="mm" type="number" min="1" max="12" placeholder="5" inputmode="numeric"></div><div><label class="f" for="dd">일</label><input class="in" id="dd" type="number" min="1" max="31" placeholder="15" inputmode="numeric"></div></div>'''

ENGINE_UI = r'''<script src="/assets/mse.js"></script><script>
function $(i){return document.getElementById(i);}
document.querySelectorAll('input[name=cal]').forEach(function(r){r.onchange=function(){$('lpw').style.display=this.value==='l'?'':'none';};});
function readDate(){var y=+$('yy').value,m=+$('mm').value,d=+$('dd').value;if(!y||!m||!d){alert('생년월일을 입력해 주세요');return null;}
 if(y<1930||y>2049){alert('1930~2049년만 계산할 수 있어요');return null;}
 var lunar=document.querySelector('input[name=cal]:checked').value==='l';
 if(lunar){var r=MS.l2s(y,m,d,$('lp').checked);if(!r||r.err){alert(r?r.err:'날짜를 확인해 주세요');return null;}return {s:r,lunarIn:[y,m,d,$('lp').checked]};}
 var t=new Date(Date.UTC(y,m-1,d));if(t.getUTCMonth()!==m-1){alert('없는 날짜예요');return null;}return {s:[y,m,d]};}
function cell(p,lab,ss,isG){var e=isG?MS.ELG[p.s]:MS.ELZ[p.b],c=isG?MS.G[p.s]:MS.Z[p.b],k=isG?MS.GK[p.s]:MS.ZK[p.b];return '<td class="e'+e+'"><small>'+ss+'</small><span class="hj">'+c+'</span><small>'+k+' · '+MS.EL[e]+'</small></td>';}
function wd(y,m,d){return '일월화수목금토'[new Date(Date.UTC(y,m-1,d)).getUTCDay()];}
</script>'''

def mse():
    body = f'''{CSS}<div class="center" style="margin-top:-14px">{IMG('tg-fan','hero-img','만세력 호랭이')}<p style="color:var(--sub);margin:0">생년월일시만 넣으면 사주팔자 여덟 글자를 바로 뽑아 드려요</p></div>
<section class="card answer"><p><b>만세력</b>은 태어난 순간을 연·월·일·시의 간지(사주팔자)로 바꿔 주는 달력입니다. 운세보는 호랭이 만세력은 한국천문연구원 음양력 자료와 절기 시각을 기준으로 계산하며, 사주 여덟 글자·오행 분포·십신·대운까지 무료로 보여 줍니다.</p></section>
<section class="card"><h2 class="mt0">🗓 만세력 계산기</h2>{FORM}
<label class="f" for="tm">태어난 시간</label><input class="in" id="tm" type="time" value="12:00"><label style="display:block;margin:6px 0"><input type="checkbox" id="tu"> 시간 모름</label>
<div class="rad"><label><input type="radio" name="sx" value="m" checked>남자</label><label><input type="radio" name="sx" value="f">여자</label></div>
<button class="btn w" onclick="run()">만세력 보기 🔎</button><div id="out"></div></section>
<section class="card prose"><h2 class="mt0">만세력 보는 법</h2>
<p>만세력 결과는 오른쪽부터 <b>년주·월주·일주·시주</b> 순서로 읽습니다. 각 기둥 위 글자가 하늘의 기운인 천간, 아래 글자가 땅의 기운인 지지이고, 네 기둥의 여덟 글자를 합쳐 사주팔자라고 부릅니다.</p>
<table class="t"><tr><th>기둥</th><th>정하는 기준</th><th>바뀌는 시점</th></tr><tr><td>년주</td><td>태어난 해</td><td>입춘 시각 (2월 4일 무렵)</td></tr><tr><td>월주</td><td>태어난 달</td><td>매달 절기 시각 (입춘·경칩·청명…)</td></tr><tr><td>일주</td><td>태어난 날</td><td>자시 시작 (밤 11시 30분)</td></tr><tr><td>시주</td><td>태어난 시간</td><td>2시간마다 (자시 23:30~01:29 …)</td></tr></table>
<p>가장 많이 헷갈리는 부분은 <b>년주가 1월 1일이 아니라 입춘에 바뀐다</b>는 점입니다. 예를 들어 2027년 2월 3일에 태어났다면 아직 입춘 전이라 2026년 병오년 생으로 봅니다. 월주도 양력 1일이나 음력 1일이 아니라 절기 시각을 기준으로 바뀝니다.</p>
<h3>일간, 내 사주의 중심 글자</h3><p>일주의 위 글자(일간)가 사주에서 나를 뜻합니다. 만세력 결과의 작은 글씨(비견·식신·정재·정관·정인 등)는 각 글자가 나와 어떤 관계인지 보여 주는 십신입니다. 같은 기운이면 비견·겁재, 내가 낳는 기운이면 식신·상관, 내가 다스리는 기운이면 편재·정재, 나를 다스리는 기운이면 편관·정관, 나를 돕는 기운이면 편인·정인입니다.</p>
<h3>오행 분포 보는 법</h3><p>여덟 글자를 목·화·토·금·수 다섯 기운으로 나눠 세면 어떤 기운이 많고 적은지 보입니다. 한 기운이 지나치게 많거나 아예 없는 경우, 부족한 기운을 채우는 방향으로 이름이나 색, 생활 습관을 고르는 것이 전통적인 활용법입니다.</p>
<h3>대운이란?</h3><p>대운은 10년 단위로 바뀌는 운의 큰 흐름입니다. 월주에서 시작해 순서대로 나아가거나(순행) 거꾸로 가며(역행), 성별과 태어난 해의 음양으로 방향이 정해집니다. 대운이 시작되는 나이(대운수)는 태어난 날부터 가까운 절기까지의 날수를 3으로 나눠 구합니다.</p>
<p class="note">계산 기준: 한국천문연구원 음양력 자료, 절기 시각은 태양 황경 계산값(분 단위). 시주와 일주는 동경 127.5도 기준 자시(23:30) 경계를 씁니다. 1954~1961년 표준시(UTC+8:30)는 자동 반영하지만, 서머타임 시행 기간(1948~1960년, 1987~1988년 여름)에 태어났다면 출생 시각에서 1시간을 빼고 입력하세요. 대운수는 반올림 방식이라 다른 만세력과 1년 차이가 날 수 있습니다.</p></section>
<section class="card"><h2 class="mt0">만세력 다음엔</h2><div class="g4"><a class="tile t-pink" href="/saju">{IMG('tg-fan')}<b>사주 풀이</b><small>내 여덟 글자 해석</small></a><a class="tile t-mint" href="/lunar-converter">{IMG('tg-fan')}<b>음력 양력 변환</b><small>음력 생일 계산</small></a><a class="tile t-lav" href="/2027">{IMG('tg-bag')}<b>2027 신년운세</b><small>정미년 흐름</small></a><a class="tile t-yel" href="/column/60gapja">{IMG('tg-fan')}<b>60갑자 표</b><small>일주 찾기</small></a></div></section>'''
    js = ENGINE_UI + r'''<script>
function run(){var D=readDate();if(!D)return;var tu=$('tu').checked,t=($('tm').value||'12:00').split(':'),s=D.s;
 var r=MS.saju(s[0],s[1],s[2],+t[0],+t[1],!tu,document.querySelector('input[name=sx]:checked').value==='m');if(!r){alert('계산 범위를 벗어났어요');return;}
 var lab=['시주','일주','월주','년주'],top='',bot='',hd='';
 r.P.forEach(function(p,i){hd+='<th>'+lab[i]+'</th>';if(!p){top+='<td class="e3"><span class="hj">?</span><small>시간 모름</small></td>';bot+='<td class="e3"><span class="hj">?</span></td>';return;}top+=cell(p,lab[i],r.ss[i].s,true);bot+=cell(p,lab[i],r.ss[i].b,false);});
 var mx=Math.max.apply(null,r.cnt)||1,tot=r.cnt.reduce(function(a,b){return a+b;},0),col=['#3aa266','#e5534b','#d9a400','#8b93a3','#3b6fd8'],eb='';
 r.cnt.forEach(function(c,i){eb+='<div class="ebar"><b>'+MS.EL[i]+'</b><i style="width:'+(c?Math.max(8,c/mx*70):2)+'%;background:'+col[i]+'"></i><span>'+c+'개</span></div>';});
 var du='';r.du.forEach(function(g){du+='<div class="e'+MS.ELG[g.s]+'"><small>'+g.age+'세</small>'+g.h+'<small>'+g.k+'</small></div>';});
 var L=r.lunar,ls=L?L.y+'년 '+(L.leap?'윤':'')+L.m+'월 '+L.d+'일':'-';
 $('out').innerHTML='<div class="card fade" style="margin-top:14px"><h3 class="mt0">'+s[0]+'년 '+s[1]+'월 '+s[2]+'일('+wd(s[0],s[1],s[2])+')'+(tu?'':' '+$('tm').value)+' 생</h3>'
 +'<p class="note">음력 '+ls+' · '+r.sy+'년 '+r.P[3].k+'년 '+r.ani+'띠 · 일주 <b>'+r.P[1].h+'('+r.P[1].k+')</b></p>'
 +'<table class="ms-t"><tr>'+hd+'</tr><tr>'+top+'</tr><tr>'+bot+'</tr></table>'
 +'<h4>오행 분포 ('+tot+'글자)</h4>'+eb+'<h4>대운 ('+(r.fw?'순행':'역행')+' · 대운수 '+r.dnum+')</h4><div class="du">'+du+'</div>'
 +'<p class="note">태어난 달의 절기: '+r.cur[0]+' '+r.cur[1]+' ~ 다음 절기 '+r.nxt[0]+' '+r.nxt[1]+(r.off===510?' · 당시 표준시 UTC+8:30 적용':'')+'</p>'
 +'<a class="btn w" href="/saju" style="margin-top:8px">이 사주, 무슨 뜻인지 풀이 보기 →</a><a class="btn gold w" href="/daeun" style="margin-top:8px">내 대운, 지나온 길부터 풀어 보기 →</a></div>';
 try{MG.ev('mg_mse_run',{t:tu?0:1});}catch(e){}}
</script>'''
    faq = [('만세력이란 무엇인가요?', '태어난 연·월·일·시를 60갑자 간지로 바꿔 사주팔자 여덟 글자를 찾는 달력입니다.'),
           ('만세력에서 년주는 언제 바뀌나요?', '양력 1월 1일이나 설날이 아니라 입춘 시각에 바뀝니다. 2027년 입춘은 2월 4일 오전 10시 46분입니다.'),
           ('태어난 시간을 모르면 만세력을 볼 수 없나요?', '년주·월주·일주 여섯 글자는 볼 수 있습니다. 시주만 비워 두고 나머지로 오행과 십신을 확인하세요.'),
           ('만세력 앱마다 결과가 다른 이유는?', '자시 경계(23:00 또는 23:30), 서머타임 반영 여부, 대운수 계산 방식(반올림·내림)이 앱마다 달라서입니다.')]
    return page('/manseryeok', '만세력 무료 — 내 사주팔자 보기·만세력 계산기 (오행·대운) | 운세보는 호랭이', '무료 만세력 계산기. 생년월일시를 넣으면 사주팔자 여덟 글자, 오행 분포, 십신, 대운을 바로 보여 줍니다. 양력·음력·윤달 입력, 절기 시각 기준 년주·월주 계산, 만세력 보는 법까지.', '만세력 🗓 사주 계산기', body, js, faq, [('만세력', '/manseryeok')], og_title='내 사주 여덟 글자, 1초 만에 🗓', kw='무료 사주팔자 보기,사주팔자,만세력,만세력 무료,사주 만세력,만세력 계산기,만세력 보는 법,만세력 사주,무료 만세력', og_img='/img/og/manseryeok.jpg')


def lunar():
    body = f'''{CSS}<div class="center" style="margin-top:-14px">{IMG('tg-fan','hero-img','음력 변환 호랭이')}<p style="color:var(--sub);margin:0">음력 생일을 올해 양력 날짜로, 양력을 음력으로 바로 바꿔요</p></div>
<section class="card answer"><p><b>음력 양력 변환기</b>로 1930년부터 2049년까지 날짜를 바꿀 수 있습니다. 한국천문연구원 음양력 자료 기준이고, 윤달과 음력 생일의 올해·내년 양력 날짜, 그날의 일진(간지)과 띠까지 함께 보여 줍니다.</p></section>
<section class="card"><h2 class="mt0">🔁 음력 양력 변환</h2>{FORM}<button class="btn w" onclick="cv()">변환하기 🔁</button><div id="out"></div></section>
<section class="card prose"><h2 class="mt0">음력 생일, 왜 해마다 양력 날짜가 바뀔까?</h2>
<p>음력은 달이 차고 기우는 주기(약 29.5일)로 한 달을 정해 1년이 354일 정도입니다. 양력 1년(365일)보다 11일가량 짧아서, 같은 음력 생일도 양력으로는 해마다 앞당겨졌다가 윤달이 든 해를 지나면 다시 뒤로 밀립니다. 그래서 음력 생일을 쇠는 사람은 매년 양력 날짜를 새로 확인해야 합니다.</p>
<h3>윤달이란?</h3><p>음력과 양력의 차이가 쌓이는 것을 맞추기 위해 약 3년에 한 번 같은 달을 한 번 더 넣는데, 이를 윤달이라고 합니다. 윤달에 태어난 사람의 음력 생일은 해당 윤달이 없는 해에는 보통 같은 숫자의 평달로 쇱니다. 위 변환기에서 음력을 고르고 ‘윤달’에 체크하면 윤달 날짜도 바꿀 수 있습니다.</p>
<table class="t"><tr><th>구분</th><th>양력</th><th>음력</th></tr><tr><td>기준</td><td>지구가 해를 도는 주기</td><td>달이 차고 기우는 주기</td></tr><tr><td>1년 길이</td><td>365일 (윤년 366일)</td><td>약 354일 (윤달 든 해 약 384일)</td></tr><tr><td>쓰는 곳</td><td>일상 달력·공휴일</td><td>설날·추석·음력 생일·제사</td></tr></table>
<h3>음력 날짜와 사주</h3><p>사주를 볼 때 음력 생일을 그대로 쓰면 안 됩니다. 사주의 년주·월주는 음력 1일이 아니라 입춘과 절기 시각을 기준으로 바뀌기 때문입니다. 음력 생일만 알고 있다면 이 변환기로 양력 날짜를 확인한 뒤 <a href="/manseryeok">만세력</a>에 넣어 보세요.</p>
<p class="note">1930~2049년 한국천문연구원 음양력 기준. 같은 날짜라도 중국·대만 음력과 하루씩 다른 해가 있으니, 한국 기준이 필요할 때 이 변환기를 쓰세요.</p></section>
<section class="card"><h2 class="mt0">함께 보면 좋은 도구</h2><div class="g4"><a class="tile t-pink" href="/manseryeok">{IMG('tg-fan')}<b>만세력</b><small>사주 여덟 글자</small></a><a class="tile t-mint" href="/son-eomneun-nal">{IMG('tg-fan')}<b>2027 손없는날</b><small>이사 날짜</small></a><a class="tile t-lav" href="/calendar-2027">{IMG('tg-fan')}<b>2027 달력</b><small>공휴일·PDF</small></a><a class="tile t-yel" href="/2027">{IMG('tg-bag')}<b>2027 신년운세</b><small>무료</small></a></div></section>'''
    js = ENGINE_UI + r'''<script>
function cv(){var D=readDate();if(!D)return;var s=D.s,L=MS.s2l(s[0],s[1],s[2]),g=MS.gz(((MS.dn(s[0],s[1],s[2])+MS.off)%60+60)%60),h='';
 var age=(new Date().getFullYear())-s[0];
 h+='<div class="card fade" style="margin-top:14px">';
 if(D.lunarIn){var q=D.lunarIn;h+='<h3 class="mt0">음력 '+q[0]+'년 '+(q[3]?'윤':'')+q[1]+'월 '+q[2]+'일 → 양력 <b>'+s[0]+'년 '+s[1]+'월 '+s[2]+'일('+wd(s[0],s[1],s[2])+')</b></h3>';
  var now=new Date().getFullYear(),bd='';[now,now+1,now+2].forEach(function(y){var r=MS.l2s(y,q[1],q[2],false);if(r&&r.err&&q[2]===30)r=MS.l2s(y,q[1],29,false);if(r&&!r.err)bd+='<li>'+y+'년: <b>'+r[1]+'월 '+r[2]+'일('+wd(r[0],r[1],r[2])+')</b></li>';});
  h+='<p>음력 생일 '+q[1]+'월 '+q[2]+'일의 양력 날짜</p><ul>'+bd+'</ul>'+(q[2]===30?'<p class="note">음력 30일이 없는 해는 29일로 표시했어요.</p>':'');}
 else h+='<h3 class="mt0">양력 '+s[0]+'년 '+s[1]+'월 '+s[2]+'일('+wd(s[0],s[1],s[2])+') → 음력 <b>'+L.y+'년 '+(L.leap?'윤':'')+L.m+'월 '+L.d+'일</b></h3><p class="note">음력 '+L.m+'월은 '+(L.big?'큰달(30일)':'작은달(29일)')+'이에요.</p>';
 h+='<p>그날의 일진: <b>'+g.h+'('+g.k+')일</b></p><a class="btn w" href="/manseryeok">이 날짜로 만세력 보기 →</a></div>';$('out').innerHTML=h;try{MG.ev('mg_lunar_cv',{l:D.lunarIn?1:0});}catch(e){}}
</script>'''
    faq = [('음력 생일을 양력으로 바꾸려면?', '위 변환기에서 음력을 고르고 생일을 넣으면 올해·내년·내후년 양력 날짜를 한 번에 보여 줍니다.'),
           ('윤달 생일은 어떻게 쇠나요?', '윤달이 없는 해에는 보통 같은 숫자의 평달 날짜로 쇱니다.'),
           ('2027년 설날은 양력으로 며칠인가요?', '음력 2027년 1월 1일은 양력 2027년 2월 7일(일)입니다.')]
    return page('/lunar-converter', '음력 양력 변환기 — 음력 생일 양력 날짜 계산 (윤달 포함) | 운세보는 호랭이', '음력 양력 변환기. 음력 생일을 올해·내년 양력 날짜로, 양력을 음력으로 바로 바꿉니다. 윤달 지원, 한국천문연구원 음양력 기준(1930~2049), 그날의 일진까지.', '음력 양력 변환기 🔁', body, js, faq, [('음력 양력 변환', '/lunar-converter')], og_title='음력 생일, 올해는 며칠? 🔁', kw='음력 양력 변환,음력 양력 변환기,음력 변환,음력 생일 양력으로,음력 생일 계산기,양력 음력 변환', og_img='/img/og/lunar-converter.jpg')


def pages():
    return {'manseryeok.html': mse(), 'lunar-converter.html': lunar()}
