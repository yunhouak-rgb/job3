from common import *

BIRTH = '''<label class="f" for="{id}">생년월일 (양력)</label><input class="in" type="date" id="{id}" min="1920-01-01" max="2026-12-31" value="">
<label class="chk"><input type="checkbox" id="{id}Late"> 밤 11시 30분 이후에 태어났어요</label>'''

GENDER = '''<label class="f">성별 <span class="note">(연애·결혼운은 전통 명리에서 성별에 따라 보는 글자가 달라요)</span></label>
<div class="seg"><label><input type="radio" name="{n}" value="f" checked><span>여성</span></label><label><input type="radio" name="{n}" value="m"><span>남성</span></label></div>'''


def cta_cards(frm, keys=('ny27', 'love27')):
    """결과 아래 개인화 상품 카드 (JS 문자열로 삽입)"""
    return "MG.crossPick(" + json.dumps(list(keys)) + ",'" + frm + "')"


IMG = lambda n, c='tile-img', a='': f'<img src="/img/{n}.webp" class="{c}" alt="{a}" loading="lazy" decoding="async">'


def index():
    body = f'''<div class="hhero"><img src="/img/tg-fan.webp" width="190" height="175" alt="부채 든 호랭이" fetchpriority="high"><div class="tx"><span class="k">2027 정미년</span><h2>내년, 나는<br>어떤 해일까?</h2><p>태어난 해만 눌러도<br>호랭이가 바로 풀어 드려요</p></div></div>
<div class="qgo"><a class="main" href="/year" onclick="MG.ev('mg_home_cta',{{p:'year'}})"><b>태어난 해로<br>보기</b><small>10초 · 무료</small></a><a href="/2027" onclick="MG.ev('mg_home_cta',{{p:'ny27'}})"><b>생일로<br>2027 달력</b><small>1~3월 무료</small></a><a href="/family" onclick="MG.ev('mg_home_cta',{{p:'fam'}})"><b>우리 가족<br>한 장 운세</b><small>6명까지</small></a></div>
<section class="card" id="me" style="display:none"></section>
<section class="card" id="bx"><h2 class="mt0">🌙 생일만 넣고 바로 보기</h2>{BIRTH.format(id='hb')}
<div style="margin-top:14px"><button class="btn w" onclick="go()">내 사주 동물 보기</button></div></section>
<section><h2 class="gh">🧧 2027 신년</h2><div class="grid g3"><a class="tile t-yel" href="/year">{IMG('tg-fan')}<b>출생연도별 2027 <span class="badge">NEW</span></b><small>합·무난·속도 조절</small></a><a class="tile t-mint" href="/family">{IMG('tg-read')}<b>가족 신년운세 <span class="badge">NEW</span></b><small>온 가족을 한 장으로</small></a><a class="tile t-yel" href="/2027">{IMG('p-ny27')}<b>2027 신년운세 <span class="badge">HOT</span></b><small>월별 직장·재물·연애운</small></a><a class="tile t-yel" href="/tojeong">{IMG('tg-bag')}<b>2027 토정비결</b><small>144괘 중 내 괘는?</small></a><a class="tile t-pink" href="/love">{IMG('p-love')}<b>연애·결혼운</b><small>2027 인연이 오는 달</small></a><a class="tile t-mint" href="/son-eomneun-nal">{IMG('z1')}<b>2027 손없는날</b><small>이사 날짜 확인</small></a></div></section>
<section><h2 class="gh">🐾 재미 테스트</h2><div class="grid g3"><a class="tile t-lav" href="/test/guardian">{IMG('z7')}<b>2027 수호동물 <span class="badge">NEW</span></b><small>친구랑 궁합까지</small></a><a class="tile t-pink" href="/test/love-animal">{IMG('fox')}<b>연애 동물 테스트</b><small>연애할 때 나는?</small></a><a class="tile t-yel" href="/test/past-life">{IMG('pl-king')}<b>조선 전생 테스트</b><small>나의 전생은?</small></a><a class="tile t-mint" href="/unse-ppopgi">{IMG('tg-shh')}<b>운세 뽑기</b><small>하루 한 번 포춘쿠키</small></a></div></section>
<section><h2 class="gh">💞 연애·궁합</h2><div class="grid g3"><a class="tile t-lav" href="/gunghap">{IMG('p-gh')}<b>궁합 보기</b><small>두 사람 궁합 점수</small></a><a class="tile t-pink" href="/name-gunghap">{IMG('tg-up')}<b>이름 궁합</b><small>획수로 보는 궁합</small></a><a class="tile t-yel" href="/tti-gunghap">{IMG('z6')}<b>띠 궁합표</b><small>12띠 한눈에</small></a><a class="tile t-lav" href="/reunion">{IMG('tg-bow')}<b>재회운</b><small>다시 연락 닿는 달</small></a></div></section>
<section><h2 class="gh">🌙 사주·만세력</h2><div class="grid g3"><a class="tile t-mint" href="/saju">{IMG('tg-read')}<b>무료 사주풀이</b><small>일주 동물·타고난 성격</small></a><a class="tile t-yel" href="/today">{IMG('tg-fan')}<b>오늘의 운세</b><small>오늘 일진 점수</small></a><a class="tile t-lav" href="/manseryeok">{IMG('z4')}<b>무료 만세력</b><small>사주 여덟 글자·대운</small></a><a class="tile t-pink" href="/lunar-converter">{IMG('rabbit')}<b>음력 양력 변환</b><small>음력 생일 계산</small></a></div></section>
<section><h2 class="gh">🔮 꿈해몽·타로</h2><div class="grid g3"><a class="tile t-lav" href="/kkumhaemong">{IMG('tg-bow')}<b>꿈해몽 사전</b><small>꿈 48가지 풀이</small></a><a class="tile t-pink" href="/tarot">{IMG('tg-shh')}<b>무료 타로</b><small>카드 한 장 메시지</small></a></div></section>
<section><h2 class="gh">✍️ 이름·부적</h2><div class="grid g3"><a class="tile t-pink" href="/naming">{IMG('tg-up')}<b>사주 작명</b><small>아기 이름 추천</small></a><a class="tile t-lav" href="/gaemyeong">{IMG('bj-wish')}<b>개명 이름 추천</b><small>지금 이름 진단</small></a><a class="tile t-yel" href="/bujeok">{IMG('bj-money')}<b>부적 만들기</b><small>행운 배경화면</small></a><a class="tile t-mint" href="/shop">{IMG('tg-bag')}<b>호랭이 상점</b><small>리포트 모아 보기</small></a></div></section>
'''
    body += f'''<section class="card"><h2 class="mt0">🔥 많이 찾는 글</h2><ul class="lk">
<li><a href="/column/gunghap-howto">궁합 보는법 — 12띠 궁합표·원진살 띠</a></li><li><a href="/manseryeok">무료 만세력 — 사주 여덟 글자·대운</a></li><li><a href="/column/tarot-meaning">타로카드 의미 총정리 (메이저 22장)</a></li><li><a href="/column/dongji-2026">2026 동지 날짜·시간, 올해는 중동지</a></li><li><a href="/column/sunrise-2027">2027 새해 일출 시간 지역별</a></li><li><a href="/lunar-converter">음력 양력 변환기 (음력 생일 계산)</a></li><li><a href="/kkumhaemong">꿈해몽 풀이사전 48가지</a></li><li><a href="/column/seollal-2027">2027 설날 연휴 총정리</a></li></ul>
<p style="margin:8px 0 0"><b>인기 꿈해몽</b> {' '.join(f'<a class="tag soso" href="/kkum/{a}">{b}</a>' for a, b in [('die','죽는 꿈'),('teeth','이빨 빠지는 꿈'),('poop','똥꿈'),('snake','뱀꿈'),('pig','돼지꿈'),('mom','엄마 꿈'),('shoes','신발 꿈'),('ex','전남친 꿈'),('cry','우는 꿈'),('fight','싸우는 꿈')])}</p>
<p style="margin:8px 0 0"><b>타로카드 의미</b> {' '.join(f'<a class="tag soso" href="/tarot-card/{a}">{b}</a>' for a, b in [('death','죽음'),('tower','탑'),('devil','악마'),('lovers','연인'),('star','별'),('sun','태양'),('moon','달'),('fool','바보')])}</p></section>
<section class="card prose"><h2 class="mt0">운세보는 호랭이는 이렇게 봐요</h2>
<p>사주는 태어난 날의 천간과 지지(일주)를 중심으로 풀어요. 일주는 60가지가 있어서 같은 띠라도 사람마다 결과가 달라져요. 운세보는 호랭이는 생년월일로 일주를 계산하고, 그 일주와 2027년(정미년)·이달·오늘의 기운이 어떤 관계인지 십신으로 읽어 쉬운 말로 풀어 드려요.</p>
<p>궁합은 두 사람의 일간 오행이 서로 살려 주는지(상생), 같은지(비화), 누르는지(상극)를 보고, 일지와 띠의 합·충·원진을 더해 점수로 보여 드려요. 연애·결혼운은 배우자를 뜻하는 글자와 도화가 2027년 어느 달에 들어오는지 짚어 드려요.</p>
<p>모든 풀이는 전통 명리와 타로의 상징을 바탕으로 한 재미 콘텐츠예요. 미래를 단정하지 않고, 한 번쯤 나를 돌아보는 계기로 즐겨 주세요.</p></section>'''
    faq = [('무료로 볼 수 있는 운세는 무엇인가요?', '사주풀이(일주 동물·성격), 궁합 점수, 오늘의 운세, 타로, 연애 동물 테스트는 모두 무료예요. 2027 신년운세와 연애·결혼운도 첫 부분은 무료로 볼 수 있어요.'),
           ('태어난 시간을 몰라도 되나요?', '네. 운세보는 호랭이는 생년월일로 일주를 계산해요. 밤 11시 30분 이후에 태어났다면 체크해 주세요. 전통 방식에 따라 다음 날 일주로 계산해요.'),
           ('음력 생일만 알아요.', '입력은 양력 기준이에요. 음력 생일은 양력으로 바꿔서 넣어 주세요. 같은 음력 날짜라도 해마다 양력 날짜가 달라요.'),
           ('입력한 생일은 저장되나요?', '서버로 보내지 않아요. 다른 메뉴에서 다시 입력하지 않도록 내 기기(브라우저)에만 잠깐 기억해요.')]
    js = '''<script>
document.addEventListener('DOMContentLoaded',function(){var v=MG.fillBirth('hb','hbLate');if(v&&MG.parse(v)){var p=MG.parse(v),late=MG.load('mg-late')==='1',q='?b='+v+(late?'&late=1':'');
 MG.$('me').innerHTML='<h2 class="mt0">📌 '+p[0]+'.'+('0'+p[1]).slice(-2)+'.'+('0'+p[2]).slice(-2)+' 생일로 바로 보기</h2><div class="grid g3" style="grid-template-columns:repeat(3,1fr)"><a class="tile t-yel" href="/today'+q+'" onclick="MG.ev(\\'mg_home_me\\',{p:\\'today\\'})"><b>☀️ 오늘의 운세</b></a><a class="tile t-pink" href="/2027" onclick="MG.ev(\\'mg_home_me\\',{p:\\'ny27\\'})"><b>🧧 2027 운세</b></a><a class="tile t-mint" href="/saju'+q+'" onclick="MG.ev(\\'mg_home_me\\',{p:\\'saju\\'})"><b>🌙 내 사주</b></a></div><p class="note center" style="margin:8px 0 0"><a href="#" onclick="MG.$(\\'bx\\').style.display=\\'\\';MG.$(\\'me\\').style.display=\\'none\\';return false">다른 생일로 보기</a></p>';
 MG.$('me').style.display='';MG.$('bx').style.display='none';}});
function go(){var v=MG.$('hb').value;if(!MG.parse(v)){alert('생년월일을 넣어 주세요');return;}MG.rememberBirth(v,MG.$('hbLate').checked);MG.ev('mg_home_go');location.href='/saju?b='+v+(MG.$('hbLate').checked?'&late=1':'');}
</script>'''
    return page('/', '무료 사주·오늘의 운세·궁합 — 2027 신년운세 무료 사이트 | 운세보는 호랭이', '회원가입 없이 쓰는 무료 사주 사이트. 생년월일만 넣으면 무료 사주풀이, 오늘의 운세, 궁합 점수, 2027 신년운세, 토정비결, 꿈해몽, 타로까지 바로 봐요.', '무료로 운세보는 호랭이', body, js, faq, None, app=False, kw='무료 사주,무료 사주 사이트,오늘의 운세,궁합,신년운세 무료,2027 신년운세,무료 운세,타로')


def saju():
    body = f'''<section class="card"><p class="mt0" style="margin-bottom:10px">무료 사주풀이: 생년월일만 넣으면 내 일주와 타고난 성격·연애·잘 맞는 일을 바로 풀어 드려요. 사주팔자 여덟 글자 전체는 <a href="/manseryeok">만세력</a>에서 볼 수 있어요.</p>{BIRTH.format(id='sb')}<div style="margin-top:14px"><button class="btn w" onclick="run()">내 사주 동물 보기 🌙</button></div></section>
<div id="out"></div>
<section class="card prose"><h2 class="mt0">일주로 보는 무료 사주풀이란?</h2>
<p>사주팔자는 태어난 해·달·날·시를 각각 천간과 지지 두 글자로 적은 여덟 글자예요. 이 가운데 <b>태어난 날의 두 글자(일주)</b>가 나 자신을 가장 잘 보여 준다고 봐요. 일주의 위 글자(일간)는 타고난 성향, 아래 글자(일지)는 속마음과 가까운 관계를 보여 줘요.</p>
<p>일간은 갑·을·병·정·무·기·경·신·임·계 10가지, 일지는 자·축·인·묘·진·사·오·미·신·유·술·해 12가지라서 조합하면 60가지 일주가 나와요. 그래서 같은 해에 태어난 친구라도 일주가 다르면 성격 풀이가 달라져요.</p>
<h2>일주 동물은 어떻게 정해지나요?</h2>
<p>일지의 동물(쥐·소·호랑이…)에 일간 오행의 색(목=푸른, 화=붉은, 토=노란, 금=하얀, 수=까만)을 붙여 불러요. 예를 들어 갑자일주는 ‘푸른 쥐’, 병오일주는 ‘붉은 말’이에요.</p>
<table class="t"><tr><th>일간</th><th>오행</th><th>상징</th><th>색 이름</th></tr>
<tr><td>갑·을</td><td>목(木)</td><td>나무·꽃</td><td>푸른</td></tr><tr><td>병·정</td><td>화(火)</td><td>태양·촛불</td><td>붉은</td></tr><tr><td>무·기</td><td>토(土)</td><td>산·밭</td><td>노란</td></tr><tr><td>경·신</td><td>금(金)</td><td>바위·보석</td><td>하얀</td></tr><tr><td>임·계</td><td>수(水)</td><td>바다·이슬</td><td>까만</td></tr></table>
<p class="note">이 풀이는 일주 중심의 간단한 풀이예요. 태어난 시간까지 넣는 정밀 사주와는 결과가 다를 수 있어요.</p></section>'''
    faq = [('무료 사주풀이는 정확한가요?', '일주 계산은 2000년 1월 1일 무오일, 2024년 1월 1일 갑자일 같은 공개된 기준일로 검산한 공식을 써요. 풀이 내용은 전통 상징을 쉽게 옮긴 재미 콘텐츠예요.'),
           ('밤 11시 30분 이후 출생은 왜 따로 체크하나요?', '전통적으로 하루가 자시(밤 11시 30분 무렵)에 바뀐다고 보는 견해가 있어서, 이 시간 이후 출생은 다음 날 일주로 계산해요. 견해가 갈리는 부분이라 선택으로 두었어요.'),
           ('같은 띠인데 결과가 달라요.', '운세보는 호랭이는 띠(태어난 해)가 아니라 태어난 날의 일주로 풀어요. 60가지 일주가 있어 같은 띠라도 결과가 달라요.')]
    js = '''<script>
function run(){var v=MG.$('sb').value,p=MG.parse(v);if(!p){alert('생년월일을 넣어 주세요');return;}
 var late=MG.$('sbLate').checked;MG.rememberBirth(v,late);
 var idx=MG.dayIdx(p[0],p[1],p[2],late),st=idx%10,br=idx%12,dm=MG.DM[st],e=MG.el(st),zb=MG.zodiac(p[0],p[1],p[2]),gen=(e+4)%5,nm=MG.ilju(st,br);
 var h='<div class="card fade"><div class="big">'+MG.img('z'+br,'res-img',MG.ANI[br][1])+'<small>나의 일주</small><b>'+nm+' · '+MG.animal(st,br)+'</b><div class="chips">'+dm.k.map(function(k){return '<span class="chip">#'+k+'</span>';}).join('')+'</div></div>'
 +'<h3 style="margin-top:18px">'+dm.e+' 일간 '+dm.n+'('+dm.h+') — '+dm.img+'</h3><p>'+dm.t+'</p>'
 +'<h3>'+MG.ANI[br][0]+' 일지 '+MG.B[br]+'('+MG.HB[br]+')의 속마음</h3><p>'+MG.BR[br]+'</p>'
 +'<h3>💗 연애할 때</h3><p>'+dm.love+'</p><h3>💼 잘 맞는 일</h3><p>'+dm.job+'</p>'
 +'<h3>🍀 기운을 채워 주는 색</h3><p><span style="display:inline-block;width:14px;height:14px;border-radius:50%;background:'+MG.ELC[gen]+';vertical-align:middle"></span> <b>'+MG.ELCN[gen]+'</b> — 일간 '+MG.EL[e]+'을(를) 살려 주는 '+MG.EL[gen]+' 기운의 색이에요.</p>'
 +'<p class="note">띠: '+MG.ANI[zb][0]+' '+MG.ANI[zb][1]+'띠 (입춘 기준, 2월 2일 이전 출생은 앞 해 띠로 봤어요)</p>'
 +'<div class="row" style="margin-top:12px"><button class="btn share" style="flex:1" onclick="card()">📸 결과 카드 저장·공유</button><button class="btn ghost" style="flex:1" onclick="sh()">링크 보내기</button></div><a class="btn w" style="margin-top:8px" href="/gunghap">친구랑 궁합 보러 가기 💞</a></div>'
 +'<div class="card"><h3>✨ '+nm+'의 2027년이 궁금하다면</h3><div class="grid">'
 +'<a class="tile t-yel" href="/2027" onclick="MG.ev(\\'mg_saju_to\\',{p:\\'ny27\\'})">'+MG.img('p-ny27','tile-img')+'<b>2027 신년운세</b><small>1~3월 무료 · 운이 강한 달</small></a>'
 +'<a class="tile t-pink" href="/love" onclick="MG.ev(\\'mg_saju_to\\',{p:\\'love27\\'})">'+MG.img('p-love','tile-img')+'<b>연애·결혼운</b><small>2027 인연이 오는 달</small></a></div></div>';
 MG.$('out').innerHTML=h;MG.$('out').scrollIntoView({behavior:'smooth'});MG.ev('mg_saju',{ilju:nm});
 window._r=nm+' '+MG.animal(st,br);window._c={br:br,nm:nm,an:MG.animal(st,br),k:dm.k};}
function card(){var c=window._c;MG.shareCard({img:'/img/z'+c.br+'.webp',kicker:'나의 일주 동물',title:c.an,sub:c.nm,lines:c.k.map(function(x){return '#'+x;})},'나는 '+c.an+'래! 너는 무슨 동물이야?','https://unse.jobok.co.kr/saju?from=share');}
function sh(){MG.share('내 일주 동물은 '+window._r,'나는 '+window._r+'래! 너는 무슨 동물이야?',location.origin+'/saju?from=share');MG.ev('mg_share',{page:'saju'});}
document.addEventListener('DOMContentLoaded',function(){var q=new URLSearchParams(location.search);if(q.get('b')){MG.$('sb').value=q.get('b');if(q.get('late'))MG.$('sbLate').checked=true;run();}else MG.fillBirth('sb','sbLate');});
</script>'''
    return page('/saju', '무료 사주 — 생년월일 사주풀이, 내 일주 동물과 성격 | 운세보는 호랭이', '무료 사주풀이: 생년월일만 넣으면 60일주 중 내 일주와 일주 동물, 타고난 성격·연애 스타일·잘 맞는 일을 무료로 풀어 드려요.', '무료 사주풀이 🌙 내 일주 동물은?', body, js, faq, [('무료 사주', '/saju')], kw='무료 사주,사주,사주풀이,무료 사주풀이,사주 보기,일주,일주 동물')


TODAY_T = {
 'bigyeon': ['친구 같은 하루', [70, 55, 65, 72], '비슷한 사람과 손발이 잘 맞는 날이에요. 혼자 끙끙대기보다 같이 하면 빨라요. 돈은 나눠 쓰게 되기 쉬워요.'],
 'geopjae': ['욕심을 살짝 내려놓는 하루', [55, 40, 55, 58], '경쟁심이 올라오고 충동구매가 생기기 쉬운 날이에요. 장바구니는 내일 다시 보세요.'],
 'siksin': ['여유가 넘치는 하루', [82, 72, 78, 76], '마음이 편하고 먹는 것도 맛있는 날이에요. 미뤄 둔 일을 끝내기 좋고, 작은 결과가 보여요.'],
 'sanggwan': ['말발이 사는 하루', [70, 62, 80, 58], '아이디어와 말재주가 빛나는 날이에요. 대신 윗사람에게 한마디 더 하고 싶을 때 한 번 참으면 좋아요.'],
 'pyeonjae': ['기회가 굴러오는 하루', [78, 85, 74, 70], '사람과 정보가 많이 오가는 날이에요. 뜻밖의 제안이나 부수입 소식이 있을 수 있어요.'],
 'jeongjae': ['차곡차곡 쌓이는 하루', [74, 82, 66, 70], '성실하게 챙긴 만큼 돌아오는 날이에요. 가계부 정리나 저축 계획에 좋아요.'],
 'pyeongwan': ['바쁘지만 성장하는 하루', [62, 52, 60, 66], '일이 몰리고 압박이 느껴질 수 있어요. 급한 것부터 하나씩 끊어 가면 버틸 만해요.'],
 'jeonggwan': ['인정받는 하루', [84, 70, 76, 86], '약속·평가·공식적인 일이 잘 풀리는 날이에요. 단정한 모습이 좋은 인상을 남겨요.'],
 'pyeonin': ['생각이 깊어지는 하루', [64, 55, 58, 62], '혼자 공부하거나 계획 세우기에 좋은 날이에요. 결정은 미루기 쉬우니 시간을 정해 두세요.'],
 'jeongin': ['도움이 오는 하루', [76, 64, 70, 80], '주변에서 챙겨 주는 손길이 있는 날이에요. 서류·계약·공부 운이 좋아요.']
}


def today():
    tj = json.dumps(TODAY_T, ensure_ascii=False)
    body = f'''<section class="card"><p class="mt0" style="margin-bottom:10px">오늘의 운세를 무료로, 띠별이 아니라 <b>내 생년월일</b>로 봐요. 회원가입 없이 바로 나와요.</p>{BIRTH.format(id='tb')}<div style="margin-top:14px"><button class="btn w" onclick="run()">오늘 운세 보기 ☀️</button></div></section>
<div id="out"></div>
<section class="card prose"><h2 class="mt0">오늘의 운세는 어떻게 계산하나요?</h2>
<p>날마다 그날을 대표하는 두 글자(일진)가 있어요. 운세보는 호랭이는 내 일간과 오늘 일진의 천간이 어떤 관계인지 십신(비견·식신·정재 등 10가지)으로 읽어서 총운·금전·연애·일 점수로 보여 드려요.</p>
<p>그래서 같은 날이라도 사람마다 점수가 다르고, 같은 사람이라도 날마다 바뀌어요. 점수는 십신의 전통적인 의미를 수치로 옮긴 재미용 지표예요.</p>
<table class="t"><tr><th>오늘의 십신</th><th>이런 날</th></tr><tr><td>식신·정관·정재</td><td>안정적이고 결과가 보이는 날</td></tr><tr><td>편재·상관</td><td>기회와 표현이 살아나는 날</td></tr><tr><td>편관·겁재</td><td>바쁘고 지출을 조심할 날</td></tr><tr><td>비견·편인·정인</td><td>사람·공부·생각의 날</td></tr></table></section>'''
    faq = [('오늘의 운세는 매일 바뀌나요?', '네. 한국 시간 기준 날짜의 일진으로 계산해서 매일 0시에 바뀌어요.'),
           ('띠별 운세와 무엇이 다른가요?', '띠별 운세는 같은 띠면 같은 결과지만, 운세보는 호랭이 오늘의 운세는 태어난 날의 일간으로 계산해 사람마다 달라요.')]
    js = '''<script>
var TT=%TT%;
function run(){var v=MG.$('tb').value,p=MG.parse(v);if(!p){alert('생년월일을 넣어 주세요');return;}
 var late=MG.$('tbLate').checked;MG.rememberBirth(v,late);
 var idx=MG.dayIdx(p[0],p[1],p[2],late),st=idx%10,br=idx%12,t=MG.todayKST(),ti=MG.dayIdx(t[0],t[1],t[2],false),k=MG.ten(st,ti%10),x=TT[k];
 var tot=Math.round((x[1][0]+x[1][1]+x[1][2]+x[1][3])/4),gen=(MG.el(st)+4)%5,num=((idx+ti)%9)+1,ax=['총운','금전','연애','일·공부'];
 var h='<div class="card fade"><div class="big">'+MG.img(tot>=75?'tg-up':tot>=62?'tg-fan':'tg-bow','res-img','호랭이')+'<small>'+t[1]+'월 '+t[2]+'일 · 오늘 일진 '+MG.S[ti%10]+MG.B[ti%12]+'('+MG.HS[ti%10]+MG.HB[ti%12]+')</small><b>'+x[0]+'</b><div class="chips"><span class="chip">'+MG.ilju(st,br)+'</span><span class="chip">오늘의 십신 '+MG.TENK[k]+'</span></div></div>'
 +'<div style="margin:16px 0 4px">'+ax.map(function(a,i){var s=i===0?tot:x[1][i];return '<div class="meter"><span>'+a+'</span><div class="bar"><i style="width:'+s+'%"></i></div><span>'+s+'</span></div>';}).join('')+'</div>'
 +'<p>'+x[2]+'</p><div class="chips"><span class="chip">🍀 행운의 색 '+MG.ELCN[gen]+'</span><span class="chip">🔢 행운의 숫자 '+num+'</span></div>'
 +'<div class="row" style="margin-top:14px"><button class="btn ghost" style="flex:1" onclick="sh()">공유하기</button><a class="btn" style="flex:1" href="/tarot">오늘의 타로 뽑기</a></div></div>'
 +'<div class="card"><h3>📅 하루 말고 2027년 12달이 궁금하다면</h3><div class="grid"><a class="tile t-yel" href="/2027" onclick="MG.ev(\\'mg_today_to\\',{p:\\'ny27\\'})">'+MG.img('p-ny27','tile-img')+'<b>2027 신년운세</b><small>운이 강한 달 찾기</small></a><a class="tile t-pink" href="/love" onclick="MG.ev(\\'mg_today_to\\',{p:\\'love27\\'})">'+MG.img('p-love','tile-img')+'<b>연애·결혼운</b><small>인연이 오는 달</small></a></div></div>';
 MG.$('out').innerHTML=h;MG.ev('mg_today',{ten:k});window._s=tot;}
function sh(){MG.share('오늘 내 운세 점수 '+window._s+'점','오늘 내 운세 점수는 '+window._s+'점! 너도 봐봐',location.origin+'/today');MG.ev('mg_share',{page:'today'});}
document.addEventListener('DOMContentLoaded',function(){if(MG.fillBirth('tb','tbLate'))run();});
</script>'''.replace('%TT%', tj)
    return page('/today', '오늘의 운세 무료 — 생년월일로 보는 오늘 운세 점수 | 운세보는 호랭이', '띠별이 아니라 내 생년월일(일주)로 계산하는 오늘의 운세. 총운·금전·연애·일 점수와 행운의 색·숫자를 무료로 확인하세요.', '오늘의 운세 ☀️ 내 점수는?', body, js, faq, [('오늘의 운세', '/today')], kw='오늘의 운세,오늘의 운세 무료,무료 운세,오늘 운세')
