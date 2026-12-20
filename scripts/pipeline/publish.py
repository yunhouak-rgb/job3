import re,json,html,sys
G='color:var(--gold);font-weight:600;'
def publish(sl,t,d,hubfile,catname,date,backlinks):
    f=hubfile;s=open(f,encoding='utf-8').read()
    if f'/blog/{sl}"' not in s:
        card=f'<a href="/blog/{sl}" class="post-item fade-up">\n        <div><div class="post-item__cat">{catname}</div><div class="post-item__title">{t}</div><div class="post-item__desc">{d}</div></div>\n        <div class="post-item__date">{date[:7].replace("-",".")}</div>\n      </a>\n      '
        s=s.replace('<div class="post-list">','<div class="post-list">'+card,1)
        m=re.search(r'("@type": "ItemList".*?"itemListElement": )(\[.*?\])(\}</script>)',s,re.S)
        il=json.loads(m.group(2)); il.insert(0,{"@type":"ListItem","position":0,"url":f"https://jobok.co.kr/blog/{sl}"})
        for i,x in enumerate(il): x['position']=i+1
        s=s[:m.start(2)]+json.dumps(il,ensure_ascii=False)+s[m.end(2):]
        open(f,'w',encoding='utf-8').write(s)
    f='sitemap.xml';s=open(f,encoding='utf-8').read()
    if f'/blog/{sl}<' not in s: s=s.replace('</urlset>',f'  <url>\n    <loc>https://jobok.co.kr/blog/{sl}</loc>\n    <lastmod>{date}</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.8</priority>\n  </url>\n</urlset>'); open(f,'w',encoding='utf-8').write(s)
    f='rss.xml';s=open(f,encoding='utf-8').read()
    if f'/blog/{sl}<' not in s:
        it=f'<item><title>{html.escape(t)}</title><link>https://jobok.co.kr/blog/{sl}</link><guid>https://jobok.co.kr/blog/{sl}</guid><description>{html.escape(d)}</description><category>{catname}</category><pubDate>{date} 09:00:00 +0900</pubDate></item>\n'
        import datetime; dt=datetime.date.fromisoformat(date); pd=dt.strftime('%a, %d %b %Y')+' 09:00:00 +0900'
        it=it.replace(f'{date} 09:00:00 +0900',pd)
        k=s.find('<item>'); s=s[:k]+it+s[k:]
        s=re.sub(r'<lastBuildDate>[^<]*</lastBuildDate>',f'<lastBuildDate>{pd}</lastBuildDate>',s,1); open(f,'w',encoding='utf-8').write(s)
    for p,txt in backlinks:
        f=p if p.endswith('.html') else f'blog/{p}.html'; s=open(f,encoding='utf-8').read()
        mark=f'data-xl="b-{sl}"'
        if mark in s: continue
        k=s.find('<div class="src-box"'); k=k if k>=0 else s.find('<h2>자주 묻는 질문')
        if k<0: k=s.find('<div class="tool-seo">')+len('<div class="tool-seo">') if '<div class="tool-seo">' in s else -1
        if k<0: print('nopos',f); continue
        s=s[:k]+f'<p {mark}>{txt}</p>\n'+s[k:]; open(f,'w',encoding='utf-8').write(s); print('bl',f)
