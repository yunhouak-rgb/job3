from common import *
from p_main import BIRTH, IMG
import tti_data as TD

ZN = ['쥐', '소', '호랑이', '토끼', '용', '뱀', '말', '양', '원숭이', '닭', '개', '돼지']
ZS = ['rat', 'ox', 'tiger', 'rabbit', 'dragon', 'snake', 'horse', 'goat', 'monkey', 'rooster', 'dog', 'pig']
# 2027 정미년(未)과의 관계 — 신년운세 페이지와 같은 기준
REL = [
 ('원진', '쥐(子)와 양(未)은 원진 관계예요. 가까운 사이에서 사소한 말이 오해로 번지기 쉬운 흐름으로 봐요. 서운한 일은 쌓아 두지 말고 그때그때 짧게 풀어 주세요.'),
 ('충(축미충)', '소(丑)와 양(未)은 정반대 자리에서 부딪히는 충 관계예요. 이사·이직·부서 이동처럼 생활이 크게 움직이기 쉬운 해로 봐요. 큰 결정은 서두르지 말고 비교해서 정하세요.'),
 ('뚜렷한 합·충 없음', '호랑이(寅)와 양(未) 사이에는 뚜렷한 합이나 충이 없어요. 띠보다 태어난 날(일주)의 흐름이 2027년 운을 더 크게 좌우해요.'),
 ('삼합(해묘미)', '토끼(卯)는 돼지·양과 함께 해묘미 삼합을 이루는 띠예요. 사람을 통해 기회가 오기 쉬운 해로 봐요. 2027년은 해묘미 띠의 삼재가 끝나는 날삼재이기도 해요.'),
 ('뚜렷한 합·충 없음', '용(辰)과 양(未) 사이에는 뚜렷한 합이나 충이 없어 무난한 흐름이에요. 띠보다 일주의 흐름이 더 크게 작용해요.'),
 ('방합(사오미)', '뱀(巳)은 말·양과 함께 사오미 방합을 이루는 띠예요. 흐름을 타기 쉬운 해로 보고, 하던 일에 속도를 붙이기 좋다고 풀어요.'),
 ('육합(오미합)', '말(午)과 양(未)은 짝을 이루는 육합 관계예요. 협력·인연·계약처럼 사람과 손잡는 일에 힘이 붙는 해로 봐요.'),
 ('본명년', '2027년은 양띠의 해, 곧 본명년이에요. 자기 띠의 해는 변화가 많다고 보는 만큼 건강과 체력 관리를 먼저 챙기세요. 해묘미 띠의 날삼재 해이기도 해요.'),
 ('뚜렷한 합·충 없음', '원숭이(申)와 양(未) 사이에는 뚜렷한 합이나 충이 없어요. 띠보다 일주의 흐름이 2027년 운을 더 크게 좌우해요.'),
 ('뚜렷한 합·충 없음', '닭(酉)과 양(未) 사이에는 뚜렷한 합이나 충이 없어 무난한 흐름이에요. 일주로 보는 월별 흐름을 함께 확인해 보세요.'),
 ('형·파', '개(戌)와 양(未)은 형·파 관계로 봐요. 계획이나 약속이 어긋나기 쉬우니 중요한 일정은 한 번 더 확인하는 습관이 도움이 돼요.'),
 ('삼합(해묘미)', '돼지(亥)는 토끼·양과 함께 해묘미 삼합을 이루는 띠예요. 사람 운이 붙는 해로 봐요. 2027년은 해묘미 띠의 삼재가 끝나는 날삼재예요.'),
]
SAM = {3, 7, 11}


def years(z):
    return [y for y in range(1936, 2027) if (y - 4) % 12 == z]


CH = {0: 6, 1: 7, 2: 8, 3: 9, 4: 10, 5: 11}
YUK = {0: 1, 2: 11, 3: 10, 4: 9, 5: 8, 6: 7}
WON = {0: 7, 1: 6, 2: 9, 3: 8, 4: 11, 5: 10}
for _d in (CH, YUK, WON): _d.update({v: k for k, v in list(_d.items())})


def sam(z): return [(z + 4) % 12, (z + 8) % 12]


def samjae_next(z):
    """띠 묶음별 삼재 첫해(들삼재): 신자진=인, 해묘미=사, 인오술=신, 사유축=해"""
    st = {0: 2, 3: 5, 2: 8, 1: 11}[z % 4]
    y = next(y for y in range(2025, 2037) if (y - 4) % 12 == st)
    return y, y + 2


def months(z):
    """2027년 달(절기 기준 지지)과 띠의 관계. 1월=축 … 11월=해, 12월=자"""
    good, care, me = [], [], []
    for m in range(1, 13):
        b = m % 12
        if b == z: me.append(m)
        elif b == YUK[z]: good.append((m, '육합'))
        elif b in sam(z): good.append((m, '삼합'))
        elif b == CH[z]: care.append((m, '충'))
        elif b == WON[z]: care.append((m, '원진'))
    return good, care, me


def L(z): return f'<a href="/tti/{ZS[z]}">{ZN[z]}띠</a>'


def zpage(z):
    n, s = ZN[z], ZS[z]
    rel, txt = REL[z]
    is_sam = z in SAM
    ch, job, money, love, one = TD.Z[z]
    ys = [y for y in range(1948, 2008) if (y - 4) % 12 == z]
    y0, y1 = samjae_next(z)
    g, c, me = months(z)
    mt = lambda l: ', '.join(f'<b>{m}월</b>({k})' for m, k in l)
    stem = lambda y: GZS[(y - 4) % 10]
    sj = ('2027년은 삼재 3년 가운데 마지막 해인 <b>날삼재</b>예요.' if is_sam else f'2027년에는 삼재에 들지 않아요. 다음 삼재는 <b>{y0}~{y1}년</b>이에요.')
    rows = ''.join(f'<tr><td><b>{y}년생</b></td><td>{MG_GZ(y)}</td><td>{TD.COLOR[stem(y)]} {n}</td><td>만 {2027 - y}세</td></tr>' for y in ys)
    ysec = ''.join(f'<h3 id="y{y}">{str(y)[2:]}년생 {n}띠 2027년 운세</h3><p class="note" style="margin:0 0 4px">{TD.COLOR[stem(y)]} {n}띠 · 2027년 만 {2027 - y}세 · 열쇳말 {TD.SIP[stem(y)][1]}</p><p>{TD.Y[y]}</p>' for y in ys)
    jump = ' '.join(f'<a class="chip" href="#y{y}">{str(y)[2:]}년생</a>' for y in ys)
    body = f"""<div class="center" style="margin-top:-14px">{IMG('z%d' % z, 'hero-img', n + '띠')}<p style="color:var(--sub);margin:0">2027 정미년(붉은 양의 해) {n}띠의 한 해 흐름</p></div>
<section class="card answer"><p><b>2027 {n}띠 운세</b> 한 줄 요약 — {txt} {sj}</p></section>
<section class="card prose"><h2 class="mt0">출생연도별 {n}띠 2027년 운세</h2><p>같은 {n}띠라도 태어난 해의 천간이 달라서 2027년과 맺는 관계가 달라요. 내 출생연도를 눌러 보세요.</p><p class="ychips">{jump}</p>{ysec}</section>
<section class="card"><h2 class="mt0">같은 해에 태어나도 생일이 다르면 달라요</h2><p>생년월일을 넣으면 2027년 1~3월 직장·재물·연애운을 무료로 볼 수 있어요.</p>
{BIRTH.format(id='zb')}<div style="margin-top:12px"><button class="btn gold w" onclick="go()">내 생일로 2027 운세 보기</button></div></section>
<section class="card prose"><h2 class="mt0">{n}띠 직장·재물·연애운</h2><h3>직장·사업운</h3><p>{job}</p><h3>재물운</h3><p>{money}</p><h3>연애·가족운</h3><p>{love}</p><p class="tip"><b>올해 한 가지만 한다면</b> {one}</p>
<h2>{n}띠가 기억할 2027년의 달</h2><table class="t"><tr><th>힘이 붙는 달</th><td>{mt(g)}</td></tr><tr><th>속도를 줄일 달</th><td>{mt(c)}</td></tr><tr><th>내 띠의 달</th><td><b>{me[0]}월</b></td></tr></table><p class="note">달의 띠와 {n}띠의 합·충·원진으로 나눴어요. 사주의 달은 절기에 바뀌어서 매달 4~8일 무렵 시작돼요.</p>
<h2>{n}띠 나이와 색 (2027년 기준)</h2><table class="t"><tr><th>출생연도</th><th>간지</th><th>색</th><th>만 나이</th></tr>{rows}</table><p class="note">만 나이는 2027년 생일이 지난 뒤 기준이에요. 1월~2월 초 출생은 입춘 전이면 앞 해 띠로 봐요.</p>
<h2>{n}띠 궁합 좋은 띠</h2><table class="t"><tr><th>잘 어울리는 띠</th><td>{L(sam(z)[0])}·{L(sam(z)[1])} (삼합), {L(YUK[z])} (육합)</td></tr><tr><th>배려가 필요한 띠</th><td>{L(CH[z])} (충), {L(WON[z])} (원진)</td></tr></table><p>띠끼리의 관계를 한눈에 보려면 <a href="/tti-gunghap">띠 궁합표</a>를, 두 사람 생일로 자세히 보려면 <a href="/gunghap">궁합 보기</a>를 이용해 보세요.</p>
<h2>{n}띠 삼재는 언제?</h2><p>{sj} 띠 묶음별 규칙과 나이표는 <a href="/column/samjae-2027">2027년 삼재띠 총정리</a>에 있어요.</p>
<h2>{n}띠 성격</h2><p>{ch}</p>
<h2>다른 띠 2027 운세</h2><p>{' · '.join(L(i) for i in range(12) if i != z)}</p>
<p class="note">출생연도 풀이는 태어난 해 천간과 2027년 천간(정)의 십신 관계를 바탕으로 쓴 재미 콘텐츠예요. 중요한 결정은 실제 상황을 보고 정해 주세요.</p></section>"""
    faq = [(f'2027년 {n}띠 운세는 어떤가요?', txt),
           (f'2027년에 {n}띠는 삼재인가요?', '네. 2027년은 돼지·토끼·양띠의 삼재가 끝나는 날삼재예요.' if is_sam else f'아니요. {n}띠의 다음 삼재는 {y0}년부터 {y1}년까지예요.'),
           (f'{n}띠와 잘 맞는 띠는 무엇인가요?', f'삼합인 {ZN[sam(z)[0]]}띠·{ZN[sam(z)[1]]}띠, 육합인 {ZN[YUK[z]]}띠와 잘 맞는다고 봐요.'),
           (f'{str(ys[2])[2:]}년생 {n}띠는 2027년에 몇 살인가요?', f'{ys[2]}년생은 2027년 생일이 지나면 만 {2027 - ys[2]}세예요.')]
    js = """<script>function go(){var v=MG.$('zb').value;if(!MG.parse(v)){alert('생년월일을 넣어 주세요');return;}MG.rememberBirth(v,MG.$('zbLate').checked);MG.ev('mg_zodiac_go',{z:%d});location.href='/2027';}document.addEventListener('DOMContentLoaded',function(){MG.fillBirth('zb','zbLate');});</script>""" % z
    sy = '·'.join(str(y)[2:] for y in ys if 1954 <= y <= 2001)
    return page(f'/tti/{s}', f'2027 {n}띠 운세 — {sy}년생 출생연도별 운세 | 운세보는 호랭이', f'2027년 {n}띠 운세를 출생연도별로 정리했어요. {sy}년생 풀이, 직장·재물·연애운, 좋은 달, 나이와 색, 궁합 좋은 띠, 삼재 여부까지.', f'2027 {n}띠 운세', body, js, faq, [('2027 신년운세', '/2027'), (f'{n}띠', f'/tti/{s}')], app=False, kw=f'2027 {n}띠 운세,{n}띠 운세,{n}띠 2027,{n}띠 궁합,{n}띠 삼재,' + ','.join(f'{str(y)[2:]}년생 {n}띠 운세' for y in ys))


GZS = '갑을병정무기경신임계'
GZB = '자축인묘진사오미신유술해'


def MG_GZ(y):
    return GZS[(y - 4) % 10] + GZB[(y - 4) % 12] + '년'


def pages():
    return {f'tti/{ZS[z]}.html': zpage(z) for z in range(12)}
