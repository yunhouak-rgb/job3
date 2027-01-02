from common import *
from p_main import IMG
from p_mse import CSS, FORM, ENGINE_UI

BK = '자축인묘진사오미신유술해'
ZN = ['쥐', '소', '호랑이', '토끼', '용', '뱀', '말', '양', '원숭이', '닭', '개', '돼지']
# 삼합 무리: (이름, 띠, 도화, 역마, 화개) — 지지 번호(자=0)
GR = [('신자진', [8, 0, 4], 9, 2, 4), ('인오술', [2, 6, 10], 3, 8, 10), ('사유축', [5, 9, 1], 6, 11, 1), ('해묘미', [11, 3, 7], 0, 5, 7)]
HJ = '子丑寅卯辰巳午未申酉戌亥'


def g(b): return f'{BK[b]}({HJ[b]})'


def nexty(b, start=2027): return next(y for y in range(start, start + 12) if (y - 4) % 12 == b)


TIME = '''<label class="f" for="tm">태어난 시간</label><input class="in" id="tm" type="time" value="12:00"><label style="display:block;margin:6px 0"><input type="checkbox" id="tu" checked> 시간 모름</label>'''

RUN = r'''<script>
var tb=$('tm'),tk=$('tu');tb.disabled=tk.checked;tk.onchange=function(){tb.disabled=tk.checked;};
function calcSaju(){var D=readDate();if(!D)return null;var tu=tk.checked,t=(tb.value||'12:00').split(':'),s=D.s,r=MS.saju(s[0],s[1],s[2],+t[0],+t[1],!tu,true);if(!r){alert('계산 범위를 벗어났어요');return null;}r.d=s;r.tu=tu;return r;}
</script>'''

SRC = '''<section class="card prose"><h2 class="mt0">참고한 자료</h2><ul><li><a href="https://smithlab.co.kr/tools/saju/sinsal-calculator/" target="_blank" rel="noopener nofollow">스미스랩 — 신살 계산기(연지·일지 삼합 기준)</a></li><li><a href="https://www.kaucim.ai/ko/articles/sinsal-guide" target="_blank" rel="noopener nofollow">신살 종류와 찾는 기준 — 삼합별 12신살 표</a></li><li><a href="https://thegot.co.kr/traveling-star" target="_blank" rel="noopener nofollow">역마살의 정의와 산출법</a></li></ul><p class="note">신살은 전통 명리의 분류법으로, 과학적으로 확인된 내용은 아닙니다. 재미로 참고해 주세요.</p></section>'''

INFO = {
 'dohwa': ('도화살', 2, '사람의 눈길을 끄는 매력', '예전에는 이성 문제로 시끄러워지는 살이라며 꺼렸지만, 요즘은 <b>주목받는 매력</b>으로 풀이하는 경우가 많습니다. 방송·영업·서비스처럼 사람 앞에 서는 일에서는 오히려 힘이 되는 기운으로 봅니다.'),
 'yeokma': ('역마살', 3, '한곳에 머물기보다 움직이는 기운', '예전에는 정착하지 못하고 떠도는 살로 봤지만, 요즘은 <b>이동과 변화에 강한 기운</b>으로 풀이합니다. 출장·해외·이사·이직처럼 움직임이 많은 일과 잘 맞는 것으로 봅니다.'),
 'hwagae': ('화개살', 4, '혼자 깊이 파고드는 기운', '화려함을 덮는다는 뜻으로, <b>고독과 예술·학문의 재능</b>을 함께 뜻하는 기운으로 풀이합니다.'),
}


def table(ks):
    head = ''.join(f'<th>{INFO[k][0]}</th>' for k in ks)
    return f'<table class="t"><tr><th>내 띠 또는 일지</th>{head}</tr>' + ''.join('<tr><td>' + '·'.join(ZN[b] for b in x[1]) + f'<br><small>{x[0]}</small></td>' + ''.join(f'<td><b>{g(x[INFO[k][1]])}</b></td>' for k in ks) + '</tr>' for x in GR) + '</table>'


def years_table(k):
    i = INFO[k][1]
    return f'<table class="t"><tr><th>띠</th><th>{INFO[k][0]}이 드는 해</th></tr>' + ''.join(f'<tr><td>{"·".join(ZN[b] for b in x[1])}띠</td><td>{nexty(x[i])}년 ({ZN[x[i]]}의 해)</td></tr>' for x in GR) + '</table>'


JS = r'''<script>
var SG=%GR%,NM={dohwa:['도화살',2,'🌸'],yeokma:['역마살',3,'🐎'],hwagae:['화개살',4,'📚']},MAIN='%MAIN%';
var TX={dohwa:{y:'사람들의 눈길이 자연스럽게 모이는 기운이에요. 첫인상과 말투가 무기가 되니, 사람 앞에 서는 일에서 힘을 쓰기 좋아요.',n:'도화가 없다고 매력이 없는 건 아니에요. 천천히 알수록 좋아지는, 오래 가는 쪽으로 풀어요.'},yeokma:{y:'한자리에 묶여 있으면 답답한 기운이에요. 출장·이사·이직·여행처럼 움직일 때 일이 풀리는 쪽으로 봐요.',n:'역마가 없는 사주는 한곳에서 차근차근 쌓는 힘이 있다고 봐요.'},hwagae:{y:'혼자 몰입하는 시간이 꼭 필요한 기운이에요. 공부·예술·기획처럼 깊이 파는 일과 잘 맞는다고 봐요.',n:''}};
var LAB=['태어난 시','태어난 날','태어난 달','태어난 해'];
function find(P,k){var i=NM[k][1],hit={};[3,1].forEach(function(b){if(!P[b])return;var gr=SG.filter(function(x){return x[1].indexOf(P[b].b)>=0;})[0],t=gr[i];P.forEach(function(p,j){if(p&&j!==b&&p.b===t){(hit[j]=hit[j]||[]).push(b===3?'띠':'태어난 날');}});});
 return Object.keys(hit).map(function(j){return {j:+j,by:hit[j]};});}
function run(){var r=calcSaju();if(!r)return;var order=[MAIN].concat(['dohwa','yeokma','hwagae'].filter(function(k){return k!==MAIN;})),h='<div class="card fade" style="margin-top:14px"><p class="note" style="margin-top:0">'+r.d.join('.')+' 생 · '+r.ani+'띠 · 일주 '+r.P[1].k+(r.tu?' · 태어난 시간 제외':'')+'</p>',first='';
 order.forEach(function(k,n){var f=find(r.P,k),nm=NM[k][0],has=f.length>0;if(!n)first=has;
  h+=(n?'<h3 style="margin:18px 0 4px">':'<h3 class="mt0" style="font-size:1.35rem;margin-bottom:4px">')+NM[k][2]+' '+nm+' <span class="tag '+(has?'good':'soso')+'">'+(has?'있어요'+(f.length>1?' · '+f.length+'개':''):'없어요')+'</span></h3>';
  if(has)h+='<ul style="margin:6px 0">'+f.map(function(x){var p=r.P[x.j];return '<li><b>'+LAB[x.j]+'</b>의 '+MS.ZK[p.b]+'('+MS.Z[p.b]+') — '+x.by.join('·')+' 기준</li>';}).join('')+'</ul>';
  var t=TX[k][has?'y':'n'];if(t)h+='<p style="margin:6px 0">'+t+'</p>';});
 h+=(r.tu?'<p class="note">태어난 시간을 넣으면 한 글자를 더 볼 수 있어 결과가 달라질 수 있어요.</p>':'')+'%CTA%</div>';
 $('out').innerHTML=h;window._has=first;$('out').scrollIntoView({behavior:'smooth',block:'start'});try{MG.ev('mg_sinsal',{k:MAIN,h:first?1:0});}catch(e){}}
</script>'''


def form(btn):
    return f'''<section class="card"><h2 class="mt0">생년월일로 바로 확인</h2>{FORM}{TIME}<button class="btn w" onclick="run()">{btn}</button><p class="note center" style="margin:10px 0 0">가입 없이 무료 · 입력한 생일은 저장하지 않아요</p></section><div id="out"></div>'''


def js(main, cta):
    import json
    return ENGINE_UI + RUN + JS.replace('%GR%', json.dumps([list(x) for x in GR], ensure_ascii=False)).replace('%MAIN%', main).replace('%CTA%', cta)


def dohwa():
    body = f'''{CSS}<div class="center">{IMG('tg-wow','hero-img','도화살을 확인하는 호랭이')}<p style="color:var(--sub);margin:0">내 사주에 도화살이 있는지 생년월일로 바로 확인해요</p></div>
{form('내 도화살 확인하기')}
<section class="card answer"><p><b>도화살</b>은 띠나 태어난 날의 지지를 기준으로, 사주에 <b>자(子)·오(午)·묘(卯)·유(酉)</b> 가운데 정해진 글자가 있을 때 있다고 봅니다. 원숭이·쥐·용띠는 유, 호랑이·말·개띠는 묘, 뱀·닭·소띠는 오, 돼지·토끼·양띠는 자가 도화 글자입니다.</p></section>
<section class="card prose"><h2 class="mt0">도화살 뜻</h2><p>도화(桃花)는 복숭아꽃입니다. 사람의 눈길을 끄는 기운을 꽃에 빗댄 이름입니다. {INFO['dohwa'][3]}</p>
<h2>도화살 보는 법</h2><p>먼저 <a href="/manseryeok">만세력</a>에서 내 사주 여덟 글자를 찾습니다. 띠(연지)와 태어난 날의 아래 글자(일지)가 어느 묶음인지 보고, 나머지 자리에 도화 글자가 있는지 확인하면 됩니다.</p>{table(['dohwa','yeokma','hwagae'])}
<p>예를 들어 토끼띠라면 도화 글자는 자(子)입니다. 태어난 달·날·시 가운데 한 곳에 자가 있으면 도화살이 있다고 봅니다.</p>
<h2>도화살이 드는 해</h2><p>사주에 도화가 없어도 도화 글자의 해가 오면 그해에 도화가 든다고 봅니다. 띠를 기준으로 2027년 이후 처음 오는 해는 아래와 같습니다.</p>{years_table('dohwa')}
<h2>도화살 여자·남자, 풀이가 다를까?</h2><p>찾는 방법은 성별과 관계없이 같습니다. 옛 책에는 성별에 따라 다르게 적은 풀이가 남아 있지만, 당시의 생활상이 담긴 내용이라 지금 그대로 받아들일 필요는 없습니다. 도화는 연애에만 쓰이는 기운이 아니라 사람의 호감을 얻는 힘으로 보는 편이 자연스럽습니다.</p>
<h2>도화살·역마살·화개살 차이</h2><table class="t"><tr><th>이름</th><th>한 줄 뜻</th><th>글자</th></tr><tr><td>도화살</td><td>{INFO['dohwa'][2]}</td><td>자·오·묘·유</td></tr><tr><td><a href="/yeokmasal">역마살</a></td><td>{INFO['yeokma'][2]}</td><td>인·신·사·해</td></tr><tr><td>화개살</td><td>{INFO['hwagae'][2]}</td><td>진·술·축·미</td></tr></table></section>{SRC}'''
    faq = [('도화살이 있으면 안 좋은가요?', '꼭 그렇지 않습니다. 예전에는 꺼렸지만 요즘은 사람의 호감을 얻는 매력으로 풀이하는 경우가 많습니다.'),
           ('도화살은 띠로 보나요, 태어난 날로 보나요?', '둘 다 봅니다. 띠(연지)와 태어난 날(일지)을 각각 기준으로 삼아 나머지 글자에 도화 글자가 있는지 확인합니다.'),
           ('태어난 시간을 몰라도 확인할 수 있나요?', '네. 태어난 해·달·날 세 자리로 먼저 확인하고, 시간을 알면 한 자리를 더 볼 수 있습니다.'),
           ('도화살이 하나도 없으면 연애를 못 하나요?', '아닙니다. 도화살은 여러 신살 가운데 하나일 뿐이고, 연애 흐름은 사주 전체와 그해 운을 함께 봅니다.')]
    cta = '<a class="btn gold w" style="margin-top:12px" href="/love">2027년 인연이 오는 달 보기 (무료)</a><a class="btn ghost w" style="margin-top:8px" href="/yeokmasal">역마살 자세히 보기</a>'
    return page('/dohwasal', '도화살 확인 — 내 사주 도화살 있는지 보는 법·뜻 | 운세보는 호랭이', '도화살 확인을 생년월일로 무료. 내 사주에 도화살·역마살·화개살이 있는지 바로 보여 주고, 도화살 뜻과 보는 법, 띠별 도화 글자, 도화가 드는 해까지 정리했습니다.', '도화살 확인', body, js('dohwa', cta), faq, [('사주', '/saju'), ('도화살 확인', '/dohwasal')], og_title='내 사주에 도화살, 있을까?', kw='도화살,도화살 확인,도화살 테스트,도화살 사주,도화살 뜻,도화살 보는법,화개살', og_img='/img/og/dohwasal.jpg')


def yeokma():
    body = f'''{CSS}<div class="center">{IMG('tg-bag','hero-img','봇짐을 멘 호랭이')}<p style="color:var(--sub);margin:0">내 사주에 역마살이 있는지 생년월일로 바로 확인해요</p></div>
{form('내 역마살 확인하기')}
<section class="card answer"><p><b>역마살</b>은 띠나 태어난 날의 지지를 기준으로, 사주에 <b>인(寅)·신(申)·사(巳)·해(亥)</b> 가운데 정해진 글자가 있을 때 있다고 봅니다. 원숭이·쥐·용띠는 인, 호랑이·말·개띠는 신, 뱀·닭·소띠는 해, 돼지·토끼·양띠는 사가 역마 글자입니다.</p></section>
<section class="card prose"><h2 class="mt0">역마살 뜻</h2><p>역마(驛馬)는 옛날 역참에서 소식을 나르던 말입니다. {INFO['yeokma'][3]}</p>
<h2>역마살 보는 법</h2><p>내 띠와 태어난 날의 지지가 속한 묶음을 찾고, 그 묶음의 첫 글자와 정반대에 있는 글자가 사주에 있는지 봅니다. 호랑이·말·개 묶음은 인(寅)에서 시작하므로 반대편인 신(申)이 역마입니다.</p>{table(['yeokma','dohwa','hwagae'])}
<h2>역마살이 드는 해</h2><p>역마 글자의 해가 오면 이사·이직·해외처럼 움직일 일이 생기기 쉬운 해로 풀이합니다. 띠를 기준으로 2027년 이후 처음 오는 해입니다.</p>{years_table('yeokma')}
<h2>어느 자리에 있느냐에 따라</h2><table class="t"><tr><th>자리</th><th>상징하는 영역</th></tr><tr><td>태어난 해</td><td>집안과 어린 시절</td></tr><tr><td>태어난 달</td><td>사회생활과 직업</td></tr><tr><td>태어난 날</td><td>나와 배우자</td></tr><tr><td>태어난 시</td><td>자녀와 노년</td></tr></table><p>네 기둥이 맡는 영역에 역마의 뜻을 겹쳐 읽습니다. 태어난 달에 역마가 있으면 이동이 잦은 일과 인연이 있다고 보는 식입니다.</p>
<h2>역마살과 이직</h2><p>역마가 있다고 꼭 회사를 옮겨야 하는 것은 아닙니다. 외근·출장·부서 이동처럼 지금 자리에서 움직임을 늘리는 방법도 있습니다. 옮길 생각이 있다면 역마보다 그해 <b>직장운이 강한 달</b>을 함께 보는 편이 계획을 세우기 쉽습니다.</p></section>{SRC}'''
    faq = [('역마살이 있으면 나쁜가요?', '아닙니다. 이동과 변화에 강한 기운으로 풀이합니다. 출장이나 해외 업무처럼 움직임이 많은 일에는 장점으로 봅니다.'),
           ('역마살은 없앨 수 있나요?', '전통 명리에서 신살은 타고난 글자라 없앤다는 개념이 없습니다. 여행이나 이동이 있는 일로 기운을 쓰면 된다고 풀이합니다.'),
           ('2027년에 역마살이 드는 띠가 있나요?', '2027년은 양(未)의 해라 띠 기준으로 역마가 드는 띠가 없습니다. 2028년 원숭이의 해에는 호랑이·말·개띠가 역마에 해당합니다.'),
           ('역마살과 도화살이 같이 있을 수 있나요?', '네. 서로 다른 글자를 보기 때문에 한 사주에 함께 있을 수 있습니다.')]
    cta = '<a class="btn gold w" style="margin-top:12px" href="/2027">2027년 움직이기 좋은 달 보기 (무료)</a><a class="btn ghost w" style="margin-top:8px" href="https://jobok.co.kr/tools/job-saju?utm_source=unse&amp;utm_medium=cross&amp;utm_campaign=yeokma" onclick="MG.ev(\\\'mg_cross_job\\\',{f:\\\'yeokma\\\'})">이직·취업 사주 무료로 보기</a>'
    return page('/yeokmasal', '역마살 확인 — 내 사주 역마살 있는지 보는 법·뜻 | 운세보는 호랭이', '역마살 확인을 생년월일로 무료. 내 사주에 역마살이 있는지 바로 보여 주고, 역마살 뜻과 보는 법, 띠별 역마 글자, 역마가 드는 해, 이직과의 관계까지 정리했습니다.', '역마살 확인', body, js('yeokma', cta), faq, [('사주', '/saju'), ('역마살 확인', '/yeokmasal')], og_title='내 사주에 역마살, 있을까?', kw='역마살,역마살 확인,역마살 사주,역마살 뜻,역마살 여자,역마살 남자', og_img='/img/og/yeokmasal.jpg')


OH = [('목', '나무', '봄', '동쪽', '초록·파랑', '새로 시작하고 뻗어 나가는 힘', '계획은 많은데 마무리가 늦어질 수 있어요', '시작이 부담스러울 수 있어요. 작은 일부터 바로 시작해 보세요'),
      ('화', '불', '여름', '남쪽', '빨강', '표현하고 드러내는 힘', '마음이 앞서 쉽게 지칠 수 있어요', '표현이 서툴다는 말을 들을 수 있어요. 고마운 마음은 말로 꺼내 보세요'),
      ('토', '흙', '환절기', '가운데', '노랑', '받아 주고 지키는 힘', '생각이 많아 결정이 늦어질 수 있어요', '중심이 흔들리기 쉬워요. 하루 한 가지 규칙을 정해 지켜 보세요'),
      ('금', '쇠', '가을', '서쪽', '하양', '끊고 정리하는 힘', '기준이 높아 나와 남에게 엄격할 수 있어요', '거절이 어려울 수 있어요. 안 되는 일은 먼저 선을 그어 보세요'),
      ('수', '물', '겨울', '북쪽', '검정', '생각하고 스며드는 힘', '걱정이 꼬리를 물 수 있어요', '쉬는 시간이 모자라기 쉬워요. 하루 중 비워 두는 시간을 만들어 보세요')]


def ohaeng():
    import json
    rows = ''.join(f'<tr><td><b>{o[0]}</b> ({o[1]})</td><td>{o[2]}</td><td>{o[3]}</td><td>{o[4]}</td><td>{o[5]}</td></tr>' for o in OH)
    body = f'''{CSS}<div class="center">{IMG('tg-read','hero-img','오행을 풀이하는 호랭이')}<p style="color:var(--sub);margin:0">내 사주에 많은 기운과 없는 기운을 생년월일로 세어 드려요</p></div>
{form('내 오행 분석하기')}
<section class="card answer"><p><b>사주 오행</b>은 사주 여덟 글자를 목(나무)·화(불)·토(흙)·금(쇠)·수(물) 다섯 기운으로 나눠 센 것입니다. 태어난 시간을 알면 여덟 글자, 모르면 여섯 글자로 셉니다.</p></section>
<section class="card prose"><h2 class="mt0">오행별 뜻·계절·방향·색</h2><table class="t"><tr><th>오행</th><th>계절</th><th>방향</th><th>색</th><th>상징</th></tr>{rows}</table>
<h2>사주 오행 보는 법</h2><p>천간은 갑·을이 목, 병·정이 화, 무·기가 토, 경·신이 금, 임·계가 수입니다. 지지는 인·묘가 목, 사·오가 화, 진·술·축·미가 토, 신·유가 금, 해·자가 수입니다. 내 여덟 글자를 여기에 맞춰 세면 됩니다.</p>
<h2>상생과 상극</h2><ul><li><b>상생</b>(서로 돕는 순서) 목 → 화 → 토 → 금 → 수 → 목</li><li><b>상극</b>(서로 누르는 순서) 목 → 토 → 수 → 화 → 금 → 목</li></ul><p>나무가 타서 불이 되고, 재가 흙이 되는 식으로 이어지는 순서가 상생입니다. 나무가 흙을 뚫고, 흙이 물을 막는 관계가 상극입니다.</p>
<h2>없는 오행은 나쁜 걸까?</h2><p>오행이 하나 비어 있는 사주는 드물지 않습니다. 글자는 여섯 개나 여덟 개뿐이라 다섯 기운이 고르게 들어가기 어렵습니다. 전통적으로는 없는 기운을 색·방향·이름 한자로 채우는 방법을 썼습니다. 개수만으로 좋고 나쁨이 정해지는 것은 아니며, 태어난 계절과 글자끼리의 관계를 함께 봅니다.</p>
<p>아이 이름에 부족한 오행을 채우고 싶다면 <a href="/naming">사주 작명</a>에서 오행을 보완하는 한자를 볼 수 있습니다.</p></section>'''
    j = ENGINE_UI + RUN + r'''<script>
var OH=%OH%;
function run(){var r=calcSaju();if(!r)return;var c=r.cnt,tot=c.reduce(function(a,b){return a+b;},0),mx=Math.max.apply(null,c),col=['#3aa266','#e5534b','#d9a400','#8b93a3','#3b6fd8'],top=[],no=[],b='';
 c.forEach(function(n,i){if(n===mx)top.push(i);if(!n)no.push(i);b+='<div class="ebar"><b>'+OH[i][0]+'</b><i style="width:'+(n?Math.max(8,n/mx*70):2)+'%;background:'+col[i]+'"></i><span>'+n+'개</span></div>';});
 var nm=function(l){return l.map(function(i){return OH[i][0]+'('+OH[i][1]+')';}).join('·');};
 var h='<div class="card fade" style="margin-top:14px"><p class="note" style="margin-top:0">'+r.d.join('.')+' 생 · 일주 '+r.P[1].k+' · '+tot+'글자 기준</p><h3 class="mt0">가장 많은 기운은 '+nm(top)+'</h3>'+b
 +'<h4>많은 기운</h4><ul>'+top.map(function(i){return '<li><b>'+OH[i][0]+'</b> — '+OH[i][5]+'이 커요. '+OH[i][6]+'.</li>';}).join('')+'</ul>'
 +(no.length?'<h4>없는 기운</h4><ul>'+no.map(function(i){return '<li><b>'+OH[i][0]+'</b> — '+OH[i][7]+'. 어울리는 색은 '+OH[i][4]+', 방향은 '+OH[i][3]+'이에요.</li>';}).join('')+'</ul>':'<p>다섯 기운이 모두 들어 있는 사주예요.</p>')
 +'<p class="note">글자 개수만 센 간단 분석이에요. 재미로 참고해 주세요.</p><a class="btn gold w" href="/2027">이 사주의 2027년 열두 달 보기 (무료)</a><a class="btn ghost w" style="margin-top:8px" href="/saju">내 일주 성격 풀이 보기</a></div>';
 var w=no.length?no[0]:c.indexOf(Math.min.apply(null,c)),ST=[['초록','그린 아벤츄린, 녹색 옥'],['빨강','카넬리안, 붉은 마노'],['노랑·갈색','호안석, 시트린'],['흰색','백수정, 백마노'],['검정·파랑','오닉스, 소달라이트']][w];
 h+='<div class="card" id="band"><small class="pay-kicker">전통에서는 모자란 기운을 색으로 채웠어요</small><h3>나에게 어울리는 팔찌 색은 '+ST[0]+'</h3><p>가장 적은 기운은 <b>'+OH[w][0]+'('+OH[w][1]+')</b>이에요. 이 색에 흔히 쓰는 돌은 '+ST[1]+'이에요.</p><p><b>사주 오행 팔찌를 준비할지 고민하고 있어요.</b> 나온다면 얼마까지 괜찮으세요? 결제는 없고 의견만 받아요.</p><div class="row" id="bq">'+['1만 원대','2만 원대','3만 원 이상','안 살래요'].map(function(t,i){return '<button class="btn ghost" style="flex:1 1 40%;font-size:1rem;padding:12px" onclick="bq('+i+')">'+t+'</button>';}).join('')+'</div><p class="note">장신구로 보는 색 이야기예요. 건강이나 운을 바꾸는 효과가 있다는 뜻은 아니에요.</p></div>'+MG.more('ohaeng',r.d[0]);window.bq=function(i){MG.ev('mg_band',{a:['1','2','3','no'][i],e:w});MG.$('bq').innerHTML='<p class="center" style="width:100%"><b>의견 고마워요!</b></p>';};
 $('out').innerHTML=h;MG.seen(['band']);$('out').scrollIntoView({behavior:'smooth',block:'start'});try{MG.ev('mg_ohaeng',{no:no.length});}catch(e){}}
</script>'''.replace('%OH%', json.dumps(OH, ensure_ascii=False))
    faq = [('내 사주 오행은 어떻게 확인하나요?', '생년월일을 넣으면 사주 글자를 뽑아 목·화·토·금·수 개수를 바로 세어 줍니다. 태어난 시간을 넣으면 여덟 글자로 셉니다.'),
           ('없는 오행이 있으면 안 좋은가요?', '아닙니다. 글자가 여덟 개뿐이라 한두 기운이 비는 사주는 드물지 않습니다. 개수만으로 좋고 나쁨을 정하지 않습니다.'),
           ('다른 사이트와 개수가 다르게 나와요.', '지지 속에 숨은 글자(지장간)까지 세거나 태어난 계절에 점수를 더 주는 곳이 있어서입니다. 이 페이지는 겉으로 드러난 글자만 셉니다.')]
    return page('/ohaeng', '사주 오행 테스트 — 내 오행 분석·부족한 오행 확인 | 운세보는 호랭이', '사주 오행 테스트를 생년월일로 무료. 목·화·토·금·수 개수를 바로 세어 많은 오행과 없는 오행을 보여 주고, 오행별 색·방향·계절과 상생상극을 정리했습니다.', '사주 오행 테스트', body, j, faq, [('사주', '/saju'), ('사주 오행', '/ohaeng')], og_title='내 사주에 없는 기운은?', kw='사주 오행,사주 오행 테스트,사주 오행 확인,사주 오행 분석,부족한 오행,오행 색깔', og_img='/img/og/ohaeng.jpg')


def pages():
    return {'dohwasal.html': dohwa(), 'yeokmasal.html': yeokma(), 'ohaeng.html': ohaeng()}
