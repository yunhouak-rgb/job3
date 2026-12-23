import json, os, re
import nav as NV
SITE = os.environ.get('SITE', 'https://unse.jobok.co.kr')
GA = 'G-Q8K3T3W5HZ'
NAME = '운세보는 호랭이'
TODAY = '2026-12-15'

MASCOT = '''<svg viewBox="0 0 120 100" xmlns="http://www.w3.org/2000/svg" aria-hidden="true"><defs><linearGradient id="mgg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#f6e4cc"/></linearGradient></defs><path d="M28 78c-14 0-22-9-22-20 0-10 8-18 18-19 2-15 14-26 30-26 12 0 22 6 27 16 3-1 6-2 9-2 13 0 24 11 24 25s-11 26-25 26z" fill="url(#mgg)" stroke="#f3b7c9" stroke-width="3"/><circle cx="46" cy="54" r="5" fill="#2c3142"/><circle cx="74" cy="54" r="5" fill="#2c3142"/><circle cx="47.5" cy="52.3" r="1.6" fill="#fff"/><circle cx="75.5" cy="52.3" r="1.6" fill="#fff"/><path d="M54 62q6 6 12 0" stroke="#2c3142" stroke-width="3" fill="none" stroke-linecap="round"/><ellipse cx="36" cy="64" rx="6" ry="3.5" fill="#e9a15a" opacity=".8"/><ellipse cx="84" cy="64" rx="6" ry="3.5" fill="#e9a15a" opacity=".8"/><path d="M96 20l2.5 5 5.5.8-4 3.9.9 5.5-4.9-2.6-4.9 2.6.9-5.5-4-3.9 5.5-.8z" fill="#e0a43a"/></svg>'''
TG = '<img src="/img/tg-logo.webp" width="36" height="36" alt="">'

INTL = {'/': '', '/saju': 'saju', '/gunghap': 'compatibility', '/test/past-life': 'past-life'}


RAWOG = "https://raw.githubusercontent.com/yunhouak-rgb/job3/mongle-site"


EMO = '[\U0001F000-\U0001FAFF\u2190-\u21ff\u2600-\u27bf\u2b00-\u2bff\ufe0f\u200d]+'
def noemo(s): return re.sub(r'\s{2,}', ' ', re.sub(EMO, ' ', s)).strip()
def header(h1, body):
    """제목 띠: 큰 제목 + 보조 제목 + 한 줄 소개 + 그림. 본문 맨 앞에 있던 그림·소개·작성 정보를 제목 옆으로 옮긴다."""
    parts = [x.strip() for x in re.split(EMO, h1) if x.strip()]
    t = parts[0] + (f'<small>{" ".join(parts[1:])}</small>' if len(parts) > 1 else '')
    img = lead = by = ''
    m = re.search(r'<p class="center note" style="margin-top:-12px">(.*?)</p>', body, re.S)
    if m and m.start() < 3000: by = f'<p class="by">{m.group(1)}</p>'; body = body.replace(m.group(0), '', 1)
    m = re.search(r'<div class="center"[^>]*>\s*(<img[^>]*>)\s*((?:<p[^>]*>(?:(?!</?(?:div|button|p)\b).)*?</p>)?)\s*</div>', body, re.S)
    if m and 'hero-img' in m.group(1) and len(re.sub('<(script|style).*?</\\1>', '', body[:m.start()], flags=re.S)) < 900:
        img = m.group(1).replace(' loading="lazy"', ''); lead = m.group(2); body = body.replace(m.group(0), '', 1)
    if not lead:
        m = re.match(r'\s*(?:<style.*?</style>\s*)?(<p class="center" style="color:var\(--sub\)[^>]*>.*?</p>)', body, re.S)
        if m: lead = m.group(1); body = body.replace(m.group(1), '', 1)
    if lead: lead = '<p class="ld">' + re.sub(r'^<p[^>]*>|</p>$', '', lead) + '</p>'
    return f'<div class="hero{" pic" if img else ""}"><div><h1>{t}</h1>{lead}{by}</div>{img}</div>', body
def page(path, title, desc, h1, body, scripts='', faq=None, crumbs=None, og_title=None, app=True, kw='', og_img=None):
    ny27b = '' if path == '/' or path.startswith(('/2027', '/year', '/family', '/shop', '/404', '/privacy', '/about')) else '<section class="card center ny27b" style="background:linear-gradient(135deg,#fbefdc,#f6e4cc)"><b style="font-size:1.08rem">🧧 2027 정미년, 내 운이 강한 달은?</b><p style="margin:6px 0 10px;color:var(--sub)">생년월일만 넣으면 1~3월 운세를 무료로 바로 보여 드려요</p><a class="btn w" href="/2027" onclick="MG.ev(\'mg_ny27_banner\',{from:location.pathname})">무료로 2027 운세 보기 →</a></section>'
    url = SITE + (path if path != '/' else '/')
    alt = ''
    if path in INTL:
        alt = f'<link rel="alternate" hreflang="ko" href="{url}">' + ''.join(f'<link rel="alternate" hreflang="{ {'zh':'zh-Hant'}.get(x, x)}" href="{SITE}/{x}/{INTL[path]}">' for x in ['en', 'ja', 'zh', 'es', 'pt', 'id', 'vi', 'th', 'tr']) + f'<link rel="alternate" hreflang="x-default" href="{SITE}/en/{INTL[path]}">'
    g = NV.group_of(path)
    if crumbs and g and path != g[2] and crumbs[0][1] != g[2] and not (len(crumbs) > 1 and crumbs[0][1] != '/columns'):
        crumbs = [(g[1], g[2])] + [x for x in crumbs if x[1] != '/columns']
    crumbs = [(noemo(a), b) for a, b in crumbs] if crumbs else crumbs
    body = re.sub(r'(<(?:button|a)[^>]*class="btn[^>]*>)([^<]*)(</)', lambda m: m.group(1) + noemo(m.group(2)) + m.group(3), body)
    hero, body = ('', body) if path == '/' else header(h1, body)
    h1 = noemo(h1)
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
        ld.append({"@context": "https://schema.org", "@type": "WebSite", "name": NAME, "url": SITE + '/', "inLanguage": "ko"}); ld.append({"@context": "https://schema.org", "@type": "Organization", "name": NAME, "url": SITE + '/', "logo": SITE + '/img/tg-logo.webp', "description": "가입 없이 쓰는 무료 운세 사이트. 사주·궁합·신년운세 계산기와 꿈해몽·타로 풀이", "sameAs": ["https://www.instagram.com/mongle.unse/", "https://www.threads.com/@mongle.unse", "https://www.youtube.com/@mongleunse"]})
    ldh = ''.join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + '</script>' for x in ld)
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
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css" media="print" onload="this.media='all'">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Jua&family=Gowun+Batang:wght@700&display=swap" media="print" onload="this.media='all'">
<noscript><link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Jua&family=Gowun+Batang:wght@700&display=swap"></noscript>
<link rel="stylesheet" href="/assets/style.css">
{ldh}
<script async src="https://www.googletagmanager.com/gtag/js?id={GA}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','{GA}',(function(){{var q=new URLSearchParams(location.search),u=[];q.forEach(function(v,k){{if(k.indexOf('utm_')===0)u.push(k+'='+encodeURIComponent(v));}});var r=document.referrer;if(r.indexOf(location.origin)===0)r=r.split(/[?#]/)[0];return {{page_location:location.origin+location.pathname+(u.length?'?'+u.join('&'):''),page_referrer:r}};}})());</script>
</head><body>
<header class="top"><div class="wrap"><a class="logo" href="/">{TG}{NAME}</a>{NV.top(path)}</div></header>
{NV.sub(path)}
<div class="shell{" one" if not NV.side(path) else ""}{" home" if path in ("/", "/columns", "/shop") else ""}"><main class="wrap">{crumb}
{hero}
{body}
{ny27b}{faqh}
</main>{NV.side(path)}</div>
<footer><div class="wrap">{NV.foot()}<div>{TG}</div><div><a href="/about">소개</a><a href="/privacy">개인정보처리방침</a><a href="/sitemap.xml">사이트맵</a></div><div><a href="/en/" hreflang="en">English</a><a href="/ja/" hreflang="ja">日本語</a><a href="/es/" hreflang="es">Español</a><a href="/pt/" hreflang="pt">Português</a><a href="/tr/" hreflang="tr">Türkçe</a><a href="/zh/" hreflang="zh-Hant">繁體中文</a><a href="/id/" hreflang="id">Bahasa Indonesia</a><a href="/vi/" hreflang="vi">Tiếng Việt</a><a href="/th/" hreflang="th">ไทย</a></div><p>운세보는 호랭이의 모든 풀이는 전통 명리·타로 상징을 바탕으로 한 재미 콘텐츠예요. 중요한 결정은 스스로 판단해 주세요.</p><p>© 2026 {NAME}</p></div></footer>
<nav class="tabbar" aria-label="하단 메뉴">{NV.tabbar(path)}</nav>{NV.sheet(path)}
<script src="/assets/core.js"></script>
{scripts}
</body></html>'''
