import json
from common import page
IMG = lambda n, c='tile-img', a='': f'<img src="/img/{n}.webp" class="{c}" alt="{a}" loading="lazy" decoding="async">'

SLUG = ['rat', 'ox', 'tiger', 'rabbit', 'dragon', 'snake', 'horse', 'sheep', 'monkey', 'rooster', 'dog', 'pig']
# 결과: [이름, 한 줄 별명, 2027 풀이, 행운 아이템, 행운 컬러]
R = [
 ['쥐', '기회 사냥꾼', '남들이 놓친 작은 기회를 제일 먼저 잡는 타입이에요. 2027년엔 정보 하나, 소개 하나가 큰 결과로 이어질 수 있어요. 메모해 둔 아이디어를 꺼내 볼 때예요.', '작은 수첩', '남색'],
 ['소', '끝까지 가는 장인', '한번 시작하면 끝을 보는 뚝심이 있어요. 2027년엔 꾸준히 쌓아 온 것이 눈에 보이는 성과로 돌아올 수 있어요. 속도보다 방향을 믿으세요.', '손때 묻은 텀블러', '베이지'],
 ['호랑이', '무대 체질 리더', '앞에 서면 더 빛나는 타입이에요. 2027년엔 맡기 싫던 역할이 오히려 기회가 될 수 있어요. 손 들고 먼저 말해 보세요.', '빨간 펜', '주황'],
 ['토끼', '분위기 힐러', '곁에 있으면 마음이 편해지는 사람이에요. 2027년엔 좋은 사람들이 먼저 다가오는 해예요. 연락 온 사람에게 답장만 잘해도 운이 열려요.', '향 좋은 핸드크림', '연분홍'],
 ['용', '스케일 큰 몽상가', '꿈이 크고 판을 크게 보는 타입이에요. 2027년엔 미뤄 둔 큰 계획을 한 단계 구체화하기 좋아요. 일단 이름부터 붙여 보세요.', '반짝이는 키링', '청록'],
 ['뱀', '조용한 전략가', '말보다 관찰이 먼저인 사람이에요. 2027년엔 혼자 준비한 것이 결정적인 순간에 빛을 볼 수 있어요. 타이밍을 기다리는 힘이 무기예요.', '이어폰', '보라'],
 ['말', '멈추지 않는 행동파', '생각보다 몸이 먼저 움직이는 타입이에요. 2027년엔 새로운 곳, 새로운 사람과 인연이 잘 닿아요. 떠나고 싶을 땐 떠나 보세요.', '편한 운동화', '빨강'],
 ['양', '다정한 해결사', '누가 힘들면 그냥 못 지나치는 사람이에요. 2027년은 양띠해라 당신의 다정함이 더 주목받아요. 나를 챙기는 일도 일정에 넣어 주세요.', '포근한 머플러', '크림'],
 ['원숭이', '재치 만렙 아이디어 뱅크', '같은 걸 봐도 다르게 보는 사람이에요. 2027년엔 재미로 시작한 일이 진짜 일이 될 수 있어요. 떠오른 아이디어는 바로 해 보세요.', '스티커', '노랑'],
 ['닭', '디테일 장인', '남들이 못 보는 디테일을 잡아내는 타입이에요. 2027년엔 정리하고 다듬는 일에서 실력이 드러나요. 미뤄 둔 정리를 끝내면 운이 들어와요.', '손거울', '하양'],
 ['강아지', '의리파 수호자', '내 사람은 끝까지 지키는 사람이에요. 2027년엔 믿을 만한 사람과 손잡을 일이 생겨요. 혼자 다 하려고 하지 않아도 돼요.', '커플 아이템', '갈색'],
 ['돼지', '복 부르는 낙천가', '어디서든 복을 몰고 다니는 타입이에요. 2027년엔 즐겁게 한 일이 뜻밖의 수입으로 이어질 수 있어요. 맛있는 거 먹으며 계획 세우세요.', '동전 지갑', '골드'],
]
G = [[8, 0, 4], [2, 6, 10], [5, 9, 1], [11, 3, 7]]  # 도전·열정·계획·감성 (삼합 묶음)
# 질문: 각 보기는 [도전, 열정, 계획, 감성] 순서
QT = [
 ['2027년 1월 1일, 제일 먼저 하고 싶은 것은?', ['올해 해볼 새로운 일 적기', '해돋이 보러 출발', '다이어리에 1년 계획 세우기', '좋아하는 사람들에게 새해 인사']],
 ['갑자기 하루 휴가가 생겼다!', ['가 본 적 없는 동네 탐험', '운동하거나 밖에서 실컷 놀기', '밀린 일 싹 정리', '친구 불러 맛집 가기']],
 ['친구들 단톡방에서 나는?', ['새로운 놀거리 제안 담당', '일단 만나자고 하는 사람', '날짜·장소 정리 담당', '리액션·공감 담당']],
 ['돈이 생기면 제일 먼저?', ['궁금했던 것에 투자해 보기', '바로 여행 예약', '일단 저축 계획부터', '고마운 사람 선물 사기']],
 ['처음 가는 식당에서 메뉴 고를 때', ['처음 보는 메뉴 도전', '제일 맵고 센 메뉴', '후기 보고 검증된 메뉴', '같이 간 사람이 먹고 싶은 걸로']],
 ['일이 꼬였을 때 나는', ['다른 방법을 새로 찾는다', '일단 부딪혀서 뚫는다', '원인부터 차근차근 따진다', '누군가와 얘기하며 마음부터 푼다']],
 ['내가 듣고 싶은 칭찬은?', ['"그런 생각을 어떻게 했어?"', '"역시 너밖에 없다!"', '"진짜 꼼꼼하다"', '"너랑 있으면 편해"']],
 ['2027년 꼭 이루고 싶은 것은?', ['새로운 분야 도전', '몸으로 하는 큰 목표 달성', '돈·커리어 차곡차곡 쌓기', '소중한 사람들과 더 가까워지기']],
 ['단체 사진 찍을 때 나는', ['특이한 포즈 제안', '맨 앞 가운데', '구도랑 각도 체크', '옆 사람 챙기며 자리 양보']],
 ['밤 12시, 나는 주로', ['새로운 아이디어 검색 중', '아직 밖이거나 운동 중', '내일 할 일 체크 중', '친구랑 통화나 메시지 중']],
 ['선물을 고를 때 기준은?', ['남들이 안 줄 것 같은 특별한 것', '받자마자 신나는 것', '오래 두고 쓸 실용적인 것', '받는 사람 취향 저격']],
 ['한 해를 돌아볼 때 제일 뿌듯한 순간은?', ['처음 해 본 일을 해냈을 때', '목표를 달성했을 때', '계획대로 착착 됐을 때', '누군가 나 덕분에 웃었을 때']],
]
REL6 = {(0, 1), (2, 11), (3, 10), (4, 9), (5, 8), (6, 7)}
WON = {(0, 7), (1, 6), (2, 9), (3, 8), (4, 11), (5, 10)}


def pair(a, b):
    x = (min(a, b), max(a, b))
    if a == b: return ['같은 수호동물', 88, '생각하는 방식이 똑같아서 말 안 해도 통해요. 둘이 경쟁만 안 하면 최강 팀!']
    if x in REL6: return ['찰떡 단짝', 98, '서로 부족한 부분을 딱 채워 주는 조합이에요. 2027년에 같이 뭘 하든 잘 풀려요.']
    if any(a in g and b in g for g in G): return ['드림팀', 93, '같은 목표를 보면 시너지가 폭발하는 조합. 같이 계획 하나 세워 보세요.']
    if (a - b) % 12 == 6: return ['티키타카 라이벌', 72, '정반대라 자꾸 부딪히지만 그래서 서로 배우는 게 많아요. 속도만 맞추면 돼요.']
    if x in WON: return ['밀당 조합', 76, '가끔 서운함이 쌓일 수 있어요. 섭섭한 건 바로 말하기, 이것만 지키면 OK.']
    return ['편안한 사이', 84, '특별히 부딪힐 일 없이 편하게 오래 가는 조합이에요.']


def data():
    qs = []
    for q, (t, opts) in enumerate(QT):
        o = [[opts[j], G[j][(q + j) % 3]] for j in range(4)]
        k = q % 4
        o = o[k:] + o[:k]
        qs.append([t, o])
    P = {f'{a}-{b}': pair(a, b) for a in range(12) for b in range(12)}
    return qs, P


def app(from_k=None):
    qs, P = data()
    js = r'''<script>
var Q=%Q%,R=%R%,S=%S%,P=%P%,FROM=%F%,GR=%G%,i=0,sc=[],ls=[];
function start(){i=0;sc=[0,0,0,0,0,0,0,0,0,0,0,0];ls=sc.slice();MG.ev('mg_gd_start',{from:FROM===null?'':S[FROM]});q();window.scrollTo(0,MG.$('box').offsetTop-70);}
function q(){var x=Q[i];MG.$('box').innerHTML='<div class="fade"><div class="note">'+(i+1)+' / '+Q.length+'</div><div class="prog"><i style="width:'+(i/Q.length*100)+'%"></i></div><div class="q"><div class="qt">'+x[0]+'</div>'+x[1].map(function(o){return '<button class="opt" onclick="ans('+o[1]+')">'+o[0]+'</button>';}).join('')+'</div></div>';}
function gs(k){for(var g=0;g<4;g++)if(GR[g].indexOf(k)>=0)return GR[g].reduce(function(a,x){return a+sc[x];},0);return 0;}
function ans(k){sc[k]++;ls[k]=i+1;i++;if(i<Q.length)q();else{var best=0;for(var j=1;j<12;j++){var d=sc[j]-sc[best]||gs(j)-gs(best)||ls[j]-ls[best];if(d>0)best=j;}MG.save('mg_gd',best);show(best);}}
function show(k){var r=R[k];
 var h='<div class="fade"><div class="big">'+MG.img('z'+k,'res-img',r[0])+'<small>2027년 나를 지켜 줄 수호동물은</small><b>'+r[1]+' '+r[0]+'</b></div><p style="margin-top:14px">'+r[2]+'</p>'
 +'<div class="grid"><div class="tile t-mint"><b>🍀 행운 아이템</b><small>'+r[3]+'</small></div><div class="tile t-lav"><b>🎨 행운 컬러</b><small>'+r[4]+'</small></div></div>';
 if(FROM!==null){var p=P[FROM+'-'+k];h+='<div class="card" style="margin-top:14px;background:linear-gradient(135deg,#fff0f6,#f3ecff)"><h3 class="mt0 center">친구('+R[FROM][0]+') × 나('+r[0]+')</h3><div class="row" style="justify-content:center">'+MG.img('z'+FROM,'','').replace('class=""','style="width:84px;height:84px"')+'<span style="font-size:1.6rem;align-self:center">💞</span>'+MG.img('z'+k,'','').replace('class=""','style="width:84px;height:84px"')+'</div><p class="center" style="font-size:1.3rem;margin:6px 0"><b>'+p[0]+' · '+p[1]+'점</b></p><p class="center">'+p[2]+'</p></div>';MG.ev('mg_gd_pair',{a:S[FROM],b:S[k]});}
 h+='<div class="row" style="margin-top:14px"><button class="btn" style="flex:1" onclick="sh('+k+')">💌 친구에게 보내고 궁합 보기</button></div><div class="row" style="margin-top:8px"><button class="btn share" style="flex:1" onclick="card('+k+')">📸 결과 카드 저장</button><button class="btn ghost" style="flex:1" onclick="start()">다시 하기</button></div>'
 +'<div class="card" style="margin-top:14px"><h3 class="mt0">'+r[0]+' 수호동물의 진짜 2027 운세는?</h3><p class="note">테스트는 성향, 사주는 타이밍! 생년월일로 2027년 좋은 달·조심할 달을 짚어 드려요.</p><div class="grid"><a class="tile t-pink" href="/2027" onclick="MG.ev(\'mg_gd_to\',{p:\'ny27\'})">'+MG.img('p-ny27','tile-img')+'<b>2027 신년운세</b><small>1~3월 무료로 보기</small></a><a class="tile t-lav" href="/gunghap" onclick="MG.ev(\'mg_gd_to\',{p:\'gh\'})">'+MG.img('p-gh','tile-img')+'<b>진짜 사주 궁합</b><small>생년월일로 몇 점?</small></a></div></div></div>';
 MG.$('box').innerHTML=h;MG.ev('mg_gd_done',{r:S[k]});window.scrollTo(0,MG.$('box').offsetTop-70);}
function url(k){return 'https://unse.jobok.co.kr/test/guardian/'+S[k];}
function sh(k){MG.share('내 2027 수호동물은 '+R[k][1]+' '+R[k][0],'내 2027 수호동물은 '+R[k][1]+' '+R[k][0]+'래 ㅋㅋ 너는 뭐 나와? 우리 궁합도 나옴',url(k));MG.ev('mg_share',{page:'guardian',r:S[k]});}
function card(k){MG.shareCard({img:'/img/z'+k+'.webp',kicker:'2027 수호동물 테스트',title:R[k][1]+' '+R[k][0],sub:'2027년 나를 지켜 줄 수호동물',lines:['행운 아이템: '+R[k][3],'행운 컬러: '+R[k][4]],path:'/test/guardian'},'내 2027 수호동물은 '+R[k][0]+'래! 너는?',url(k));}
</script>'''
    return (js.replace('%Q%', json.dumps(qs, ensure_ascii=False)).replace('%R%', json.dumps(R, ensure_ascii=False))
            .replace('%S%', json.dumps(SLUG)).replace('%P%', json.dumps(P, ensure_ascii=False)).replace('%G%', json.dumps(G)).replace('%F%', 'null' if from_k is None else str(from_k)))


ABOUT = '''<section class="card prose"><h2 class="mt0">2027 수호동물 테스트란?</h2><p>질문 12개에 답하면 2027년 나를 지켜 줄 수호동물 12가지 중 하나가 나와요. 기회 사냥꾼 쥐부터 복 부르는 낙천가 돼지까지, 결과마다 2027년 한 줄 풀이와 행운 아이템·행운 컬러를 알려 드려요.</p>
<p>결과를 친구에게 보내면 친구가 테스트를 마친 뒤 <b>두 사람의 수호동물 궁합</b>이 바로 나와요. 찰떡 단짝, 드림팀, 티키타카 라이벌 중 우리는 어떤 조합일까요?</p>
<p class="note">수호동물은 태어난 해의 띠와는 달라요. 내 띠로 보는 2027년 운세는 신년운세에서 확인하세요.</p></section>'''
FAQ = [('2027 수호동물 테스트는 몇 문항인가요?', '전체 12문항이고 1분 정도 걸려요.'), ('결과는 몇 가지인가요?', '12가지 수호동물이 있어요.'), ('친구와 궁합은 어떻게 보나요?', '결과 화면에서 친구에게 보내기를 누르세요. 친구가 그 링크로 테스트를 마치면 두 사람의 조합이 나와요.')]
START = '''<section class="card" id="box"><div class="center"><div>''' + ''.join(IMG(f'z{k}', '', '').replace('class=""', 'style="width:64px;height:64px"') for k in [0, 3, 7, 11]) + '''</div><p>%s</p><button class="btn w" onclick="start()">테스트 시작하기</button><p class="note">전체 12문항 · 약 1분 · 무료</p></div></section>'''


def pages():
    out = {}
    body = START % '질문 12개면 끝! 2027년 나를 지켜 줄 수호동물은 누구일까요?' + ABOUT
    out['test/guardian.html'] = page('/test/guardian', '2027 수호동물 테스트 무료 — 내년 나를 지켜 줄 동물은? | 운세보는 호랭이',
        '무료 2027 심리테스트. 12문항으로 알아보는 2027년 나의 수호동물과 행운 아이템·행운 컬러. 친구에게 보내면 둘의 수호동물 궁합까지 나와요.',
        '2027 수호동물 테스트 🐾', body, app(), FAQ, [('테스트', '/test/guardian')], og_title='2027년 나를 지켜 줄 수호동물은? 🐾',
        kw='2027 테스트,심리테스트,수호동물 테스트,신년 테스트,무료 심리테스트', og_img='/img/og/gd-main.jpg')
    for k, s in enumerate(SLUG):
        r = R[k]
        top = f'''<section class="card center" style="background:linear-gradient(135deg,#fff0f6,#f3ecff)"><p class="note">친구가 받은 결과예요 👀</p>{IMG(f"z{k}", "res-img", r[0])}<h2 style="margin:6px 0">{r[1]} {r[0]}</h2><p>{r[2]}</p><button class="btn w" style="margin-top:6px" onclick="start()">나도 해 보고 친구랑 궁합 보기 💞</button><p class="note">12문항 · 1분 · 무료</p></section>'''
        body = top + START % '나도 해 보고 친구와 수호동물 궁합 보기 💞' + ABOUT
        out[f'test/guardian/{s}.html'] = page(f'/test/guardian/{s}', f'2027 수호동물 {r[1]} {r[0]} — 수호동물 테스트 결과 | 운세보는 호랭이',
            f'2027 수호동물 테스트 결과: {r[1]} {r[0]}. {r[2][:60]}… 나도 테스트하고 친구와 수호동물 궁합 보기.',
            f'친구의 2027 수호동물은 {r[0]} 🐾', body, app(k), FAQ, [('테스트', '/test/guardian'), (r[0], f'/test/guardian/{s}')],
            og_title=f'내 2027 수호동물은 {r[1]} {r[0]}! 너는? 🐾', kw='2027 테스트,수호동물 테스트,심리테스트', og_img=f'/img/og/gd-{s}.jpg')
    return out
