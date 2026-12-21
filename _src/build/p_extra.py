from common import *
from p_main import BIRTH, GENDER, IMG

ZN = ['쥐', '소', '호랑이', '토끼', '용', '뱀', '말', '양', '원숭이', '닭', '개', '돼지']
ZE = '🐭🐮🐯🐰🐲🐍🐴🐑🐵🐔🐶🐷'
LIUHE = [(0, 1), (2, 11), (3, 10), (4, 9), (5, 8), (6, 7)]
WONJIN = [(0, 7), (1, 6), (2, 9), (3, 8), (4, 11), (5, 10)]
SANHE = [(8, 0, 4), (11, 3, 7), (2, 6, 10), (5, 9, 1)]


def rel(a, b):
    if a == b: return ('same', '같은 띠')
    if (a, b) in LIUHE or (b, a) in LIUHE: return ('liuhe', '육합')
    if (a + 6) % 12 == b: return ('chung', '충')
    if (a, b) in WONJIN or (b, a) in WONJIN: return ('wonjin', '원진')
    if any(a in g and b in g for g in SANHE): return ('sanhe', '삼합')
    return ('none', '무난')


def name_gunghap():
    body = f'''<div class="center" style="margin-top:-14px">{IMG('mg-love','hero-img','이름 궁합 몽글이')}<p style="color:var(--sub);margin:0">어릴 때 공책에 적던 그 이름 궁합, 획수 피라미드로 계산해 드려요</p></div>
<section class="card"><label class="f" for="na">💗 내 이름</label><input class="in" id="na" maxlength="5" placeholder="예: 김몽글">
<label class="f" for="nb">💙 상대 이름</label><input class="in" id="nb" maxlength="5" placeholder="예: 이구름">
<div style="margin-top:14px"><button class="btn w" onclick="run()">이름 궁합 보기 💞</button></div></section>
<div id="out"></div>
<section class="card prose"><h2 class="mt0">이름 궁합 계산법</h2>
<p>두 이름을 한 글자씩 번갈아 이어 붙여요(김몽글·이구름 → 김·이·몽·구·글·름). 글자마다 초성·중성·종성의 획수를 더해 숫자로 바꾼 뒤, 이웃한 두 숫자를 더해 일의 자리만 남기는 일을 두 자리가 남을 때까지 반복해요. 마지막 두 자리가 궁합 점수예요.</p>
<p>이어 붙이는 순서를 바꾸면 점수가 달라져서, 보통 ‘내가 상대를 좋아하는 마음’과 ‘상대가 나를 좋아하는 마음’으로 나눠 읽어요.</p>
<table class="t"><tr><th>자음</th><th>획수</th><th>모음</th><th>획수</th></tr><tr><td>ㄱ ㄴ ㅅ</td><td>2</td><td>ㅡ ㅣ</td><td>1</td></tr><tr><td>ㄷ ㅈ ㅋ ㅎ</td><td>3</td><td>ㅏ ㅓ ㅗ ㅜ ㅢ</td><td>2</td></tr><tr><td>ㅁ ㅂ ㅊ ㅌ ㅍ</td><td>4</td><td>ㅐ ㅔ ㅑ ㅕ ㅛ ㅠ ㅚ ㅟ</td><td>3</td></tr><tr><td>ㄹ</td><td>5</td><td>ㅒ ㅖ ㅘ ㅝ</td><td>4</td></tr><tr><td>ㅇ</td><td>1</td><td>ㅙ ㅞ</td><td>5</td></tr></table>
<p class="note">획수 기준은 계산기마다 조금씩 달라 같은 이름이라도 사이트마다 점수가 다를 수 있어요. 재미로만 봐 주세요.</p></section>'''
    faq = [('이름 궁합은 어떻게 계산하나요?', '두 이름을 한 글자씩 번갈아 놓고 글자별 획수를 적은 뒤, 이웃한 두 수를 더해 일의 자리만 남기는 과정을 두 자리가 남을 때까지 반복해요.'),
           ('왜 점수가 두 개 나오나요?', '이름을 이어 붙이는 순서(내 이름 먼저/상대 이름 먼저)에 따라 숫자 배열이 달라지기 때문이에요.'),
           ('이름 궁합이 낮으면 안 맞는 건가요?', '아니에요. 한글 획수만 보는 놀이예요. 생년월일로 보는 사주 궁합도 함께 확인해 보세요.')]
    js = r'''<script>
var CH=[2,4,2,3,6,5,4,4,8,2,4,1,3,6,4,3,4,4,3],JU=[2,3,3,4,2,3,3,4,2,4,5,3,3,2,4,5,3,3,1,2,1],JO=[0,2,4,4,2,5,5,3,5,7,9,9,7,9,9,8,4,4,6,2,4,1,3,4,3,4,4,3];
function st(ch){var c=ch.charCodeAt(0)-0xAC00;if(c<0||c>11171)return null;return CH[Math.floor(c/588)]+JU[Math.floor((c%588)/28)]+JO[c%28];}
function calc(a,b){var s=[],n=Math.max(a.length,b.length);for(var i=0;i<n;i++){if(i<a.length)s.push(a[i]);if(i<b.length)s.push(b[i]);}
 var row=s.map(st);if(row.some(function(x){return x===null;}))return null;var rows=[row.slice()];
 while(row.length>2){var nx=[];for(var k=0;k<row.length-1;k++)nx.push((row[k]+row[k+1])%10);row=nx;rows.push(row);}
 return{score:row[0]*10+row[1],rows:rows,letters:s};}
function pyr(r){return '<div class="pyr">'+r.letters.join(' ')+'<br>'+r.rows.map(function(x,i){return i===r.rows.length-1?'<b>'+x.join(' ')+'</b>':x.join(' ');}).join('<br>')+'</div>';}
function msg(s){return s>=90?'운명 같은 사이 💖':s>=75?'서로 끌리는 사이 💗':s>=55?'알아 갈수록 좋은 사이 💛':s>=35?'천천히 맞춰 가는 사이 🧡':'친구로 시작하면 좋은 사이 🤍';}
function run(){var a=MG.$('na').value.trim().replace(/\s/g,''),b=MG.$('nb').value.trim().replace(/\s/g,'');if(!a||!b){alert('두 사람의 이름을 넣어 주세요');return;}
 var x=calc(a,b),y=calc(b,a);if(!x||!y){alert('한글 이름만 넣어 주세요');return;}
 window._r=[a,b,x.score,y.score];
 MG.$('out').innerHTML='<div class="card fade"><div class="big"><span class="emo">'+(x.score+y.score>=150?'💖':'💞')+'</span><small>'+a+' ♥ '+b+'</small><b>'+a+' → '+b+' '+x.score+'%</b><b style="font-size:1.3rem">'+b+' → '+a+' '+y.score+'%</b></div>'
 +'<p class="center" style="margin-top:12px"><b>'+msg(Math.round((x.score+y.score)/2))+'</b><br><span class="note">'+(x.score>y.score?a+' 님이 조금 더 마음을 쓰는 사이로 나왔어요.':x.score<y.score?b+' 님이 조금 더 마음을 쓰는 사이로 나왔어요.':'두 사람의 마음이 똑같이 나왔어요!')+'</span></p>'
 +pyr(x)+'<div class="row"><button class="btn share" style="flex:1" onclick="card()">📸 결과 카드 저장·공유</button><button class="btn ghost" style="flex:1" onclick="sh()">링크 보내기</button></div></div>'
 +'<div class="card"><h3>🔮 이름 말고 생일로 보면?</h3><p class="note">이름 궁합은 놀이, 사주 궁합은 두 사람의 기운이에요. 생년월일만 넣으면 끌림·다툼·2027년 흐름까지 볼 수 있어요.</p><a class="btn w" href="/gunghap" onclick="MG.ev(\'mg_name_to_gh\')">생년월일 궁합 보기 →</a></div>';
 MG.ev('mg_name_gh',{s:x.score});}
function card(){var r=window._r;MG.shareCard({img:'/img/mg-love.webp',kicker:'이름 궁합',title:r[0]+' ♥ '+r[1],sub:'획수로 본 우리 궁합',lines:[r[0]+' → '+r[1]+'  '+r[2]+'%',r[1]+' → '+r[0]+'  '+r[3]+'%',msg(Math.round((r[2]+r[3])/2))],path:'/name-gunghap'},'우리 이름 궁합 '+r[2]+'% 나왔어 ㅋㅋ','https://mongle-fortune.pages.dev/name-gunghap?from=share');}
function sh(){var r=window._r;MG.share('이름 궁합 '+r[2]+'%','우리 이름 궁합 '+r[2]+'% 나왔어 ㅋㅋ 너도 해 봐',location.origin+'/name-gunghap?from=share');MG.ev('mg_share',{page:'name'});}
</script>'''
    return page('/name-gunghap', '이름 궁합 테스트 — 획수로 보는 이름 궁합 계산기 | 몽글운세', '두 사람 이름만 넣으면 한글 획수 피라미드로 이름 궁합 점수를 계산해 드려요. 내가 좋아하는 마음, 상대가 좋아하는 마음까지 두 방향으로.', '이름 궁합 테스트 💞', body, js, faq, [('이름 궁합', '/name-gunghap')], og_title='우리 이름 궁합 몇 %일까? 💞', kw='이름 궁합,이름 궁합 테스트,이름 궁합 계산기,이름궁합')


def tti_table():
    head = '<tr><th></th>' + ''.join(f'<th>{ZE[i]}<br>{ZN[i]}</th>' for i in range(12)) + '</tr>'
    cls = {'liuhe': 'g', 'sanhe': 'g', 'chung': 'b', 'wonjin': 'c', 'same': '', 'none': ''}
    rows = ''.join('<tr><th>' + ZE[a] + ZN[a] + '</th>' + ''.join(f'<td class="{cls[rel(a, b)[0]]}">{rel(a, b)[1]}</td>' for b in range(12)) + '</tr>' for a in range(12))
    best = ''.join(f'<tr><td>{ZE[a]} {ZN[a]}띠</td><td>{", ".join(ZN[b] + "띠" for b in range(12) if rel(a, b)[0] in ("liuhe", "sanhe"))}</td><td>{", ".join(ZN[b] + "띠" for b in range(12) if rel(a, b)[0] in ("chung", "wonjin"))}</td></tr>' for a in range(12))
    body = f'''<div class="center" style="margin-top:-14px">{IMG('p-gh','hero-img','띠 궁합')}<p style="color:var(--sub);margin:0">12띠 궁합을 한눈에 — 육합·삼합·충·원진</p></div>
<section class="card"><h2 class="mt0">띠별 잘 맞는 띠·부딪히는 띠</h2><table class="t">{'<tr><th>띠</th><th>잘 맞는 띠(합)</th><th>부딪히기 쉬운 띠(충·원진)</th></tr>'}{best}</table></section>
<section class="card" style="overflow-x:auto"><h2 class="mt0">12띠 궁합표</h2><table class="gtable">{head}{rows}</table><p class="note">분홍=육합·삼합(잘 맞음), 회색=충(정반대), 노랑=원진(서운함이 쌓이기 쉬움)</p></section>
<section class="card"><h2 class="mt0">띠 궁합보다 정확하게</h2><p>띠는 태어난 해 하나만 봐요. 생년월일로 보는 사주 궁합은 두 사람의 일간 오행, 일지, 띠를 함께 봐서 같은 띠끼리도 결과가 달라요.</p><a class="btn w" href="/gunghap" onclick="MG.ev('mg_ttig_to_gh')">생년월일 궁합 점수 보기 →</a></section>
<section class="card prose"><h2 class="mt0">띠 궁합 용어</h2><ul><li><b>육합</b>: 둘이 짝을 이루는 사이(쥐–소, 호랑이–돼지, 토끼–개, 용–닭, 뱀–원숭이, 말–양)</li><li><b>삼합</b>: 세 띠가 한 팀이 되는 사이(원숭이·쥐·용 / 돼지·토끼·양 / 호랑이·말·개 / 뱀·닭·소)</li><li><b>충</b>: 정반대에서 부딪히는 사이(6살 차이)</li><li><b>원진</b>: 괜히 서운함이 쌓이기 쉬운 사이(쥐–양, 소–말, 호랑이–닭, 토끼–원숭이, 용–돼지, 뱀–개)</li></ul><p class="note">띠는 입춘 기준이에요. 재미로 참고해 주세요.</p></section>'''
    faq = [('띠 궁합이 가장 좋은 조합은?', '전통적으로 육합(짝을 이루는 두 띠)과 삼합(한 팀이 되는 세 띠)을 잘 맞는 궁합으로 봐요.'),
           ('띠 궁합이 나쁘면 헤어져야 하나요?', '아니에요. 띠는 운의 일부일 뿐이에요. 부딪히기 쉬운 지점을 알고 맞춰 가면 돼요.')]
    return page('/tti-gunghap', '띠 궁합표 — 12띠 잘 맞는 띠·안 맞는 띠 한눈에 | 몽글운세', '쥐띠부터 돼지띠까지 12띠 궁합표. 육합·삼합으로 잘 맞는 띠, 충·원진으로 부딪히기 쉬운 띠를 한눈에 확인하세요.', '띠 궁합표 🐭🐷', body, '', faq, [('띠 궁합표', '/tti-gunghap')], app=False, kw='띠 궁합,띠 궁합표,띠별 궁합,12띠 궁합')


def reunion():
    body = f'''<div class="center" style="margin-top:-14px">{IMG('mg-sleep','hero-img','재회운 몽글이')}<p style="color:var(--sub);margin:0">다시 연락이 닿기 쉬운 달, 사주로 짚어 볼까요</p></div>
<section class="card">{BIRTH.format(id='rb')}{GENDER.format(n='rg')}<label class="f" for="rx">그 사람 생년월일 (알면)</label><input class="in" type="date" id="rx">
<div style="margin-top:14px"><button class="btn w" onclick="run()">재회운 보기 🌙</button></div></section>
<div id="out"></div>
<section class="card prose"><h2 class="mt0">사주로 보는 재회운</h2><p>전통 명리에서 연인·배우자를 뜻하는 글자(여성은 관성, 남성은 재성)가 들어오는 달, 그리고 내 일지와 그달 지지가 <b>육합</b>을 이루는 달을 마음이 다시 이어지기 쉬운 흐름으로 봐요. 반대로 <b>충·원진</b>이 드는 달은 감정이 부딪히기 쉬워 연락을 서두르지 않는 편이 좋다고 풀어요.</p>
<p>그 사람의 생년월일을 알면 두 사람의 일간 오행 관계도 함께 짚어 드려요. 재회운은 재미로 보는 풀이예요. 상대의 마음과 결정을 존중해 주세요.</p></section>'''
    faq = [('재회운은 어떻게 계산하나요?', '내 일주와 2027년 각 달의 천간·지지 관계를 보고, 연인을 뜻하는 글자나 일지와의 합이 드는 달을 재회 흐름이 있는 달로 짚어요.'),
           ('재회운이 낮게 나오면?', '흐름일 뿐이에요. 무엇보다 상대의 뜻을 존중하는 게 먼저예요.')]
    js = r'''<script>
function run(){var v=MG.$('rb').value,p=MG.parse(v);if(!p){alert('생년월일을 넣어 주세요');return;}MG.rememberBirth(v,MG.$('rbLate').checked);
 var g=(document.querySelector('input[name=rg]:checked')||{}).value||'f',i=MG.dayIdx(p[0],p[1],p[2],MG.$('rbLate').checked),st=i%10,br=i%12,sp=g==='m'?['pyeonjae','jeongjae']:['pyeongwan','jeonggwan'];
 var ms=MG.M27.map(function(m){var t=MG.ten(st,m[1]),r=MG.brRel(br,m[2]),s=(sp.indexOf(t)>=0?2:0)+(r==='liuhe'?2:r==='sanhe'?1:r==='chung'?-2:r==='wonjin'?-1:0);return{m:m[0],s:s};});
 var good=ms.filter(function(x){return x.s>=2;}),bad=ms.filter(function(x){return x.s<0;}),q=MG.parse(MG.$('rx').value),ex='';
 if(q){var j=MG.dayIdx(q[0],q[1],q[2],false),a=MG.el(st),b=MG.el(j%10);ex=a===b?'같은 오행이라 서로를 잘 알지만 고집이 부딪히기 쉬웠던 사이예요.':(a+1)%5===b||(b+1)%5===a?'오행이 서로 살려 주는 상생 관계예요. 다시 이어질 여지가 있는 흐름으로 봐요.':'오행이 서로 누르는 상극 관계라, 다시 만난다면 예전과 다른 방식이 필요해요.';}
 var h='<div class="card fade"><div class="big">'+MG.img('mg-sleep','res-img')+'<small>'+MG.ilju(st,br)+'</small><b>2027 재회 흐름이 있는 달 '+good.length+'개</b></div>'+(ex?'<p style="margin-top:12px"><b>두 사람의 관계</b> — '+ex+'</p>':'')+'<p class="note">재회 흐름 달과 연락을 서두르지 않을 달은 아래 리포트에서 달별로 확인할 수 있어요.</p></div>';
 if(MG.unlocked('love27')){h+='<div class="card"><h3>🌙 2027 재회 타이밍</h3><p><b>연락이 닿기 쉬운 달:</b> '+(good.map(function(x){return x.m+'월';}).join(', ')||'뚜렷한 달 없음')+'<br><b>연락을 서두르지 않을 달:</b> '+(bad.map(function(x){return x.m+'월';}).join(', ')||'없음')+'</p><a class="btn ghost w" href="/love">연애·결혼운 전체 보기 →</a></div>';}
 else{h+=MG.payBox('love27',{kicker:'✦ '+MG.ilju(st,br)+' 전용',title:'재회 타이밍이 담긴 2027 연애·결혼운',items:['🌙 재회 연락이 닿기 쉬운 달','⚠️ 연락을 서두르지 않을 달','💘 2027년 월별 연애운 별점과 풀이','💍 결혼 이야기 진전 달 · 잘 맞는 상대'],cta:'재회 타이밍 보기'});MG.sticky('🌙 재회 흐름 달 '+good.length+'개, 언제인지 보기');}
 MG.$('out').innerHTML=h;MG.$('out').scrollIntoView({behavior:'smooth'});MG.ev('mg_reunion',{n:good.length});}
document.addEventListener('DOMContentLoaded',async function(){await MG.codeFromUrl();MG.fillBirth('rb','rbLate');});
</script>'''
    return page('/reunion', '재회운 사주 무료 — 2027년 다시 연락 닿기 쉬운 달 | 몽글운세', '생년월일로 무료로 보는 재회운. 2027년 연인을 뜻하는 글자와 일지 합으로 다시 연락이 닿기 쉬운 달을 짚어 드려요. 그 사람 생일을 알면 두 사람의 관계도 함께.', '재회운 🌙 다시 이어질까?', body, js, faq, [('재회운', '/reunion')], kw='재회운,재회운 사주,재회운 사주 무료,재회 시기')


PL_Q = [
 ['조선시대에 눈을 떴다! 가장 먼저 한 일은?', [['궁궐 구경부터 간다', 'king'], ['칼부터 찾는다', 'general'], ['서책을 펼친다', 'scholar'], ['장터로 달려간다', 'merchant']]],
 ['친구가 아프다고 한다. 나는?', [['직접 약초를 달인다', 'doctor'], ['맛있는 국밥을 끓여 준다', 'innkeeper'], ['좋은 의원을 소개한다', 'merchant'], ['괜찮아질 거라 시를 써 준다', 'painter']]],
 ['마을에 도둑이 들었다!', [['내가 잡는다, 출동!', 'police'], ['군사를 모아 작전을 짠다', 'general'], ['모두를 모아 규칙을 정한다', 'king'], ['도둑 얼굴을 그려 붙인다', 'painter']]],
 ['쉬는 날 하는 일은?', [['산수화 그리기', 'painter'], ['책 읽고 토론하기', 'scholar'], ['주막에서 사람 구경', 'innkeeper'], ['다음 장사 계획 세우기', 'merchant']]],
 ['내가 가장 자신 있는 것은?', [['사람을 이끄는 힘', 'king'], ['꼼꼼한 손재주', 'doctor'], ['체력과 용기', 'police'], ['말솜씨와 흥정', 'merchant']]],
 ['장터에서 산 물건은?', [['귀한 약재', 'doctor'], ['좋은 붓과 먹', 'scholar'], ['든든한 고기 한 근', 'innkeeper'], ['튼튼한 신발', 'police']]],
 ['큰 시험(과거)이 열렸다!', [['당연히 장원 급제 도전', 'scholar'], ['무과로 간다', 'general'], ['시험보다 그림이 좋다', 'painter'], ['시험장 앞에서 떡을 판다', 'innkeeper']]],
 ['마지막 소원 하나를 빈다면?', [['나라가 평안하기를', 'king'], ['아픈 사람이 없기를', 'doctor'], ['모두가 배부르기를', 'innkeeper'], ['전국을 누비며 살기를', 'merchant']]],
 ['나를 한마디로 표현하면?', [['든든한 방패', 'general'], ['정의의 사도', 'police'], ['감성 장인', 'painter'], ['타고난 리더', 'king']]],
 ['친구들이 나를 찾을 때는?', [['고민 상담할 때', 'doctor'], ['싸움 말릴 때', 'police'], ['재밌는 일 꾸밀 때', 'merchant'], ['공부 모르는 거 물어볼 때', 'scholar']]],
]
PL_R = {
 'king': ['👑', '임금', '사람을 모으고 이끄는 리더의 기운이에요. 큰 그림을 보고 책임지는 걸 두려워하지 않아요. 가끔은 혼자 다 짊어지지 말고 기대도 괜찮아요.', 'pl-king'],
 'general': ['🛡️', '장군', '위기에 강하고 의리가 두터운 사람이에요. 내 사람을 지키는 일이라면 앞장서요. 쉬는 법도 배워 두면 더 오래 빛나요.', 'pl-general'],
 'scholar': ['📜', '선비', '배우고 생각하는 걸 즐기는 지혜형이에요. 말 한마디에 무게가 있어 사람들이 조언을 구하러 와요.', 'pl-scholar'],
 'doctor': ['🌿', '의원', '남의 아픔을 먼저 알아채는 따뜻한 사람이에요. 섬세하고 손재주가 좋아요. 내 몸과 마음도 꼭 챙겨 주세요.', 'pl-doctor'],
 'painter': ['🎨', '화원(화가)', '감성과 상상력이 넘치는 예술가 기운이에요. 평범한 것도 특별하게 보는 눈이 있어요.', 'pl-painter'],
 'innkeeper': ['🍲', '주막 주인', '사람을 편하게 해 주는 분위기 메이커예요. 정이 많고 손이 커서 주변에 늘 사람이 모여요.', 'pl-innkeeper'],
 'merchant': ['🎒', '보부상', '어디든 길을 만드는 행동파예요. 말솜씨와 감각으로 기회를 잡는 데 능해요.', 'pl-merchant'],
 'police': ['⚔️', '포졸', '정의감이 넘치고 몸이 먼저 움직이는 사람이에요. 불의를 보면 못 참아요. 든든한 우리 동네 지킴이!', 'pl-police'],
}


def past_life():
    qj = json.dumps(PL_Q, ensure_ascii=False)
    rj = json.dumps(PL_R, ensure_ascii=False)
    body = f'''<section class="card" id="box"><div class="center">{IMG('pl-king','hero-img','조선시대 전생')}<p>질문 10개로 알아보는 나의 조선시대 전생!<br>임금일까, 장군일까, 주막 주인일까?</p><button class="btn w" onclick="start()">전생 테스트 시작하기</button><p class="note">전체 10문항 · 약 1분</p></div></section>
<section class="card prose"><h2 class="mt0">조선시대 전생 테스트 결과 8가지</h2><p>임금, 장군, 선비, 의원, 화원, 주막 주인, 보부상, 포졸 중 하나가 나와요. 결과를 친구에게 보내면 서로의 전생을 비교해 볼 수 있어요. 재미로 즐기는 심리테스트예요.</p></section>'''
    faq = [('전생 테스트는 몇 문항인가요?', '전체 10문항이고 1분 정도 걸려요.'), ('결과는 몇 가지인가요?', '조선시대 직업 8가지 중 하나가 나와요.')]
    js = r'''<script>
var Q=%Q%,R=%R%,i=0,sc={};
function start(){i=0;sc={};MG.ev('mg_pl_start');q();}
function q(){var x=Q[i];MG.$('box').innerHTML='<div class="fade"><div class="note">'+(i+1)+' / '+Q.length+'</div><div class="prog"><i style="width:'+(i/Q.length*100)+'%"></i></div><div class="q"><div class="qt">'+x[0]+'</div>'+x[1].map(function(o){return '<button class="opt" onclick="ans(\''+o[1]+'\')">'+o[0]+'</button>';}).join('')+'</div></div>';}
function ans(k){sc[k]=(sc[k]||0)+1;i++;if(i<Q.length)q();else{var best=Object.keys(sc).sort(function(a,b){return sc[b]-sc[a];})[0];history.replaceState(null,'','?r='+best);show(best,true);}}
function show(k,mine){var r=R[k];if(!r)return;
 MG.$('box').innerHTML='<div class="fade">'+(mine?'':'<p class="center note">친구의 전생이에요 👀</p>')+'<div class="big">'+MG.img(r[3],'res-img',r[1])+'<small>'+(mine?'나의':'친구의')+' 조선시대 전생은</small><b>'+r[0]+' '+r[1]+'</b></div><p style="margin-top:14px">'+r[2]+'</p>'
 +(mine?'<div class="row"><button class="btn share" style="flex:1" onclick="card(\''+k+'\')">📸 결과 카드 저장·공유</button><button class="btn ghost" style="flex:1" onclick="sh(\''+k+'\')">링크 보내기</button></div>':'<button class="btn w" onclick="start()">나도 전생 보기</button>')
 +'<div class="card" style="margin-top:14px"><h3>전생 말고 이번 생 2027년은?</h3><div class="grid"><a class="tile t-yel" href="/2027" onclick="MG.ev(\'mg_pl_to\',{p:\'ny27\'})">'+MG.img('p-ny27','tile-img')+'<b>2027 신년운세</b><small>1~3월 무료</small></a><a class="tile t-pink" href="/bujeok" onclick="MG.ev(\'mg_pl_to\',{p:\'bj\'})">'+MG.img('mg-bok','tile-img')+'<b>행운 부적</b><small>무료 배경화면</small></a></div></div></div>';
 if(mine)MG.ev('mg_pl_done',{r:k});}
function card(k){var r=R[k];MG.shareCard({img:'/img/'+r[3]+'.webp',kicker:'조선시대 전생 테스트',title:r[0]+' '+r[1],sub:'나의 전생은…',lines:[r[2].split('. ')[0]+'.'],path:'/test/past-life'},'내 전생 '+r[1]+'이래 ㅋㅋ','https://mongle-fortune.pages.dev/test/past-life?r='+k);}
function sh(k){MG.share('나의 조선시대 전생은 '+R[k][1],'내 전생 '+R[k][1]+'이래 ㅋㅋ 너는?',location.origin+'/test/past-life?r='+k);MG.ev('mg_share',{page:'pastlife',r:k});}
document.addEventListener('DOMContentLoaded',function(){var r=new URLSearchParams(location.search).get('r');if(r&&R[r])show(r,false);});
</script>'''.replace('%Q%', qj).replace('%R%', rj)
    return page('/test/past-life', '조선시대 전생 테스트 — 나의 전생은 임금? 장군? | 몽글운세', '10문항으로 알아보는 나의 조선시대 전생. 임금·장군·선비·의원·화원·주막 주인·보부상·포졸 중 나는 누구였을까?', '조선시대 전생 테스트 👑', body, js, faq, [('테스트', '/test/love-animal'), ('전생 테스트', '/test/past-life')], og_title='나의 조선시대 전생은? 👑', kw='전생 테스트,조선시대 전생 테스트,나의 전생 테스트,심리테스트')


def pages():
    return {'name-gunghap.html': name_gunghap(), 'tti-gunghap.html': tti_table(), 'reunion.html': reunion(), 'test/past-life.html': past_life()}
