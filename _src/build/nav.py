"""사이트 구조(메뉴·페이지 안 이동·모바일 전체 메뉴·푸터)의 단일 기준.
메뉴를 바꿀 때는 여기만 고친다. (분류 키, 메뉴 이름, 대표 주소, [(주소, 이름, 한 줄 설명)])"""
GROUPS = [
    ('ny', '2027 신년', '/2027', [
        ('/2027', '신년운세', '생일로 보는 열두 달 달력'),
        ('/year', '출생연도별', '태어난 해만 누르면 끝'),
        ('/family', '가족운세', '온 가족을 한 장으로'),
        ('/tojeong', '토정비결', '144괘 중 내 괘'),
        ('/column/samjae-2027', '삼재띠', '2027년 삼재는 무슨 띠'),
        ('/good-day', '좋은 날 찾기', '이사·계약·개업 날짜'),
        ('/son-eomneun-nal', '손없는날', '이사하기 좋은 날짜'),
        ('/calendar-2027', '2027 달력', '공휴일과 음력 날짜'),
    ]),
    ('sj', '사주', '/saju', [
        ('/saju', '무료 사주풀이', '타고난 성격과 일주 동물'),
        ('/today', '오늘의 운세', '오늘 하루 점수'),
        ('/daeun', '대운표', '10년마다 바뀌는 운'),
        ('/manseryeok', '만세력', '사주 여덟 글자와 대운'),
        ('/dohwasal', '도화살 확인', '내 사주에 도화가 있을까'),
        ('/yeokmasal', '역마살 확인', '움직여야 풀리는 사주일까'),
        ('/ohaeng', '오행 테스트', '많은 기운과 없는 기운'),
        ('/lunar-converter', '음력 양력 변환', '음력 생일을 양력으로'),
        ('/column/60gapja', '60갑자 일주표', '내 일주 찾아보기'),
    ]),
    ('gh', '궁합·연애', '/gunghap', [
        ('/gunghap', '궁합 보기', '두 사람 생일로 보는 점수'),
        ('/love', '연애·결혼운', '인연이 오는 달'),
        ('/tti-gunghap', '띠 궁합표', '열두 띠 한눈에'),
        ('/name-gunghap', '이름 궁합', '획수로 보는 궁합'),
        ('/reunion', '재회운', '다시 연락이 닿는 달'),
    ]),
    ('dr', '꿈해몽·타로', '/kkumhaemong', [
        ('/kkumhaemong', '꿈해몽 사전', '꿈 내용으로 검색'),
        ('/tarot', '무료 타로', '카드 한 장의 메시지'),
        ('/column/tarot-meaning', '타로카드 의미', '메이저 22장 풀이'),
        ('/column/taemong', '태몽', '동물·과일 태몽 풀이'),
    ]),
    ('nm', '이름·부적', '/naming', [
        ('/naming', '아기 작명', '사주에 맞는 이름 후보'),
        ('/gaemyeong', '개명', '지금 이름 진단과 후보'),
        ('/column/inmyeong-hanja', '인명용 한자', '이름에 쓰는 한자 확인'),
        ('/bujeok', '부적 만들기', '행운 배경화면'),
    ]),
    ('ts', '재미 테스트', '/test/guardian', [
        ('/test/guardian', '수호동물', '2027년 나를 지키는 동물'),
        ('/test/love-animal', '연애 동물', '연애할 때 나는 어떤 동물'),
        ('/test/past-life', '조선 전생', '나는 조선에서 누구였을까'),
        ('/unse-ppopgi', '운세 뽑기', '하루 한 번 포춘쿠키'),
    ]),
]
COL = ('/columns', '읽을거리')
SHOP = ('/shop', '리포트 상점')

PREFIX = [('/tti/', 'ny'), ('/kkum/', 'dr'), ('/tarot-card/', 'dr'), ('/bujeok-', 'nm'), ('/test/guardian/', 'ts')]


def group_of(path):
    for g in GROUPS:
        if any(path == h for h, _, _ in g[3]):
            return g
    for pre, k in PREFIX:
        if path.startswith(pre):
            return next(g for g in GROUPS if g[0] == k)
    return None


def _cur(h, path):
    if h == path:
        return ' aria-current="page"'
    if (path.startswith('/kkum/') and h == '/kkumhaemong') or (path.startswith('/tarot-card/') and h == '/column/tarot-meaning') or (path.startswith('/bujeok-') and h == '/bujeok') or (path.startswith('/test/guardian/') and h == '/test/guardian') or (path.startswith('/tti/') and h == '/year'):
        return ' aria-current="true"'
    return ''


def top(path):
    g0 = group_of(path)
    out = ''
    for k, n, h, items in GROUPS:
        on = ' on' if g0 and g0[0] == k else ''
        out += f'<li class="g{on}"><a href="{h}">{n}</a><div class="dd"><ul>' + ''.join(f'<li><a href="{a}"{_cur(a, path)}><b>{b}</b><small>{c}</small></a></li>' for a, b, c in items) + '</ul></div></li>'
    con = ' on' if path == '/columns' or (path.startswith('/column/') and not g0) else ''
    return f'<nav class="gnb" aria-label="주 메뉴"><ul>{out}<li class="g{con}"><a href="{COL[0]}">{COL[1]}</a></li></ul></nav><a class="shopbtn" href="{SHOP[0]}">{SHOP[1]}</a><button type="button" class="mbtn" aria-expanded="false" aria-controls="allmenu" onclick="MG.menu()"><i></i><i></i><i></i><span class="sr">전체 메뉴</span></button>'


def sub(path):
    g = group_of(path)
    if not g:
        return ''
    return f'<nav class="snb" aria-label="{g[1]} 메뉴"><div class="in"><b>{g[1]}</b>' + ''.join(f'<a href="{a}"{_cur(a, path)}>{b}</a>' for a, b, _ in g[3]) + '</div></nav>'


def sheet(path):
    s = ''.join(f'<section><h2>{n}</h2><ul>' + ''.join(f'<li><a href="{a}"{_cur(a, path)}>{b}</a></li>' for a, b, _ in items) + '</ul></section>' for _, n, _, items in GROUPS)
    return f'<div id="allmenu" hidden><div class="amh"><b>전체 메뉴</b><button type="button" onclick="MG.menu(false)" aria-label="닫기">✕</button></div><div class="amb"><a class="amshop" href="{SHOP[0]}"><b>{SHOP[1]}</b><small>신년운세·가족·궁합 리포트</small></a>{s}<section><h2>{COL[1]}</h2><ul><li><a href="{COL[0]}">칼럼 전체 보기</a></li></ul></section></div></div>'


ICO = {
    'home': '<path d="M3 11.5 12 4l9 7.5M5.5 10v10h13V10"/>',
    'cal': '<rect x="3.5" y="5.5" width="17" height="15" rx="2.5"/><path d="M3.5 10h17M8 3.5v4M16 3.5v4"/>',
    'heart': '<path d="M12 20s-7.5-4.6-7.5-10A4.2 4.2 0 0 1 12 7.4 4.2 4.2 0 0 1 19.500 10c0 5.400-7.500 10-7.500 10z"/>',
    'moon': '<path d="M19.500 14.500A8 8 0 1 1 9.500 4.500a6.500 6.500 0 0 0 10 10z"/>',
    'all': '<path d="M4 7h16M4 12h16M4 17h16"/>',
}


def ico(k):
    return f'<svg viewBox="0 0 24 24" width="24" height="24" fill="none" stroke="currentColor" stroke-width="1.900" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICO[k]}</svg>'


def tabbar(path):
    g = group_of(path)
    k = g[0] if g else ''
    T = [('/', '홈', 'home', path == '/'), ('/2027', '2027', 'cal', k == 'ny'), ('/gunghap', '궁합', 'heart', k == 'gh'), ('/kkumhaemong', '꿈해몽', 'moon', k == 'dr')]
    return ''.join(f'<a href="{h}"{" class=on" if on else ""}>{ico(i)}{n}</a>' for h, n, i, on in T) + f'<button type="button" onclick="MG.menu()">{ico("all")}전체 메뉴</button>'


def foot():
    return '<div class="fmap">' + ''.join(f'<div><b>{n}</b>' + ''.join(f'<a href="{a}">{b}</a>' for a, b, _ in items) + '</div>' for _, n, _, items in GROUPS) + '</div>'


def side(path):
    """PC 오른쪽 칸: 신년운세 유도 + 가족운세 + 같은 분류의 다른 메뉴"""
    if path in ('/', '/shop', '/404', '/about', '/privacy', '/columns'):
        return ''
    a = '<a class="sd1" href="/2027" onclick="MG.ev(\'mg_side\',{p:\'ny27\'})"><img src="/img/tg-fan.webp" alt="" width="120" height="111" loading="lazy"><b>내 2027년,<br>힘이 실리는 달은?</b><span>생일만 넣으면 1~3월 무료</span><i>내 달력 보기</i></a>' if path != '/2027' else '<a class="sd1" href="/family" onclick="MG.ev(\'mg_side\',{p:\'fam\'})"><img src="/img/tg-read.webp" alt="" width="120" height="117" loading="lazy"><b>우리 가족은<br>어떤 해일까?</b><span>부모님·배우자·아이까지 한 장</span><i>가족운세 보기</i></a>'
    g = group_of(path)
    b = ''
    if g:
        b = f'<div class="sd2"><b>{g[1]} 더 보기</b>' + ''.join(f'<a href="{h}"><span>{n}</span><small>{d}</small></a>' for h, n, d in g[3] if h != path) + '</div>'
    else:
        b = '<div class="sd2"><b>많이 찾는 메뉴</b>' + ''.join(f'<a href="{h}"><span>{n}</span><small>{d}</small></a>' for h, n, d in [GROUPS[0][3][1], GROUPS[2][3][0], GROUPS[3][3][0], GROUPS[1][3][2]]) + '</div>'
    return f'<aside class="side">{a}{b}</aside>'
