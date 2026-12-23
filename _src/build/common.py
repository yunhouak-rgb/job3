import json, os
SITE = os.environ.get('SITE', 'https://unse.jobok.co.kr')
GA = 'G-Q8K3T3W5HZ'
NAME = '운세보는 호랭이'
TODAY = '2026-12-15'

MASCOT = '''<svg viewBox="0 0 120 100" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><defs><linearGradient id="mgg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#f6e4cc"/></linearGradient></defs><path d="M28 78c-14 0-22-9-22-20 0-10 8-18 18-19 2-15 14-26 30-26 12 0 22 6 27 16 3-1 6-2 9-2 13 0 24 11 24 25s-11 26-25 26z" fill="url(#mgg)" stroke="#f3b7c9" stroke-width="3"/><circle cx="46" cy="54" r="5" fill="#2c3142"/><circle cx="74" cy="54" r="5" fill="#2c3142"/><circle cx="47.5" cy="52.3" r="1.6" fill="#fff"/><circle cx="75.5" cy="52.3" r="1.6" fill="#fff"/><path d="M54 62q6 6 12 0" stroke="#2c3142" stroke-width="3" fill="none" stroke-linecap="round"/><ellipse cx="36" cy="64" rx="6" ry="3.5" fill="#e9a15a" opacity=".8"/><ellipse cx="84" cy="64" rx="6" ry="3.5" fill="#e9a15a" opacity=".8"/><path d="M96 20l2.5 5 5.5.8-4 3.9.9 5.5-4.9-2.6-4.9 2.6.9-5.5-4-3.9 5.5-.8z" fill="#e0a43a"/></svg>'''
TG = '<img src="/img/tg-logo.webp" width="36" height="36" alt="">'

NAV = [('/', '홈', '🏠'), ('/2027', '신년운세', '🧧'), ('/year', '출생연도별', '🐯'), ('/family', '가족운세', '🏡'), ('/tojeong', '토정비결', '📜'), ('/kkumhaemong', '꿈해몽', '🌙'), ('/naming', '작명', '✍️'), ('/love', '연애운', '💘'), ('/gunghap', '궁합', '💞'), ('/bujeok', '부적', '🧧'), ('/saju', '사주', '🌙'), ('/manseryeok', '만세력', '🗓'), ('/today', '오늘운세', '☀️'), ('/tarot', '타로', '🔮'), ('/test/guardian', '테스트', '🐾'), ('/name-gunghap', '이름궁합', '💌'), ('/columns', '칼럼', '📚'), ('/shop', '상점', '🎁')]
TAB = ['/', '/2027', '/test/guardian', '/gunghap', '/today', '/shop']


INTL = {'/': '', '/saju': 'saju', '/gunghap': 'compatibility', '/test/past-life': 'past-life'}


RAWOG = "https://raw.githubusercontent.com/yunhouak-rgb/job3/mongle-site"


def page(path, title, desc, h1, body, scripts='', faq=None, crumbs=None, og_title=None, app=True, kw='', og_img=None):
    ny27b = '' if path.startswith(('/2027', '/year', '/family', '/shop', '/404', '/privacy', '/about')) else '<section class="card center ny27b" style="background:linear-gradient(135deg,#fbefdc,#f6e4cc)"><b style="font-size:1.08rem">🧧 2027 정미년, 내 운이 강한 달은?</b><p style="margin:6px 0 10px;color:var(--sub)">생년월일만 넣으면 1~3월 운세를 무료로 바로 보여 드려요</p><a class="btn w" href="/2027" onclick="MG.ev(\'mg_ny27_banner\',{from:location.pathname})">무료로 2027 운세 보기 →</a></section>'
    url = SITE + (path if path != '/' else '/')
    alt = ''
    if path in INTL:
        alt = f'<link rel="alternate" hreflang="ko" href="{url}">' + ''.join(f'<link rel="alternate" hreflang="{ {'zh':'zh-Hant'}.get(x, x)}" href="{SITE}/{x}/{INTL[path]}">' for x in ['en', 'ja', 'zh', 'es', 'pt', 'id', 'vi', 'th', 'tr']) + f'<link rel="alternate" hreflang="x-default" href="{SITE}/en/{INTL[path]}">'
    ld = []
    if app:
        ld.append({"@context": "https://schema.org", "@type": "WebApplication", "name": h1, "url": url,
                   "applicationCategory": "LifestyleApplication", "operatingSystem": "All", "inLanguage": "ko",
                   "offers": {"@type": "Offer", "price": "0", "priceCurrency": "KRW"}, "description": desc})
    if crumbs:
        items = [{"@type": "ListItem", "position": 1, "name": NAME, "item": SITE + '/'}]
        for i, (n, p) in enumerate(crumbs):
            items.append({"@type": "ListItem", "position": i + 2, "name": n, "item": SITE + p})
        ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items})
    if faq:
        ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]})
    if path == '/':
        ld.append({"@context": "https://schema.org", "@type": "WebSite", "name": NAME, "url": SITE + '/', "inLanguage": "ko"})
    ldh = ''.join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + '</script>' for x in ld)
    MAIN = ['/2027', '/year', '/family', '/gunghap', '/tojeong', '/kkumhaemong']
    nav = ''.join(f'<a href="{h}">{n}</a>' for h, n, _ in NAV if h in MAIN) + '<details class="more"><summary>전체 메뉴</summary><div class="dd">' + ''.join(f'<a href="{h}"><span>{e}</span>{n}</a>' for h, n, e in NAV if h not in MAIN and h != '/') + '</div></details><a class="shopbtn" href="/shop">상점</a>'
    tab = ''.join(f'<a href="{h}"><span>{e}</span>{n}</a>' for h, n, e in NAV if h in TAB)
    crumb = ''
    if crumbs:
        crumb = '<div class="crumb"><a href="/">홈</a>' + ''.join(f' › <a href="{p}">{n}</a>' for n, p in crumbs) + '</div>'
    faqh = ''
    if faq:
        faqh = '<section class="card faq"><h2>자주 묻는 질문</h2>' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in faq) + '</section>'
    return f'''<!DOCTYPE html>
<html lang="ko"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
{('<meta name="keywords" content="'+kw+'">') if kw else ''}
<link rel="alternate" type="application/rss+xml" title="운세보는 호랭이" href="/rss.xml"><link rel="canonical" href="{url}">{alt}
<meta property="og:type" content="website"><meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{og_title or title}"><meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{(RAWOG + og_img) if (og_img or "").startswith("/img/og/") else SITE + (og_img or "/og.jpg")}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:locale" content="ko_KR">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#f6eee1">
<!-- NAVER_VERIFY --><meta name="google-site-verification" content="tyzMlyTqUZjNMoar2ssAm8Mp-3mXF2uvJRkgolnlAYs">
<link rel="icon" href="/favicon.png" type="image/png"><link rel="apple-touch-icon" href="/favicon.png">
<link rel="stylesheet" href="/assets/style.css">
{ldh}
<script async src="https://www.googletagmanager.com/gtag/js?id={GA}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','{GA}',(function(){{var q=new URLSearchParams(location.search),u=[];q.forEach(function(v,k){{if(k.indexOf('utm_')===0)u.push(k+'='+encodeURIComponent(v));}});var r=document.referrer;if(r.indexOf(location.origin)===0)r=r.split(/[?#]/)[0];return {{page_location:location.origin+location.pathname+(u.length?'?'+u.join('&'):''),page_referrer:r}};}})());</script>
</head><body>
<header class="top"><div class="wrap"><a class="logo" href="/">{TG}{NAME}</a><nav class="menu">{nav}</nav></div></header>
<main class="wrap">{crumb}
<div class="hero"><h1>{h1}</h1></div>
{body}
{ny27b}{faqh}
</main>
<footer><div class="wrap"><div>{TG}</div><div><a href="/about">소개</a><a href="/privacy">개인정보처리방침</a><a href="/sitemap.xml">사이트맵</a></div><div><a href="/en/" hreflang="en">English</a><a href="/ja/" hreflang="ja">日本語</a><a href="/es/" hreflang="es">Español</a><a href="/pt/" hreflang="pt">Português</a><a href="/tr/" hreflang="tr">Türkçe</a><a href="/zh/" hreflang="zh-Hant">繁體中文</a><a href="/id/" hreflang="id">Bahasa Indonesia</a><a href="/vi/" hreflang="vi">Tiếng Việt</a><a href="/th/" hreflang="th">ไทย</a></div><p>운세보는 호랭이의 모든 풀이는 전통 명리·타로 상징을 바탕으로 한 재미 콘텐츠예요. 중요한 결정은 스스로 판단해 주세요.</p><p>© 2026 {NAME}</p></div></footer>
<nav class="tabbar">{tab}</nav>
<script src="/assets/core.js"></script>
{scripts}
</body></html>'''
