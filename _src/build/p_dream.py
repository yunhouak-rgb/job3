import json
import dream_more as DM
from common import *
from p_main import IMG
from dream_data import D, EXTRA

TONE = {'길': ('good', '길몽'), '흉': ('bad', '조심하라는 꿈'), '반반': ('soso', '상황 따라 달라요')}
CTA = {
    'ny27': ('/2027', '🧧 2027 신년운세', '재물운·좋은 달까지 2027년 흐름 보기'),
    'today': ('/today', '☀️ 오늘의 운세', '꿈 꾼 오늘, 내 운세는?'),
    'saju': ('/saju', '🌙 무료 사주', '내 일주와 오행으로 흐름 보기'),
    'naming': ('/naming', '👶 태몽이라면? 사주 작명', '아기 사주에 맞는 이름 찾기'),
    'reunion': ('/reunion', '💔 재회운', '2027년 다시 만날 흐름 보기'),
    'love27': ('/love', '💘 2027 연애·결혼운', '인연이 오는 달 보기'),
    'bujeok': ('/bujeok', '🧧 행운 부적', '불안할 때 내 사주 맞춤 부적'),
    'son': ('/son-eomneun-nal', '📅 2027 손없는날', '이사 날짜 확인하기'),
}


def card(x, small=False):
    s, n = x[0], x[1]
    t = TONE[x[4]]
    return f'<a class="dcard" href="/kkum/{s}"><b>{n}</b> <span class="tag {t[0]}">{t[1]}</span>{"" if small else "<small>" + x[5][:46] + "…</small>"}</a>'


def hub():
    gil = [x for x in D if x[4] == '길']
    body = f'''<div class="center" style="margin-top:-14px">{IMG('tg-fan', 'hero-img', '꿈해몽 호랭이')}<p style="color:var(--sub);margin:0">어젯밤 꿈, 길몽일까? 꿈 내용을 적으면 바로 풀어 줘요</p></div>
<section class="card"><h2 class="mt0">🔎 꿈해몽 검색</h2>
<label class="f" for="dq">꿈 내용 (짧게 적어도 돼요)</label><input class="in" id="dq" placeholder="예) 뱀한테 물렸어요 / 이빨이 빠졌어요" onkeydown="if(event.key==='Enter')dfind()">
<div style="margin-top:12px"><button class="btn w" onclick="dfind()">꿈 풀이 보기 🌙</button></div><div id="dout"></div></section>
<section class="card"><h2 class="mt0">꿈해몽 풀이사전 {len(D)}가지</h2>
<div class="seg" style="margin-bottom:10px"><label><input type="radio" name="dt" value="" checked onchange="dfil()"> 전체</label><label><input type="radio" name="dt" value="good" onchange="dfil()"> 길몽</label><label><input type="radio" name="dt" value="bad" onchange="dfil()"> 조심</label><label><input type="radio" name="dt" value="soso" onchange="dfil()"> 반반</label></div>
<div class="dlist" id="dlist">{''.join(card(x) for x in D)}</div></section>
<section class="card"><h2 class="mt0">🍀 재물 길몽 모음</h2><p>전통 해몽에서 돈이 들어온다고 많이 보는 꿈이에요.</p><div class="dlist">{''.join(card(x, True) for x in gil if x[8] == 'ny27')}</div></section>
<section class="card"><h2 class="mt0">👶 태몽으로 많이 꾸는 꿈</h2><div class="dlist">{''.join(card(x, True) for x in D if x[8] == 'naming')}</div><p class="note">태몽을 꿨다면 → <a href="/naming">아기 사주 맞춤 이름 찾기</a></p></section>
<section class="card prose"><h2 class="mt0">꿈해몽, 이렇게 봐 주세요</h2>
<p>꿈해몽은 예부터 전해 온 상징 풀이예요. 같은 꿈이라도 책과 지역마다 풀이가 다르고, 꿈속 감정과 지금 내 상황에 따라 뜻이 달라져요. 운세보는 호랭이는 전통 해몽에서 흔히 쓰는 풀이를 모으고, 요즘 상황에 맞게 함께 볼 점을 덧붙였어요.</p>
<p>꿈은 미래를 정하지 않아요. 좋은 꿈은 기분 좋게, 나쁜 꿈은 조심하라는 신호 정도로 가볍게 받아들여 주세요. 무서운 꿈이 계속되거나 잠을 이루기 힘들다면 생활 리듬을 먼저 살피고, 필요하면 전문가와 이야기해 보세요.</p></section>'''
    idx = [[x[0], x[1], (x[1].replace(' ', '') + ' ' + x[3]).split(), TONE[x[4]][0]] for x in D]
    js = '<script>var DI=' + json.dumps(idx, ensure_ascii=False) + r''';
function dfind(){var q=(MG.$('dq').value||'').replace(/\s+/g,'');if(!q){alert('꿈 내용을 적어 주세요');return;}
 var sc=DI.map(function(d){var s=0;d[2].forEach(function(w){w=w.replace(/꿈$/,'');var k=q.indexOf(w);if(k<0||!w)return;if(w.length===1&&/[렸리려린]/.test(q.charAt(k+1)))return;s+=w.length*w.length;});return[s,d];}).filter(function(z){return z[0]>0;}).sort(function(a,b){return b[0]-a[0];}).slice(0,4);
 MG.ev('mg_dream_search',{hit:sc.length});
 MG.$('dout').innerHTML=sc.length?'<div class="dlist fade" style="margin-top:12px">'+sc.map(function(z){return '<a class="dcard" href="/kkum/'+z[1][0]+'"><b>'+z[1][1]+' 풀이 보기 →</b></a>';}).join('')+'</div>':'<p class="note" style="margin-top:12px">비슷한 꿈을 찾지 못했어요. 아래 풀이사전에서 골라 보세요.</p>';}
function dfil(){var v=document.querySelector('input[name=dt]:checked').value;[].forEach.call(document.querySelectorAll('#dlist .dcard'),function(a){a.style.display=(!v||a.querySelector('.tag.'+v))?'':'none';});}
</script>'''
    faq = [('꿈해몽 무료로 볼 수 있나요?', f'네. 운세보는 호랭이 꿈해몽 풀이사전 {len(D)}가지와 꿈 검색은 모두 무료예요.'),
           ('대표적인 길몽은 무엇인가요?', '전통 해몽에서는 돼지꿈·똥꿈·용꿈·불나는 꿈·조상이 무언가를 주는 꿈을 대표 길몽으로 많이 꼽아요.'),
           ('죽는 꿈은 나쁜 꿈인가요?', '전통 해몽에서는 오히려 새 출발과 변화를 뜻하는 길몽으로 봐요.'),
           ('꿈해몽은 맞나요?', '꿈해몽은 상징 풀이라 과학적 근거가 있는 예측은 아니에요. 재미와 마음 정리용으로 봐 주세요.')]
    return page('/kkumhaemong', '꿈해몽 풀이사전 무료 — 꿈해몽 검색·길몽 흉몽 총정리 | 운세보는 호랭이', f'무료 꿈해몽 풀이사전 {len(D)}가지. 꿈 내용을 적으면 바로 찾아 주는 꿈해몽 검색, 돼지꿈·똥꿈·뱀꿈·죽는 꿈·이빨 빠지는 꿈 등 상황별 풀이와 길몽·흉몽 모음.', '꿈해몽 풀이사전 🌙', body, js, faq, [('꿈해몽', '/kkumhaemong')], og_title='어젯밤 꿈, 길몽일까? 🌙', kw='꿈해몽,꿈 해몽,꿈해몽 풀이사전,꿈해몽 검색,꿈해몽 사이트,길몽,흉몽', og_img='/img/og/kkumhaemong.jpg')


def dpage(i):
    s, n, kw, alias, tone, summ, cases, mind, cta = D[i]
    t = TONE[tone]
    c = CTA[cta]
    rel = [D[(i + k) % len(D)] for k in (1, 2, 3, 5)]
    toc = ''.join(f'<li>{a}</li>' for a, _ in cases)
    secs = ''.join(f'<h3>{a}</h3><p>{b}</p>' for a, b in cases)
    ld = {'@context': 'https://schema.org', '@type': 'Article', 'headline': kw, 'description': summ, 'datePublished': '2026-12-16', 'dateModified': '2026-12-17', 'author': {'@type': 'Organization', 'name': '운세보는 호랭이 편집팀', 'url': SITE + '/about'}, 'publisher': {'@type': 'Organization', 'name': NAME}, 'image': RAWOG + f'/img/og/kkum-{s}.jpg', 'mainEntityOfPage': SITE + f'/kkum/{s}'}
    body = '<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>' + f'''<p class="center note" style="margin-top:-12px">운세보는 호랭이 편집팀 · 2026-12-16 작성</p>
<section class="card answer"><p><span class="tag {t[0]}">{t[1]}</span> {summ}</p></section>
<section class="card prose"><h2 class="mt0">{n} 상황별 풀이</h2><ul class="note">{toc}</ul>{secs}</section>
''' + ''.join(f'<section class="card prose"><h2 class="mt0">{h}</h2>{x}</section>' for h, x in EXTRA.get(s, [])) + (f'<section class="card prose"><h2 class="mt0">{n} 더 찾아보는 장면</h2>' + ''.join(f'<h3>{h}</h3><p>{x}</p>' for h, x in DM.V[s]) + '</section>' if s in DM.V else '') + f'''<section class="card prose"><h2 class="mt0">마음으로 보면</h2><p>{mind}</p></section>
<section class="card center"><h2 class="mt0">꿈 꾼 날, 함께 보면 좋아요</h2><a class="btn w" href="{c[0]}" onclick="MG.ev('mg_dream_cta',{{d:'{s}',to:'{c[0]}'}})">{c[1]}</a><p class="note">{c[2]}</p>
<p><a href="/kkumhaemong">🔎 다른 꿈 검색하기</a></p></section>
<section class="card"><h2 class="mt0">다른 꿈 풀이</h2><div class="dlist">{''.join(card(x, True) for x in rel)}</div></section>
<p class="note center">꿈해몽은 전통 상징 풀이를 모은 것이라 책과 지역마다 다를 수 있어요. 재미와 참고용으로 봐 주세요.</p>'''
    faq = [(f'{n}은 길몽인가요?', summ.split('. ')[0] + '.')] + [(f'{a}은 무슨 뜻인가요?', b) for a, b in cases[:3]] + ([DM.Q[s]] if s in DM.Q else [])
    first = cases[0][0]
    return page(f'/kkum/{s}', _dt(kw, cases), _dd(kw, summ, cases), f'{kw} 🌙', body, '', faq, [('꿈해몽', '/kkumhaemong'), (n, f'/kkum/{s}')], og_title=f'{n}, 길몽일까? 🌙', kw=f'{kw},{n},{n} 해몽,{n} 뜻,꿈해몽', app=False, og_img=f'/img/og/kkum-{s}.jpg')


def _dd(kw, summ, cases):
    s = summ.split('. ')[0].rstrip('.') + '.'
    a = f'{kw} 무료 풀이. {s} {cases[0][0]}, {cases[1][0]} 등 상황별 뜻을 정리했어요.'
    return a if len(a) <= 130 else f'{kw} 무료 풀이. {s} {cases[0][0]} 등 상황별 뜻을 정리했어요.'


def _dt(kw, cases):
    """제목: 대표 검색어 + 겹치지 않는 상황 1~2개, 브랜드 포함 45자 안쪽"""
    base = kw.replace(' 해몽', '').replace(' ', '')
    c = [a for a, _ in cases if a.replace(' ', '') != base] or [cases[0][0]]
    t = f'{kw} — {c[0]}'
    if len(c) > 1 and len(t + c[1]) + 1 <= 34: t += '·' + c[1]
    return t + ' | 운세보는 호랭이'


def pages():
    o = {'kkumhaemong.html': hub()}
    for i in range(len(D)):
        o[f'kkum/{D[i][0]}.html'] = dpage(i)
    return o
