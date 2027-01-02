import os, sys, re
sys.path.insert(0, os.path.dirname(__file__))
from common import *
import p_main, p_2027, p_more, p_love, p_bujeok, p_zodiac, p_extra, p_tojeong, p_column, p_naming, p_son, p_dream, p_cal, p_game, p_mse, p_tcard, p_guardian, p_year, p_family, p_sinsal, p_luck, intl, shutil

OUT = os.environ.get('OUT', '/home/claude/mgit')
shutil.copytree(os.path.join(os.path.dirname(__file__), '..', 'assets'), os.path.join(OUT, 'assets'), dirs_exist_ok=True)
# 디자인·스크립트 파일 주소에 내용 해시를 붙여, 배포 직후 옛 파일이 섞이지 않게 한다
def _h(m):
    import hashlib
    return m.group(0) + '?v=' + hashlib.md5(open(os.path.join(OUT, m.group(0)[1:]), 'rb').read()).hexdigest()[:8]
IV='v5'  # 그림을 같은 이름으로 바꿨을 때만 올린다
def ver(h):
    h = re.sub(r'(src=\\?["\'])(/img/[a-z0-9-]+\.webp)(?=\\?["\'])', lambda m: m.group(1) + m.group(2) + '?' + IV, h)
    return re.sub(r'(?<=["\'])/assets/[a-z0-9]+\.(?:css|js)(?=["\'])', _h, h)
pages = {
    'index.html': p_main.index(), 'saju.html': p_main.saju(), 'today.html': p_main.today(),
    '2027.html': p_2027.ny2027(), 'gunghap.html': p_more.gunghap(), 'tarot.html': p_more.tarot(),
    'test/love-animal.html': p_more.love_test(), 'love.html': p_love.love(), 'shop.html': p_love.shop(), **p_sinsal.pages(), **p_luck.pages(), **p_bujeok.pages(), **p_zodiac.pages(), **p_extra.pages(), **p_tojeong.pages(), **p_column.pages(), **p_naming.pages(), **p_son.pages(), **p_dream.pages(), **p_cal.pages(), **p_game.pages(), **p_mse.pages(), **p_tcard.pages(), **p_guardian.pages(), **p_year.pages(), **p_family.pages(), **intl.pages(), 'about.html': p_more.about(), 'privacy.html': p_more.privacy(),
}
# 수호동물 결과 12장은 공유용(본문이 거의 같음) → 검색 제외, 사이트맵에서도 뺀다
for k in list(pages):
    if k.startswith('test/guardian/'): pages[k] = pages[k].replace('<link rel="canonical"', '<meta name="robots" content="noindex,follow"><link rel="canonical"', 1)
# 외국어 54쪽: 한국어 핵심 쪽이 먼저 색인되도록 구글에서만 잠시 제외(2026-12-28 운영자 승인). 되돌리려면 INTL_HOLD=False
INTL_HOLD = True
if INTL_HOLD:
    for k in intl.pages(): pages[k] = pages[k].replace('<link rel="canonical"', '<meta name="googlebot" content="noindex,follow"><link rel="canonical"', 1)
NAVER = os.environ.get('NAVER_VERIFY', '')
import geo
for _fn in list(pages):
    _p = '/' + re.sub(r'(index)?\.html$', '', _fn).rstrip('/')
    pages[_fn] = geo.inject(_p or '/', pages[_fn])
open(os.path.join(OUT, 'llms.txt'), 'w').write(geo.LLMS)
import seo_gate
_err = seo_gate.check(pages, SITE)
if _err:
    print('SEO 검사 실패', len(_err)); print('\n'.join(_err[:80]))
    if not os.environ.get('SKIP_GATE'): sys.exit(1)
print('SEO 검사 통과') if not _err else None
for fn, html in pages.items():
    if NAVER:
        html = html.replace('<!-- NAVER_VERIFY -->', f'<meta name="naver-site-verification" content="{NAVER}">')
    p = os.path.join(OUT, fn)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(ver(html))

pri = {**{k: '0.9' for k in [*p_sinsal.pages(), 'good-day.html', 'daeun.html']}, 'year.html': '0.9', 'family.html': '0.9', 'tojeong.html': '0.9', 'naming.html': '0.9', 'gaemyeong.html': '0.9', 'son-eomneun-nal.html': '0.9', 'kkumhaemong.html': '0.9', 'calendar-2027.html': '0.9', 'unse-ppopgi.html': '0.9', 'manseryeok.html': '0.9', **{k: '0.7' for k in p_tcard.pages()}, 'lunar-converter.html': '0.9', **{k: '0.7' for k in p_dream.pages() if k.startswith('kkum/')}, **{k: '0.7' for k in p_column.pages()}, **{k: ('0.8' if k.endswith('index.html') else '0.7') for k in intl.pages()}, **{k: '0.8' for k in p_extra.pages()}, **{k: '0.8' for k in p_bujeok.pages()}, **{k: '0.7' for k in p_zodiac.pages()}, 'index.html': '1.0', '2027.html': '0.9', 'love.html': '0.9', 'shop.html': '0.6', 'saju.html': '0.9', 'gunghap.html': '0.9', 'today.html': '0.8', 'tarot.html': '0.8', 'test/love-animal.html': '0.7', 'test/guardian.html': '0.9', 'about.html': '0.3', 'privacy.html': '0.2'}
import json, hashlib, datetime
LMF = os.path.join(os.path.dirname(__file__), '..', 'lastmod.json')
try: LM = json.load(open(LMF))
except Exception: LM = {}
NOW = datetime.date.today().isoformat()
# 제목·설명·본문이 바뀐 경우에만 수정일을 올린다(메뉴·스크립트 변경은 제외)
def _norm(h): return ''.join(re.findall(r'<title>.*?</title>|<meta name="description"[^>]*>|<main.*?</main>|</main>.*?</html>', h, re.S)[:3])
urls = []
for fn, pr in pri.items():
    loc = SITE + '/' + ('' if fn == 'index.html' else fn[:-10] if fn.endswith('/index.html') else fn[:-5])
    hsh = hashlib.md5(_norm(pages[fn]).encode()).hexdigest()
    if fn not in LM:
        import subprocess
        gd = subprocess.run(['git', '-C', OUT, 'log', '-1', '--format=%cs', '--', fn], capture_output=True, text=True).stdout.strip()
        LM[fn] = [hsh, gd or NOW]
    elif LM[fn][0] != hsh: LM[fn] = [hsh, NOW]
    urls.append(f'<url><loc>{loc}</loc><lastmod>{LM[fn][1]}</lastmod><priority>{pr}</priority></url>')
json.dump(LM, open(LMF, 'w'))
# 최신성 표시: 스키마 dateModified와 화면의 업데이트 날짜를 sitemap lastmod와 똑같이 맞춘다
for fn, pr in pri.items():
    d = LM[fn][1]; fp = os.path.join(OUT, fn); h = open(fp, encoding='utf-8').read()
    if '"dateModified"' in h: h = re.sub(r'"dateModified": ?"[0-9-]+"', f'"dateModified": "{d}"', h)
    else:
        loc = SITE + '/' + ('' if fn == 'index.html' else fn[:-5])
        wp = {"@context": "https://schema.org", "@type": "WebPage", "url": loc, "dateModified": d, "inLanguage": "ko", "isPartOf": {"@type": "WebSite", "name": NAME, "url": SITE + "/"}, "publisher": {"@type": "Organization", "name": NAME, "url": SITE + "/about"}}
        h = h.replace('</head>', '<script type="application/ld+json">' + json.dumps(wp, ensure_ascii=False) + '</script></head>', 1)
    if '<html lang="ko' in h and 'class="upd"' not in h:
        h = h.replace('</main>', f'<p class="note center upd">마지막 업데이트 {d} · <a href="/about">운세보는 호랭이 편집팀</a></p></main>', 1)
    open(fp, 'w', encoding='utf-8').write(h)
# 사이트맵: 인덱스(sitemap.xml) + 묶음별 파일. 서치콘솔에서 묶음별 색인 현황을 따로 볼 수 있다
def _grp(u):
    p = u[len(SITE):]
    for k, pre in (('dream', ('/kkum',)), ('tarot', ('/tarot-card', '/tarot', '/column/tarot')), ('column', ('/column',)), ('year', ('/tti', '/year', '/2027', '/family', '/tojeong', '/son-eomneun-nal', '/calendar-2027')), ('intl', ('/en', '/ja', '/zh', '/es', '/pt', '/id', '/vi', '/th', '/tr'))):
        if p.startswith(pre): return k
    return 'service'
_G = {}
for x in urls:
    if INTL_HOLD and _grp(re.search(r'<loc>(.*?)</loc>', x).group(1)) == 'intl': continue
    _G.setdefault(_grp(re.search(r'<loc>(.*?)</loc>', x).group(1)), []).append(x)
for os_ in [f for f in os.listdir(OUT) if f.startswith('sitemap-') and f.endswith('.xml')]: os.remove(os.path.join(OUT, os_))
for k, v in _G.items():
    open(os.path.join(OUT, f'sitemap-{k}.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(v) + '</urlset>')
SM = '<?xml version="1.0" encoding="UTF-8"?>\n<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<sitemap><loc>{SITE}/sitemap-{k}.xml</loc><lastmod>{max(re.findall(r"<lastmod>(.*?)</lastmod>", "".join(v)))}</lastmod></sitemap>' for k, v in sorted(_G.items())) + '</sitemapindex>'
open(os.path.join(OUT, 'sitemap.xml'), 'w').write(SM)
open(os.path.join(OUT, 'sitemap-pages.xml'), 'w').write(SM)  # 예전에 제출한 주소가 끊기지 않게 같은 인덱스를 둔다(주소 중복 아님)
print('sitemap', {k: len(v) for k, v in _G.items()})
# RSS (네이버 서치어드바이저 RSS 제출용)
items = []
for fn in sorted([k for k in pri if k.startswith(('column/', 'kkum/', 'tarot-card/', 'tti/')) or k in ('manseryeok.html', 'lunar-converter.html', 'unse-ppopgi.html', 'calendar-2027.html', 'son-eomneun-nal.html', 'dohwasal.html', 'yeokmasal.html', 'ohaeng.html', 'year.html', '2027.html', 'tojeong.html', 'kkumhaemong.html')], key=lambda k: LM[k][1], reverse=True)[:200]:
    h = pages[fn]; t = re.search(r'<title>(.*?)</title>', h).group(1); d = re.search(r'name="description" content="([^"]*)"', h).group(1)
    loc = SITE + '/' + fn[:-5]
    dt = datetime.datetime.fromisoformat(LM[fn][1]).strftime('%a, %d %b %Y 09:00:00 +0900')
    items.append(f'<item><title>{t}</title><link>{loc}</link><guid>{loc}</guid><description>{d}</description><pubDate>{dt}</pubDate></item>')
open(os.path.join(OUT, 'rss.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>운세보는 호랭이</title><link>' + SITE + '/</link><description>무료 운세·꿈해몽·타로·만세력</description><language>ko</language>' + ''.join(items) + '</channel></rss>')
open(os.path.join(OUT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n')
nf = page('/404', '페이지를 찾을 수 없어요 | 운세보는 호랭이', '요청한 페이지가 없어요.', '앗, 길을 잃었어요 ☁️', '<section class="card center"><p>찾는 페이지가 없어요.</p><a class="btn" href="/">홈으로 가기</a></section>', '', None, None, app=False)
nf=re.sub(r'<link rel="canonical"[^>]*>','<meta name="robots" content="noindex">',nf)
open(os.path.join(OUT, '404.html'), 'w', encoding='utf-8').write(ver(nf))
# 정적 호스팅 공통 리다이렉트(Cloudflare Pages/Netlify)
open(os.path.join(OUT, 'googleacc0b96bdeb95685.html'), 'w').write('google-site-verification: googleacc0b96bdeb95685.html')
print('built', len(pages), 'pages ->', os.path.abspath(OUT))
