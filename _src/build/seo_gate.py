"""배포 전 SEO 검사. 하나라도 걸리면 빌드를 멈춘다. (운영자 지시 2026-12-23: SEO·키워드 실수 금지)
새 페이지를 만들면 kw_map.json에 {주소: {kw, ac(자동완성에 나온 실제 검색어), tr(트렌드 상대값, 삼재=1), checked}}를
자동완성에 안 떠도 많이 찾는 말이 있으니(예: 이빨 빠지는 꿈) 둘 중 하나로 확인하고, 버릴 때는 반드시 트렌드까지 본다.
먼저 적어야 한다."""
import re, json, os, html, collections
HERE = os.path.dirname(os.path.abspath(__file__))
TITLE_MAX, DESC = 48, (50, 135)
MINLEN = {'tti/': 1800, 'kkum/': 1450, 'column/': 1500, 'tarot-card/': 1200}
BAN = ['몽글운세', '댓글로 남겨', '댓글에 적어', 'pages.dev']


def text(h):
    m = re.search(r'<main[^>]*>(.*?)</main>', h, re.S)
    return ' '.join(html.unescape(re.sub(r'<script.*?</script>|<style.*?</style>|<[^>]+>', ' ', m.group(1) if m else h, flags=re.S)).split())


def sq(s): return re.sub(r'[\s·,()—\-?!]', '', s)


def check(pages, SITE):
    KW = json.load(open(os.path.join(HERE, 'kw_map.json'), encoding='utf-8'))
    E, T, D, B = [], collections.defaultdict(list), collections.defaultdict(list), collections.defaultdict(dict)
    urls = {'/' + re.sub(r'(index)?\.html$', '', f).rstrip('/') for f in pages}
    for f, h in pages.items():
        if 'content="noindex' in h: continue
        u = '/' + re.sub(r'(index)?\.html$', '', f).rstrip('/')
        t = html.unescape(re.search(r'<title>(.*?)</title>', h, re.S).group(1)); d = html.unescape(re.search(r'name="description" content="(.*?)"', h, re.S).group(1))
        T[t].append(u); D[d].append(u)
        if len(re.findall('<h1', h)) != 1: E.append(f'{u}: H1이 1개가 아님')
        if f'rel="canonical" href="{SITE}{u if u != "/" else "/"}' not in h: E.append(f'{u}: canonical 확인')
        for x in BAN:
            if x in h: E.append(f'{u}: 금지 문구 "{x}"')
        for l in set(re.findall(r'<a [^>]*href="(/[^"#?]*)', h)):
            l2 = l.rstrip('/') or '/'
            if l2 not in urls and not os.path.splitext(l2)[1] and "'" not in l2: E.append(f'{u}: 없는 주소로 링크 {l}')
        if '<html lang="ko' not in h: continue
        if len(t) > TITLE_MAX: E.append(f'{u}: 제목 {len(t)}자 (한도 {TITLE_MAX}) {t}')
        x = text(h)
        for p, n in MINLEN.items():
            if f.startswith(p) and len(x) < n: E.append(f'{u}: 본문 {len(x)}자 (최소 {n})')
            if f.startswith(p): B[p][u] = x
        if u in ('/about', '/privacy', '/shop', '/columns', '/404'): continue
        import json as _j
        for _m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S):
            try: _o = _j.loads(_m)
            except Exception: continue
            for _x in (_o if isinstance(_o, list) else [_o]):
                if _x.get('@type') == 'FAQPage':
                    _q = [sq(e['name']).replace('길몽인가요흉몽인가요', '길몽인가요') for e in _x['mainEntity']]
                    if len(_q) != len(set(_q)): E.append(f'{u}: 자주 묻는 질문이 겹침')
        if 'class="card answer"' not in h and u not in ('/privacy',): E.append(f'{u}: 한 줄 답(answer) 상자 없음')
        _mm = re.search(r'<main[^>]*>(.*?)</main>', h, re.S)
        if 'class="card answer"' in h and (not _mm or 'class="card answer"' not in _mm.group(1) or re.search(r'<div class="hero[^"]*">(?:(?!</h1>).)*</h1>(?:(?!</div>).)*class="card answer"', _mm.group(1), re.S)): E.append(f'{u}: 한 줄 답 상자 위치가 본문 밖이거나 제목 칸 안')
        if not DESC[0] <= len(d) <= DESC[1]: E.append(f'{u}: 설명 {len(d)}자')
        k = KW.get(u)
        if not k: E.append(f'{u}: kw_map.json에 검증된 키워드가 없음'); continue
        if not (k.get('ac') or k.get('tr')): E.append(f'{u}: 자동완성·트렌드 어디에서도 확인되지 않은 키워드 ({k["kw"]})')
        h1 = re.sub('<[^>]+>', '', re.search(r'<h1[^>]*>(.*?)</h1>', h, re.S).group(1))
        w = [sq(y) for y in k['kw'].split()]
        if not all(y in sq(t) for y in w): E.append(f'{u}: 제목에 키워드 "{k["kw"]}" 없음 — {t}')
        if not all(y in sq(h1 + d) for y in w): E.append(f'{u}: H1·설명에 키워드 "{k["kw"]}" 없음')
    E += [f'제목 중복: {v}' for v in T.values() if len(v) > 1] + [f'설명 중복: {v}' for v in D.values() if len(v) > 1]
    # 같은 묶음 안에서 본문이 비슷한 정도(5글자 조각 자카드)
    for p, d in B.items():
        S = {u: {x[i:i + 5] for i in range(len(x) - 4)} for u, x in d.items()}; us = list(S)
        mx = max(((len(S[a] & S[b]) / len(S[a] | S[b]), a, b) for i, a in enumerate(us) for b in us[i + 1:]), default=(0, '', ''))
        print(f'  유사도 최대 {p} {mx[0]:.2f} {mx[1]} {mx[2]}')
        if mx[0] > 0.55: E.append(f'본문이 너무 비슷함 {mx}')
    return E
