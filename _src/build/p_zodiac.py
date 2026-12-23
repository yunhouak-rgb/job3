from common import *
from p_main import BIRTH, IMG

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


def zpage(z):
    n, s = ZN[z], ZS[z]
    ys = years(z)
    rel, txt = REL[z]
    sam = z in SAM
    yrs_txt = '·'.join(str(y) for y in ys[-6:][::-1])
    body = f'''<div class="center" style="margin-top:-14px">{IMG('z%d' % z, 'hero-img', n + '띠')}<p style="color:var(--sub);margin:0">2027 정미년(붉은 양의 해) {n}띠의 한 해 흐름</p></div>
<section class="card"><h2 class="mt0">{n}띠 × 2027 양(未) — {rel}{' · 날삼재' if sam else ''}</h2><p>{txt}</p>
<p class="note">띠는 입춘 기준이에요. 1월~2월 초 출생은 앞 해 띠일 수 있어요(2027년 입춘은 2월 4일).</p></section>
<section class="card"><h2 class="mt0">같은 {n}띠라도 운은 달라요</h2><p>띠는 태어난 해 하나만 봐서 같은 띠면 모두 같은 풀이가 나와요. 실제 사주에서는 <b>태어난 날(일주)</b>이 나를 가장 잘 보여 줘요. 생년월일을 넣으면 2027년 월별 직장·재물·연애운을 무료로 볼 수 있어요.</p>
{BIRTH.format(id='zb')}<div style="margin-top:12px"><button class="btn gold w" onclick="go()">내 생일로 2027 운세 보기 🧧</button></div></section>
<section class="card prose"><h2 class="mt0">{n}띠 출생 연도</h2><table class="t ztable"><tr><th>출생 연도</th><th>간지</th></tr>{''.join(f'<tr><td>{y}년생</td><td>{MG_GZ(y)}</td></tr>' for y in ys[::-1] if y >= 1948)}</table>
<h2>다른 띠 2027 운세</h2><p>{' · '.join(f'<a href="/tti/{ZS[i]}">{ZN[i]}띠</a>' for i in range(12) if i != z)}</p></section>'''
    faq = [(f'2027년 {n}띠 운세는 어떤가요?', f'{n}띠와 2027년 양(未)은 {rel} 관계예요. {txt}'),
           (f'2027년에 {n}띠는 삼재인가요?', ('네. 2027년은 돼지·토끼·양띠의 삼재가 끝나는 날삼재예요.' if sam else f'아니요. 2027년 삼재띠는 돼지·토끼·양띠(날삼재)예요. {n}띠는 해당하지 않아요.')),
           (f'{n}띠는 몇 년생인가요?', f'최근 출생 연도로는 {yrs_txt}년생이에요. 1월~2월 초 출생은 입춘 기준으로 앞 해 띠일 수 있어요.')]
    js = '''<script>function go(){var v=MG.$('zb').value;if(!MG.parse(v)){alert('생년월일을 넣어 주세요');return;}MG.rememberBirth(v,MG.$('zbLate').checked);MG.ev('mg_zodiac_go',{z:%d});location.href='/2027';}document.addEventListener('DOMContentLoaded',function(){MG.fillBirth('zb','zbLate');});</script>''' % z
    _t = f"2027 {n}띠 운세 — {'·'.join(str(y)[2:] for y in ys if 1954 <= y <= 2001)}년생 신년운세 | 운세보는 호랭이"
    _t=_t if len(_t)<=60 else _t.replace('정미년 ','')
    return page(f'/tti/{s}', _t, f'2027년 정미년 {n}띠 운세. {n}띠와 양(未)의 관계({rel}), 삼재 여부, 출생 연도표와 생년월일로 보는 월별 운세까지.', f'2027 {n}띠 운세 {"🐭🐮🐯🐰🐲🐍🐴🐑🐵🐔🐶🐷"[z]}', body, js, faq, [('2027 신년운세', '/2027'), (f'{n}띠', f'/tti/{s}')], app=False, kw=f'2027 {n}띠 운세,{n}띠 운세,{n}띠 2027,{n}띠 신년운세')


GZS = '갑을병정무기경신임계'
GZB = '자축인묘진사오미신유술해'


def MG_GZ(y):
    return GZS[(y - 4) % 10] + GZB[(y - 4) % 12] + '년'


def pages():
    return {f'tti/{ZS[z]}.html': zpage(z) for z in range(12)}
