from common import *
from p_main import BIRTH, IMG

from p_gh import gunghap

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
<p>운세보는 호랭이 타로는 메이저 아르카나 22장으로 봐요. 바보(0번)부터 세계(21번)까지, 사람이 성장해 가는 여정을 그린 카드들이에요. 카드는 매번 무작위로 섞이고, 정방향과 역방향의 뜻이 달라요.</p>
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
    body = '<div class="center" style="margin-top:-14px">'+IMG('tg-shh','hero-img','타로 호랭이')+'</div>'+body+'<div class="card"><h3>💘 연애 고민으로 카드를 뽑았다면</h3><div class="grid"><a class="tile t-pink" href="/love" onclick="MG.ev(\'mg_tarot_to\',{p:\'love27\'})">'+IMG('p-love')+'<b>2027 연애·결혼운</b><small>인연이 오는 달·고백 타이밍</small></a><a class="tile t-lav" href="/gunghap" onclick="MG.ev(\'mg_tarot_to\',{p:\'gh\'})">'+IMG('p-gh')+'<b>궁합 보기</b><small>그 사람과 몇 점?</small></a></div></div>'
    return page('/tarot', '무료 타로 — 오늘의 타로 카드 한 장·연애 타로 | 운세보는 호랭이', '질문을 떠올리고 카드를 고르면 오늘의 메시지를 알려 주는 무료 타로. 메이저 아르카나 22장, 정방향·역방향, 과거·현재·미래 3장 스프레드.', '무료 타로 🔮 오늘의 카드', body, js, faq, [('타로', '/tarot')], kw='무료 타로,타로,오늘의 타로,연애 타로,타로카드')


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
    body = '''<section class="card" id="box"><div class="center"><div>'''+''.join(IMG(n,'',n).replace('class=""','style="width:72px;height:72px"') for n in ['dog','cat','rabbit','fox'])+'''</div><p>질문 8개면 끝! 연애할 때 내 모습은 어떤 동물일까요?</p><button class="btn w" onclick="start()">테스트 시작하기</button><p class="note">전체 8문항 · 약 1분</p></div></section>
<section class="card prose"><h2 class="mt0">연애 동물 테스트 결과 8가지</h2><p>직진 리트리버, 츤데레 고양이, 애교 만점 토끼, 센스쟁이 여우, 일편단심 펭귄, 실속파 다람쥐, 든든한 곰, 분위기 메이커 돌고래 중 하나가 나와요. 결과마다 나와 잘 맞는 동물과 조금 어려운 동물도 알려 드려요.</p>
<p>결과를 친구나 연인에게 공유하면 서로의 동물을 비교해 볼 수 있어요. 생년월일로 보는 진짜 궁합이 궁금하다면 궁합 보기에서 두 사람의 사주 궁합 점수도 확인해 보세요.</p></section>'''
    faq = [('연애 동물 테스트는 몇 문항인가요?', '전체 8문항이고 1분 정도 걸려요.'), ('결과는 몇 가지인가요?', '8가지 동물 유형이 있어요.')]
    js = r'''<script>
var Q=%Q%,R=%R%,i=0,sc={};
function start(){i=0;sc={};MG.ev('mg_test_start');q();}
function q(){var x=Q[i];MG.$('box').innerHTML='<div class="fade"><div class="note">'+(i+1)+' / '+Q.length+'</div><div class="prog"><i style="width:'+(i/Q.length*100)+'%"></i></div><div class="q"><div class="qt">'+x[0]+'</div>'+x[1].map(function(o,k){return '<button class="opt" onclick="ans(\''+o[1]+'\')">'+o[0]+'</button>';}).join('')+'</div></div>';}
function ans(k){sc[k]=(sc[k]||0)+1;i++;if(i<Q.length)q();else{var best=Object.keys(sc).sort(function(a,b){return sc[b]-sc[a];})[0];history.replaceState(null,'','?r='+best);show(best,true);}}
function show(k,mine){var r=R[k];if(!r)return;
 MG.$('box').innerHTML='<div class="fade">'+(mine?'':'<p class="center note">친구가 받은 결과예요 👀</p>')+'<div class="big">'+MG.img(k,'res-img',r[1])+'<small>연애할 때 '+(mine?'나는':'이 친구는')+'</small><b>'+r[1]+'</b></div><p style="margin-top:14px">'+r[2]+'</p>'
 +'<div class="grid"><div class="tile t-mint">'+MG.img(r[3],'tile-img')+'<b>잘 맞는 동물</b><small>'+R[r[3]][1]+'</small></div><div class="tile t-pink">'+MG.img(r[4],'tile-img')+'<b>조금 어려운 동물</b><small>'+R[r[4]][1]+'</small></div></div>'
 +(mine?'<div class="row" style="margin-top:14px"><button class="btn share" style="flex:1" onclick="card(\''+k+'\')">📸 결과 카드</button><button class="btn" style="flex:1" onclick="sh(\''+k+'\')">친구에게 공유하기</button><button class="btn ghost" style="flex:1" onclick="start()">다시 하기</button></div>':'<button class="btn w" style="margin-top:14px" onclick="start()">나도 테스트하기</button>')
 +'<div class="card" style="margin-top:14px"><h3>'+r[0]+' 유형의 2027 연애운은?</h3><p class="note">테스트는 성향, 사주는 타이밍! 생년월일로 2027년 인연이 오는 달을 짚어 드려요.</p><div class="grid"><a class="tile t-pink" href="/love" onclick="MG.ev(\'mg_test_to\',{p:\'love27\'})">'+MG.img('p-love','tile-img')+'<b>2027 연애·결혼운</b><small>인연 오는 달·고백 타이밍</small></a><a class="tile t-lav" href="/gunghap" onclick="MG.ev(\'mg_test_to\',{p:\'gh\'})">'+MG.img('p-gh','tile-img')+'<b>궁합 점수</b><small>그 사람과 몇 점?</small></a></div></div></div>';
 if(mine)MG.ev('mg_test_done',{r:k});}
function card(k){MG.shareCard({img:'/img/'+k+'.webp',kicker:'연애 동물 테스트',title:R[k][1],sub:'연애할 때 나는…',lines:['잘 맞는 동물: '+R[R[k][3]][1]],path:'/test/love-animal'},'연애할 때 나는 '+R[k][1]+'래 ㅋㅋ 너는?','https://unse.jobok.co.kr/test/love-animal?r='+k);}
function sh(k){MG.share('연애할 때 나는 '+R[k][1]+' '+R[k][0],'연애할 때 나는 '+R[k][1]+'래 ㅋㅋ 너는?',location.origin+'/test/love-animal?r='+k);MG.ev('mg_share',{page:'love',r:k});}
document.addEventListener('DOMContentLoaded',function(){var r=new URLSearchParams(location.search).get('r');if(r&&R[r])show(r,false);});
</script>'''.replace('%Q%', qj).replace('%R%', rj)
    return page('/test/love-animal', '연애 테스트 무료 — 연애할 때 나는 어떤 동물? | 운세보는 호랭이', '무료 연애 테스트. 8문항으로 알아보는 나의 연애 동물 유형. 직진 리트리버부터 츤데레 고양이까지, 잘 맞는 동물과 어려운 동물도 알려 드려요.', '연애 동물 테스트 🐾', body, js, faq, [('테스트', '/test/love-animal')], og_title='연애할 때 나는 어떤 동물일까? 🐾', kw='연애 테스트,심리테스트,연애 동물 테스트,연애 유형 테스트')


def about():
    body = '''<section class="card answer"><p style="margin:0"><b>운세보는 호랭이</b>는 가입 없이 쓰는 무료 운세 사이트예요. 사주·궁합·신년운세 계산기와 꿈해몽·타로 풀이, 입춘·설날·손없는날 같은 날짜 정보를 운세보는 호랭이 편집팀이 만들고 고쳐 나가요.</p></section>
<section class="card prose"><h2 class="mt0">어떤 기준으로 계산하나요?</h2><table class="t"><tr><th>항목</th><th>기준</th></tr>
<tr><td>해·띠</td><td>입춘 시각에 바뀌어요. 2027년 입춘은 2월 4일 오전 10시 46분이에요. 입춘 날짜는 해마다 2월 3~5일 사이로 달라져요.</td></tr>
<tr><td>달</td><td>음력 1일이 아니라 매달 절기 시각에 바뀌어요.</td></tr>
<tr><td>날</td><td>양력 생년월일로 계산하고 2000년 1월 1일(무오일), 2024년 1월 1일(갑자일)로 검산해요. 시주는 밤 11시 30분(자시)을 날짜 경계로 써요.</td></tr>
<tr><td>음력</td><td>한국천문연구원 음양력 자료 기준(1930~2049년)이에요.</td></tr>
<tr><td>한자</td><td>대법원 전자가족관계등록시스템의 인명용 한자 목록을 써요.</td></tr></table>
<h2>날짜와 숫자는 어떻게 확인하나요?</h2><p>공휴일·절기·손없는날처럼 사실로 확인할 수 있는 내용은 한국천문연구원 같은 공식 자료를 먼저 보고, 서로 다른 자료 두 곳 이상에서 같은 값이 나올 때만 실어요. 자료마다 값이 다르면 숫자를 빼거나 다르다고 적어요. 출처는 각 글의 <b>참고한 자료</b>에 남겨요.</p>
<h2>풀이는 어디까지 믿어야 하나요?</h2><p>사주·띠·꿈·타로 풀이는 전통 명리와 상징을 쉽게 옮긴 재미 콘텐츠예요. 같은 꿈이나 같은 띠라도 책과 지역마다 풀이가 다를 수 있어요. 의료·법률·투자 같은 중요한 결정의 근거로 쓰지 말아 주세요.</p>
<h2>개인정보는요?</h2><p>입력한 생년월일은 서버로 보내지 않고 내 기기 브라우저에만 남아요. 자세한 내용은 <a href="/privacy">개인정보처리방침</a>에 있어요.</p></section>'''
    faq = [('운세보는 호랭이는 무료인가요?', '사주풀이·궁합·만세력·꿈해몽·타로 등 대부분 무료예요. 2027년 12개월 전체처럼 일부 상세 리포트만 한 번 결제로 열려요.'),
           ('띠는 설날 기준인가요, 입춘 기준인가요?', '운세보는 호랭이는 사주와 같은 입춘 기준으로 봐요.')]
    return page('/about', '운세보는 호랭이 소개 — 계산 기준과 자료 | 운세보는 호랭이', '운세보는 호랭이는 가입 없이 쓰는 무료 운세 사이트예요. 입춘·절기 기준 사주 계산, 한국천문연구원 음양력, 인명용 한자 등 계산 기준과 자료 확인 방법을 소개해요.', '운세보는 호랭이 소개', body, '', faq, [('소개', '/about')], app=False)


def privacy():
    body = '''<section class="card prose"><h2 class="mt0">수집하는 정보</h2><p>운세보는 호랭이는 회원가입이 없고, 사이트에 입력한 생년월일을 서버로 보내거나 저장하지 않아요. 생년월일은 다시 입력하지 않도록 이용자 기기의 브라우저 저장소(localStorage)에만 보관되며, 브라우저 설정에서 언제든 지울 수 있어요.</p>
<h2>방문 통계</h2><p>서비스 개선을 위해 Google Analytics로 방문 페이지, 기기 종류 같은 익명 통계를 수집해요. 생년월일은 통계로 보내지 않아요. 어떤 결과 유형(예: 일주 이름, 궁합 점수)이 많이 나왔는지만 익명으로 집계해요.</p>
<h2>유료 콘텐츠 결제</h2><p>유료 콘텐츠 결제는 외부 결제 서비스(래피드)에서 이루어지며, 결제에 필요한 정보는 해당 서비스의 개인정보처리방침에 따라요.</p>
<h2>상세 사주 리포트 신청 정보</h2><p>상세 사주 리포트를 신청하면 래피드 결제 화면에서 이메일, 생일, 태어난 시간, 성별을 받아요. 리포트를 작성하고 이메일로 보내는 데만 쓰고, 작성 파일은 보낸 뒤 30일이 지나면 지워요. 결제 기록과 결제 화면에 입력한 내용은 래피드 정책에 따라 보관돼요.</p>
<p class="note">시행일: 2027년 1월 1일</p></section>'''
    return page('/privacy', '개인정보처리방침 | 운세보는 호랭이', '운세보는 호랭이 개인정보처리방침. 입력한 생년월일은 서버에 저장하지 않고 내 기기에만 남으며, 익명 방문 통계만 수집해요.', '개인정보처리방침', body, '', None, [('개인정보처리방침', '/privacy')], app=False)
