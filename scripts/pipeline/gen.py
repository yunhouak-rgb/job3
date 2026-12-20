import re, json, html as H
REPO = '/home/claude/work/job3-site'
TPL = open(REPO + '/blog/withholding-tax-receipt.html', encoding='utf-8').read()
CP = json.load(open(REPO + '/cp-links.json', encoding='utf-8'))['items']
G = 'color:var(--gold);font-weight:600;'

def a(href, txt): return f'<a href="{href}" style="{G}">{txt}</a>'

def table(head, rows, minw=520):
    th = ''.join(f'<th style="text-align:left;padding:8px 10px 8px 0;border-bottom:2px solid var(--black);">{h}</th>' for h in head)
    out = []
    for i, r in enumerate(rows):
        bb = '' if i == len(rows) - 1 else 'border-bottom:1px solid var(--gray-100);'
        out.append('<tr>' + ''.join(f'<td style="padding:8px 10px 8px 0;{bb}vertical-align:top;">{c}</td>' for c in r) + '</tr>')
    return f'<div style="overflow-x:auto;margin:16px 0;"><table style="border-collapse:collapse;font-size:.88rem;min-width:{minw}px;"><tr>{th}</tr>' + ''.join(out) + '</table></div>'

def chips(head, sent, keys):
    cs = []
    for k in keys:
        v = CP[k]; lab = v.get('chip') or v['label'].replace(' 보기', '')
        cs.append(f'<a href="{v["url"]}" target="_blank" rel="sponsored nofollow noopener" data-cpk="{k}" onclick="if(typeof gtag!==\'undefined\')gtag(\'event\',\'cp_click\',{{item:\'{k}\',page:location.pathname,pos:\'chip\'}});" style="display:inline-flex;align-items:center;gap:4px;margin:4px 6px 4px 0;padding:8px 13px;border-radius:999px;background:#fff;border:1px solid #f0d4cc;color:#1f1f1f;font-weight:700;font-size:.85rem;text-decoration:none;box-shadow:0 1px 3px rgba(229,37,40,.08);">{lab}<span style="color:#e52528;font-weight:900;">›</span></a>')
    return ('<div data-cp-top="1" style="margin:22px 0;padding:16px 16px 12px;border-radius:16px;background:linear-gradient(135deg,#fff7f4,#fffaf6);border:1px solid #f7e1da;">'
            f'<div style="font-size:.76rem;font-weight:800;color:#e52528;letter-spacing:.02em;margin-bottom:4px;">🛒 {head}</div>'
            f'<div style="font-size:.9rem;line-height:1.7;color:var(--text-sub);margin-bottom:8px;">{sent}</div><div>' + ''.join(cs) +
            '</div><div style="font-size:.7rem;color:var(--text-muted,#999);margin-top:6px;">쿠팡 파트너스 링크 · 구매 시 일정액의 수수료를 받습니다</div></div>')

def srcbox(items):
    li = ''.join(f'<li style="margin:6px 0;"><a href="{u}" target="_blank" rel="noopener" style="color:var(--gold);font-weight:700;text-decoration:none;">{t}</a> — {n}</li>' for u, t, n in items)
    return f'<div class="src-box" style="margin:30px 0;padding:18px 20px;border:1.5px solid var(--gray-200);border-radius:12px;"><div style="font-size:.95rem;font-weight:900;color:var(--black);margin-bottom:6px;">출처</div><ul style="margin:0;padding-left:18px;font-size:.88rem;line-height:1.7;color:var(--text-sub);">{li}</ul></div>'

def steps_fig(title, items, cap):
    h = 38 + 80 * len(items)
    p = [f'<text x="0" y="22" font-size="18" font-weight="800" fill="#1a1a1a">{title}</text>']
    for i, (t, s) in enumerate(items):
        y = 38 + 80 * i
        p.append(f'<rect x="0" y="{y}" width="400" height="70" rx="10" fill="#fff8e7" stroke="#e8d9a8"/><circle cx="24" cy="{y+35}" r="13" fill="#c9a227"/><text x="24" y="{y+40}" text-anchor="middle" font-size="14" font-weight="800" fill="#fff">{i+1}</text><text x="48" y="{y+30}" font-size="17" font-weight="800" fill="#1a1a1a">{t}</text><text x="48" y="{y+53}" font-size="14.5" fill="#555">{s}</text>')
        if i < len(items) - 1: p.append(f'<path d="M24 {y+70} l0 10" stroke="#c9a227" stroke-width="2"/>')
    return f'<figure id="auto-fig" style="margin:24px 0;"><svg viewBox="0 0 400 {h}" width="100%" role="img" aria-label="{title}" xmlns="http://www.w3.org/2000/svg" style="max-width:460px;height:auto;font-family:inherit;display:block;">{"".join(p)}</svg><figcaption style="font-size:.8rem;color:var(--text-sub);margin-top:6px;">{cap}</figcaption></figure>'

def toolbox(links):
    b = ''.join(f'<a href="{h}" style="display:inline-block;margin:4px 8px 4px 0;padding:8px 14px;background:var(--white);border:1.5px solid var(--gold);border-radius:99px;color:var(--gold);font-size:.85rem;font-weight:700;text-decoration:none;">🔧 {t}</a>\n' for h, t in links)
    return f'<div class="inline-tool-box" style="background:var(--gray-50);border-radius:var(--radius);padding:20px 22px;margin:28px 0;">\n  <div style="font-size:.8rem;font-weight:700;color:var(--text-sub);margin-bottom:10px;">✦ 이 글과 함께 쓰면 좋은 무료 도구</div>\n{b}</div>'

def build(slug, title, desc, kw, date, answer, intro, toc, body, faq, related, cat=('마음관리', '/mind-care')):
    import os
    for h, _ in related:
        assert os.path.exists(REPO + h + '.html'), h
    s = TPL
    head, rest = s.split('<body>', 1)
    url = f'https://jobok.co.kr/blog/{slug}'
    E = lambda x: H.escape(x, quote=True)
    head = re.sub(r'<title>.*?</title>', f'<title>{H.escape(title, quote=False)} | 좋은 취업</title>', head)
    head = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + E(desc), head)
    head = re.sub(r'(<meta name="keywords" content=")[^"]*', lambda m: m.group(1) + E(kw), head)
    head = re.sub(r'(<link rel="canonical" href=")[^"]*', lambda m: m.group(1) + url, head)
    head = re.sub(r'(<meta property="og:title" content=")[^"]*', lambda m: m.group(1) + E(title) + ' | 좋은 취업', head)
    head = re.sub(r'(<meta property="og:description" content=")[^"]*', lambda m: m.group(1) + E(desc), head)
    head = re.sub(r'(<meta property="og:url" content=")[^"]*', lambda m: m.group(1) + url, head)
    head = re.sub(r'(<meta property="article:section" content=")[^"]*', lambda m: m.group(1) + cat[0], head)
    art = {"@context": "https://schema.org", "@type": "Article", "headline": title, "description": desc, "datePublished": date, "dateModified": date,
           "author": {"@type": "Organization", "name": "좋은 취업", "url": "https://jobok.co.kr/about"},
           "publisher": {"@type": "Organization", "name": "좋은 취업", "url": "https://jobok.co.kr/", "logo": {"@type": "ImageObject", "url": "https://jobok.co.kr/logo.png", "width": 512, "height": 512}},
           "mainEntityOfPage": {"@type": "WebPage", "@id": url}, "articleSection": cat[0], "image": ["https://jobok.co.kr/og-mind-care.png"], "inLanguage": "ko-KR"}
    fq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub('<[^>]+>', '', an)}} for q, an in faq]}
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "홈", "item": "https://jobok.co.kr/"},
        {"@type": "ListItem", "position": 2, "name": cat[0], "item": "https://jobok.co.kr" + cat[1]},
        {"@type": "ListItem", "position": 3, "name": title, "item": url}]}
    lds = re.findall(r'<script type="application/ld\+json">.*?</script>', head)
    for old, new in zip(lds, [art, fq, bc]):
        head = head.replace(old, '<script type="application/ld+json">' + json.dumps(new, ensure_ascii=False) + '</script>')
    # body
    i = rest.find('<main>'); j = rest.find('<div style="margin:40px 0 72px;">')
    faqh = '<h2>자주 묻는 질문 (FAQ)</h2>' + ''.join(f'<h3>Q. {q}</h3><p>{an}</p>' for q, an in faq)
    rel1 = '<div class="related-posts">관련 글 → ' + ' · '.join(a(h, t) for h, t in related[:3]) + '</div>'
    rel2 = '<div class="related-posts"><div class="container"><h3 style="font-size:1rem;font-weight:900;margin-bottom:14px;">함께 읽으면 좋은 글</h3><ul style="list-style:none;padding:0;margin:0;">' + ''.join(
        f'<li style="padding:8px 0;border-bottom:1px solid var(--gray-100);"><a href="{h}" style="color:var(--text);text-decoration:none;font-size:.92rem;font-weight:400;">{t}</a></li>' for h, t in related) + '</ul></div></div>\n    '
    tocs = '<div style="background:var(--gray-50);border-radius:var(--radius);padding:20px 24px;margin:28px 0;">\n  <div style="font-size:.85rem;font-weight:700;color:var(--text-sub);margin-bottom:12px;">📑 목차</div>\n  <ol style="margin:0;padding-left:20px;font-size:.9rem;line-height:1.9;color:var(--text-sub);">' + ''.join(f'<li>{t}</li>' for t in toc) + '</ol>\n</div>'
    main = (f'<main>\n  <nav class="breadcrumb"><div class="container"><a href="/">홈</a><span>›</span><a href="{cat[1]}">{cat[0]}</a><span>›</span>{H.escape(title, quote=False)}</div></nav>\n'
            f'  <div class="post-header"><div class="container">\n    <div class="post-header__label"><a href="{cat[1]}" style="color:var(--text-muted);text-decoration:none;">{cat[0]}</a></div>\n'
            f'    <h1 class="post-header__title">{H.escape(title, quote=False)}</h1>\n    <div class="post-header__meta"><span><a href="/about" style="color:inherit;text-decoration:none;">좋은 취업 · 15년차 인사담당자</a></span><span>{date}</span></div>\n  </div></div>\n'
            '  <div class="container"><div class="post-body"><p style="font-size:.78rem;color:var(--text-muted,#999);margin:0 0 14px;">이 글에는 쿠팡 파트너스 링크가 있으며, 이를 통해 구매하면 일정액의 수수료를 받습니다.</p>\n'
            f'<div class="answer-box"><b>핵심 답변</b>{answer}</div>\n{intro}\n{tocs}\n{body}\n{faqh}\n{rel1}\n{rel2}')
    out = head + '<body>' + rest[:i] + main + rest[j:]
    open(REPO + f'/blog/{slug}.html', 'w', encoding='utf-8').write(out)
    return out
