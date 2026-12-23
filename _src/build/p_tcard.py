from common import *
from p_main import IMG
from tarot_data import C

ALIAS = {'fool': '광대', 'death': '데스', 'wheel-of-fortune': '운명의 수레', 'hanged-man': '행맨', 'magician': '매지션'}


def card(i):
    s, n, k, e, pic, up, rv, love, work, adv = C[i]
    al = ALIAS.get(s)
    nm = f'{k}({al})' if al else k
    prv, nxt = C[i - 1] if i > 0 else None, C[i + 1] if i < len(C) - 1 else None
    nav = (f'<a href="/tarot-card/{prv[0]}">← {prv[1]}번 {prv[2]}</a>' if prv else '<span></span>') + (f'<a href="/tarot-card/{nxt[0]}">{nxt[1]}번 {nxt[2]} →</a>' if nxt else '<span></span>')
    body = f'''<div class="center" style="margin-top:-14px">{IMG('tg-shh','hero-img','타로 호랭이')}<p style="color:var(--sub);margin:0">메이저 아르카나 {n}번 · {e}</p></div>
<section class="card answer"><p><b>타로 {nm} 카드 의미</b>는 정방향에서 <b>{up.split('.')[0]}</b>, 역방향에서 <b>{rv.split('.')[0]}</b>입니다. {nm} 카드는 메이저 아르카나 22장 가운데 {n}번 카드입니다.</p></section>
<section class="card prose"><h2 class="mt0">{k} 카드 그림과 상징</h2><p>{pic} 라이더-웨이트 타로를 기준으로 한 설명이며, 덱마다 그림은 조금씩 다를 수 있습니다.</p>
<h2>{k} 카드 정방향 의미</h2><p>{up}</p>
<h2>{k} 카드 역방향 의미</h2><p>{rv}</p>
<table class="t"><tr><th>질문</th><th>{k} 카드 해석</th></tr><tr><td>연애·관계</td><td>{love}</td></tr><tr><td>일·돈</td><td>{work}</td></tr><tr><td>오늘의 조언</td><td>{adv}</td></tr></table>
<h2>{k} 카드, 이렇게 읽어 보세요</h2><p>타로는 한 장의 뜻을 외우는 것보다 지금 내 질문에 대입해 보는 것이 중요합니다. 같은 {k} 카드라도 연애 질문에서는 관계의 흐름으로, 일 질문에서는 일의 단계로 읽습니다. 앞뒤에 함께 나온 카드가 있다면 그 카드와 이어서 하나의 이야기로 풀어 보세요. 역방향은 무조건 나쁜 뜻이 아니라, 카드의 기운이 막혀 있거나 지나친 상태로 보는 경우가 많습니다.</p>
<p>22장 전체 의미는 <a href="/column/tarot-meaning">타로카드 의미 총정리</a>에서 한 표로 볼 수 있습니다. 직접 한 장 뽑아 보고 싶다면 <a href="/tarot">무료 타로</a>를 이용해 보세요.</p></section>
<nav class="card" style="display:flex;justify-content:space-between;gap:8px">{nav}</nav>
<section class="card"><h2 class="mt0">다른 타로카드 의미</h2><p>{' '.join(f'<a class="tag soso" href="/tarot-card/{c[0]}">{c[1]} {c[2]}</a>' for c in C)}</p></section>'''
    faq = [(f'타로 {k} 카드 정방향 뜻은?', up), (f'타로 {k} 카드 역방향 뜻은?', rv), (f'{k} 카드는 연애에서 어떤 의미인가요?', love)]
    kw = f'타로 {k},{k} 카드,타로카드 {k} 의미,{k} 카드 뜻,{k} 역방향,{e}' + (f',{al} 카드,타로 {al}' if al else '')
    return page(f'/tarot-card/{s}', f'타로 {nm} 카드 의미 — 정방향·역방향' + ('·연애 해석' if len(nm) <= 12 else '') + ' | 운세보는 호랭이',
                f'타로카드 {n}번 {nm}({e}) 카드 의미. 정방향은 {up.split(".")[0]}, 역방향은 {rv.split(".")[0]}. 연애·일·돈 해석과 그림 상징까지 정리했습니다.',
                f'타로 {nm} 카드 의미 🔮', body, '', faq, [('타로카드 의미', '/column/tarot-meaning'), (k, f'/tarot-card/{s}')],
                og_title=f'타로 {k} 카드, 무슨 뜻일까? 🔮', kw=kw, app=False, og_img='/img/og/col-tarot-meaning.jpg')


def pages():
    return {f'tarot-card/{C[i][0]}.html': card(i) for i in range(len(C))}
