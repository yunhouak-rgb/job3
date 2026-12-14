from common import *
from p_main import BIRTH, CTA27

GH_BUY = ''  # 래피드 궁합 리포트 등록 후 URL 입력 → 결제 버튼으로 전환


def gunghap():
    body = f'''<section class="card"><h3 class="mt0">💗 나</h3>{BIRTH.format(id='ga')}<h3 style="margin-top:16px">💙 상대</h3>{BIRTH.format(id='gb')}
<div style="margin-top:14px"><button class="btn w" onclick="run()">궁합 점수 보기 💞</button></div></section>
<div id="out"></div>
<section class="card prose"><h2 class="mt0">생년월일 궁합은 무엇을 보나요?</h2>
<p>몽글운세 궁합은 세 가지를 봐요. ① 두 사람 <b>일간의 오행</b>이 서로 살려 주는지(상생), 같은지(비화), 누르는지(상극) ② 두 사람 <b>일지</b>의 합·충·원진 ③ <b>띠</b>의 합·충·원진이에요. 이 세 가지를 더해 100점 만점 점수로 보여 드려요.</p>
<table class="t"><tr><th>관계</th><th>뜻</th><th>예</th></tr>
<tr><td>육합</td><td>둘이 짝을 이루는 사이</td><td>쥐–소, 호랑이–돼지, 토끼–개, 용–닭, 뱀–원숭이, 말–양</td></tr>
<tr><td>삼합</td><td>세 띠가 한 팀이 되는 사이(4살 차이)</td><td>원숭이·쥐·용 / 돼지·토끼·양 / 호랑이·말·개 / 뱀·닭·소</td></tr>
<tr><td>충</td><td>정반대에서 부딪히는 사이(6살 차이)</td><td>쥐–말, 소–양, 호랑이–원숭이 등</td></tr>
<tr><td>원진</td><td>괜히 서운함이 쌓이기 쉬운 사이</td><td>쥐–양, 소–말, 호랑이–닭, 토끼–원숭이, 용–돼지, 뱀–개</td></tr></table>
<p>궁합 점수가 낮다고 나쁜 인연이라는 뜻은 아니에요. 부딪히는 지점을 미리 알면 오히려 더 잘 맞춰 갈 수 있어요.</p></section>'''
    faq = [('무료 궁합은 어디까지 볼 수 있나요?', '궁합 점수, 두 사람의 기본 관계(오행), 일지·띠 궁합 풀이는 무료예요.'),
           ('4살 차이 궁합이 좋다는 말은 왜 나오나요?', '4살 차이는 같은 삼합 그룹에 속하는 경우가 많아서예요. 예를 들어 원숭이·쥐·용띠는 4살씩 차이 나요.'),
           ('6살 차이는 궁합이 나쁜가요?', '6살 차이는 띠로 정반대인 ‘충’이 돼서 부딪히기 쉽다고 봐요. 하지만 일간 오행이 상생이면 서로 자극이 되는 사이로도 풀어요.')]
    js = r'''<script>
var GH_BUY='%GHBUY%';
var LIUHE=[[0,1],[2,11],[3,10],[4,9],[5,8],[6,7]],SANHE=[[8,0,4],[11,3,7],[2,6,10],[5,9,1]],WONJIN=[[0,7],[1,6],[2,9],[3,8],[4,11],[5,10]];
function rel(a,b){if(a===b)return['same','같은 기운',4];
 for(var i=0;i<6;i++){var x=LIUHE[i];if((x[0]===a&&x[1]===b)||(x[0]===b&&x[1]===a))return['liuhe','육합',12];}
 if((a+6)%12===b)return['chung','충',-10];
 for(i=0;i<6;i++){x=WONJIN[i];if((x[0]===a&&x[1]===b)||(x[0]===b&&x[1]===a))return['wonjin','원진',-7];}
 for(i=0;i<4;i++){x=SANHE[i];if(x.indexOf(a)>=0&&x.indexOf(b)>=0)return['sanhe','삼합',10];}
 return['none','무난',2];}
var RT={same:'같은 글자라 비슷한 생각을 해요. 편하지만 둘 다 고집이 생기면 누구도 안 물러서요.',liuhe:'서로 끌어당기는 짝꿍 자리예요. 말하지 않아도 통하는 순간이 많아요.',sanhe:'한 팀처럼 같은 방향을 보는 사이예요. 함께 무언가를 이루기 좋아요.',chung:'정반대 성향이라 처음엔 강하게 끌리고, 생활에서는 부딪히기 쉬워요. 거리 조절이 핵심이에요.',wonjin:'이유 없이 서운함이 쌓이기 쉬운 사이예요. 서운한 건 그날 바로 말하는 게 좋아요.',none:'특별히 부딪히거나 묶이는 관계가 없어 무난해요. 오행 궁합이 더 크게 작용해요.'};
function elrel(a,b){if(a===b)return['bihwa','비화(같은 오행)',8,'같은 결의 사람이라 편한 친구 같은 사이예요. 경쟁하지 않도록 역할을 나누면 좋아요.'];
 if((a+1)%5===b)return['saeng1','상생(내가 살려 줌)',14,'내가 상대를 챙기고 키워 주는 사이예요. 상대는 나에게 편안함을 느껴요.'];
 if((b+1)%5===a)return['saeng2','상생(상대가 살려 줌)',14,'상대가 나를 챙기고 키워 주는 사이예요. 나는 상대 곁에서 힘이 나요.'];
 if((a+2)%5===b)return['geuk1','상극(내가 누름)',0,'내가 이끌고 상대가 맞춰 주는 구도가 되기 쉬워요. 상대의 속도를 존중해 주세요.'];
 return['geuk2','상극(상대가 누름)',0,'상대가 리드하는 구도가 되기 쉬워요. 내 마음을 분명히 말해야 오래가요.'];}
function bd(id){var v=MG.$(id).value,p=MG.parse(v);if(!p)return null;var i=MG.dayIdx(p[0],p[1],p[2],MG.$(id+'Late').checked);return{st:i%10,br:i%12,zb:MG.zodiac(p[0],p[1],p[2])};}
function run(){var A=bd('ga'),B=bd('gb');if(!A||!B){alert('두 사람의 생년월일을 모두 넣어 주세요');return;}
 MG.rememberBirth(MG.$('ga').value,MG.$('gaLate').checked);
 var e=elrel(MG.el(A.st),MG.el(B.st)),d=rel(A.br,B.br),z=rel(A.zb,B.zb);
 var s=Math.max(52,Math.min(98,62+e[2]+d[2]+Math.round(z[2]/2)));
 var mood=s>=88?['💖','찰떡궁합']:s>=78?['💗','잘 맞는 사이']:s>=66?['💛','맞춰 가면 좋은 사이']:['🧡','노력형 궁합'];
 var h='<div class="card fade"><div class="big"><span class="emo">'+mood[0]+'</span><small>'+MG.ilju(A.st,A.br)+' × '+MG.ilju(B.st,B.br)+'</small><b>'+s+'점 · '+mood[1]+'</b><div class="bar" style="max-width:280px;margin:8px auto"><i style="width:'+s+'%"></i></div></div>'
 +'<h3 style="margin-top:16px">🌿 기본 궁합 — '+e[1]+'</h3><p>'+MG.DM[A.st].e+' '+MG.DM[A.st].n+' × '+MG.DM[B.st].e+' '+MG.DM[B.st].n+'. '+e[3]+'</p>'
 +'<h3>🏠 속마음 궁합(일지) — '+d[1]+'</h3><p>'+RT[d[0]]+'</p>'
 +'<h3>'+MG.ANI[A.zb][0]+MG.ANI[B.zb][0]+' 띠 궁합 — '+MG.ANI[A.zb][1]+'띠 × '+MG.ANI[B.zb][1]+'띠 · '+z[1]+'</h3><p>'+RT[z[0]]+'</p>'
 +'<div class="row" style="margin-top:12px"><button class="btn ghost" style="flex:1" onclick="sh()">궁합 결과 공유</button></div></div>'
 +'<div class="card"><h3>🔒 상세 궁합 리포트</h3>'+['서로에게 끌리는 진짜 이유','싸울 때 각자의 패턴과 화해법','2027년 두 사람의 월별 흐름','오래가려면 지켜야 할 3가지'].map(function(t){return '<div class="lock"><span>'+t+'</span><span>🔒</span></div>';}).join('')
 +(GH_BUY?'<a class="btn gold w" style="margin-top:10px" href="'+GH_BUY+'" target="_blank" rel="noopener" onclick="MG.ev(\'mg_gh_buy_click\')">상세 궁합 리포트 열기 →</a>':(MG.load('mg-gh-res')?'<p class="center note">사전 예약 완료! 출시되면 여기서 열 수 있어요.</p>':'<button class="btn gold w" style="margin-top:10px" onclick="res()">상세 궁합 리포트 사전 예약</button>'))+'<div id="resv"></div></div>'
 +'%CTA%';
 MG.$('out').innerHTML=h;MG.$('out').scrollIntoView({behavior:'smooth'});MG.ev('mg_gh',{score:s});window._s=s;}
function res(){MG.ev('mg_gh_reserve_open');MG.$('resv').innerHTML='<div class="fade" style="margin-top:12px"><p>상세 궁합 리포트는 곧 나와요. 출시 가격은 <b>4,900원</b>으로 준비하고 있어요. 지금은 결제 없이 예약 의사만 받아요.</p><div class="row"><button class="btn" style="flex:1" onclick="resY()">이 가격이면 볼래요</button><button class="btn ghost" style="flex:1" onclick="resN()">지금은 괜찮아요</button></div></div>';}
function resY(){MG.save('mg-gh-res','1');MG.ev('mg_gh_reserve_yes');MG.$('resv').innerHTML='<p class="center"><b>예약 고마워요!</b> 요금은 나가지 않았어요. 출시되면 이 페이지에서 바로 열 수 있어요 💞</p>';}
function resN(){MG.ev('mg_gh_reserve_no');MG.$('resv').innerHTML='<p>괜찮다면 이유를 하나만 골라 주세요.</p><div class="row">'+['가격이 부담돼요','내용이 더 궁금해요','궁합을 안 믿어요'].map(function(t,i){return '<button class="btn ghost" onclick="MG.ev(\'mg_gh_reason\',{r:'+i+'});MG.$(\'resv\').innerHTML=\'<p class=note>의견 고마워요!</p>\'">'+t+'</button>';}).join('')+'</div>';}
function sh(){MG.share('우리 궁합 '+window._s+'점','우리 궁합 '+window._s+'점 나왔어! 너희도 해봐 💞',location.origin+'/gunghap');MG.ev('mg_share',{page:'gunghap'});}
document.addEventListener('DOMContentLoaded',function(){MG.fillBirth('ga','gaLate');});
</script>'''.replace('%GHBUY%', GH_BUY).replace('%CTA%', CTA27.replace("'", "\\'") % 'gunghap')
    return page('/gunghap', '무료 궁합 보기 — 생년월일 사주 궁합 점수 | 몽글운세', '두 사람의 생년월일로 보는 무료 궁합. 일간 오행 상생·상극, 일지와 띠의 육합·삼합·충·원진까지 점수로 알려 드려요.', '무료 궁합 💞 우리 몇 점?', body, js, faq, [('궁합', '/gunghap')], og_title='우리 궁합 몇 점일까? 💞', kw='무료 궁합,궁합 보기,사주 궁합,띠 궁합,생년월일 궁합')


TAROT = [
 ['바보', '🃏', '새 출발·자유·순수한 모험', '조급함·준비 없는 출발'], ['마법사', '🪄', '시작할 힘이 충분해요·재능 발휘', '재주를 엉뚱한 데 쓰는 중'],
 ['여사제', '🌙', '직감을 믿어요·조용한 지혜', '속마음을 숨기는 중'], ['여황제', '👑', '풍요·사랑받음·돌봄', '지나친 의존·게으름'],
 ['황제', '🏛️', '책임감·안정·리더십', '고집·통제하려는 마음'], ['교황', '📜', '조언·배움·믿을 만한 사람', '틀에 갇힘·형식만 남음'],
 ['연인', '💞', '마음이 통하는 선택·설렘', '망설임·엇갈린 마음'], ['전차', '🏇', '밀고 나가면 이겨요·전진', '방향 잃음·과속'],
 ['힘', '🦁', '부드러운 강함·인내', '자신감 부족·감정 폭발'], ['은둔자', '🏮', '나를 돌아볼 시간·내면의 답', '고립·혼자 끙끙'],
 ['운명의 수레바퀴', '🎡', '흐름이 바뀌어요·행운의 전환점', '타이밍이 엇갈림'], ['정의', '⚖️', '공정한 결과·균형', '불공평함·판단 미루기'],
 ['매달린 사람', '🙃', '잠시 멈춤·다른 시선', '쓸데없는 희생'], ['죽음', '🦋', '끝과 새 시작·변화', '변화를 거부함'],
 ['절제', '🍵', '조화·천천히 맞춰 가기', '균형이 깨짐·과함'], ['악마', '😈', '유혹·집착을 알아차릴 때', '벗어나기 시작함'],
 ['탑', '🗼', '갑작스러운 변화·깨달음', '피할 수 있었던 충격'], ['별', '⭐', '희망·회복·소원', '실망·자신감 잃음'],
 ['달', '🌕', '불확실함·상상과 불안', '오해가 풀려요'], ['태양', '🌞', '성공·기쁨·밝은 에너지', '잠깐 흐림·과한 낙관'],
 ['심판', '📯', '다시 일어남·좋은 소식', '미련·결정 미루기'], ['세계', '🌍', '완성·목표 달성·마무리', '마지막 한 걸음 부족']
]


def tarot():
    tj = json.dumps(TAROT, ensure_ascii=False)
    body = '''<section class="card center"><p style="margin:0 0 6px">마음속으로 질문을 하나 떠올리고 카드를 골라 주세요</p>
<div class="row" style="justify-content:center"><button class="btn" id="m1" onclick="mode(1)">오늘의 한 장</button><button class="btn ghost" id="m3" onclick="mode(3)">과거·현재·미래</button></div>
<p class="note" id="hint">카드 1장을 골라 주세요</p><div class="tarot-deck" id="deck"></div><div id="out"></div></section>
<section class="card prose"><h2 class="mt0">무료 타로는 어떻게 보나요?</h2>
<p>몽글운세 타로는 메이저 아르카나 22장으로 봐요. 바보(0번)부터 세계(21번)까지, 사람이 성장해 가는 여정을 그린 카드들이에요. 카드는 매번 무작위로 섞이고, 정방향과 역방향의 뜻이 달라요.</p>
<p><b>오늘의 한 장</b>은 하루의 메시지를, <b>과거·현재·미래</b>는 고민이 어디서 와서 어디로 가는지 흐름을 보여 줘요. 연애 고민이라면 ‘연인’, ‘별’, ‘태양’ 카드가 반가운 신호예요.</p>
<table class="t"><tr><th>카드</th><th>정방향</th></tr><tr><td>🌞 태양</td><td>성공·기쁨</td></tr><tr><td>💞 연인</td><td>마음이 통하는 선택</td></tr><tr><td>⭐ 별</td><td>희망·회복</td></tr><tr><td>🎡 운명의 수레바퀴</td><td>행운의 전환점</td></tr></table></section>'''
    faq = [('무료 타로는 하루에 몇 번 볼 수 있나요?', '제한은 없어요. 다만 같은 질문을 여러 번 뽑기보다 처음 나온 카드의 메시지를 곱씹어 보는 걸 추천해요.'),
           ('역방향 카드는 나쁜 뜻인가요?', '나쁘다기보다 그 카드의 에너지가 막혀 있거나 지나치다는 뜻이에요. 무엇을 조심하면 좋을지 알려 주는 신호로 읽어요.')]
    js = r'''<script>
var T=%T%,N=1,picked=[],deck=[];
function mode(n){N=n;picked=[];MG.$('m1').className='btn'+(n===1?'':' ghost');MG.$('m3').className='btn'+(n===3?'':' ghost');MG.$('hint').textContent='카드 '+n+'장을 골라 주세요';MG.$('out').innerHTML='';deal();}
function deal(){deck=T.map(function(_,i){return i;});for(var i=deck.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1));var t=deck[i];deck[i]=deck[j];deck[j]=t;}
 MG.$('deck').innerHTML=deck.slice(0,12).map(function(c,i){return '<div class="tc" onclick="pick(this,'+i+')">✦</div>';}).join('');}
function pick(el,i){if(picked.length>=N)return;el.classList.add('picked');picked.push([deck[i],Math.random()<0.3]);if(picked.length===N)show();else MG.$('hint').textContent=(N-picked.length)+'장 더 골라 주세요';}
function show(){var lab=N===1?['오늘의 메시지']:['과거','현재','미래'];
 MG.$('out').innerHTML='<div class="fade"><div class="row" style="justify-content:center;margin:10px 0">'+picked.map(function(p,i){var c=T[p[0]];return '<div><div class="note center">'+lab[i]+'</div><div class="tcard'+(p[1]?' rev':'')+'"><div class="e">'+c[1]+'</div><b>'+c[0]+'</b><small class="note">'+(p[1]?'역방향':'정방향')+'</small></div></div>';}).join('')+'</div>'
 +picked.map(function(p,i){var c=T[p[0]];return '<p style="text-align:left"><b>'+lab[i]+' · '+c[0]+(p[1]?'(역)':'')+'</b> — '+(p[1]?c[3]:c[2])+'</p>';}).join('')
 +'<div class="row"><button class="btn ghost" style="flex:1" onclick="mode(N)">다시 뽑기</button><button class="btn" style="flex:1" onclick="sh()">공유하기</button></div></div>';
 MG.$('hint').textContent='';MG.ev('mg_tarot',{n:N,card:T[picked[0][0]][0]});window._c=T[picked[0][0]][0];}
function sh(){MG.share('오늘 나온 타로 카드: '+window._c,'오늘 내 타로 카드는 '+window._c+'! 너도 한 장 뽑아봐 🔮',location.origin+'/tarot');MG.ev('mg_share',{page:'tarot'});}
document.addEventListener('DOMContentLoaded',deal);
</script>'''.replace('%T%', tj)
    body += CTA27 % 'tarot'
    return page('/tarot', '무료 타로 — 오늘의 타로 카드 한 장·연애 타로 | 몽글운세', '질문을 떠올리고 카드를 고르면 오늘의 메시지를 알려 주는 무료 타로. 메이저 아르카나 22장, 정방향·역방향, 과거·현재·미래 3장 스프레드.', '무료 타로 🔮 오늘의 카드', body, js, faq, [('타로', '/tarot')], kw='무료 타로,타로,오늘의 타로,연애 타로,타로카드')


QS = [
 ['좋아하는 사람이 생기면 나는?', [['먼저 연락하고 티를 팍팍 낸다', 'dog'], ['관심 없는 척, 속으로만 좋아한다', 'cat'], ['친구들한테 작전 회의를 연다', 'fox'], ['자연스럽게 자주 마주치게 만든다', 'squirrel']]],
 ['연락 스타일은?', [['자기 전까지 계속 톡', 'rabbit'], ['답장은 느려도 할 말은 다 함', 'bear'], ['전화가 편해요', 'dolphin'], ['용건 위주, 대신 만나면 잘함', 'penguin']]],
 ['첫 데이트 장소를 고른다면?', [['요즘 핫플 맛집', 'fox'], ['조용한 카페에서 오래 이야기', 'cat'], ['놀이공원·전시처럼 같이 노는 곳', 'dolphin'], ['동네 산책, 편한 게 최고', 'bear']]],
 ['서운한 일이 생기면?', [['바로 말하고 푼다', 'dog'], ['혼자 삭이다가 한 번에 터진다', 'rabbit'], ['일단 거리를 둔다', 'cat'], ['장난처럼 돌려서 말한다', 'squirrel']]],
 ['연인에게 가장 바라는 건?', [['한결같은 믿음', 'penguin'], ['많은 표현과 스킨십', 'rabbit'], ['서로의 자유 존중', 'cat'], ['같이 웃을 수 있는 유머', 'dolphin']]],
 ['기념일을 대하는 자세는?', [['서프라이즈 이벤트 준비', 'dog'], ['실용적인 선물이 최고', 'squirrel'], ['손편지 한 장에 진심을', 'bear'], ['특별한 장소 예약 완료', 'fox']]],
 ['싸운 다음 날 나는?', [['먼저 미안하다고 연락', 'penguin'], ['맛있는 거 사 들고 찾아감', 'bear'], ['상대가 먼저 연락하길 기다림', 'cat'], ['아무 일 없던 듯 밝게 인사', 'dolphin']]],
 ['오래 만나면 나는?', [['처음이랑 똑같이 다정함', 'penguin'], ['더 편해지고 장난이 늘어남', 'squirrel'], ['미래 계획을 같이 세움', 'fox'], ['여전히 매일 사랑한다고 말함', 'rabbit']]]
]
RES = {
 'dog': ['🐶', '직진 리트리버', '좋아하면 숨기지 못하는 직진형이에요. 표현이 확실해서 상대가 사랑받는다는 걸 의심할 틈이 없어요. 다만 반응이 미지근하면 쉽게 시무룩해져요.', 'cat', 'fox'],
 'cat': ['🐱', '츤데레 고양이', '겉으로는 쿨한데 속은 누구보다 깊어요. 내 공간과 시간을 존중해 주는 사람에게 천천히 마음을 열어요. 한번 열면 오래가요.', 'bear', 'rabbit'],
 'rabbit': ['🐰', '애교 만점 토끼', '사랑을 주고받는 게 행복의 전부인 타입이에요. 연락과 표현이 많을수록 안정감을 느껴요. 서운함을 쌓아 두지 않는 게 숙제예요.', 'dog', 'cat'],
 'fox': ['🦊', '센스쟁이 여우', '분위기와 타이밍을 아는 연애 고수예요. 데이트 코스부터 선물까지 센스가 넘쳐요. 가끔은 계산보다 마음 가는 대로 해 보세요.', 'dolphin', 'penguin'],
 'penguin': ['🐧', '일편단심 펭귄', '한 사람만 바라보는 순정파예요. 화려하진 않아도 한결같아서 믿음이 가요. 마음을 말로도 표현해 주면 금상첨화예요.', 'squirrel', 'fox'],
 'squirrel': ['🐿️', '실속파 다람쥐', '현실적이고 알뜰하게 사랑을 키워요. 같이 미래를 차곡차곡 준비하는 연애를 좋아해요. 가끔은 계획 없는 즉흥 데이트도 즐겨 보세요.', 'penguin', 'dolphin'],
 'bear': ['🐻', '든든한 곰', '말보다 행동으로 사랑하는 듬직한 타입이에요. 곁에 있으면 마음이 편해져요. 표현이 서툴러 오해받지 않게 작은 말 한마디를 챙겨 보세요.', 'cat', 'dog'],
 'dolphin': ['🐬', '분위기 메이커 돌고래', '같이 있으면 웃음이 끊이지 않는 즐거운 연인이에요. 재미와 대화가 통하는 사람에게 끌려요. 진지한 대화도 피하지 않으면 더 깊어져요.', 'fox', 'bear']
}


def love_test():
    qj = json.dumps(QS, ensure_ascii=False)
    rj = json.dumps(RES, ensure_ascii=False)
    body = '''<section class="card" id="box"><div class="center"><div style="font-size:3.2rem">🐶🐱🐰🦊</div><p>질문 8개면 끝! 연애할 때 내 모습은 어떤 동물일까요?</p><button class="btn w" onclick="start()">테스트 시작하기</button><p class="note">전체 8문항 · 약 1분</p></div></section>
<section class="card prose"><h2 class="mt0">연애 동물 테스트 결과 8가지</h2><p>직진 리트리버, 츤데레 고양이, 애교 만점 토끼, 센스쟁이 여우, 일편단심 펭귄, 실속파 다람쥐, 든든한 곰, 분위기 메이커 돌고래 중 하나가 나와요. 결과마다 나와 잘 맞는 동물과 조금 어려운 동물도 알려 드려요.</p>
<p>결과를 친구나 연인에게 공유하면 서로의 동물을 비교해 볼 수 있어요. 생년월일로 보는 진짜 궁합이 궁금하다면 궁합 보기에서 두 사람의 사주 궁합 점수도 확인해 보세요.</p></section>'''
    faq = [('연애 동물 테스트는 몇 문항인가요?', '전체 8문항이고 1분 정도 걸려요.'), ('결과는 몇 가지인가요?', '8가지 동물 유형이 있어요.')]
    js = r'''<script>
var Q=%Q%,R=%R%,i=0,sc={};
function start(){i=0;sc={};MG.ev('mg_test_start');q();}
function q(){var x=Q[i];MG.$('box').innerHTML='<div class="fade"><div class="note">'+(i+1)+' / '+Q.length+'</div><div class="prog"><i style="width:'+(i/Q.length*100)+'%"></i></div><div class="q"><div class="qt">'+x[0]+'</div>'+x[1].map(function(o,k){return '<button class="opt" onclick="ans(\''+o[1]+'\')">'+o[0]+'</button>';}).join('')+'</div></div>';}
function ans(k){sc[k]=(sc[k]||0)+1;i++;if(i<Q.length)q();else{var best=Object.keys(sc).sort(function(a,b){return sc[b]-sc[a];})[0];history.replaceState(null,'','?r='+best);show(best,true);}}
function show(k,mine){var r=R[k];if(!r)return;
 MG.$('box').innerHTML='<div class="fade">'+(mine?'':'<p class="center note">친구가 받은 결과예요 👀</p>')+'<div class="big"><span class="emo">'+r[0]+'</span><small>연애할 때 '+(mine?'나는':'이 친구는')+'</small><b>'+r[1]+'</b></div><p style="margin-top:14px">'+r[2]+'</p>'
 +'<div class="grid"><div class="tile t-mint"><span class="ic">'+R[r[3]][0]+'</span><b>잘 맞는 동물</b><small>'+R[r[3]][1]+'</small></div><div class="tile t-pink"><span class="ic">'+R[r[4]][0]+'</span><b>조금 어려운 동물</b><small>'+R[r[4]][1]+'</small></div></div>'
 +(mine?'<div class="row" style="margin-top:14px"><button class="btn" style="flex:1" onclick="sh(\''+k+'\')">친구에게 공유하기</button><button class="btn ghost" style="flex:1" onclick="start()">다시 하기</button></div>':'<button class="btn w" style="margin-top:14px" onclick="start()">나도 테스트하기</button>')
 +'<a class="btn gold w" style="margin-top:10px" href="/gunghap" onclick="MG.ev(\'mg_test_to_gh\')">생년월일로 진짜 궁합 보기 💞</a></div>';
 if(mine)MG.ev('mg_test_done',{r:k});}
function sh(k){MG.share('연애할 때 나는 '+R[k][1]+' '+R[k][0],'연애할 때 나는 '+R[k][1]+'래 ㅋㅋ 너는?',location.origin+'/test/love-animal?r='+k);MG.ev('mg_share',{page:'love',r:k});}
document.addEventListener('DOMContentLoaded',function(){var r=new URLSearchParams(location.search).get('r');if(r&&R[r])show(r,false);});
</script>'''.replace('%Q%', qj).replace('%R%', rj)
    return page('/test/love-animal', '연애 동물 테스트 — 연애할 때 나는 어떤 동물? | 몽글운세', '8문항으로 알아보는 나의 연애 동물 유형. 직진 리트리버부터 츤데레 고양이까지, 잘 맞는 동물과 어려운 동물도 알려 드려요.', '연애 동물 테스트 🐾', body, js, faq, [('테스트', '/test/love-animal')], og_title='연애할 때 나는 어떤 동물일까? 🐾', kw='연애 테스트,심리테스트,연애 동물 테스트,연애 유형 테스트')


def about():
    body = '''<section class="card prose"><p>몽글운세는 사주·궁합·신년운세·타로를 누구나 쉽고 귀엽게 즐길 수 있도록 만든 무료 운세 사이트예요.</p>
<h2>계산 기준</h2><ul><li>일주: 양력 생년월일로 계산하며 2000년 1월 1일(무오일)과 2024년 1월 1일(갑자일)로 검산해요.</li><li>띠: 입춘 기준으로 봐요. 2월 2일 이전 출생은 앞 해 띠로 계산해요.</li><li>신년·월운: 해는 입춘, 달은 절기를 경계로 바뀌어요.</li></ul>
<h2>안내</h2><p>모든 풀이는 전통 명리와 타로의 상징을 쉽게 옮긴 재미 콘텐츠예요. 의료·법률·투자 같은 중요한 결정의 근거로 쓰지 말아 주세요.</p></section>'''
    return page('/about', '몽글운세 소개 | 몽글운세', '몽글운세는 무료 사주·궁합·신년운세·타로를 쉽고 귀엽게 풀어 주는 운세 사이트예요. 계산 기준과 안내를 확인하세요.', '몽글운세 소개', body, '', None, [('소개', '/about')], app=False)


def privacy():
    body = '''<section class="card prose"><h2 class="mt0">수집하는 정보</h2><p>몽글운세는 회원가입이 없고, 입력한 생년월일을 서버로 보내거나 저장하지 않아요. 생년월일은 다시 입력하지 않도록 이용자 기기의 브라우저 저장소(localStorage)에만 보관되며, 브라우저 설정에서 언제든 지울 수 있어요.</p>
<h2>방문 통계</h2><p>서비스 개선을 위해 Google Analytics로 방문 페이지, 기기 종류 같은 익명 통계를 수집해요. 생년월일은 통계로 보내지 않아요. 어떤 결과 유형(예: 일주 이름, 궁합 점수)이 많이 나왔는지만 익명으로 집계해요.</p>
<h2>유료 콘텐츠 결제</h2><p>유료 콘텐츠 결제는 외부 결제 서비스(래피드)에서 이루어지며, 결제에 필요한 정보는 해당 서비스의 개인정보처리방침에 따라요.</p>
<p class="note">시행일: 2026년 12월 15일</p></section>'''
    return page('/privacy', '개인정보처리방침 | 몽글운세', '몽글운세 개인정보처리방침. 생년월일은 서버에 저장하지 않으며 익명 방문 통계만 수집해요.', '개인정보처리방침', body, '', None, [('개인정보처리방침', '/privacy')], app=False)
