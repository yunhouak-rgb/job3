import os, sys, re
sys.path.insert(0, os.path.dirname(__file__))
from common import *
import p_main, p_2027, p_more, p_love, p_bujeok, p_zodiac, shutil

OUT = os.environ.get('OUT', '/home/claude/mgit')
shutil.copytree(os.path.join(os.path.dirname(__file__), '..', 'assets'), os.path.join(OUT, 'assets'), dirs_exist_ok=True)
pages = {
    'index.html': p_main.index(), 'saju.html': p_main.saju(), 'today.html': p_main.today(),
    '2027.html': p_2027.ny2027(), 'gunghap.html': p_more.gunghap(), 'tarot.html': p_more.tarot(),
    'test/love-animal.html': p_more.love_test(), 'love.html': p_love.love(), 'shop.html': p_love.shop(), **p_bujeok.pages(), **p_zodiac.pages(), 'about.html': p_more.about(), 'privacy.html': p_more.privacy(),
}
NAVER = os.environ.get('NAVER_VERIFY', '')
for fn, html in pages.items():
    if NAVER:
        html = html.replace('<!-- NAVER_VERIFY -->', f'<meta name="naver-site-verification" content="{NAVER}">')
    p = os.path.join(OUT, fn)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, 'w', encoding='utf-8').write(html)

pri = {**{k: '0.8' for k in p_bujeok.pages()}, **{k: '0.7' for k in p_zodiac.pages()}, 'index.html': '1.0', '2027.html': '0.9', 'love.html': '0.9', 'shop.html': '0.6', 'saju.html': '0.9', 'gunghap.html': '0.9', 'today.html': '0.8', 'tarot.html': '0.8', 'test/love-animal.html': '0.7', 'about.html': '0.3', 'privacy.html': '0.2'}
urls = []
for fn, pr in pri.items():
    loc = SITE + '/' + ('' if fn == 'index.html' else fn[:-5])
    urls.append(f'<url><loc>{loc}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>')
open(os.path.join(OUT, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(urls) + '</urlset>')
open(os.path.join(OUT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n')
nf = page('/404', '페이지를 찾을 수 없어요 | 몽글운세', '요청한 페이지가 없어요.', '앗, 길을 잃었어요 ☁️', '<section class="card center"><p>찾는 페이지가 없어요.</p><a class="btn" href="/">홈으로 가기</a></section>', '', None, None, app=False)
nf=re.sub(r'<link rel="canonical"[^>]*>','<meta name="robots" content="noindex">',nf)
open(os.path.join(OUT, '404.html'), 'w', encoding='utf-8').write(nf)
# 정적 호스팅 공통 리다이렉트(Cloudflare Pages/Netlify)
open(os.path.join(OUT, 'googleacc0b96bdeb95685.html'), 'w').write('google-site-verification: googleacc0b96bdeb95685.html')
print('built', len(pages), 'pages ->', os.path.abspath(OUT))
