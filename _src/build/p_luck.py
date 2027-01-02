from common import *
from p_main import IMG

CSS = '''<style>.lk-b{display:flex;gap:8px}.lk-b input{flex:1;min-width:0;font-size:1.2rem}.lk-b select{width:128px}.lk-p{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}.lk-p button{padding:14px 4px;border-radius:14px;border:2px solid var(--line);background:#fff;font:700 1rem Pretendard,sans-serif;color:var(--ink);cursor:pointer}.lk-p button.on{border-color:#c4472f;background:#fbe6df;color:#c4472f}
.lk-d{display:flex;align-items:center;gap:12px;padding:12px;border:1px solid var(--line);border-radius:16px;margin:8px 0;background:#fffdf8}.lk-d .dd{flex:none;width:92px;text-align:center;font-weight:800;font-size:1.3rem;line-height:1.25;color:#2f4268}.lk-d .dd small{display:block;font-size:.85rem;color:var(--sub)}.lk-d .r{color:#c4472f}.lk-d p{margin:0;font-size:1rem}
.lk-m{display:flex;gap:6px;overflow-x:auto;padding:4px 0 8px}.lk-m button{flex:none;min-width:58px;padding:10px 8px;border-radius:999px;border:1px solid var(--line);background:#fff;font:700 1rem Pretendard,sans-serif;color:var(--ink);cursor:pointer}.lk-m button.on{background:#33466b;color:#fff}.lk-x{background:#f3eee5;border-radius:14px;padding:12px 14px;margin:10px 0;font-size:1rem}
.dw-g{display:flex;align-items:flex-end;gap:5px;height:190px;margin:14px 0 4px}.dw-g div{flex:1;text-align:center;font-size:.8rem;color:var(--sub);min-width:0}.dw-g i{display:block;border-radius:8px 8px 3px 3px;margin-bottom:4px}.dw-g .now{color:#c4472f;font-weight:800}
.dw{border:1px solid var(--line);border-radius:18px;padding:16px;margin:12px 0;background:#fffdf8}.dw.now{border:3px solid #c4472f}.dw h3{margin:2px 0 6px;color:#2f4268;font-size:1.2rem}.dw p{margin:6px 0;font-size:1.05rem}.dw .y{font-weight:800;color:var(--sub);font-size:.95rem}.dw.lk{background:#f6f0e5}.dw.lk p{filter:blur(5px);user-select:none}.dw .do{background:#e6eee2;border-radius:12px;padding:8px 12px}.dw .no{background:#fbe6df;border-radius:12px;padding:8px 12px}</style>'''
JS = '<script src="/assets/mse.js"></script><script src="/assets/luck.js"></script><script src="/assets/report.js"></script>'


def good_day():
    body = f'''{CSS}<div class="center" style="margin-top:-14px">{IMG('tg-up','hero-img','날짜를 가리키는 호랭이')}<p style="color:var(--sub);margin:0">이사·계약·개업·결혼 날짜, 내 생일에 맞춰 골라 드려요</p></div>
<section class="card answer"><p><b>이사 택일은 손 없는 날만 보는 것이 아니에요.</b> 손 없는 날 가운데 내 띠, 태어난 날과 부딪히는 날을 빼고 짝이 맞는 날을 고르는 것이 기본이에요. 생일을 넣으면 이번 달 좋은 날 3개와 피할 날을 무료로 바로 보여 드려요.</p></section>
<section class="card"><h2 class="mt0">어떤 날을 잡으세요?</h2><div class="lk-p" id="pu"></div><div id="f1"></div>
<details style="margin-top:10px"><summary style="cursor:pointer;font-weight:700">함께 볼 사람 추가 (배우자·동업자)</summary><div id="f2"></div></details>
<label class="chk" style="font-size:1rem"><input type="checkbox" id="wk"> 주말·공휴일만 보기</label>
<div style="margin-top:14px"><button class="btn gold w" onclick="go(true)">좋은 날 보기</button></div><p class="note center" style="margin:10px 0 0">가입 없이 무료 · 입력한 생일은 이 기기에만 저장돼요</p></section>
<div id="out"></div>
<section class="card prose"><h2 class="mt0">이사 택일, 어떤 기준으로 고르나요?</h2>
<table class="t"><tr><th>기준</th><th>뜻</th><th>반영</th></tr><tr><td>손 없는 날</td><td>음력 끝자리가 9나 0인 날</td><td>이사·개업·결혼에서 점수를 더해요</td></tr><tr><td>충</td><td>내 띠나 태어난 날의 글자와 정면으로 부딪히는 날</td><td>후보에서 빼요</td></tr><tr><td>합</td><td>태어난 날과 짝이 되거나 한 팀이 되는 날</td><td>점수를 더해요</td></tr><tr><td>천을귀인</td><td>도와주는 사람이 든다고 보는 날</td><td>점수를 더해요</td></tr><tr><td>그날의 기운</td><td>계약은 문서, 개업은 돈 기운이 드는 날</td><td>하려는 일에 맞을 때 더해요</td></tr></table>
<h2>개업 날짜와 계약 날짜는 이사와 다른가요?</h2><p>네. 이사는 손 없는 날을 가장 크게 보고, 개업은 돈이 도는 기운(재성)과 먹을 복(식신)이 드는 날을 함께 봐요. 계약이나 도장 찍는 일은 문서 기운(인성)이 드는 날을 먼저 골라요. 그래서 같은 사람이라도 하려는 일에 따라 좋은 날이 달라져요.</p>
<h2>손 없는 날인데 나와 부딪히면 어떻게 하나요?</h2><p>전통 택일에서는 나와 부딪히는 날을 먼저 빼요. 이 도구도 손 없는 날이라도 내 띠나 태어난 날과 충이면 추천하지 않아요. 손 없는 날 전체 목록은 <a href="/son-eomneun-nal">2027 손없는날 달력</a>에서 볼 수 있어요.</p>
<p class="note">음력과 일진은 한국천문연구원 음양력 기준으로 계산했어요. 달의 경계는 절기를 따라요. 택일은 민속 풍습이고 재미로 보는 내용이에요. 잔금일, 가족 일정, 날씨 같은 실제 사정이 먼저예요. 수술, 출산, 투자, 소송 날짜는 이 도구로 정하지 마세요.</p></section>'''
    js = JS + r'''<script>
var PK=0,CM=Math.max(1,(function(){var t=MG.todayKST();return t[0]<2027?1:t[0]>2027?12:t[1];})()),SM=CM,PS=null,TX='';
MG.$('pu').innerHTML=LK.PU.map(function(p,i){return '<button type="button" class="'+(i?'':'on')+'" onclick="sp('+i+')">'+p[1]+'</button>';}).join('');
MG.$('f1').innerHTML=LK.form('b1','내 생년월일');MG.$('f2').innerHTML=LK.form('b2','함께 볼 사람 생년월일');LK.wire('b1');LK.wire('b2');
(function(){var v=(MG.load('lk-b1')||'').split('|');if(v[0]){MG.$('b1').value=v[0];MG.$('b1c').value=v[1]||'s';}else{var o=MG.load('mg-birth');if(o)MG.$('b1').value=o.replace(/-/g,'.');}})();
function sp(i){PK=i;document.querySelectorAll('#pu button').forEach(function(b,j){b.classList.toggle('on',j===i);});if(PS)draw();}
function go(ev){var a=LK.read('b1'),b=LK.read('b2',true);if(a.err||(b&&b.err)){alert(a.err||'함께 볼 사람: '+b.err);return;}
 MG.save('lk-b1',MG.$('b1').value+'|'+MG.$('b1c').value);PS=[LK.per(a.d)];TX=a.t+(b?' · 함께 '+b.t:'');PS[0].nm=MG.animal(PS[0].s,PS[0].b);if(b)PS.push(LK.per(b.d));
 if(ev)MG.ev('mg_gd_calc',{p:LK.PU[PK][0],two:b?1:0});draw();if(ev)MG.$('out').scrollIntoView({behavior:'smooth'});}
function row(z,i){var x=z.x,r=x.w===0||x.w===6||x.h;return '<div class="lk-d"><div class="dd '+(r?'r':'')+'">'+x.m+'/'+x.d+'<small>'+LK.W[x.w]+'요일</small></div><p><b>'+(i===0?'이 달의 첫 번째 · ':'')+(z.why.slice(0,2).join(', ')||'무난한 날')+'</b><br><span class="note" style="font-size:.9rem">'+x.k+'일 · 음력 '+x.l.m+'월 '+x.l.d+'일'+(x.son?' · 손 없는 날':'')+'</span></p></div>';}
function sm(m){SM=m;draw();}
function draw(){var U=MG.unlocked('gd'),pu=LK.PU[PK],wk=MG.$('wk').checked,open=U||SM===CM,a=LK.pick(PS,pu,SM,wk,3),av=LK.avoid(PS,SM),h='<section class="card fade"><h2 class="mt0">'+pu[1]+', 2027년 '+SM+'월</h2><p class="note" style="font-size:.9rem">'+TX+'</p><div class="lk-m">';
 for(var m=1;m<=12;m++)h+='<button type="button" class="'+(m===SM?'on':'')+'" onclick="sm('+m+')">'+m+'월'+(U||m===CM?'':' 🔒')+'</button>';h+='</div>';
 if(open){h+=a.length?a.map(row).join(''):'<div class="lk-x">조건에 맞는 날이 이 달에는 없어요.'+(wk?' "주말·공휴일만 보기"를 끄면 더 나와요.':' 옆 달을 눌러 보세요.')+'</div>';h+='<div class="lk-x"><b>피할 날</b> '+(av.length?av.map(function(x){return x.d+'일';}).join(', '):'없음')+'<br><span class="note">내 띠나 태어난 날과 부딪히는 날이에요.</span></div>';}
 else h+='<div class="lk-x"><b>'+SM+'월에는 추천할 날이 '+a.length+'개, 피할 날이 '+av.length+'개 있어요.</b><br>'+(a[0]?'첫 번째 날은 <b>'+LK.W[a[0].x.w]+'요일</b>이고, 이유는 "'+a[0].why[0]+'"이에요.':'')+'</div>';
 h+='</section>';
 if(U)h+='<section class="card"><h3>1년 치를 파일로 저장하기</h3><p>여섯 가지 일의 달별 좋은 날과 열두 달 달력, 모두 14쪽이에요. 글씨가 커서 인쇄해 두고 보기 좋아요.</p><button class="btn gold w" id="pb" onclick="pd()">좋은 날 달력 저장하기 (PDF)</button></section>';
 else h+='<div id="gate">'+MG.payBox('gd',{kicker:'2027년 1년 치',title:'열두 달, 여섯 가지 일의 좋은 날을 한 번에',cta:'1년 치 좋은 날 열기',items:['이사·계약·개업·결혼·모임·여행, 달마다 좋은 날 3개씩','내가 피할 날이 표시된 열두 달 달력','배우자나 동업자 생일까지 넣어 함께 맞는 날 찾기','글씨가 큰 PDF 14쪽 저장 · 생일을 바꿔 가족 것도 보기']})+'</div>';
 MG.$('out').innerHTML=h+MG.more('gd');MG.seen&&MG.seen(['gate']);}
async function pd(){var b=MG.$('pb'),o=b.textContent;b.disabled=true;try{var r=await LK.pdfDay(PS,TX,function(n,t){b.textContent='만드는 중… '+n+'/'+t+'쪽';});MG.viewer({title:'2027 내 좋은 날',btn:'좋은 날 달력 저장하기 (PDF)',main:{b:r.pdf,n:'2027-good-days.pdf'},files:r.pages.map(function(p,i){return {b:p,n:'2027-good-days-'+(i+1)+'.jpg'};})});}catch(e){alert('파일을 만들지 못했어요. 새로고침한 뒤 다시 눌러 주세요.');}b.disabled=false;b.textContent=o;}
MG.$('wk').onchange=function(){if(PS)draw();};
document.addEventListener('DOMContentLoaded',async function(){await MG.codeFromUrl();if(MG.$('b1').value.replace(/\D/g,'').length===8&&MG.load('lk-b1'))go(false);});
</script>'''
    faq = [('2027년 이사하기 좋은 날은 언제인가요?', '손 없는 날은 2027년에 68일이에요. 이 가운데 내 띠와 태어난 날에 부딪히지 않는 날을 고르면 돼요. 생일을 넣으면 달마다 나눠서 보여 드려요.'),
           ('개업 날짜 택일도 되나요?', '네. 개업·새 일을 고르면 손 없는 날과 함께 돈이 도는 기운이 드는 날을 골라 드려요.'),
           ('부부 두 사람 생일로 볼 수 있나요?', '함께 볼 사람을 추가하면 두 사람 모두와 부딪히지 않는 날만 골라요.'),
           ('음력 생일도 넣을 수 있나요?', '생일 옆 칸에서 음력이나 음력 윤달을 고르면 양력으로 바꿔 계산해요.')]
    return page('/good-day', '이사 택일 무료 — 2027 이사·개업·계약 좋은 날 | 운세보는 호랭이', '이사 택일을 무료로 해 보세요. 생일을 넣으면 손 없는 날 가운데 내 띠와 태어난 날에 맞는 이사·개업·계약·결혼 날짜와 피할 날을 골라 드려요.', '이사 택일, 내 좋은 날 찾기', body, js, faq, [('이사 택일', '/good-day')], kw='이사 택일,개업 택일,이사 날짜')


def daeun():
    body = f'''{CSS}<div class="center" style="margin-top:-14px">{IMG('tg-read','hero-img','책을 읽는 호랭이')}<p style="color:var(--sub);margin:0">지나온 10년들은 무료로, 앞으로의 길은 이어서</p></div>
<section class="card answer"><p><b>사주 대운은 10년마다 바뀌는 운의 큰 흐름이에요.</b> 생일과 성별을 넣으면 내 대운이 바뀌는 해와, 태어나서 지금까지 지나온 대운 풀이를 무료로 보여 드려요.</p></section>
<section class="card"><div id="f1"></div><label class="f" for="tm">태어난 시간 (모르면 비워 두세요)</label><input class="in" type="time" id="tm">
<label class="f">성별</label><div class="seg"><label><input type="radio" name="sx" value="f" checked><span>여성</span></label><label><input type="radio" name="sx" value="m"><span>남성</span></label></div>
<div style="margin-top:14px"><button class="btn gold w" onclick="go(true)">내 대운 보기</button></div><p class="note center" style="margin:10px 0 0">가입 없이 무료 · 입력한 생일은 이 기기에만 저장돼요</p></section>
<div id="out"></div>
<section class="card prose"><h2 class="mt0">대운 바뀌는 시기는 어떻게 정해지나요?</h2><p>태어난 날부터 가까운 절기까지의 날수를 3으로 나눈 만큼 나이를 먹었을 때 첫 대운이 시작돼요. 그 뒤로 10년마다 한 번씩 바뀌어요. 그래서 사람마다 바뀌는 해가 달라요.</p>
<h2>남자와 여자의 대운 방향이 다른가요?</h2><p>태어난 해의 음양과 성별에 따라 달력을 앞으로 가거나 거꾸로 가요. 같은 날 태어났어도 남녀의 대운 순서가 다른 이유예요.</p>
<h2>대운이 들어오는 징조가 있나요?</h2><p>대운이 바뀌는 앞뒤 1~2년에 이사, 직장, 사람 관계가 달라졌다고 말하는 사람이 많아요. 다만 과학으로 확인된 내용은 아니에요. 지나온 해를 떠올리며 견주어 보는 재미로 봐 주세요.</p>
<h2>좋은 대운과 나쁜 대운이 정해져 있나요?</h2><p>여기서는 나쁜 대운이라고 부르지 않고 "천천히 가는 때"라고 적어요. 힘이 실리는 때에 벌여 놓고, 천천히 가는 때에 정리하고 배우는 식으로 쓰면 돼요.</p>
<p class="note">대운 시작은 절기 시각으로 계산하고, 나이는 만 나이로 적었어요. 태어난 시간이 없으면 낮 12시로 계산해 몇 달 차이가 날 수 있어요. 반올림 방식에 따라 다른 만세력과 1년 차이가 나기도 해요. 여덟 글자 전체는 <a href="/manseryeok">만세력</a>에서 볼 수 있어요. 전통 풀이를 재미로 정리한 내용이에요.</p></section>'''
    js = JS + r'''<script>
var D=null,TX='';MG.$('f1').innerHTML=LK.form('b1','생년월일');LK.wire('b1');
(function(){var v=(MG.load('lk-b1')||'').split('|');if(v[0]){MG.$('b1').value=v[0];MG.$('b1c').value=v[1]||'s';}else{var o=MG.load('mg-birth');if(o)MG.$('b1').value=o.replace(/-/g,'.');}})();
var CC=['#aeb9cc','#e9c583','#e08a3c'];
function go(ev){var a=LK.read('b1');if(a.err){alert(a.err);return;}var t=MG.$('tm').value,ma=document.querySelector('input[name=sx]:checked').value==='m';MG.save('lk-b1',MG.$('b1').value+'|'+MG.$('b1c').value);MG.save('lk-sx',ma?'m':'f');MG.save('lk-tm',t||'');
 D=LK.daeun(a.d,ma,t?t.split(':').map(Number):null);TX=a.t+' · '+(ma?'남성':'여성');if(ev)MG.ev('mg_dw_calc',{t:t?1:0});draw();if(ev)MG.$('out').scrollIntoView({behavior:'smooth'});}
function one(g,i,U){var fu=i>=D.cur,now=i===D.cur,X=LK.DT[g.t],open=U||!fu||now,h='<div class="dw'+(now?' now':'')+(open?'':' lk')+'"><span class="y">'+g.y0+'~'+g.y1+'년 · 만 '+g.a0+'~'+(g.a0+10)+'세'+(now?' · <b style="color:#c4472f">지금</b>':'')+'</span>';
 if(!open)return h+'<h3>🔒 '+LK.LN[LK.lv(g.sc)]+'</h3><p>'+X[2]+'</p></div>';
 h+='<h3>'+X[0]+'</h3><p>'+(fu?X[2]:X[1])+' '+LK.ageTx(D,g,fu)+'</p>'+(LK.RT[g.rel]?'<p style="color:#8a5a1c;font-weight:700">'+LK.RT[g.rel]+'</p>':'');
 if(fu&&U)h+='<p class="do"><b>해볼 일</b> '+X[3]+'</p><p class="no"><b>조심할 일</b> '+X[4]+'</p>';return h+'</div>';}
function draw(){var U=MG.unlocked('dw'),A=D.a,nx=A[D.cur].y1,past=A.slice(1,D.cur),h='<section class="card fade"><h2 class="mt0">'+D.name+', 내 인생 대운</h2><p class="note" style="font-size:.9rem">'+TX+' · '+D.ilju+'</p><div class="big"><small>다음 대운이 바뀌는 해</small><b>'+nx+'년 무렵</b></div><div class="dw-g">';
 A.forEach(function(g,i){if(!g.t)return;var now=i===D.cur,op=U||i<=D.cur,hh=op?Math.max(24,Math.min(140,(g.sc-6)*14)):70;h+='<div class="'+(now?'now':'')+'"><i style="height:'+hh+'px;background:'+(now?'#c4472f':op?CC[LK.lv(g.sc)]:'#e4dccd')+'"></i>'+(now?'지금':op?g.a0+'세':'?')+'</div>';});
 h+='</div><p class="note center">막대가 높을수록 힘이 실리는 10년이에요</p></section><section class="card"><h2 class="mt0">지나온 길, 이랬나요?</h2>'+(past.length?past.map(function(g){return one(g,A.indexOf(g),U);}).join(''):'<p>아직 지나온 대운이 없어요.</p>')+(A[D.cur].t?one(A[D.cur],D.cur,U):'')+'</section>';
 var fut=A.slice(D.cur+1);
 h+='<section class="card"><h2 class="mt0">앞으로의 길</h2>'+fut.slice(0,U?9:2).map(function(g){return one(g,A.indexOf(g),U);}).join('');
 if(U){h+='</section><section class="card"><h2 class="mt0">2027~2036년, 해마다</h2>'+D.ys.map(function(y){var X=LK.YT[y.t];return '<div class="dw"><span class="y">'+y.y+' '+y.k+'년</span><h3>'+X[0]+'</h3><p class="do"><b>해볼 일</b> '+X[1]+'</p><p class="no"><b>조심할 일</b> '+X[2]+'</p>'+(LK.RT[y.rel]?'<p>'+LK.RT[y.rel]+'</p>':'')+'</div>';}).join('')+'</section><section class="card"><h3>파일로 저장하기</h3><p>인생 그래프, 10년씩 자세한 풀이, 앞으로 10년을 큰 글씨 PDF로 저장해요.</p><button class="btn gold w" id="pb" onclick="pd()">대운표 저장하기 (PDF)</button></section>';}
 else h+='</section><div id="gate">'+MG.payBox('dw',{kicker:'지나온 길이 비슷했다면',title:nx+'년에 바뀌는 다음 10년, 이어서 볼까요?',cta:'앞으로의 대운 열기',items:['앞으로 남은 10년씩의 풀이와 해볼 일·조심할 일','2027~2036년, 한 해씩 보는 10년표','인생에서 가장 힘이 실리는 때가 보이는 그래프','글씨가 큰 PDF 저장 · 생일을 바꿔 배우자·자녀 것도 보기']})+'</div>';
 MG.$('out').innerHTML=h+MG.more('dw',D.b[0]);MG.seen&&MG.seen(['gate']);}
async function pd(){var b=MG.$('pb'),o=b.textContent;b.disabled=true;try{var r=await LK.pdfDw(D,TX,function(n,t){b.textContent='만드는 중… '+n+'/'+t+'쪽';});MG.viewer({title:'내 인생 대운표',btn:'대운표 저장하기 (PDF)',main:{b:r.pdf,n:'my-daeun.pdf'},files:r.pages.map(function(p,i){return {b:p,n:'my-daeun-'+(i+1)+'.jpg'};})});}catch(e){alert('파일을 만들지 못했어요. 새로고침한 뒤 다시 눌러 주세요.');}b.disabled=false;b.textContent=o;}
document.addEventListener('DOMContentLoaded',async function(){await MG.codeFromUrl();if(MG.load('lk-sx')){var q=document.querySelector('input[name=sx][value='+MG.load('lk-sx')+']');if(q)q.checked=true;MG.$('tm').value=MG.load('lk-tm')||'';if(MG.$('b1').value.replace(/\D/g,'').length===8)go(false);}});
</script>'''
    faq = [('사주 대운은 몇 년마다 바뀌나요?', '10년마다 바뀌어요. 첫 대운이 시작되는 나이는 사람마다 1세에서 10세 사이로 달라요.'),
           ('대운 나이는 만 나이인가요?', '날수를 3으로 나눠 구하는 값이라 이 페이지에서는 만 나이와 연도를 함께 적었어요. 다른 만세력은 세는나이로 적는 곳도 있어요.'),
           ('태어난 시간을 몰라도 대운을 볼 수 있나요?', '볼 수 있어요. 시간을 비우면 낮 12시로 계산하고, 바뀌는 시점이 몇 달 정도 다를 수 있어요.')]
    return page('/daeun', '사주 대운 풀이 무료 — 대운 바뀌는 시기 계산 | 운세보는 호랭이', '사주 대운 풀이를 무료로 보세요. 생일만 넣으면 대운이 바뀌는 해와 지나온 10년 단위의 운을 그래프와 쉬운 말로 보여 드려요. 음력 생일도 됩니다.', '사주 대운, 내 인생 대운표', body, js, faq, [('사주 대운', '/daeun')], kw='사주 대운,대운 계산기,대운 바뀌는 시기')


def sample():
    im = ''.join(f'<img src="https://jobok.co.kr/latpeed-assets/unse/s{i:02d}.jpg" alt="상세 사주 리포트 견본 {i}쪽" width="910" height="1287" loading="{"eager" if i < 3 else "lazy"}" style="width:100%;height:auto;border-radius:14px;border:1px solid var(--line);margin:0 0 14px;display:block">' for i in range(1, 17))
    buy = '<div class="card center"><b style="font-size:1.15rem">내 생일로 쓴 리포트 받기</b><p>태어난 시간까지 넣어 한 사람 것만 씁니다. 3일 안에 이메일로 보냅니다.</p><a class="btn gold w" href="https://www.latpeed.com/products/lbxuM" target="_blank" rel="noopener" onclick="MG.ev(\'mg_buy_click\',{p:\'det\',from:\'sample%s\'})">신청하기 · 19,900원</a><p class="note" style="margin-bottom:0">결제하면 12개월 리포트, 좋은 날 찾기, 대운표는 바로 열려요</p></div>'
    body = f'''<section class="card answer"><p><b>가상 인물로 만든 견본이에요.</b> 1967년 5월 18일 오전 9시 10분에 태어난 여성을 예로 들어, 실제로 보내 드리는 분량 그대로 16쪽을 모두 공개해요. 실제 리포트는 신청한 사람의 사주로 새로 써요.</p></section>{buy % '_top'}{im}{buy % '_end'}<p class="center"><a href="https://jobok.co.kr/latpeed-assets/unse/sample.pdf" target="_blank" rel="noopener">견본 PDF 파일로 보기</a></p>'''
    return page('/sample', '상세 사주 리포트 견본 16쪽 | 운세보는 호랭이', '2027 상세 사주 리포트 견본입니다. 여덟 글자와 성향, 총운, 돈·일·가족, 열두 달, 대운까지 실제로 받는 16쪽을 미리 볼 수 있습니다.', '상세 사주 리포트 견본', body, "<script>MG.ev('mg_sample_view');</script>", None, [('호랭이 상점', '/shop'), ('견본', '/sample')], app=False).replace('<link rel="canonical"', '<meta name="robots" content="noindex,follow"><link rel="canonical"', 1)


def pages():
    return {'good-day.html': good_day(), 'daeun.html': daeun(), 'sample.html': sample()}
